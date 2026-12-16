# Ro-KDE-KWin: the Ro-ASD window decoration plugin, derived from KDE Aurorae (v2 engine).
# Built from the Aurorae source archive plus the Ro patches in patches/aurorae (see README.md); no Fedora package is replaced.
%global aurorae_version 6.8.4

Name:           ro-kwin-aurorae
Version:        0.1.3
Release:        1%{?dist}
Summary:        Ro-ASD window decoration plugin, derived from KDE Aurorae
License:        GPL-2.0-or-later
URL:            https://github.com/Project-Ro-ASD/Ro-KDE-KWin
Source0:        https://download.kde.org/stable/plasma/%{aurorae_version}/aurorae-%{aurorae_version}.tar.xz
# Ro patches, in order (tests/check-spec.sh checks that every patches/aurorae/*.patch is listed)
Patch0:         0001-aurorae-ro-centre-caption-on-title-bar.patch
Patch1:         0002-aurorae-ro-plugin-and-theme-dir.patch
Patch2:         0003-aurorae-ro-tiled-edges.patch
Patch3:         0004-aurorae-ro-follow-colour-scheme.patch

BuildRequires:  cmake
BuildRequires:  extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  kf6-rpm-macros
BuildRequires:  cmake(Qt6Core)
BuildRequires:  cmake(Qt6DBus)
BuildRequires:  cmake(Qt6Quick)
BuildRequires:  cmake(Qt6UiTools)
BuildRequires:  cmake(Qt6Widgets)
BuildRequires:  cmake(KF6ColorScheme)
BuildRequires:  cmake(KF6Config)
BuildRequires:  cmake(KF6CoreAddons)
BuildRequires:  cmake(KF6I18n)
BuildRequires:  cmake(KF6KCMUtils)
BuildRequires:  cmake(KF6NewStuff)
BuildRequires:  cmake(KF6Package)
BuildRequires:  cmake(KF6Svg)
BuildRequires:  cmake(KF6WindowSystem)
BuildRequires:  cmake(KDecoration3)

Requires:       kwin
# Button tooltips and the theme settings page come from Fedora's Aurorae.
Recommends:     aurorae

%description
The window decoration plugin of Ro-ASD. It is the Aurorae v2 engine with a
centred caption that stays at the middle of the title bar when the buttons are
on one side only. It is a separate plugin (org.ro.kwin.aurorae) next to
Fedora's Aurorae and reads its themes from /usr/share/ro-aurorae/themes, where
Ro-Theme installs Ro Dark and Ro Light.

%prep
%autosetup -p1 -n aurorae-%{aurorae_version}

%build
%cmake_kf6 -DBUILD_TESTING=OFF
%cmake_build --target aurorae_v2

%install
install -Dm0755 %{__cmake_builddir}/bin/org.ro.kwin.aurorae.so \
    %{buildroot}%{_qt6_plugindir}/org.kde.kdecoration3/org.ro.kwin.aurorae.so

%files
%license LICENSES/*
%{_qt6_plugindir}/org.kde.kdecoration3/org.ro.kwin.aurorae.so

%changelog
* Wed Dec 16 2026 Project Ro-ASD <contact@roasd.org> - 0.1.3-1
- Title bar follows the colour scheme for themes with FollowColorScheme=true:
  caption colour from the scheme, open windows repaint on scheme change
  (0004-aurorae-ro-follow-colour-scheme)

* Mon Dec 14 2026 Project Ro-ASD <contact@roasd.org> - 0.1.2-1
- Also build for aarch64; no change to the plugin.

* Sat Dec 12 2026 Project Ro-ASD <contact@roasd.org> - 0.1.1-1
- Drop the border, padding and rounded corners on the screen edge(s) a window is tiled
  against, like a maximised window; the other sides keep their decoration and resize
  handles.

* Fri Dec 11 2026 Project Ro-ASD <contact@roasd.org> - 0.1.0-1
- First package: the Aurorae v2 plugin from Aurorae 6.8.4 as org.ro.kwin.aurorae, reading
  ro-aurorae/themes, with the caption centred on the whole title bar (Ro-Theme-Docs WD-25).
