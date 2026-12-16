## 0004-aurorae-ro-follow-colour-scheme

- Upstream repository: https://invent.kde.org/plasma/aurorae.git
- Upstream base tag/commit: v6.8.4, applied after 0001, 0002 and 0003
- Fedora 44 package version checked: aurorae-6.8.4-1.fc44
- Affected upstream files:
  - v2/decorationtheme.cpp, v2/decorationtheme.h (new optional `[General] FollowColorScheme` key, default false)
  - v2/decoration.cpp, v2/decoration.h (caption colour from KWin's window-manager colours; palette/SVG refresh)
  - v2/decorationbutton.cpp, v2/decorationbutton.h (clear and reconnect button SVG caches on colour-scheme changes)
- Layer: window decoration drawing only
- Reason (Ro-ASD): Ro-Theme is moving its decoration and button SVGs to KSvg colour-scheme classes (`currentColor`, `ColorScheme-...`). New windows picked up the scheme colours, but already open windows kept the old colours after `plasma-apply-colorscheme`, and the caption colour always came from the theme rc. With `[General] FollowColorScheme=true` the caption uses `DecoratedWindow::color(Active/Inactive, Foreground)` (the scheme's `[WM]` active/inactive foreground), and on `DecoratedWindow::paletteChanged` the decoration and button frame SVG caches are cleared and repainted; `KSvg::Svg::repaintNeeded` is also connected so a KSvg colour change updates the frame and shadow. Themes without the key keep the rc caption colours and the old behaviour.
- Override considered: yes. Colours and SVGs are owned by Ro-Theme, but KWin only offers live palette changes to the decoration; no theme or `kwinrc` key can make already open windows refresh their decoration.
- Upstreamable: maybe, as an option; `FollowColorScheme` defaults to false and is Ro-specific.
- Verification: `cmake --build --target aurorae_v2` against Fedora 44 KDecoration 6.8.4 and KSvg 6.33 (KSvg 6.32 ABI, no new warnings in the changed files); `tests/check-patches.sh` applies the patch after 0001-0003 with `--fuzz=0`. Not tested in a live KWin session.
- Upgrade risk: low; all new behaviour is behind the opt-in key and only uses `paletteChanged`, `DecoratedWindow::color()`, `KSvg::Svg::clearCache/repaintNeeded`. On the next Plasma release check those APIs and the `[WM]` foreground colours.
