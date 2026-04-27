Name:           perl-Module-Build
Version:        0.4234
Release:        1%{?dist}

Summary:        Tools for building and installing Perl modules
Summary(ru):    Инструменты для сборки и установки модулей Perl

License:        Artistic-1.0-Perl
URL:            https://metacpan.org/pod/Module::Build
Source0:        https://cpan.metacpan.org/authors/id/L/LE/LEONT/Module-Build-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker)

Requires:       perl
Requires:       perl(:MODULE_COMPAT_%(eval "`perl -V:version`"; echo $version))

%description
Module::Build is a toolchain for building, testing, and installing Perl modules.
It provides an alternative to the classic Makefile.PL workflow and aims to make
authoring and distributing Perl modules more consistent and portable.

%description -l ru
Module::Build — инструмент для сборки, тестирования и установки модулей Perl.
Он предоставляет альтернативу классическому Makefile.PL и упрощает создание и
распространение модулей Perl, делая процесс более единообразным и переносимым.

%prep
%autosetup -n Module-Build-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%doc Changes
%{_bindir}/config_data

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 0.4234-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
