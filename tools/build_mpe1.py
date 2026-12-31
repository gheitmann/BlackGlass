"""Build an installable .mpe1 for a skin tree with MpeCore-generated file list.

Usage:
  python tools/make_skin_mpe1.py --skin-dir <dir> --name "Apollo" --guid <guid> \
      --version 2.0.0.0 --author "..." --homepage "..." --forum "..." \
      --description "..." --output dist/Apollo-2.0.0.0-MP139.mpe1 \
      [--extra "<local file>=<destination>" ...] [--indexer <MpeIndex.exe>]

The description is generated, then indexed by MpeIndex.exe (which uses MpeCore
itself), and finally zipped with exactly the files the index lists. That keeps
UniqueFileList and payload identical, the mistake that broke earlier packages.
"""
from __future__ import annotations

import argparse
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import uuid
import xml.etree.ElementTree as ET
import zipfile
from pathlib import Path

DEFAULT_INDEXER = r"C:\OpenCode\aMPed\_incoming\mpe\MpeIndex.exe"

SECTIONS_TEMPLATE = r"C:\OpenCode\mp-tools\templates\sections.xml"


def normalize_wizard(root):
    """Replace <Sections> with the standard Welcome/Install/Setup Complete flow.

    MpeCore's wizard dereferences Package.Groups for any ConditionGroup and
    MpeInstaller.SectionPanels by PanelName without null checks. MpeIndex's own
    "Default" group references broke packages whose group was called "Skin files"
    and packages where only the Welcome section was present.
    """
    old = root.find("Sections")
    tpl = ET.parse(SECTIONS_TEMPLATE).getroot()
    for sec in tpl.find("Items").findall("SectionItem"):
        sec.set("ConditionGroup", "")
        sec.set("Condition", "None")
        for act in sec.iter("ActionItem"):
            act.set("ConditionGroup", "")
        ig = sec.find("IncludedGroups")
        if ig is not None:
            ig.clear()
    if old is not None:
        idx = list(root).index(old)
        root.remove(old)
        root.insert(idx, tpl)
    else:
        root.append(tpl)

SECTION_ACTION = "{0d7e4d1a-1f2f-4a0a-9b7f-0d1c6a1b2c31}"


def el(parent, tag, text=None, **attrs):
    node = ET.SubElement(parent, tag, attrs)
    if text is not None:
        node.text = str(text)
    return node


def version_node(parent, values):
    v = el(parent, "Version")
    for key, value in zip(("Major", "Minor", "Build", "Revision"), values):
        el(v, key, value)
    return v


