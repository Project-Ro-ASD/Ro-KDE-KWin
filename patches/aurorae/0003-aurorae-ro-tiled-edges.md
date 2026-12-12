## 0003-aurorae-ro-tiled-edges

- Upstream repository: https://invent.kde.org/plasma/aurorae.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/aurorae-6.8.4.tar.xz), applied after 0001 and 0002
- Fedora 44 package version checked: aurorae-6.8.4-1.fc44
- Affected upstream files:
  - v2/decoration.cpp (`Decoration::updateBorders`, `updateResizeOnlyBorders`, `updateSize`, `updateTitleBar`, `updateDecoration`, `updateShadow`, `updateBlur`, `paint`)
  - v2/decoration.h (new private helpers, `m_shadowPadding`; no public API change)
- Layer: window decoration drawing only
- Reason (Ro-ASD): a Quick Tiled window (tiled against a screen edge) is not maximised, so Aurorae kept the theme border (about 5 px), the theme padding and the rounded frame corners on the tiled side. The window therefore showed a gap and rounded corners against the screen edge while a maximised window is flush and square. The patch reads `DecoratedWindow::adjacentScreenEdges()` and applies the maximised treatment per edge: border 0 and padding 0 on a tiled side, the frame SVG border of that side disabled so its corners stay square, no resize-only border on a tiled side, and the inner border and shadow kept consistent with the reduced padding. The top border holds the title bar, so a window tiled against the top edge keeps it; only its padding and frame edge are dropped there. Re-run on `adjacentScreenEdgesChanged`. Checked in a Fedora 44 VM: Konsole tiled left keeps caption and buttons, the tiled sides are square and flush.
- Override considered: yes. The theme can set a smaller border and padding, but it would apply to every window; `kwinrc` and window rules give no per-edge decoration border or corner setting.
- Upstreamable: maybe, as an option; it follows the documented hint on `adjacentScreenEdges`.
- Verification: builds against Fedora 44 KDecoration 6.8.4 and KSvg 6.32 (`cmake --build --target aurorae_v2`, no new warnings); `tests/check-patches.sh` applies it after 0001 and 0002 with `--fuzz=0`. Not tested in a live KWin session.
- Upgrade risk: low; only the per-edge border, padding, frame borders and shadow padding of a non-maximised window. On the next Plasma release check `adjacentScreenEdges()` in KDecoration and `FrameSvg::setEnabledBorders`.
