import os, tempfile, runpy, cairo
from unittest.mock import Mock
from pathlib import Path
with tempfile.TemporaryDirectory() as tmp:
    os.environ.update(XDG_CONFIG_HOME=tmp, LANGUAGE="de_CH")
    m=runpy.run_path("pkg/usr/bin/papertray",run_name="paper_test")
    assert m["_"]("Grain size (%)")=="Korngrösse (%)"
    config=m["config"]
    assert config.is_relative_to(Path(tmp))
    config.parent.mkdir()
    config.write_text("2 45")
    assert m["settings"]()==(2,45,100,True)
    m["save"](1,65,125,False)
    assert m["settings"]()==(1,65,125,False)
    config.write_text("{}")
    assert m["settings"]()==(3,35,100,True)
    ui=Mock()
    ui.scale.get_value.return_value=35
    out=cairo.ImageSurface(cairo.FORMAT_ARGB32,128,128)
    results=set()
    for style in range(4):
        ui.kind.get_active.return_value=style
        for grain in (50,100,400):
            ui.grain.get_value.return_value=grain
            m["App"].draw(ui,None,cairo.Context(out))
            results.add(bytes(out.get_data()))
    assert len(results)==12
    ui=Mock(spec=m["App"])
    cmd=Mock()
    cmd.get_arguments.return_value=["papertray","--daemon"]
    m["App"].do_command_line(ui,cmd)
    ui.setup.assert_called_once()
    ui.win=Mock()
    cmd.get_arguments.return_value=["papertray"]
    m["App"].do_command_line(ui,cmd)
    ui.show_settings.assert_called_once()
    cmd.get_arguments.return_value=["papertray","--quit"]
    m["App"].do_command_line(ui,cmd)
    ui.quit.assert_called_once()
    print("OK")
    assert m["_"]("Soft grain")=="Sanfte Körnung"
    assert not m["startup_enabled"]()
    m["autostart"](True)
    assert m["startup_enabled"]()
    import subprocess
    subprocess.run(["desktop-file-validate",str(m["startup"])], check=True)
    with m["startup"].open("a") as f:
        f.write("Hidden=true\n")
    assert not m["startup_enabled"]()
    m["autostart"](False)
    assert not m["startup"].exists()
    m["save"](3,35,100,True,False,True,False)
    assert m["preferences"]()==(False,True,False,False)
    for tray in (True,False):
        for minimized in (True,False):
            ui=Mock()
            ui.tray.get_active.return_value=tray
            ui.start_min.get_active.return_value=minimized
            m["App"].login_start(ui)
            assert ui.show_settings.called == (not minimized)
            assert ui.win.iconify.called == (minimized and not tray)
            assert ui.win.show_all.called == (minimized and not tray)
    ui=Mock()
    for active in (True,False):
        ui.on.get_active.return_value=active
        m["App"].pause(ui)
        ui.on.set_active.assert_called_with(not active)
        m["App"].refresh(ui)
        ui.pause_item.set_label.assert_called_with("Pausieren" if active else "Fortsetzen")
    event=Mock()
    event.changed_mask=event.new_window_state=m['Gdk'].WindowState.ICONIFIED
    ui.tray.get_active.return_value=True
    ui.minimize.get_active.return_value=True
    ui.icon.is_embedded.return_value=True
    m["App"].window_state(ui,ui.win,event)
    ui.win.hide.assert_called_once()
    m["App"].show_settings(ui)
    ui.win.deiconify.assert_called_once()
    ui.win.present_with_time.assert_called_once()
    print("Tray logic OK")
    for visible, active, minimized, to_tray, expected in [
        (False,False,False,True,"show"),
        (True,True,False,True,"hide"),
        (True,True,False,False,"iconify"),
        (True,False,False,True,"show"),
        (True,True,True,False,"show")]:
        ui=Mock()
        ui.win.get_visible.return_value=visible
        ui.win.is_active.return_value=active
        ui.win.get_window.return_value.get_state.return_value=event.new_window_state if minimized else 0
        ui.minimize.get_active.return_value=to_tray
        ui.icon.is_embedded.return_value=True
        m["App"].toggle_window(ui,ui.icon)
        assert ui.show_settings.called==(expected=="show")
        assert ui.win.hide.called==(expected=="hide")
        assert ui.win.iconify.called==(expected=="iconify")
    print("Toggle OK")
    m["save"](3,35,100,True,True,True,True,True)
    assert m["preferences"]()[-1] is True
    ui=Mock()
    for enabled,auto,full,visible in [(True,True,True,False),(True,True,False,True),
                                      (False,True,False,False),(True,False,True,True)]:
        ui.on.get_active.return_value=enabled
        ui.full.get_active.return_value=auto
        ui.tracked.is_fullscreen.return_value=full
        m["App"].apply_visibility(ui)
        ui.layer.set_visible.assert_called_with(visible)
    ui.tracked=None
    m["App"].apply_visibility(ui)
    ui.layer.set_visible.assert_called_with(True)
    print("Fullscreen logic OK")
