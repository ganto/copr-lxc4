# https://github.com/lxc/distrobuilder
%global goipath github.com/lxc/distrobuilder
Version:        3.4.0
%gometa

%global godocs      AUTHORS CONTRIBUTING.md
%global golicenses  COPYING

Name:           distrobuilder
Release:        0.1%{?dist}
Summary:        System container image builder for LXC and Incus

License:        Apache-2.0
URL:            %{gourl}
Source0:        https://linuxcontainers.org/downloads/distrobuilder/%{name}-%{version}.tar.gz
Patch0:         %{name}-%{version}-Disable-online-tests.patch
# Backport of https://github.com/lxc/distrobuilder/commit/d163c3913e8eed40f06440990c4d406b0fb97495
Patch1:         %{name}-%{version}-Fix-vet-errors-in-compression-level-messages.patch

BuildRequires:  gnupg2
BuildRequires:  gpgme-devel
BuildRequires:  help2man
BuildRequires:  btrfs-progs-devel
BuildRequires:  squashfs-tools

Requires:       gnupg2
Requires:       rsync
Requires:       squashfs-tools
Requires:       tar
Requires:       util-linux-core
Requires:       xz

Recommends:     debootstrap
Recommends:     genisoimage
Recommends:     gzip
Recommends:     hivex

%description
%{summary}.

%gopkg

%prep
%goprep -k
%patch 0 -p1
%patch 1 -p1

%generate_buildrequires

%build

%gobuild -o %{gobuilddir}/bin/%{name} %{goipath}/%{name}

help2man %{gobuilddir}/bin/%{name} -n "System container image builder" --no-info --no-discard-stderr > %{name}.1

%install
%gopkginstall
install -m 0755 -vd                     %{buildroot}%{_bindir}
install -m 0755 -vp %{gobuilddir}/bin/* %{buildroot}%{_bindir}/

install -m 0755 -vd                     %{buildroot}%{_mandir}/man1
install -m 0644 -vp %{name}.1           %{buildroot}%{_mandir}/man1/

%check
%gocheck

%files
%license %{golicenses}
%doc doc/examples
%{_bindir}/%{name}
%{_mandir}/man1/%{name}.1.*

%gopkgfiles

%changelog
* Tue Dec 22 2026 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 3.4.0-0.1
- Update to 3.4.0

* Mon Mar 16 2026 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 3.3.1-0.1
- Update to 3.3.1.

* Sun Aug 24 2025 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 3.2-0.1
- Update to 3.2
- Remove doc sub-package

* Sun Nov 03 2024 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 3.1-0.1
- Update to 3.1.

* Sun Nov 19 2023 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 3.0-0.1
- Update to 3.0.
- Create subpackage for documentation

* Wed Jun 29 2022 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 2.1-0.1
- Update to 2.1.

* Sun Feb 27 2022 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 2.0-0.2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_36_Mass_Rebuild

* Thu Oct 28 2021 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 2.0-0.1
- Update to 2.0.

* Sun Aug 22 2021 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 1.3-0.1
- Update to 1.3.

* Wed Apr 14 2021 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 1.2-0.1
- Update to 1.2.

* Sat Oct 03 2020 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 1.1-0.1
- Update to 1.1.

* Thu Oct 24 2019 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 1.0-0.1
- Update to 1.0
- Add man-page through help2man

* Wed Jul 10 2019 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 0-0.1.20190710gitd686c88
- Update to commit d686c88 from July 10, 2019

* Sat Sep 22 2018 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 0-0.1.20180707git7274ea2
- Update to commit 7274ea2 from Jul 7, 2018

* Fri Jun 01 2018 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 0-0.1.20180522gita15b067
- Update to commit a15b067 from May 22, 2018

* Tue May 08 2018 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 0-0.1.20180428git406fd5f
- Update to commit 406fd5f from Apr 28, 2018

* Wed Apr 04 2018 Reto Gantenbein <reto.gantenbein@linuxmonk.ch> 0-0.1.20180403gitc0e1763
- Initial package
