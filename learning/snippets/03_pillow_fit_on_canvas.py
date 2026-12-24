from PIL import Image

CANVAS = (4500, 5400)   # 15 x 18 in at 300 DPI

def place_on_canvas(src_path, dst_path):
    design = Image.open(src_path).convert("RGBA")   # keep transparency
    design.thumbnail(CANVAS, Image.Resampling.LANCZOS)   # scale down to fit, keep aspect ratio

    canvas = Image.new("RGBA", CANVAS, (0, 0, 0, 0))      # transparent background
    x = (CANVAS[0] - design.width) // 2
    y = (CANVAS[1] - design.height) // 2
    canvas.paste(design, (x, y), design)                  # use design as its own mask

    canvas.save(dst_path, dpi=(300, 300))
