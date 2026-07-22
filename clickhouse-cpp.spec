#
# Conditional build:
%bcond_with	ilp32		# force 32-bit build (MAY BE UNRELIABLE)
#
Summary:	ClickHouse C++ client library
Summary(pl.UTF-8):	Biblioteka klienta ClichHouse dla C++
Name:		clickhouse-cpp
Version:	2.6.2
Release:	1
License:	Apache v2.0
Group:		Libraries
#Source0Download: https://github.com/ClickHouse/clickhouse-cpp/releases
Source0:	https://github.com/ClickHouse/clickhouse-cpp/archive/v%{version}/%{name}-%{version}.tar.gz
# Source0-md5:	b5cdf86f0a88488bceb3f30da5cd688e
Patch0:		%{name}-32bit.patch
URL:		https://github.com/ClickHouse/clickhouse-cpp
BuildRequires:	abseil-cpp-devel
BuildRequires:	cityhash-devel
BuildRequires:	cmake >= 3.12
BuildRequires:	lz4-devel
BuildRequires:	libstdc++-devel >= 6:7
BuildRequires:	openssl-devel
BuildRequires:	zstd-devel
%if %{without ilp32}
# assumes size_t==uint64_t and probably 64-bit time_t
ExclusiveArch:	%{x8664} aarch64
%endif
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
C++ client for ClickHouse <https://clickhouse.com/>.

%description -l pl.UTF-8
Klient C++ do bazy ClickHouse <https://clickhouse.com/>.

%package devel
Summary:	Header files for ClickHouse C++ client library
Summary(pl.UTF-8):	Pliki nagłówkowe biblioteki klienta C++ ClichHouse
Group:		Development/Libraries
Requires:	%{name} = %{version}-%{release}

%description devel
Header files for ClickHouse C++ client library.

%description devel -l pl.UTF-8
Pliki nagłówkowe biblioteki klienta C++ ClichHouse.

%prep
%setup -q
%if %{with ilp32}
%patch -P0 -p1
%endif

%build
install -d build
cd build
%cmake .. \
	-DCH_MAP_BOOL_TO_UINT8=OFF \
	-DWITH_OPENSSL=ON \
	-DWITH_SYSTEM_ABSEIL=ON \
	-DWITH_SYSTEM_LZ4=ON \
	-DWITH_SYSTEM_CITYHASH=ON \
	-DWITH_SYSTEM_ZSTD=ON

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} -C build install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%post	-p /sbin/ldconfig
%postun	-p /sbin/ldconfig

%files
%defattr(644,root,root,755)
%doc README.md
%{_libdir}/libclickhouse-cpp-lib.so.%{version}

%files devel
%defattr(644,root,root,755)
%{_libdir}/libclickhouse-cpp-lib.so
%{_includedir}/clickhouse
