"""
Free-flight viewer for a triplebrot volume.

logistic_mandelbrot.py flies a fixed 1440-frame camera path, and for its
duration -- about half a minute -- camera_move() overwrites elevation, azimuth
and distance on every single frame, so dragging with the mouse is undone
immediately. When the path runs out, camera_move() raises IndexError reaching
for a sixth keyframe and prints "length mismatch for elevation/distance/
azimuth" on every frame from then on. That is upstream issue #50.

Worth knowing: the exception fires *before* the setattr, so from that point the
camera is never touched again and the volume actually is freely draggable. The
spam is noise, not a lockup. But you have to wait it out, it never stops, and
the pose it leaves you in shows very little.

This viewer drops the camera path entirely, so neither happens. It keeps the
look of the original -- same colormap, same patched translucent shader, same
aspect correction -- but starts from a pose you can actually see something in
(pass --original-view for the script's own).

Examples
--------
    # the volume that ships with the repo
    python tools/view_volume.py

    # something you generated yourself -- D=500 with 8x oversampling
    python tools/view_volume.py 500x8

    # a big volume on a small GPU
    python tools/view_volume.py 1000x16 --downsample 2

    # maximum-intensity projection instead of the translucent integration
    python tools/view_volume.py --method mip
"""

import argparse
import ast
import math
import re
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parent.parent
DEFAULT_VOLUME = REPO / "data" / "fractal_mandelbrot_data100_iter1500_ovs1.npz"
SOURCE = REPO / "visualizations" / "logistic_mandelbrot.py"

CONTROLS = """
  Mouse
    drag left        orbit
    drag right       zoom (or use the wheel)
    shift + drag     pan
  Keys
    m                cycle render method
    r                back to the starting view
    f                fit the volume to the window
    + / -            step size (quality vs. framerate)
    [ / ]            upper contrast limit down / up
    s                save a screenshot next to the volume file
    q or Escape      quit
"""


def load_translucent_snippets():
    """Lift NEW_TRANSLUCENT_SNIPPETS out of logistic_mandelbrot.py.

    The original patches vispy's translucent shader to integrate alpha from the
    voxel value instead of the red channel. Reading it from the source rather
    than copying it keeps the two in sync if the shader is ever tweaked.
    """
    tree = ast.parse(SOURCE.read_text(encoding="utf-8"), filename=str(SOURCE))
    for node in tree.body:
        if isinstance(node, ast.Assign) and any(
            isinstance(t, ast.Name) and t.id == "NEW_TRANSLUCENT_SNIPPETS"
            for t in node.targets
        ):
            # It is a dict(...) call, not a literal, so literal_eval is out.
            # Evaluating with only `dict` in scope is safe for our own file.
            return eval(compile(ast.Expression(node.value), str(SOURCE), "eval"),
                        {"__builtins__": {}, "dict": dict})
    raise RuntimeError(
        f"NEW_TRANSLUCENT_SNIPPETS not found in {SOURCE.name} -- "
        f"pass --no-patch to render with vispy's stock shader instead."
    )


