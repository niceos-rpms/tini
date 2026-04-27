%global debug_package %{nil}
%global TINI_GITCOMMIT de40ad0

Name:           tini
Version:        0.19.0
Release:        1%{?dist}
Summary:        A tiny but valid init for containers
Summary(ru):    Минималистичный init для контейнеров

License:        MIT
URL:            https://github.com/krallin/tini
Source0:        https://github.com/krallin/tini/archive/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  cmake
BuildRequires:  gcc
BuildRequires:  glibc-devel

%description
Tini is a minimal but valid init process designed for containers. Its main job
is to spawn a single child process, reap zombie processes, and forward signals,
then wait for the child to exit.

%description -l ru
Tini — простейшая реализация программы init, предназначенная для работы внутри
контейнера. Основная задача Tini — запустить один дочерний процесс, корректно
обрабатывать «зомби»-процессы и пересылать сигналы, затем дождаться завершения
дочернего процесса. Для работы внутри контейнера требуется наличие libc.

%prep
%autosetup -p1

%build
CFLAGS="${CFLAGS-} -DPR_SET_CHILD_SUBREAPER=36 -DPR_GET_CHILD_SUBREAPER=37"
export CFLAGS

%cmake \
    -Dtini_VERSION_GIT:STRING=%{TINI_GITCOMMIT} \
    -Dgit_version_check_ret=0 \
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5

%cmake_build

%install
%cmake_install

%files
%{_bindir}/tini
%exclude %{_bindir}/tini-static

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 0.19.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
