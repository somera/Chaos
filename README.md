# Chaos
#### Visualizations connecting chaos theory, fractals, and  the logistic map!
###### Written by [Jonny Hyman](https://www.jonnyhyman.com), 2020
###### Local fork of <https://github.com/jonnyhyman/Chaos>, updated to run on Python 3.15 (2026-12-26)

> **What changed in this fork:** dependency floors in `requirements.txt` were
> raised so that all three scripts install and run on Python 3.15 (the original
> pins target Python 3.6–3.10 and have no wheels for it). `matplotlib` is kept
> as a dependency because vispy needs it to resolve the `nipy_spectral_r`
> colormap used by `logistic_mandelbrot.py`. The setup instructions below now
> use a project-local `.venv`, and the image links are relative instead of
> pointing at GitHub. The three scripts moved to `visualizations/`. They still
> draw what they always drew; what changed in them are bug fixes: the
> interactive plots (see [below](#logistic-map---interactive)) and recording to
> a movie, which could not finish or lost its frames.

This code was developed for [this YouTube video from Veritasium](https://www.youtube.com/watch?v=ovJcsL7vyrk)

This is not a library, but rather a collection of standalone scripts! As such, there is a bit of code duplication between scripts.

# Layout

| | |
|---|---|
| `visualizations/` | the three scripts from the video |
| `tools/` | helpers added in this fork: generate, view and compare volumes |
| `data/` | volumes for the 3D view; only the preview is tracked in git |
| `images/`, `docs/` | pictures for this README, inventory of the forks |
| `frames/` | created when needed: recorded frames and movies, not tracked |

# Quick start guide

Tested with **Python 3.15** on Windows 11. Older versions from 3.9 on should
work too. `requirements.txt` skips PyQt5 5.15.12 on purpose: on Windows it
crashes as soon as a window is created, or claims that `no Qt platform plugin
could be initialized`.

#### Set up a virtual environment and install the dependencies

**Windows — PowerShell**
```powershell
py -3.15 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If activation is blocked, allow it for the current session with
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`.

**Windows — Git Bash**
```bash
py -3.15 -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**macOS / Linux — bash / zsh**
```bash
python3.15 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The environment only has to be created once. In every new shell just activate
it again (the `Activate.ps1` / `source ... activate` line). `deactivate` leaves it.

#### Run a visualization
With the environment active, run whichever script you're interested in:
```bash
python visualizations/logistic_interactive.py
python visualizations/logistic_mandelbrot.py
python visualizations/logistic_zoom.py
```
Without activating, call the interpreter directly — `.venv\Scripts\python.exe
visualizations\logistic_interactive.py` on Windows, `.venv/bin/python
visualizations/logistic_interactive.py` elsewhere.

#### If you run into problems

`ModuleNotFoundError: No module named '<something>'` from deep inside numba,
naming a module that has nothing to do with anything: numba's `cache=True`
pickles the defining module's name into `__pycache__` and re-imports it on the
next run, so a cache written while the script was imported under another name
poisons later runs. Delete `__pycache__` and it goes away.

0. Google the problem you're running into
1. If it seems to be a problem with **this** code, check if others are having the
   same problem in the "Issues" of the upstream repository:
   <https://github.com/jonnyhyman/Chaos>
2. Post an issue there if no one else has encountered the same thing

----

## Logistic Map - Interactive
`python visualizations/logistic_interactive.py`
![Interactive](images/logistic-interactive.png)

This visualization creates a cobweb plot, time series graph, and bifurcation plot for visualizing the logistic map. The font pictured is "Avenir Next" which is licensed as part of macOS. Other OSes will see their default font.

#### Shortcuts:
- Spacebar: play/pause
- Backspace: reset view & animation

Two upstream issues are fixed here, plus two smaller bugs: typing an initial
population into its box now redraws the plots (only the slider did), and
"Reset" during an animation puts the button back to "Play".

**Issue #23** -- a plot that will not come back. Toggling checkboxes normally is
fine; the bug needs all three off at some point. Hiding the last one collapses
the `GraphicsLayoutWidget` grid to the bare row height, and showing a plot again
does not restore the size hints, so it returns at roughly 151x96 px in an 800 px
window and looks like it never appeared. Re-applying the geometry at the end of
`redraw_plots()` and `animate_plot()` rebuilds them (`layout.invalidate()` and
re-adding the items both do nothing). Measured before: `151x96`. After:
`1234x760`. Without the fix, resizing the window by a pixel also works.

**Issue #40** -- the animation stopping at 100. `self.fmax = 100` is not an
arbitrary cap, it is exactly where the data runs out: `cobweb_plot` was called
without `cobweb_n`, whose default 100 yields `1 + 3*100` points, and the
animation strides three at a time. Raising `fmax` alone therefore keeps the
counter going while the picture stands still -- the "it doesn't add up" in the
issue. `cobweb_n=self.fmax` is now passed at both call sites, and `fmax` lives
in one place (`__init__`) so it can be changed there. Measured at `fmax = 300`:
300 points with the fix, 101 without.

----

## 3D Mandelbrot Set
`python visualizations/logistic_mandelbrot.py`
![Mandelbrot Set within Logistic Map GIF](images/logistic-mandelbrot.gif)

Here we see the Mandelbrot set on the x-y plane, and iterations of the Mandelbrot set in the z axis. This reveals the bifurcation plot beneath the Mandelbrot set!

Final visualization is accomplished by a volume rendering of 1000x1000x1000 voxels, oversampled by 16 to reduce aliasing. At that resolution the visual _does not run in realtime_.

By default the script does **not** compute anything: it loads the precomputed
volume `data/fractal_mandelbrot_data100_iter1500_ovs1.npz` (100³ voxels, 1500
iterations, no oversampling) and renders that. Set `generate = True` near the
top of the script to recompute the volume from scratch and overwrite the `.npz`
— the surrounding parameters `D` (cube side length), `I` (iterations) and
`Omax` (oversampling) control the cost, which grows very quickly.

Set `rec = True` to write frames to `frames/` instead of showing a window;
`ffmpeg` on your PATH is then needed to turn them into a movie, which ends up in
`frames/` as well. The frames are deleted once the movie is written and kept if
`ffmpeg` is missing or fails.

### tools/ -- viewing and generating volumes

Two helpers added in this fork. They are not part of the upstream project and
do not change any of its code; they reuse the original numba kernels and the
original shader patch, so what they produce is what `logistic_mandelbrot.py`
produces.

**`tools/view_volume.py`** -- look at a volume and actually steer it.

```bash
python tools/view_volume.py --list       # what is in data/, with shorthands
python tools/view_volume.py              # the volume shipped with the repo
python tools/view_volume.py 500x8        # D=500, 8x oversampled
python tools/view_volume.py 1000x16 --downsample 2   # if it will not fit in VRAM
python tools/view_volume.py --method mip
```

Volumes are picked by a `DxO` shorthand -- `500x8`, `1000x16`; `/`, `:` and `,`
work as separators too -- or by a full path, or by any unambiguous part of a
file name. An ambiguous fragment lists the candidates with their shorthands
instead of guessing. `tools/render_levels.py` takes the same shorthands, so
`python tools/render_levels.py 100x1 1000x16` puts just those two side by side.

Drag with the left button to orbit, right button or wheel to zoom, shift-drag
to pan. `m` cycles the rendering method, `f` fits the volume to the window, `r`
returns to the starting view, `+`/`-` trade framerate for quality, `[`/`]`
change contrast, `s` saves a screenshot, `q` quits.

It deliberately does *not* start from the camera pose that
`logistic_mandelbrot.py` sets on `view.camera`. That pose looks straight down from far away
and fills 5% of the frame -- and since elevation is clamped at 90, dragging
*downwards* out of it does nothing at all, which reads as a broken mouse. The
default here is elevation 20, azimuth 30, at a distance computed from the
volume size: 29% of the frame, same framing at every resolution.
`--original-view` gives you the script's pose if you want it.

#### About issue #50, and what it actually means

Running `logistic_mandelbrot.py` prints `length mismatch for elevation`, then
`distance`, then `azimuth`, over and over. Its `camera_move()` walks five keyframes in blocks of `F = 360`
frames and interpolates between `keyframes[k][phase]` and
`keyframes[k][phase + 1]`. At frame 1440 `phase` reaches 4, the second index
runs past the end of a five-element list, and the `except IndexError` there
prints the message. Nothing stops the timer, so it repeats on every frame
for as long as the program runs.

It looks worse than it is. The exception fires while evaluating the arguments
to `smooth()`, so `setattr(view.camera, k, val)` never executes --
from frame 1440 on, nothing writes to the camera any more and **the volume
becomes freely draggable**. The message is really "the camera ride is over, it
is yours now". Before that point the opposite is true: for the first 1440
frames (around half a minute here) `camera_move()` overwrites elevation,
azimuth and distance every frame, so mouse input is undone as fast as you
produce it. Only `fov` and `center` are not in the keyframes, so shift-drag and
shift-right-drag work throughout.

Three ways out, in order of effort:

- `python visualizations/logistic_mandelbrot.py > NUL` (`> /dev/null` in bash) -- silences the
  message without touching anything. You still wait out the camera ride.
- Set `play = False` near the top of the script -- no message at all, camera
  free from the start. You land on the 5% view, so change the
  `view.camera.elevation` and `distance` it starts with as well.
- Use `tools/view_volume.py`, which has neither problem.

**`tools/generate_volume.py`** -- build a volume at any resolution, with a
runtime estimate up front. It calibrates against the machine it runs on rather
than guessing, and refuses to start if the result would not fit in RAM:

```bash
python tools/generate_volume.py --dim 500 --oversample 4 --estimate-only
python tools/generate_volume.py --dim 500 --oversample 4
```

The default output name is the one `logistic_mandelbrot.py` looks for, so
setting `D`, `Omax` and `I` in that script to the same values makes it pick the
new file up.

`--benchmark` measures the machine it runs on -- six short runs, about ten
seconds -- and prints its own scaling exponents plus a projection table across
D and O. Use it to size up a machine before committing to a long run, and to
compare machines: the reference figure it prints (D=100, O=1) is the single
number to compare by. Run it on an idle machine; the kernel saturates every
core, and anything else running inflates both the timings and the fitted
exponents.

**`tools/render_levels.py`** -- render several volumes from one camera into a
single contact sheet. Comparing quality settings by opening the viewer twice
does not work; putting the renders side by side does:

```bash
python tools/render_levels.py                          # everything in data/
python tools/render_levels.py --elevation 0 --azimuth 90 --separate
python tools/render_levels.py --vram-limit 12          # on a bigger GPU
```

Volumes larger than `--vram-limit` (1.4 GB by default, sized for a 2 GB card)
are shrunk by block maximum until they fit and the tile says so. Output goes to
`images/quality-levels.png`.

#### Another option: napari

If you would rather have a general-purpose volume viewer with a UI --
contrast, gamma, MIP, slice planes, colormaps, all as controls -- [napari](
https://napari.org) opens these files fine. Give it its own environment; it
pulls in around a hundred packages against this project's twenty-odd, and it
has deprecated the PyQt5 backend this project pins:

```bash
python -m venv napari-venv
napari-venv\Scripts\activate      # or: source napari-venv/bin/activate
pip install "napari[all]"
python -c "import napari, numpy as np; v = np.load('data/fractal_mandelbrot_data500_iter1500_ovs8.npz')['data']; napari.view_image(v, rendering='mip', colormap='turbo', gamma=0.35); napari.run()"
```

Verified with napari 0.8.0 on Python 3.12. It is a heavier install than
`tools/view_volume.py` and does not apply the project's translucent shader, so
it will not look like the video -- but for poking at the data it is better.

#### Why the shipped volume looks coarser than the GIF

`data/fractal_mandelbrot_data100_iter1500_ovs1.npz` is a preview: `D = 100` and
no oversampling. The video used `D = 1000` with 16x oversampling -- a thousand
times the voxels and 256 times the sampling density. That is the whole
difference; nothing is broken.

![Quality levels](images/quality-levels.png)

Seven volumes, one camera, generated with `tools/generate_volume.py` and
rendered with `tools/render_levels.py`. The bifurcation plane and the satellite
bulbs only resolve from about D=500 on.

Kernel time measured on an i9-7920X (12 cores / 24 threads), `I = 1500`:

| D | O=1 | O=2 | O=4 | O=8 | O=16 |
|---|---|---|---|---|---|
| 500  | 1.1 s | 4.5 s | 15 s | 63 s | -- |
| 1000 | 4.5 s | 16 s  | --   | 4.0 min | **15.4 min** |

Least-squares over those runs gives `t = 0.059 * (D/100)^1.86 * O^1.92` seconds,
which predicts every measured point within 12%. So full video quality is about
a quarter of an hour on a desktop -- not the hours the script's own ETA comment
predicts. That comment is simply wrong about what the kernel costs.

Compressed, even the largest volume is small, because it is 99% empty:

| D | O | time | `.npz` (compressed) | float32 in memory |
|---|---|---|---|---|
| 100  | 1  | --      | 8.0 MB *(shipped, uncompressed)* | 4 MB |
| 250  | 4  | 4 s     | 1.3 MB  | 60 MB |
| 500  | 4  | 15 s    | 5.9 MB  | 0.47 GB |
| 500  | 8  | 63 s    | 7.7 MB  | 0.47 GB |
| 750  | 8  | 2.3 min | 18.9 MB | 1.57 GB |
| 1000 | 8  | 4.0 min | 36.4 MB | 3.73 GB |
| 1000 | 16 | 15.4 min| 46.7 MB | 3.73 GB |

`--compress` is worth it at every size: the D=1000, O=16 volume is 4 GB in
memory and 46.7 MB on disk, a factor of 86.

Two things to know before scaling up:

- **The generator is CPU-only.** `make_triplebrot` is a `@njit(parallel=True)`
  function, so core count is what matters. A fast GPU does nothing for it. The
  GPU only matters for *viewing*, where it caps how large a volume you can
  display.
- **Memory, not time, is the real ceiling.** The kernel always builds float64,
  so peak RAM is `D**3 * 8` bytes regardless of how you store it: 0.93 GB at
  D=500, 7.5 GB at D=1000, 60 GB at D=2000. Stored as float32 (the default, and
  all a GPU can use anyway) the file is half that.

For viewing, the volume becomes a 3D texture and has to fit in VRAM as float32:

| D | VRAM | fits in 2 GB | fits in 8 GB | fits in 16 GB |
|---|---|---|---|---|
| 500  | 0.47 GB | yes | yes | yes |
| 800  | 1.91 GB | no  | yes | yes |
| 1000 | 3.7 GB  | no  | yes | yes |
| 1400 | 10.2 GB | no  | no  | yes |

`--downsample N` shrinks a volume by an NxNxN block maximum before upload, so
an oversized volume is still viewable on a small card. Block maximum rather
than striding: the volume is ~97% zeros and plain subsampling would drop most
of the structure.

#### A caveat on reproducibility

`make_triplebrot` accumulates with `result[i,j,k] += ...` inside a `prange`
loop, with no atomics. That is a data race: two runs with identical inputs
differ in a handful of voxels (measured at D=150: 6 voxels out of 67,552
filled, largest difference 6e-6). It is far too small to see, but it does mean the
output is not bit-reproducible unless you pin generation to a single thread
with `--threads 1`.

----

## Logistic Map Zoom
`python visualizations/logistic_zoom.py`
![Logistic Map Zoom GIF](images/logistic-zoom.gif)

- Note: The final version of the visualization used a custom version of Vispy, modified to improve the appearance of axes. I have not released this and don't plan to.
- Set `record_project = True` near the top of the script to render frames into
  `frames/` and stitch them with `ffmpeg` instead of playing back live. As
  above, the movie lands in `frames/` and the frames survive a failed `ffmpeg`.
