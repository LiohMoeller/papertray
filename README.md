<p align="center"><img src="pkg/usr/share/icons/hicolor/128x128/apps/papertray.png" width="96" alt=""></p>
<h1 align="center">Papertray</h1>
<p align="center">A paper texture for your Linux desktop · GTK 3 · X11 · GPL-3.0-or-later</p>

A little while ago I came across [an article in WIRED](https://www.wired.com/story/paperman-makes-your-laptop-screen-look-like-paper/) about an application called [Paperman](https://paperman.cc/). The idea of making whatever you're reading on your screen look a little more like it's printed on paper appealed to me. Of course, the first thing I wanted to know was whether there was something similar for Linux.

As it turns out, there's already [PaperShell](https://github.com/LaloVene/PaperShell) for GNOME. Since I use Xfce, I thought I'd have a go at writing a little application for my desktop. The result is Papertray.

![Four finishes on light and dark backgrounds](docs/textures.png)

You can choose between four types of paper. I've turned the intensity up to 65 for the comparison above so you can see the differences on both light and dark backgrounds. To try the settings shown in the Papertray window further down, tick **Enable paper texture**, select **Soft grain**, leave the grain size at **100%** and set the intensity to **35**.

Here's what the [Spacefun](https://spacefun.ch/) website looks like with **Soft grain** enabled at intensity **35** and a grain size of **100%**. If you open the screenshot at its original size, you'll see the grain particularly well on the dark Firefox toolbar and the Xfce panel.

[![Spacefun in Firefox with Papertray’s Soft grain texture applied across the desktop](docs/spacefun.png)](docs/spacefun.png)

[Install](#installation) · [Build a Debian package](#build-a-debian-package) · [Use the tray](#using-papertray) · [Translate](#translations)

## Requirements

I developed Papertray on **Xfce running on X11**. If you're using another X11 desktop with a compositing window manager, XShape input regions and a D-Bus session, I'd be interested to hear how you get on. To use the tray icon, your panel also needs to support XEmbed. Papertray doesn't currently support native Wayland sessions.

## Installation

### Debian and Ubuntu

[Download](https://github.com/LiohMoeller/papertray/releases/latest) the latest Debian package and run the following from the download directory. Quit any running instance before upgrading.

```sh
sudo apt install ./papertray_0.6.0_all.deb
papertray
```

### From source on Linux

If you're using a different distribution or would simply like to have a look at the code, [download the source](https://github.com/LiohMoeller/papertray/archive/refs/heads/main.zip), unpack it and open a terminal in the directory containing the Makefile. Papertray is written in Python, so once you've installed the dependencies you can run it straight from that directory. The icons and compiled translations are already included.

I've listed the packages for a few distributions below. The names may vary slightly depending on the release you're using.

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

To run the tests and give Papertray a try before installing it, use the following commands.

```sh
make test
/usr/bin/python3 pkg/usr/bin/papertray
```

If you'd like to keep it, choose **Quit** from the tray menu and install it just for your account. Make sure `~/.local/bin` is in your desktop session's `PATH` so you can launch Papertray from the applications menu and have it start when you log in.

```sh
make install PREFIX="$HOME/.local"
"$HOME/.local/bin/papertray"
```

For a system-wide installation under `/usr/local`, use `sudo make install` instead. If you're packaging Papertray for your distribution, you can stage the files with `make install PREFIX=/usr DESTDIR="$PWD/stage"`.

### Build a Debian package

If you'd prefer to build the Debian package yourself, install `dpkg` along with the Debian dependencies listed above and run these commands as a regular user.

```sh
make deb
dpkg-deb --info papertray_0.6.0_all.deb
```

You'll find the resulting .deb file in the current directory. You can install it using the same `apt` command as the [downloaded package](#debian-and-ubuntu).

## Using Papertray

<img src="docs/settings.png" width="300" alt="Papertray settings on Xfce with Soft grain selected and automatic fullscreen pause enabled">
<img src="docs/tray.png" width="250" alt="Papertray paused in the Xfce panel with Show, Resume and Quit in the tray menu">

One thing I wanted to be able to do was leave Papertray running while I went about my day. A bit of grain is quite nice when I'm reading, but I can happily do without it when I'm watching a film.

That's what **Pause automatically in fullscreen** is for. Once you've enabled it, the texture disappears from all screens as soon as the active window goes fullscreen and comes back when you leave fullscreen. This works for games and your browser as well. You can still maximise a window without losing the effect.

When you're working on a photo, for example, you can right-click the tray icon and select **Pause**. Papertray will then wait until you choose **Resume**, even if you've gone in and out of fullscreen in the meantime.

A left click brings up the settings, where you can adjust the intensity and grain size independently. Click the icon again to minimise the window. Closing the window leaves Papertray running. To exit completely, choose **Quit**.

If you'd like Papertray to go straight to the tray when you log in, enable **Show tray icon**, **Start automatically at login** and **Start minimized at login**. With the tray icon disabled, the minimised window will appear in the taskbar instead.

### Command line

| Command | Action |
| --- | --- |
| `papertray` | Open settings or bring the running instance forward |
| `papertray --daemon` | Start in the background without showing settings |
| `papertray --login` | Apply the login preferences |
| `papertray --quit` | Stop Papertray |

Papertray saves your preferences in `~/.config/papertray/settings` and creates `~/.config/autostart/papertray.desktop` when you enable automatic startup. If you've set `XDG_CONFIG_HOME`, both files go there instead.

## Troubleshooting

If you can't see the texture, first check that `echo "$XDG_SESSION_TYPE"` returns `x11`. In Xfce you'll also need to enable display compositing under **Window Manager Tweaks**.

If the tray icon is missing, check that you've added the **Status Tray Plugin** to your Xfce panel and that legacy icons are visible. In the meantime, you can always open the settings by running `papertray` again.

If Python can't find the GTK bindings, try running Papertray with `/usr/bin/python3` outside your virtual environment so it can use the packages installed by your distribution.

## Translations

Papertray picks up the language of your desktop when it starts. English and German are currently available, with English as the fallback.

If you'd like to add another language, I'd be happy to include your translation. For French, for example, copy `po/papertray.pot` to `po/fr.po`, set the Language header to `fr` and translate the messages. With GNU gettext installed, run `make translations`, reinstall Papertray and restart it to see your changes.

## Development

You'll find the application in [pkg/usr/bin/papertray](pkg/usr/bin/papertray). You can run `make test` without a graphical session to check rendering, preferences, login entries, fullscreen handling, tray logic and desktop metadata. To check how the tray behaves in your panel and whether you can interact with the windows underneath the overlay, you'll need a composited X11 session.

If you're experimenting with the textures, run `/usr/bin/python3 preview.py` to regenerate the comparison at the top of this page.

## Uninstall

Before removing Papertray, turn off automatic startup and choose **Quit**. If you installed the Debian package, run `sudo apt remove papertray`. If you installed from source, run `make uninstall PREFIX="$HOME/.local"` or `sudo make uninstall` from the source directory, using the same prefix you chose during installation. Your preferences will be kept in case you decide to install Papertray again.

## License

[GNU General Public License, version 3 or later](LICENSE).