def block_max(volume, factor):
    """Shrink by taking the max of each factor^3 block.

    Plain striding would be wrong here: the volume is ~97% zeros, so throwing
    away 7 of every 8 voxels throws away most of the structure. Taking the
    block maximum keeps every thin filament visible.
    """
    trimmed = volume[
        : volume.shape[0] // factor * factor,
        : volume.shape[1] // factor * factor,
        : volume.shape[2] // factor * factor,
    ]
    x, y, z = (s // factor for s in trimmed.shape)
    return trimmed.reshape(x, factor, y, factor, z, factor).max(axis=(1, 3, 5))


NAME_RE = re.compile(r"data(\d+)_iter(\d+)_ovs(\d+)")
SPEC_RE = re.compile(r"(\d+)\s*[xX/,:]\s*(\d+)")


def available():
    """Every volume in data/, smallest first."""
    return sorted((REPO / "data").glob("*.npz"),
                  key=lambda p: (p.stat().st_size, p.name))


def shorthand(path):
    """'500x8' for a file following the data<D>_iter<I>_ovs<O> convention."""
    m = NAME_RE.search(path.stem)
    return f"{m.group(1)}x{m.group(3)}" if m else None


def show_list():
    volumes = available()
    if not volumes:
        print("No volumes in data/. Build one with tools/generate_volume.py.")
        return
    print(f"{'DxO':>9}  {'file':<48} {'on disk':>10}")
    for path in volumes:
        print(f"{shorthand(path) or '-':>9}  {path.name:<48} "
              f"{path.stat().st_size / 1e6:>7.1f} MB")
    print("\nPick one by its DxO shorthand, or by any unambiguous part of the\n"
          "file name:\n"
          "    python tools/view_volume.py 500x8\n"
          "    python tools/view_volume.py ovs16")


def resolve(spec):
    """Take a path, a DxO shorthand, or an unambiguous fragment of a name.

    Takes str or Path. Deliberately not argparse type=Path: on Windows that
    rewrites "1000/16" into the path "1000\16" and the slash form dies.
    """
    text = str(spec)
    if Path(text).exists():
        return Path(text)

    # 500x8 / 500/8 / 1000x16 -- the way anyone actually thinks about these
    m = SPEC_RE.fullmatch(text.strip())
    if m:
        want = (m.group(1), m.group(2))
        hits = [p for p in available()
                if (lambda k: k and (k.group(1), k.group(3)) == want)(
                    NAME_RE.search(p.stem))]
        if len(hits) == 1:
            return hits[0]
        if not hits:
            raise SystemExit(
                f"No volume with D={want[0]} and O={want[1]} in data/.\n"
                f"Build one:  python tools/generate_volume.py "
                f"--dim {want[0]} --oversample {want[1]}\n"
                f"Or see what is there:  python tools/view_volume.py --list"
            )

    matches = [p for p in available() if text in p.name]
    if len(matches) == 1:
        return matches[0]
    if not matches:
        raise SystemExit(
            f"{spec} is neither a file, a DxO shorthand, nor part of any name "
            f"in data/.\nRun  python tools/view_volume.py --list  to see what "
            f"is there."
        )

    listed = "\n".join(f"  {shorthand(p) or '?':>9}  {p.name}" for p in matches)
    raise SystemExit(
        f"'{text}' matches {len(matches)} volumes. Pick one by its shorthand:\n"
        f"{listed}"
    )


def load_volume(path):
    if path.suffix == ".npy":
        return np.load(path)

    with np.load(path) as handle:
        keys = list(handle.keys())
        if "data" in keys:
            return handle["data"]
        if len(keys) == 1:
            return handle[keys[0]]
        raise RuntimeError(
            f"{path.name} holds several arrays ({', '.join(keys)}) and none is "
            f"called 'data' -- not sure which one to render."
        )


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Look at a triplebrot volume and drag it around",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Examples\n--------\n")[1] + CONTROLS,
    )
    parser.add_argument("volume", nargs="?", default=DEFAULT_VOLUME,
                        help="an .npz/.npy volume, a DxO shorthand like "
                             "'500x8', or any unambiguous part of a name in "
                             "data/ (default: the volume shipped with the repo)")
    parser.add_argument("-l", "--list", action="store_true",
                        help="list the volumes in data/ and exit")
    parser.add_argument("--method", default="translucent",
                        choices=("translucent", "mip", "attenuated_mip", "additive",
                                 "iso", "average", "minip"),
                        help="vispy rendering method (default: translucent, what "
                             "the original uses)")
    parser.add_argument("--cmap", default="nipy_spectral_r",
                        help="colormap name; vispy's own or any matplotlib one "
                             "(default: nipy_spectral_r, as in the original)")
    parser.add_argument("--step", type=float, default=0.1,
                        help="relative step size through the volume. Smaller is "
                             "better looking and slower (default: 0.1)")
    parser.add_argument("--downsample", type=int, default=1, metavar="N",
                        help="shrink by NxNxN block-maximum before uploading. Use "
                             "this when the volume does not fit in VRAM")
    parser.add_argument("--clim", type=float, default=None, metavar="MAX",
                        help="upper contrast limit (default: the volume maximum)")
    parser.add_argument("--size", default="1280x720", metavar="WxH",
                        help="window size (default: 1280x720)")
    parser.add_argument("--no-patch", action="store_true",
                        help="skip the original's translucent shader patch and use "
                             "vispy's stock one")
    parser.add_argument("--original-view", action="store_true",
                        help="start from logistic_mandelbrot.py's own camera "
                             "pose (straight down, far away). Faithful, but it "
                             "shows almost nothing until you zoom in")
    parser.add_argument("--no-enhance", action="store_true",
                        help="skip the sqrt brightening of the x-z plane that the "
                             "original applies to make the logistic map stand out")
    args = parser.parse_args(argv)

    if args.list:
        show_list()
        return 0

    args.volume = resolve(args.volume)

    if args.downsample < 1:
        parser.error("--downsample must be >= 1")

    try:
        width, height = (int(v) for v in args.size.lower().split("x"))
    except ValueError:
        parser.error("--size must look like 1280x720")

    print(f"Loading {args.volume} ...", flush=True)
    volume = load_volume(args.volume)
    print(f"  {'x'.join(str(s) for s in volume.shape)} voxels, {volume.dtype}")

    if args.downsample > 1:
        volume = block_max(volume, args.downsample)
        print(f"  downsampled by {args.downsample} to "
              f"{'x'.join(str(s) for s in volume.shape)}")

    # The GPU cannot hold float64 -- vispy would downcast it on upload and warn
    # about it. Doing it here keeps the warning away and halves the copy.
    if volume.dtype != np.float32:
        volume = volume.astype(np.float32)

    vram = volume.nbytes / 1024 ** 3
    print(f"  needs about {vram:.2f} GB of VRAM as a 3D texture")
    if vram > 1.5:
        print(f"  if the window stays black or the driver resets, retry with "
              f"--downsample {args.downsample * 2}")

    if not args.no_enhance:
        # Straight out of logistic_mandelbrot.py: the logistic map sits on the
        # x-z plane and is otherwise too faint to see next to the mandelbrot set.
        mid = volume.shape[1] // 2
        volume[:, mid, :] = np.sqrt(volume[:, mid, :])

    print("Opening the window ...", flush=True)
    from vispy import app, scene
    from vispy import io as vispy_io

    canvas = scene.SceneCanvas(keys="interactive", size=(width, height), show=True,
                               title=f"triplebrot -- {args.volume.name}")
    view = canvas.central_widget.add_view()

    volume_class = scene.visuals.Volume
    if not args.no_patch:
        # Whatever method we start in: 'm' can switch to translucent later.
        snippets = load_translucent_snippets()

        class PatchedVolume(scene.visuals.Volume):
            def __init__(self, *a, **kw):
                # Mutating the class-level dict is how the original does it; it
                # has to happen before the base __init__ builds the shader.
                self._rendering_methods["translucent"] = snippets
                super().__init__(*a, **kw)

        volume_class = PatchedVolume

    clim = (0, args.clim) if args.clim else (0, float(volume.max()))
    visual = volume_class(volume, parent=view.scene, cmap=args.cmap,
                          method=args.method, relative_step_size=args.step,
                          clim=clim)

    if not args.no_patch:
        # Confirm the patch landed in the class dict the shader is built from.
        # (Reading back the assembled GLSL is not an option: vispy keeps the
        # fragment shader as an unexpanded template object until draw time.)
        installed = scene.visuals.Volume._rendering_methods.get("translucent")
        print("  translucent shader patch: "
              + ("active" if installed is snippets
                 else "NOT ACTIVE -- expect a featureless grey block"))

    # Aspect correction and framing, same numbers as the original script.
    visual.transform = scene.MatrixTransform()
    visual.transform.scale([1, 2 / 3, 1])
    visual.transform.rotate(90, [0, 1, 0])
    visual.transform.translate([0, 1 / 6 * volume.shape[1], volume.shape[0]])

    FOV = 2.0
    camera = scene.cameras.TurntableCamera(parent=view.scene, fov=FOV,
                                           name="Turntable")
    view.camera = camera

    def fit_distance(fill=1.15):
        """Distance at which the volume roughly fills the frame.

        vispy's own camera.set_range() is useless here: at fov=2 the framing is
        driven by `distance`, and set_range() only touches scale_factor and
        center. Measured, it changes the rendered image by nothing at all.
        So compute it from the geometry instead -- at distance d the visible
        extent is 2*d*tan(fov/2).
        """
        return max(volume.shape) / (fill * 2 * math.tan(math.radians(FOV / 2)))

    def reset_camera():
        if args.original_view:
            # Exactly what logistic_mandelbrot.py starts with. Looking straight
            # down from far away: measured 5% of the frame non-black, and
            # elevation is clamped at 90 so dragging *down* does nothing --
            # which reads as "the mouse is broken". Available on request only.
            camera.elevation = 90
            camera.azimuth = 0
            camera.distance = 5000 * volume.shape[0] / 100
        else:
            camera.elevation = 20
            camera.azimuth = 30
            camera.distance = fit_distance()

    reset_camera()

    methods = ["translucent", "mip", "additive", "iso", "average"]
    state = {"method": args.method, "step": args.step, "clim": clim[1], "shot": 0}

    @canvas.events.key_press.connect
    def on_key_press(event):
        key = event.key.name.lower() if event.key else ""

        if key in ("q", "escape"):
            canvas.close()

        elif key == "r":
            reset_camera()
            canvas.update()

        elif key == "f":
            camera.distance = fit_distance()
            canvas.update()

        elif key == "m":
            state["method"] = methods[(methods.index(state["method"]) + 1)
                                      % len(methods)] if state["method"] in methods \
                              else methods[0]
            visual.method = state["method"]
            print(f"method: {state['method']}", flush=True)
            canvas.update()

        elif key in ("+", "-", "=") or event.text in ("+", "-"):
            factor = 0.75 if event.text == "-" else 1 / 0.75
            state["step"] = min(2.0, max(0.02, state["step"] * factor))
            visual.relative_step_size = state["step"]
            print(f"step size: {state['step']:.3f}", flush=True)
            canvas.update()

        elif event.text in ("[", "]"):
            state["clim"] *= 0.7 if event.text == "[" else 1 / 0.7
            visual.clim = (0, state["clim"])
            print(f"clim: 0 .. {state['clim']:.5g}", flush=True)
            canvas.update()

        elif key == "s":
            state["shot"] += 1
            out = args.volume.with_name(
                f"{args.volume.stem}_view{state['shot']:02d}.png")
            vispy_io.write_png(str(out), canvas.render())
            print(f"saved {out}", flush=True)

    print(CONTROLS)
    app.run()
    return 0


if __name__ == "__main__":
    sys.exit(main())
