## 0001-aurorae-ro-centre-caption-on-title-bar

- Upstream repository: https://invent.kde.org/plasma/aurorae.git
- Upstream base tag/commit: v6.8.4 (release tarball https://download.kde.org/stable/plasma/6.8.4/aurorae-6.8.4.tar.xz)
- Fedora 44 package version checked: aurorae-6.8.4-1.fc44
- Affected upstream files:
  - v2/decoration.cpp (`Decoration::paint`: where the caption is drawn)
- Layer: window decoration drawing only
- Reason (Ro-ASD): Ro-Theme-Docs WD-25. Upstream centres a centred caption between the left and right button groups. Ro has buttons on the right only, so the caption sat about 42 px left of the window centre (about 27 px in narrow dialogs). With the patch a centred caption is centred on the whole title bar; a caption that does not fit there moves toward the wider side and never leaves the original caption area, so it never runs under the buttons.
- Override considered: yes. The Aurorae theme only chooses left/centre/right within the area between the button groups; padding in the theme would shift every window by a fixed amount and break when the buttons change.
- Upstreamable: maybe, as an option; upstream Breeze has the same behaviour.
- Verification: built against Fedora 44 KDecoration 6.8.4; nested `kwin_wayland --virtual` with the Ro theme: short caption at the window centre, long caption elided and clear of the buttons (screenshots in Ro-Theme-Docs WD-25).
- Upgrade risk: low; one block in the caption paint code.
