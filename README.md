# Black Glass for MediaPortal 1.39

## Original project

- Original repository: https://github.com/Tgxcorporation/blackglass
- Original author(s): Tgx
- Licence: No licence file in the upstream repository; all rights remain with the author.
- This repository is an unofficial MediaPortal 1.39 port maintained by the
  Mediaportal-Plugin-Team. All credit for the original work remains with its authors.

Unofficial port of the **Black Glass** skin (upstream 2.8.1 by Tgx) to MediaPortal
1.39, x86 and x64. Black Glass is the classic dark glass skin with the curved
Basic Home tile wall, a theme folder (Xmas) and plugin window skins.

## Status

| Item | Value |
|---|---|
| Version | 2.8.14.2 (port) |
| Package | `BlackGlass-2.8.14.2-MP139.mpe1`, 74,244,276 bytes, 2,847 files |
| Resolution | Original 1280x720 skin layout (scaled by the MediaPortal 1.39 skin engine) |
| Static audit | 551 root XML, 0 parse errors; the 134 ingested plugin XML parse and resolve all imports (0 unresolved); plugin textures remain plugin-provided |
| Client test | x64 and x86: `Main: Skin is Black Glass using theme Skin default`; Basic Home renders the 7x3 curved tile wall with header logo, clock/date and selected `TV` label; Xmas theme renders on x64 (`using theme Xmas`) |
| Plugin sweep | x64 and x86, skin package alone: 56/56 plugin windows open, 0 skin errors |

## Changes

- 2.8.3.0: `FritzManager.xml` carries the FritzBox Feed label control (id 4711, property `headerLabel`) from the FritzBox plugin's Black Glass layout; FritzBox no longer logs a missing control id for Black Glass.
- 2.8.6.0: MPEIPlugin compatibility stub controls added to the Extensions layouts where the skin's older layout lacked the bound control ids (myextensions2.xml 9/10/11, myextensions2settings.xml 3, myextensions2info.xml 9); P4 sweep after standalone install into both portable clients: MPEIPlugin window 801 opens on all 21 complete skins x64 and x86 with 0 missing controls, 0 skin errors.
- 2.8.5.0: `myprograms.xml` adapted to the 1.39 MyPrograms layout contract: the Layout and Switch View buttons are menubutton controls (controls 2 and 5), Refresh stays control 4, and the window carries the invisible sort button stub (control 3). MyPrograms no longer logs missing control ids or button type conversion errors for Black Glass. Both the layout and its Xmas theme copy were adapted. P4 sweep after standalone install into both portable clients: MyPrograms window 3 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors.
- 2.8.4.0: `myEmulators.xml` (and the Xmas theme copy) carries the invisible MyEmulators compatibility stub controls (9 `headerText`, 101-110 `starimage1-10`) from the plugin layout; MyEmulators no longer logs missing control ids for Black Glass.
- Owns the plugin layouts: 308 plugin window layouts and media that plugin packages used to install into the Black Glass folder are now shipped by the skin package (444 plugin payload entries in the plugin manifests: 27 were already present, 109 divergent existing files were kept).
- `movingpictures.xml`, `TVSeries.xml`, `mvCentral.xml` and `myLyrics.xml` adopted the plugins' invisible compatibility stub controls; the existing Black Glass designs were kept.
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
- Plugin packages for MPEIPlugin, MyPrograms, PowerControl, ScreenControl,
  ShowTimes, VolumeControl and WorldClock log missing control ids against Black
  Glass's own older layouts (`myextensions2.xml:9-11`, `myprograms.xml:3`,
  `PowerControl.xml:5`, `ScreenControl.xml:3-4`, `ShowTimesGUI.xml:51-53,55,56`,
  `VolumeControl.xml:6-7`, `WorldClock.xml:4-6`). Those plugin packages must keep
  their own layouts until the Black Glass layouts define the controls.
