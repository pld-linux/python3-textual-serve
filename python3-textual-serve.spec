Summary:	Turn your Textual TUIs in to web applications
Summary(pl.UTF-8):	Zamiana tekstowych interfejsów użytkownika Textual w aplikacje WWW
Name:		python3-textual-serve
Version:	1.1.3
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/textual-serve/
Source0:	https://files.pythonhosted.org/packages/source/t/textual-serve/textual_serve-%{version}.tar.gz
# Source0-md5:	ee3ee1bfcd59d6f88052e4bbeabdd35e
URL:		https://pypi.org/project/textual-serve/
BuildRequires:	python3-build
BuildRequires:	python3-hatchling >= 1.26.1
BuildRequires:	python3-installer
BuildRequires:	python3-modules >= 1:3.9
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
Requires:	python3-modules >= 1:3.9
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Every Textual application is now a web application.

With 3 lines of code, any Textual app can run in the browser.

%description -l pl.UTF-8
Każda aplikacja Textual jest teraz aplikacją WWW.

Przy użyciu 3 linii kodu można każdą aplikację Textual uruchomić w
przeglądarce.

%prep
%setup -q -n textual_serve-%{version}

%build
%py3_build_pyproject

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

install -d $RPM_BUILD_ROOT%{_examplesdir}/python3-textual-serve-%{version}
cp -p examples/* $RPM_BUILD_ROOT%{_examplesdir}/python3-textual-serve-%{version}

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc LICENSE README.md
%{py3_sitescriptdir}/textual_serve
%{py3_sitescriptdir}/textual_serve-%{version}.dist-info
%{_examplesdir}/%{name}-%{version}