def build_description(args, files):
    root = ET.Element("PackageClass")
    el(root, "Version", "2.0")   # Formatversion des Pakets, nicht die Skin-Version
    el(root, "Revision", 1)

    deps = el(root, "Dependencies")
    items = el(deps, "Items")
    dep = el(items, "DependencyItem")
    el(dep, "Type", "MediaPortal")
    el(dep, "Id")
    version_node(el(dep, "MinVersion"), (1, 4, 0, 0))
    version_node(el(dep, "MaxVersion"), (1, 999, 999, 999))
    el(dep, "WarnOnly", "true")
    el(dep, "Message", f"{args.name} targets MediaPortal 1.39. Other MP1 releases are unverified.")
    el(dep, "Name", "MediaPortal")
    el(dep, "Condition", "None")

    sections = el(root, "Sections")
    sec_items = el(sections, "Items")
    welcome = el(sec_items, "SectionItem", Guid=str(uuid.uuid5(uuid.NAMESPACE_DNS, args.name + "-welcome")),
                 Name="Welcome Screen", ConditionGroup="")
    params = el(welcome, "Params")
    p_items = el(params, "Items")
    for name, value, kind in (
        ("Header text", f"Welcome to the [{args.name}] Installer.", "String"),
        ("Description",
         f"This installs {args.name} {args.version_text} for MediaPortal 1.39.\n"
         "Close MediaPortal before continuing.", "String"),
    ):
        param = el(p_items, "SectionParam", Name=name)
        el(param, "Value", value)
        el(param, "ValueType", kind)
        el(param, "Description")

    general = el(root, "GeneralInfo")
    el(general, "Name", args.name)
    el(general, "Id", args.guid)
    el(general, "Author", args.author)
    el(general, "HomePage", args.homepage)
    el(general, "ForumPage", args.forum)
    el(general, "UpdateUrl")
    version_node(general, args.version_values)
    el(general, "ExtensionDescription", args.description)
    el(general, "VersionDescription", args.version_notes)
    el(general, "ReleaseDate", args.release_date)
    el(general, "IsSkin", "true")
    el(general, "Location")
    el(general, "Tags", "skin")

    groups = el(root, "Groups")
    g_items = el(groups, "Items")
    group = el(g_items, "GroupItem", Name="Default")
    el(group, "DisplayName", f"{args.name} skin")
    el(group, "DefaulChecked", "true")
    el(group, "Description", f"{args.name} skin files")
    g_files = el(group, "Files")
    f_items = el(g_files, "Items")
    for local, dest, update in files:
        item = el(f_items, "FileItem", InstallType="CopyFile", SystemFile="false", Modified="true")
        el(item, "Param1")
        el(item, "UpdateOption", "NeverOverwrite" if update == "NeverOverwrite" else "AlwaysOverwrite")
        el(item, "LocalFileName", local)
        zip_name = "{CopyFile}\\" + str(uuid.uuid5(uuid.NAMESPACE_URL, local)) + "-" + os.path.basename(local)
        el(item, "ZipFileName", "Installer" + zip_name)
        el(item, "DestinationFilename", dest)
    return root


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--skin-dir", required=True)
    ap.add_argument("--name", required=True)
    ap.add_argument("--guid", required=True)
    ap.add_argument("--version", required=True, help="a.b.c.d")
    ap.add_argument("--author", default="")
    ap.add_argument("--homepage", default="")
    ap.add_argument("--forum", default="")
    ap.add_argument("--description", default="")
    ap.add_argument("--version-notes", default="")
    ap.add_argument("--release-date", default="")
    ap.add_argument("--extra", action="append", default=[], metavar="LOCAL=DESTINATION")
    ap.add_argument("--output", required=True)
    ap.add_argument("--indexer", default=DEFAULT_INDEXER)
    ap.add_argument("--workdir", default=None)
    args = ap.parse_args()

    args.version_values = [int(x) for x in args.version.split(".")]
    if len(args.version_values) != 4:
        sys.exit("--version braucht vier Zahlen")
    args.version_text = args.version

    skin_dir = Path(args.skin_dir).resolve()
    repo = skin_dir.parent
    for candidate in skin_dir.parents:
        if (candidate / ".git").exists():
            repo = candidate
            break
    work = Path(args.workdir or tempfile.mkdtemp(prefix="skinpkg-"))
    work.mkdir(parents=True, exist_ok=True)

    files = []
    for path in sorted(skin_dir.rglob("*")):
        if not path.is_file():
            continue
        rel = path.relative_to(skin_dir).as_posix()
        if rel.lower() == "skinsettings.xml":
            update = "NeverOverwrite"
        else:
            update = "Always"
        files.append((os.path.relpath(path, repo).replace(os.sep, "/"),
                      f"%Skin%\\{args.name}\\{rel.replace('/', chr(92))}", update))

    for spec in args.extra:
        local, dest = spec.split("=", 1)
        files.append((os.path.relpath(local, repo).replace(os.sep, "/"), dest, "Always"))

    description = build_description(args, files)
    template = work / "template.xml"
    ET.ElementTree(description).write(template, encoding="utf-8", xml_declaration=True)

    indexed = work / "indexed.xml"
    result = subprocess.run([args.indexer, str(template), str(indexed)], capture_output=True, text=True, cwd=str(repo))
    if result.returncode != 0 or not indexed.exists():
        sys.exit(f"MpeIndex fehlgeschlagen: {result.stdout} {result.stderr}")

    root = ET.parse(indexed).getroot()
    normalize_wizard(root)
    # MpeIndex derives some GeneralInfo fields itself; enforce the explicit package metadata.
    general = root.find("GeneralInfo")
    if general is not None:
        ver = general.find("Version")
        if ver is not None:
            for key, value in zip(("Major", "Minor", "Build", "Revision"), args.version_values):
                node = ver.find(key)
                if node is None:
                    node = ET.SubElement(ver, key)
                node.text = str(value)
        platform = general.find("PlatformCompatibility")
        if platform is None:
            platform = ET.SubElement(general, "PlatformCompatibility")
        platform.text = "AnyCPU"
    entries = root.findall("./Groups/Items/GroupItem/Files/Items/FileItem")
    unique = root.findall("./UniqueFileList/Items/FileItem")
    if not unique:
        sys.exit("UniqueFileList ist leer - MpeIndex hat nicht indexiert")

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    written = 0
    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for entry in entries:
            local = entry.findtext("LocalFileName")
            source = repo / local
            if not source.exists():
                sys.exit(f"fehlt: {local}")
            name = (entry.findtext("ZipFileName") or "").replace("\\", "/")
            archive.writestr(name, source.read_bytes())
            written += 1
        archive.writestr("MediaPortalExtension.xml", ET.tostring(root, encoding="utf-8", xml_declaration=True))

    with zipfile.ZipFile(output) as archive:
        if len(archive.namelist()) != written + 1:
            sys.exit("Zip-Einträge passen nicht zur Dateiliste")

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    Path(str(output) + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="utf-8")
    print(f"{output} | {output.stat().st_size} B | {written} Dateien + Manifest")
    print(f"SHA256 {digest}")
    print(f"UniqueFileList {len(unique)} Einträge")


if __name__ == "__main__":
    main()
