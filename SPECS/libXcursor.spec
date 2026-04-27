%bcond_with     32bit

%global tarball libXcursor

Name:           libXcursor
Version:        1.2.3
Release:        1%{?dist}
Summary:        Library for handling cursors in the X Window System
Summary(ru):    Библиотека для работы с курсорами мыши в X Window System
License:        HPND-sell-variant
URL:            http://www.x.org

Source0:        https://www.x.org/pub/individual/lib/%{name}-%{version}.tar.xz
Source1:        index.theme

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       libX11 >= 1.5.99.902

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  libtool
BuildRequires:  libX11-devel >= 1.5.99.902
BuildRequires:  libXfixes-devel
BuildRequires:  libXrender-devel >= 0.8.2
BuildRequires:  make
BuildRequires:  pkgconfig
BuildRequires:  xorg-x11-proto-devel
BuildRequires:  xorg-x11-util-macros

# RU: Отключение создания статических библиотек по умолчанию
# EN: Disable building static libraries by default
%define with_static 0

%description
The libXcursor library provides functions to load, manipulate, and render mouse
cursors in the X Window System. It allows applications to use custom cursor
themes and control cursor appearance.

%description -l ru
Библиотека libXcursor предоставляет функции для загрузки, обработки и отображения
курсоров мыши в среде X Window System. Она позволяет приложениям использовать
кастомные курсоры и управлять их внешним видом.

%package devel
Summary:        Development files for libXcursor library
Summary(ru):    Разработка приложений с использованием библиотеки libXcursor
Requires:       %{name} = %{version}-%{release}

%description -n %{name}-devel
This package contains header files, pkg-config metadata and development symlinks
needed to build applications against libXcursor.

%description -l ru -n %{name}-devel
Этот подпакет содержит заголовочные файлы, pkg-config-метаданные и
разработческие симлинки, необходимые для компиляции и разработки приложений,
использующих libXcursor.

%if %{with 32bit}
%package_32bit
%endif

%prep
%setup -q -n %{tarball}-%{version}
iconv --from=ISO-8859-2 --to=UTF-8 COPYING > COPYING.new && \
touch -r COPYING COPYING.new && \
mv COPYING.new COPYING

%build
autoreconf -v --install --force

mkdir -pv build64
pushd build64
%configure64 \
%if ! %{with_static}
    --disable-static
%endif
make V=1 %{?_smp_mflags}
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 \
%if ! %{with_static}
    --disable-static
%endif
make V=1 %{?_smp_mflags}
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif

# RU: Создание структуры для темы курсоров
# EN: Create cursor theme structure
mkdir -p %{buildroot}%{_datadir}/icons/default
install -m 0644 -p %{SOURCE1} %{buildroot}%{_datadir}/icons/default/index.theme

# RU: Удаление файлов *.la, так как они не нужны
# EN: Remove *.la files as they are not needed
rm -f %{buildroot}%{_libdir}/*.la

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%files
%doc AUTHORS COPYING README.md
%{_libdir}/libXcursor.so.*
%dir %{_datadir}/icons/default
%{_datadir}/icons/default/index.theme

%files devel
%dir %{_includedir}/X11/Xcursor
%{_includedir}/X11/Xcursor/Xcursor.h
%if %{with_static}
%{_libdir}/libXcursor.a
%endif
%{_libdir}/libXcursor.so
%{_libdir}/pkgconfig/xcursor.pc
%{_mandir}/man3/Xcursor*.3*

%if %{with 32bit}
%files_32bit
%endif

%changelog
* Wed Jan 28 2026 NiceOS Team <niceos@ncsgp.ru> - 1.2.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
