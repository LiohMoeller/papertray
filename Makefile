PREFIX ?= /usr/local
DESTDIR ?=
PYTHON ?= /usr/bin/python3
VERSION := $(shell sed -n 's/^Version: //p' pkg/DEBIAN/control)
ROOT = $(DESTDIR)$(PREFIX)
.PHONY: all test install uninstall deb translations
all: test
test:
	$(PYTHON) test.py
	desktop-file-validate pkg/usr/share/applications/papertray.desktop
translations:
	@set -e; for file in po/*.po; do lang=$$(basename "$$file" .po); dir=pkg/usr/share/locale/$$lang/LC_MESSAGES; mkdir -p $$dir; msgfmt "$$file" -o $$dir/papertray.mo; done
install:
	install -Dm755 pkg/usr/bin/papertray "$(ROOT)/bin/papertray"
	cd pkg/usr && find share -type f -exec install -Dm644 {} "$(abspath $(ROOT))/{}" \;
	install -Dm644 README.md "$(ROOT)/share/doc/papertray/README.md"
uninstall:
	rm -f "$(ROOT)/bin/papertray" "$(ROOT)/share/doc/papertray/README.md"
	cd pkg/usr && find share -type f -exec rm -f "$(abspath $(ROOT))/{}" \;
deb: test
	rm -rf build/package
	$(MAKE) install DESTDIR="$(CURDIR)/build/package" PREFIX=/usr
	install -Dm644 pkg/DEBIAN/control build/package/DEBIAN/control
	dpkg-deb --root-owner-group -b build/package papertray_$(VERSION)_all.deb
