Summary:	Stream I/O framework for serial ports, TCP, and TLS
Name:		gensio
Version:	3.0.5
Release:	1
License:	LGPL-2.1-only AND GPL-2.0-only
Group:		System/Libraries
URL:		https://github.com/cminyard/gensio
Source0:	https://github.com/cminyard/gensio/releases/download/v%{version}/gensio-%{version}.tar.gz

BuildSystem:	autotools
BuildRequires:	pkgconfig(openssl)
BuildRequires:	pkgconfig(avahi-client)
BuildRequires:	pkgconfig(pam)
BuildOption:	--with-openssl=yes
BuildOption:	--with-avahi=yes
BuildOption:	--with-mdns=yes
BuildOption:	--with-cplusplus=yes
BuildOption:	--without-python
BuildOption:	--without-tcl
BuildOption:	--without-glib
BuildOption:	--without-openipmi
BuildOption:	--without-alsa
BuildOption:	--without-portaudio
BuildOption:	--with-sound=no

Requires:	rsync

%description
gensio is one API for serial ports, TCP, and TLS, and those streams
can be stacked. ser2net 4 uses it for every connection.

3.0.5 is the current release. This package builds the C and C++
libraries, the command-line tools, and Avahi mDNS. The Python, Tcl,
and glib bindings are not built.

%prep -a
# pkg-config can miss. The fallback then links the 32-bit libssl
# directory on x86_64, so point it at the arch library directory.
# Leave the m4 file alone: touching it makes make run aclocal-1.16,
# and that version is not installed.
sed -i 's|-L$ssldir/lib|-L$ssldir/%{_lib}|' configure

%package devel
Summary:	Development files for %{name}
Group:		Development/C
Requires:	%{name} = %{EVRD}

%description devel
Headers and pkg-config files for building against libgensio.

%install -a
# greflector imports the Python gensio module, which is not built.
rm -f %{buildroot}%{_bindir}/greflector
rm -f %{buildroot}%{_mandir}/man1/greflector.1*
find %{buildroot} -name '*.la' -delete

%files
%doc README.rst COPYING COPYING.LIB
%{_libdir}/libgensio.so.*
%{_libdir}/libgensioosh.so.*
%{_libdir}/libgensiomdns.so.*
%{_libdir}/libgensiocpp.so.*
%{_libdir}/libgensiooshcpp.so.*
%{_libdir}/libgensiomdnscpp.so.*
%{_bindir}/gensiot
%{_bindir}/gtlssh
%{_bindir}/gsh
%{_bindir}/gtlssh-keygen
%{_bindir}/gtlssync
%{_bindir}/gmdns
%{_bindir}/gsound
%{_bindir}/gagwpe
%{_sbindir}/gtlsshd
%{_libexecdir}/gensio/
%{_mandir}/man1/*
%{_mandir}/man5/*
%{_mandir}/man8/*

%files devel
%{_includedir}/gensio/
%{_libdir}/libgensio.so
%{_libdir}/libgensioosh.so
%{_libdir}/libgensiomdns.so
%{_libdir}/libgensiocpp.so
%{_libdir}/libgensiooshcpp.so
%{_libdir}/libgensiomdnscpp.so
%{_libdir}/pkgconfig/libgensio.pc
%{_libdir}/pkgconfig/libgensioosh.pc
%{_libdir}/pkgconfig/libgensiomdns.pc
%{_libdir}/pkgconfig/libgensiocpp.pc
%{_libdir}/pkgconfig/libgensiooshcpp.pc
%{_libdir}/pkgconfig/libgensiomdnscpp.pc
%{_mandir}/man3/*
