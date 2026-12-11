pkgname = "libtermkey"
pkgver = "0.22"
pkgrel = 1
build_style = "makefile"
hostmakedepends = ["libtool", "perl"]
makedepends = ["unibilium-devel"]
pkgdesc = "Library for easy processing of keyboard entry from terminal-based programs"
license = "MIT"
url = "https://www.leonerd.org.uk/code/libtermkey"
source = f"https://{url}/{pkgname}-{pkgver}.tar.xz"
sha256 = "6945bd3c4aaa83da83d80a045c5563da4edd7d0374c62c0d35aec09eb3014600"


def post_install(self):
    self.install_license("LICENSE")
