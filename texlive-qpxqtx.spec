%global tl_name qpxqtx
%global tl_revision 45797

Name:		texlive-%{tl_name}
Version:	%{tl_revision}
Release:	1
Summary:	Polish macros and fonts supporting Pagella/pxfonts and Termes/txfonts
Group:		Publishing
URL:		https://www.ctan.org/pkg/qpxqtx
License:	LPPL
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/qpxqtx.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/qpxqtx.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
Polish macros and fonts supporting Pagella/pxfonts and Termes/txfonts

