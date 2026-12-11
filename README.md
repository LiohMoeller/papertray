<p align="center"><img src="pkg/usr/share/icons/hicolor/128x128/apps/papertray.png" width="96" alt=""></p>
<h1 align="center">Papertray</h1>
<p align="center">A paper texture for your Linux desktop · GTK 3 · X11 · GPL-3.0-or-later</p>

Papertray adds a transparent layer of grain across your desktop. Choose a paper finish, adjust the size of the grain and dial in the intensity while you read or write. Your clicks pass through to the windows underneath. Pause the effect from the tray when you need a clear view of a photo or a design.

Inspired by [Paperman](https://paperman.cc/).

![Four finishes on light and dark backgrounds](docs/textures.png)

These samples use the same renderer as the app, with intensity 65 and grain size 100%. For a subtler starting point, try **Soft grain** at intensity **35**.

[Install](#installation) · [Build a Debian package](#build-a-debian-package) · [Use the tray](#using-papertray) · [Translate](#translations)

## Requirements

Papertray targets **Xfce on X11**. It needs a compositing window manager, XShape input regions and a session D-Bus. The tray uses the legacy XEmbed protocol. Other X11 desktops with these features may work. Native Wayland sessions are unsupported.

## Installation

### Debian and Ubuntu

If you have the Debian package, run the following from the download directory. Quit any running instance before upgrading.

```sh
sudo apt install ./papertray_0.6.0_all.deb
papertray
```

### From source on Linux

Extract the source archive and open a terminal in the directory containing the Makefile. Papertray is written in Python. The repository includes the icons and compiled translations, so no compiler is required.

Install the dependencies for your distribution. Package names can vary by release.

**Debian / Ubuntu**

```sh
sudo apt install make desktop-file-utils python3 python3-gi python3-gi-cairo python3-cairo gir1.2-gtk-3.0 gir1.2-wnck-3.0
```

**Fedora**

```sh
sudo dnf install make desktop-file-utils python3 python3-gobject python3-cairo gtk3 libwnck3
```

**Arch Linux**

```sh
sudo pacman -S --needed make desktop-file-utils python python-gobject python-cairo gtk3 libwnck3
```

On other distributions, install Python 3.9+, PyGObject with Cairo integration, Pycairo, GTK 3 with GObject introspection data for Gtk, Gdk and GdkX11, libwnck 3 with Wnck introspection data, GNU Make and desktop-file-utils.

Run the tests and try the application before installing it.

```sh
make test
/usr/bin/python3 pkg/usr/bin/papertray
```

Choose **Quit** and install for your account. Ensure that ~/.local/bin is on your desktop session's PATH so the menu and autostart entry can find Papertray.

```sh
make install PREFIX="$HOME/.local"
"$HOME/.local/bin/papertray"
```

For a system-wide install, use `sudo make install` instead. This uses /usr/local by default. Distribution packagers can stage files with `make install PREFIX=/usr DESTDIR="$PWD/stage"`.

### Build a Debian package

With the Debian dependencies above and dpkg installed, run the following as a regular user.

```sh
make deb
dpkg-deb --info papertray_0.6.0_all.deb
```

Install the resulting package using the apt command above.

## Using Papertray

<img src="docs/settings.png" width="300" alt="Papertray settings on Xfce with Soft grain selected">
<img src="docs/tray.png" width="296" alt="Papertray in the Xfce panel with the Show, Pause and Quit menu open">


- **Pause automatically in fullscreen** hides the overlay on all monitors while the active window is fullscreen. It works with videos, games and browser fullscreen. Maximizing a window leaves the effect on. Manual pause takes priority. This optional setting is off by default and was added after the screenshots above.
- **Intensity** changes the strength of the overlay. **Grain size** scales its pattern independently.
- **Left-click** the tray icon to bring settings forward. Click again to minimize.
- **Right-click** for Show, Pause or Resume, and Quit. Closing the settings window leaves Papertray running.
- Enable **Show tray icon**, **Start automatically at login** and **Start minimized at login** to start directly in the tray. With the tray disabled, minimized startup uses the taskbar.

| Command | Action |
| --- | --- |
| `papertray` | Open settings or bring the running instance forward |
| `papertray --daemon` | Start in the background without showing settings |
| `papertray --login` | Apply the login preferences |
| `papertray --quit` | Stop Papertray |

Settings are stored in ~/.config/papertray/settings. The login entry lives in ~/.config/autostart/papertray.desktop. Both paths respect XDG_CONFIG_HOME.

## Troubleshooting

- **No texture** — Check that `echo "$XDG_SESSION_TYPE"` prints `x11`. In Xfce, open Window Manager Tweaks and enable display compositing.
- **Missing icon** — Add the Status Tray Plugin to the Xfce panel and check that legacy icons are visible. Run `papertray` to recover the settings window.
- **Missing Python bindings** — Use the system Python with the distribution packages above. A virtual environment may hide the GTK bindings.

## Translations

English is the fallback. German is included. Restart Papertray after changing the session language. To add a translation, copy po/papertray.pot to po/fr.po, set the Language header to fr and translate each message. Install GNU gettext, run `make translations`, then reinstall. Use your own language code in place of fr.

## Development

The application lives in [pkg/usr/bin/papertray](pkg/usr/bin/papertray). Run `make test` for headless checks of rendering, preferences, login entries, tray logic and desktop metadata. Regenerate the comparison image with `/usr/bin/python3 preview.py`. Test actual panel interaction and click-through behavior in a composited X11 session.

## Uninstall

Disable automatic startup and quit Papertray. For Debian packages run `sudo apt remove papertray`. For source installations run `make uninstall PREFIX="$HOME/.local"` or `sudo make uninstall` using the same prefix you installed with. Your preferences are preserved.

## License

[GNU General Public License, version 3 or later](LICENSE).
