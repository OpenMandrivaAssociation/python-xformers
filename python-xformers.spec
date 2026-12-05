Name:		python-xformers
Version:	0.0.36
Release:	1
Summary:	Hackable transformer building blocks
License:	BSD-3-Clause
Group:		Development/Python
URL:		https://github.com/facebookresearch/xformers
Source0:	https://files.pythonhosted.org/packages/source/x/xformers/xformers-%{version}.tar.gz
BuildArch:	noarch

BuildSystem:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)
BuildRequires:	python%{pyver}dist(torch)
BuildRequires:	python%{pyver}dist(numpy)
Requires:	python%{pyver}dist(torch)
Requires:	python%{pyver}dist(numpy)

%description
xFormers transformer building blocks. As of 0.0.36 the open-source
package is pure Python. Flash-attention and the other compiled kernels
live in mslk; this package re-exports them when mslk is installed and
otherwise keeps the rest of the Python API.

%prep -a
# mslk is not packaged. The import treats it as optional.
sed -i '/^mslk$/d' requirements.txt

%files
%doc README.md
%license LICENSE
%{python_sitelib}/xformers
%{python_sitelib}/xformers-*.*-info
