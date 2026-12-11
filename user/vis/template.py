pkgname = "vis"
pkgver = "0.9"
pkgrel = 0
build_style = "gnu_configure"
hostmakedepens = ["pkg-conf", "gmake"]
makedepends = ["acl-devel", "ncurses-devel", "lua5.4-devel"]
depends = "lua5.4-lpeg"
pkgdesc = "Modern, legacy free, simple yet efficient vim-like editor"
license = "ISC"
url = "https://github.com/martanne/vis"
source = f"{url}/archive/refs/tags/v{pkgver}.tar.gz"
sha256 = "bd37ffba5535e665c1e883c25ba5f4e3307569b6d392c60f3c7d5dedd2efcfca"

def post_install(self):
        self.install_license("LICENSE")