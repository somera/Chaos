"""
Render every volume in data/ from one camera into a side-by-side contact sheet.

Point of this: comparing quality settings by opening the viewer twice and
squinting does not work. Rendering them all from an identical camera pose does.

Volumes too large for the GPU are shrunk by block maximum until they fit, and
the tile is labelled to say so -- an oversampled volume shown at half size
still carries more detail than a natively small one, but it is not the same
picture and the sheet should not pretend otherwise.

Examples
--------
    # everything in data/, sorted by resolution
    python tools/render_levels.py

    # a different angle, and one PNG per level as well as the sheet
    python tools/render_levels.py --elevation 0 --azimuth 90 --separate

    # just two of them, larger tiles
    python tools/render_levels.py 500x8 1000x16 --size 900x760

    # on a card with more VRAM than the 1.4 GB assumed by default
    python tools/render_levels.py --vram-limit 12
"""

import argparse
import re
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(Path(__file__).resolve().parent))

from view_volume import (block_max, load_translucent_snippets, load_volume,  # noqa: E402
                         resolve)

# data<D>_iter<I>_ovs<O>, the naming logistic_mandelbrot.py builds and expects
NAME_RE = re.compile(r"data(\d+)_iter(\d+)_ovs(\d+)")


def describe(path):
    """(sort key, label) for a volume file, from its name where possible."""
    m = NAME_RE.search(path.stem)
    if m:
        dim, iters, ovs = (int(g) for g in m.groups())
        return (dim, ovs, iters), f"D={dim}  O={ovs}", dim, ovs
    return (1 << 30, 0, 0), path.stem, None, None


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Render volumes side by side from one camera",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Examples\n--------\n")[1],
    )
    parser.add_argument("volumes", nargs="*",
                        help="volume files, or DxO shorthands like '500x8' "
                             "(default: every .npz in data/)")
    parser.add_argument("-o", "--out", type=Path,
                        default=REPO / "images" / "quality-levels.png",
                        help="contact sheet path (default: images/quality-levels.png)")
    parser.add_argument("--separate", action="store_true",
                        help="also write one PNG per volume next to --out")
    parser.add_argument("--elevation", type=float, default=22.0,
                        help="camera elevation in degrees (default: 22)")
    parser.add_argument("--azimuth", type=float, default=35.0,
                        help="camera azimuth in degrees (default: 35)")
    parser.add_argument("--size", default="640x520", metavar="WxH",
                        help="tile size (default: 640x520)")
    parser.add_argument("--zoom", type=float, default=0.75,
                        help="how tightly to frame after auto-fitting; below 1 "
                             "moves in, above 1 pulls back (default: 0.75)")
    parser.add_argument("--original-framing", action="store_true",
                        help="use logistic_mandelbrot.py's fixed camera distance "
                             "instead of auto-fitting. Matches the original "
                             "exactly, but leaves most of each tile empty")
    parser.add_argument("--cols", type=int, default=4,
                        help="tiles per row (default: 4)")
    parser.add_argument("--step", type=float, default=0.04,
                        help="relative step size; smaller is slower and cleaner "
                             "(default: 0.04)")
    parser.add_argument("--cmap", default="nipy_spectral_r",
                        help="colormap (default: nipy_spectral_r, as in the original)")
    parser.add_argument("--method", default="translucent",
                        help="vispy rendering method (default: translucent)")
    parser.add_argument("--vram-limit", type=float, default=1.4, metavar="GB",
                        help="shrink any volume larger than this before uploading. "
                             "Default 1.4 suits a 2 GB card; raise it on a bigger "
                             "GPU to render large volumes natively")
    parser.add_argument("--no-enhance", action="store_true",
                        help="skip the sqrt brightening of the x-z plane")
    args = parser.parse_args(argv)

    try:
        tile_w, tile_h = (int(v) for v in args.size.lower().split("x"))
    except ValueError:
        parser.error("--size must look like 640x560")
    if args.cols < 1:
        parser.error("--cols must be >= 1")

    if args.volumes:
        paths = [resolve(v) for v in args.volumes]
    else:
        paths = [p for p in sorted((REPO / "data").glob("*.npz")) if p.exists()]
    if not paths:
        parser.error("no volumes found. Generate one with tools/generate_volume.py")

    from PIL import Image, ImageDraw
    from vispy import scene
    from vispy.visuals.volume import VolumeVisual

    if args.method == "translucent":
        # Without this the stock shader takes alpha from the colormap, which is
        # opaque everywhere, and every tile comes out a featureless grey block.
        VolumeVisual._rendering_methods["translucent"] = load_translucent_snippets()

    entries = sorted(((describe(p), p) for p in paths), key=lambda e: e[0][0])

    tiles = []
    for (_, label, _dim, _ovs), path in entries:
        volume = load_volume(path)
        if volume.ndim != 3:
            print(f"  skipped {path.name}: not a 3D array ({volume.shape})")
            continue
        if volume.dtype != np.float32:
            volume = volume.astype(np.float32)

        full_gb = volume.nbytes / 1024 ** 3
        if full_gb > args.vram_limit:
            factor = 2
            while volume.nbytes / factor ** 3 / 1024 ** 3 > args.vram_limit:
                factor += 1
            volume = block_max(volume, factor)
            label += f"   [shown /{factor}: {full_gb:.1f} GB exceeds --vram-limit]"

        if not args.no_enhance:
            mid = volume.shape[1] // 2
            volume[:, mid, :] = np.sqrt(volume[:, mid, :])

        canvas = scene.SceneCanvas(size=(tile_w, tile_h), show=False)
        view = canvas.central_widget.add_view()
        visual = scene.visuals.Volume(volume, parent=view.scene, cmap=args.cmap,
                                      method=args.method,
                                      relative_step_size=args.step)
        visual.transform = scene.MatrixTransform()
        visual.transform.scale([1, 2 / 3, 1])
        visual.transform.rotate(90, [0, 1, 0])
        visual.transform.translate([0, 1 / 6 * volume.shape[1], volume.shape[0]])

        camera = scene.cameras.TurntableCamera(parent=view.scene, fov=2.0)
        view.camera = camera
        camera.elevation = args.elevation
        camera.azimuth = args.azimuth
        if args.original_framing:
            # The script's own number. Apparent size stays constant across D
            # because both the volume and the distance scale with shape[0] --
            # but it frames very loosely, leaving most of the tile black.
            camera.distance = 5000 * volume.shape[0] / 100
        else:
            # Auto-fit, then move in. set_range() drives scale_factor and
            # leaves distance as None, so the zoom has to be applied there.
            camera.set_range()
            camera.scale_factor *= args.zoom

        image = Image.fromarray(canvas.render()[..., :3])
        canvas.close()
        del volume

        tiles.append((image, label))
        print(f"  {label}", flush=True)

        if args.separate:
            single = args.out.with_name(f"{args.out.stem}_{path.stem}.png")
            single.parent.mkdir(parents=True, exist_ok=True)
            image.save(single)

    if not tiles:
        print("nothing rendered", file=sys.stderr)
        return 1

    cols = min(args.cols, len(tiles))
    rows = (len(tiles) + cols - 1) // cols
    bar = 26
    sheet = Image.new("RGB", (tile_w * cols, (tile_h + bar) * rows), (0, 0, 0))
    draw = ImageDraw.Draw(sheet)
    for i, (image, label) in enumerate(tiles):
        x, y = (i % cols) * tile_w, (i // cols) * (tile_h + bar)
        sheet.paste(image, (x, y + bar))
        draw.text((x + 10, y + 7), label, fill=(235, 235, 235))
        draw.line([(x, y), (x, y + tile_h + bar)], fill=(55, 55, 55))
        draw.line([(x, y), (x + tile_w, y)], fill=(55, 55, 55))

    args.out.parent.mkdir(parents=True, exist_ok=True)
    sheet.save(args.out)
    print(f"\n{len(tiles)} tiles -> {args.out} ({sheet.width}x{sheet.height})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
