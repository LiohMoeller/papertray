"""Render a comparison using Papertray's real texture renderer."""
import cairo, runpy
from unittest.mock import Mock
app=runpy.run_path("pkg/usr/bin/papertray",run_name="preview")
surface=cairo.ImageSurface(cairo.FORMAT_RGB24,1200,310)
cr=cairo.Context(surface)
ui=Mock()
ui.scale.get_value.return_value=65
ui.grain.get_value.return_value=100
for i,title in enumerate(["Fine matte","Warm paper","Natural paper","Soft grain"]):
    x=300*i
    cr.set_source_rgb(.96,.95,.9)
    cr.rectangle(x,0,300,155)
    cr.fill()
    cr.set_source_rgb(.063,.19,.19)
    cr.rectangle(x,155,300,155)
    cr.fill()
    cr.select_font_face("serif")
    cr.set_font_size(42)
    cr.move_to(x+22,93)
    cr.show_text("Aa  123")
    cr.set_source_rgb(.96,.95,.9)
    cr.select_font_face("sans")
    cr.set_font_size(25)
    cr.move_to(x+22,242)
    cr.show_text(title)
    layer=cairo.ImageSurface(cairo.FORMAT_ARGB32,300,310)
    ui.kind.get_active.return_value=i
    app["App"].draw(ui,None,cairo.Context(layer))
    cr.set_source_surface(layer,x,0)
    cr.paint()
surface.write_to_png("docs/textures.png")
