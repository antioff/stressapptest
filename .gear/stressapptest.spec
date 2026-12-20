# stressapptest.spec - Stressful Application Test (Google), packaged for
# ALT Linux p11 (AltLinux).
#
# NOTE (ASCII header): rpmbuild in ALT checks the beginning of a spec file
# and refuses it ("does not appear to be a specfile") when it contains
# non-ASCII bytes. This English header is therefore kept longer than 1 KiB
# and all detailed comments in Russian follow below it. Do not shorten it
# and do not put Russian text above the line of dashes.
#
# Package summary: stressapptest generates a realistic high load on
# memory, CPU caches, disk and network to find faulty RAM, CPU, chipset
# and storage. It is used to burn in servers (Supermicro X8DTL-6F and
# others) and to check spare parts before putting them into service.
#
# Upstream: https://github.com/stressapptest/stressapptest (Apache-2.0).
# The gear repo is a clone of upstream; branch afalina starts at the
# upstream tag and adds only .gear/, README-AFALINA.md and
# update-sources.sh. The tar rule packs the upstream tag v<version>.
#
# Build: ~/aflinux/git/RPM/build-gear.sh stressapptest (hasher p11).
# Update: ./update-sources.sh [-c] (merges the newest upstream tag, sets
# Version and Release, adds a changelog entry, tags the commit).
# Maintainer notes: README-AFALINA.md in this repository.
# -------------------------------------------------------------------------
# Пакет stressapptest: нагрузочный тест памяти, кешей процессора, дисков и
# сети от Google. Им проверяют серверы и запчасти (модули памяти,
# процессоры, платы) перед вводом в работу.
# В p11 пакета нет (в Sisyphus лежит старый импорт 1.0.9 из Fedora),
# поэтому собираем свежий upstream сами.

Name: stressapptest
Version: 1.0.11
Release: alt1
Summary: Stressful Application Test - memory, CPU and I/O stress test
License: Apache-2.0
Group: System/Kernel and hardware
Url: https://github.com/stressapptest/stressapptest
Packager: antioff <nobody@altlinux.org>

Source0: %name-%version.tar

# libaio: асинхронный ввод-вывод для дисковых потоков (-d)
BuildRequires: gcc-c++ libaio-devel

%description
Stressful Application Test (stressapptest) tries to maximize randomized
traffic to memory from processor and I/O, with the intent of creating a
realistic high load situation in order to test the existing hardware
devices in a computer. It finds bad memory modules, unstable CPUs and
chipsets, and disk or network problems under load.

%prep
%setup

%build
# configure из upstream уже сгенерирован, но autoreconf нужен для
# config.guess/config.sub текущей системы
%autoreconf
%configure
%make_build

%install
%makeinstall_std
install -pDm644 stressapptest.1 %buildroot%_man1dir/stressapptest.1

%files
%doc COPYING NOTICE README.md
%_bindir/stressapptest
%_man1dir/stressapptest.1*

%changelog
* Sun Dec 20 2026 antioff <nobody@altlinux.org> 1.0.11-alt1
- Initial build for p11 (AltLinux) from upstream tag v1.0.11.
