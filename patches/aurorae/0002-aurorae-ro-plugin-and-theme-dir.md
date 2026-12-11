## 0002-aurorae-ro-plugin-and-theme-dir

- Upstream repository: https://invent.kde.org/plasma/aurorae.git
- Upstream base tag/commit: v6.8.4, applied after 0001
- Fedora 44 package version checked: aurorae-6.8.4-1.fc44
- Affected upstream files:
  - v2/CMakeLists.txt (plugin file name `org.ro.kwin.aurorae`)
  - v2/decorationthemeprovider.cpp, v2/decorationtheme.cpp (theme directory `ro-aurorae/themes/`)
- Layer: packaging / plugin identity
- Reason (Ro-ASD): the package must not replace Fedora's `aurorae` (no version race with Fedora updates). It installs a second decoration plugin next to Fedora's; Ro-Theme points `kwinrc` at it. Ro themes live in their own directory so that the window decoration settings list each Ro theme once, under this plugin, and not again under Fedora's Aurorae.
- Override considered: yes; reading `aurorae/themes/` would list Ro Dark and Ro Light twice in System Settings.
- Upstreamable: no, Ro-specific.
- Verification: the built plugin is `org.ro.kwin.aurorae.so`; KWin loads it with `library=org.ro.kwin.aurorae` and the Ro themes from `/usr/share/ro-aurorae/themes`.
- Upgrade risk: low; three path strings and one target property.
