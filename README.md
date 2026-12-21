# Black Glass for MediaPortal 1.39

Unofficial port of the **Black Glass** skin (upstream 2.8.1 by Tgx) to MediaPortal
1.39, x86 and x64. Black Glass is the classic dark glass skin with the curved
Basic Home tile wall, a theme folder (Xmas) and plugin window skins.

## Status

| Item | Value |
|---|---|
| Version | 2.8.1.999 (port) |
| Package | `BlackGlass-2.8.1.999-MP139.mpe1`, 66,114,243 bytes, 2,537 files |
| Resolution | Original 1280x720 skin layout (scaled by the MediaPortal 1.39 skin engine) |
| Static audit | 417 XML, 0 parse errors, 0 missing imports, 0 blocking issues, 0 unknown fonts; 73 unresolved texture names are plugin-provided (MediaBrowser, MyFilms, MyTorrents, Argus/TV plugins) |
| Client test | x64 and x86: `Main: Skin is Black Glass using theme Skin default`; Basic Home renders the 7x3 curved tile wall with header logo, clock/date and selected `TV` label; Xmas theme renders on x64 (`using theme Xmas`) |

## Changes

- Restored the missing kernel includes `common.time.xml`, `common.settings.xml`
  and `common.overlay.xml` from MediaPortal 1.39 (fonts mapped to Black Glass
  fonts, missing textures copied from 1.39 assets).
- Added safe overlay stubs/includes for obsolete plugin references
  (`MP-MyTorrents.common.overlay.xml`, `TVSeries.Overlay.xml`).
- Updated legacy window IDs to MediaPortal 1.39 IDs: `topbarhome` 3004 -> 3005,
  `screencontrol` 7975 -> 3359, `volumecontrol` 7971 -> 3362,
  `mediatipoverlay` 7979 -> 79800, `myemulators` 2497 -> 50910 and the Trakt
  list/related windows (87270->87276, 87277->87263, 87278->87262).
- Mapped undefined plugin-skin fonts (TitanLight*, fontB*, mediastream*,
  font11tc) to the existing Black Glass font set.
- Rebuilt the package with the original extension GUID
  `b152a9ee-1e6c-486e-8083-99dff5adc83f`; original 2,507 skin files and the Xmas
  theme are kept.
- `tools/build_mpe1.py` now writes the explicit package version and
  `AnyCPU` platform after MpeIndex indexing; MpeIndex otherwise rewrites these
  fields.

## Known limits

- Source is the 1280x720 upstream tree; MediaPortal 1.39 scales it at runtime.
  An optional 1.5x upscale of the full art set is not part of this port.
- Plugin windows whose plugins are not installed in the test client are
  documented as plugin-provided; the UI tests cover the Basic Home and Xmas
  themes only.
- Black Glass HD, Black Glass Nova and Black Glass Nova HD are ported in
  separate repositories: [BlackGlassHD](https://github.com/gheitmann/BlackGlassHD),
  [BlackGlassNova](https://github.com/gheitmann/BlackGlassNova) and
  [BlackGlassNovaHD](https://github.com/gheitmann/BlackGlassNovaHD).

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`BlackGlass-2.8.1.999-MP139.mpe1`, then select Black Glass in the skin settings.

Origin and licence: see `NOTICE.md`.