- Black Glass HD, Black Glass Nova and Black Glass Nova HD are ported in
  separate repositories: [BlackGlassHD](https://github.com/gheitmann/BlackGlassHD),
  [BlackGlassNova](https://github.com/gheitmann/BlackGlassNova) and
  [BlackGlassNovaHD](https://github.com/gheitmann/BlackGlassNovaHD).

## Install

MediaPortal Configuration -> Extensions -> **File -> Install package** ->
`BlackGlass-2.8.6.0-MP139.mpe1`, then select Black Glass in the skin settings.

Origin and licence: see `NOTICE.md`.

## ShowTimes layout (2.8.7.0)

The skin now owns the ShowTimes layout: `tree/skin/Black Glass/ShowTimesGUI.xml` and the Xmas theme copy carries the per-skin layout ShowTimes 1.5.19 shipped, moved into the skin package. The older skin layout lacked the controls the plugin binds (listcontrol 50, headerLabel 51, detailsText 52, statusLabel 53, posterImage 55, fanartImage 56). ShowTimes 1.5.20 no longer ships skin files.

Package 2.8.7.0 rebuilt with the new layout (same payload file set). P4 sweep after standalone install into both portable clients: ShowTimes window 7111992 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-showtimes-fix-x64.log, logs/sweep-showtimes-fix-x86.log).

## MyFilms layout (2.8.8.0)

The skin carries the controls the MyFilms plugin binds (MyFilmsGUI.MyFilms [SkinControl] ids): the Xmas theme copy `tree/skin/Black Glass/Themes/Xmas/MyFilms.xml` now has invisible compatibility stubs for the bound ids the Xmas theme layout lacked (BtnGlobalUpdates 8, dummyFacade controls 36-41). The stubs are 1x1 at -10,-10, visible no; no design changes. MyFilms 6.1.5.1 no longer ships skin files.

Package 2.8.8.0 rebuilt with the replaced layout member(s) (tree/skin/Black Glass/Themes/Xmas/MyFilms.xml); bytes otherwise identical to the previous package. P4 sweep after standalone install into both portable clients: MyFilms window 7986 opens on x64 and x86, 0 missing controls, 0 skin errors; no MyFilms layout or control type errors in MediaPortal.log (logs/sweep-myfilms-final-x64.log, logs/sweep-myfilms-final-x86.log).

## WorldPlaces layout (2.8.9.0)

WorldPlaces 2.1.22 no longer installs skin files; the skin owns its WorldPlaces layouts. `tree/skin/Black Glass/WorldPlaces.xml` now carry WorldPlaces 2.1.22 layouts from the plugin repository Skins/Black Glass: status label id 8, list facade view, map image id 51 (#WorldPlaces.LocationItemMapImage), zoom button id 5 (#WorldPlaces.TranslationZoomMap), overlay #WorldPlaces.OverlayImage/#WorldPlaces.OverlayFooter.

Package 2.8.9.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: WorldPlaces window 7981 opens on all 21 selectable skins x64 and x86, 0 missing controls, 0 skin errors (logs/sweep-wp-fix-x64.log, logs/sweep-wp-fix-x86.log).

## WorldClock layout (2.8.10.0)

WorldClock 2.0.4 no longer installs skin files; the skin owns its WorldClock layout. `tree/skin/Black Glass/WorldClock.xml`, `tree/skin/Black Glass/Themes/Xmas/WorldClock.xml` now carry the invisible compatibility stub controls for the WorldClock plugin's [SkinControl] bindings (4 headerLabel, 5 footerLabel, 6 profileLabel).

Package 2.8.10.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after tree sync and after standalone install in both portable clients: WorldClock window 7978 opens on x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-worldclock-fix-x64.log, -x86.log, logs/sweep-worldclock-final-x64.log, -x86.log).

## MediaPortal 1.39 UI plugin layouts (2.8.11.0)

VolumeControl.xml, PowerControl.xml and ScreenControl.xml (plus their Xmas theme copies) now carry the 1.39 plugin layouts; they are the plugin projects' existing 1.39 per-skin layouts, the legacy layouts belonged to the discontinued upstream VolumeControl/PowerControl/ScreenControl/BingImage plugins (old window ids 7971/7983/7975/7974); the 1.39 plugin projects generated per-skin layouts for all maintained skins, the same layouts the other skins already carry. 

Package 2.8.11.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep after standalone install in both portable clients: VolumeControl (3362), PowerControl (3361), ScreenControl (3359), BingImage (3356) and MailTip (7970) windows open on the 8 rebuilt skins x64 and x86, 0 missing controls, 0 log errors, 0 skin errors (logs/sweep-ui133-x64.log, logs/sweep-ui133-x86.log, logs/sweep-ui133-amped-mailtip-x64.log).

## MyFilms detail layout compatibility (2.8.12.0)

MyFilms 6.1.5.1 no longer installs skin files; the skin owns its MyFilms layouts. `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml`, `MyFilmsDetail.xml`, `MyFilmsDialogRating.xml` now carry the invisible MyFilms compatibility stubs the plugin binds ([SkinControl] fields of MyFilmsDetail / MyFilmsDialogSetRating: facadePersons 50, facadeMovieThumbs 51, ImgMovieThumbsDir 1002, dummyFacadeMovieThumbsAvailable 45, BtnMaj/BtnFirst/BtnLast 107/106/105, BtnTraktMenu 110, ImgDetFilm/ImgDetFilm2 2024/2023, ImgID2001/2002/2003/2012, ImgDD 2072, m_SearchAnimation 2080, ImgFanart/ImgFanartDir 1000/1001; rating dialog LblRating 5) and the rating heading (id 2) is a fadelabel like the plugin's own layout. Stubs are 1x1 at -10,-10 with `visible no`; no design changes. 

Package 2.8.12.0 rebuilt with the replaced layout member(s); bytes otherwise identical to the previous package. P4 sweep in both portable clients: MyFilmsDetail window 7987 and MyFilmsDialogRating window 7988 open on all 21 selectable skins x64 and x86, 0 missing controls, 0 type errors, 0 skin errors (logs/sweep-myfilms-detail-x64.log, logs/sweep-myfilms-detail-x86.log).

## MediaPortal 1.39 plugin layout fixes (2.8.13.0)

Round-2 plugin layout fixes for MediaPortal 1.39: `hiddenmenu_tab_up.png`, `SleepControl.xml`, `SleepControl.xml`, `mvCentral.xml`, `myEmulators.xml`, `mvCentral.xml`, `myEmulators.xml`. Control types in the plugin-owned [SkinControl] layouts match the classes the plugins cast to, missing textures are shipped by the skin, SleepControl (window 3360) and HTPCInfoSummary carry the controls the plugins bind.

Package 2.8.13.0 rebuilt with the replaced/added payload members; bytes otherwise identical to the previous package. Retested in both portable clients after the round-2 fixes; see mp-tools/final-verification for the per-case evidence.

## MailTip footer buttons (2.8.14.0)

`MailTip.xml`: the five footer buttons (control ids 2, 3, 4, 5, 9) are wider so "Loeschen/Papierkorb", "Alle loeschen", "Anhaenge speichern" and "Synchronisieren" are no longer clipped.

Package 2.8.14.0 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.

## MediaPortal 1.39 REVIEW baseline fixes (2.8.14.1)

MediaPortal 1.39 skin layout fix.

* Add `SkinInfo.xml` (window 7982, MediaPortal.Plugins.mySkinInfo.GUISkinInfo) with the contract controls 0, 1, 2 and 3 (skin info page with Back control). The skin previously had no layout for window 7982, so the plugin window fell back to the missing-skin-file screen.
* Package 2.8.14.1 rebuilt with the added payload member; all other bytes unchanged.
* Retested in both portable MediaPortal 1.39 clients (x64/x86); the SkinInfo window opens with the skin info page and Escape returns to Basic Home.

## MyFilms skin interface version header (2.8.14.2)

`MyFilms.xml` now carries the `<controls><settings><skininterfaceversion>` block (version 1.0) that the MyFilms plugin reads on every skin change. Without it the plugin shows the "Your MyFilms skin should be updated ... Required Version 'V1.0'" dialog.

Package 2.8.14.2 rebuilt with the replaced layout member; bytes otherwise identical to the previous package.
