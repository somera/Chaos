# Chaos
#### Visualizations connecting chaos theory, fractals, and  the logistic map!
###### Written by [Jonny Hyman](https://www.jonnyhyman.com), 2020
###### Fork of <https://github.com/jonnyhyman/Chaos>, updated to run on Python 3.15 (2026-12-26)

This code was developed for [this YouTube video from Veritasium](https://www.youtube.com/watch?v=ovJcsL7vyrk)

This is not a library, but rather a collection of standalone scripts! As such, there is a bit of code duplication between scripts.

# What is different in this fork

The three visualizations are still the ones from the video. Around them, a few
things have changed:

- Everything runs on Python 3.15. The original was written for Python 3.6 to 3.10.
- A handful of bugs are gone: in the interactive plots, in recording movies, and
  in how the 3D volumes are computed. You can read about each of them in its
  section below.
- There are three small tools for generating, viewing and comparing 3D volumes.

Here is where to find things:

| | |
|---|---|
| `visualizations/` | the three scripts from the video |
| `tools/` | the helpers for 3D volumes |
| `data/` | the volumes themselves; only a small preview comes with the repository |
| `images/` | the pictures in this README |
| `frames/` | recorded frames and movies, created when you need it |

Curious whether one of the other 300 or so forks has something useful to offer?
[docs/forks.md](docs/forks.md) went through them. Short answer: not really.

# Quick start guide

This has been tested with **Python 3.15** on Windows 11. Anything from Python 3.9
on should work too.

#### Set up a virtual environment and install the dependencies

**Windows, PowerShell**
```powershell
py -3.15 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If PowerShell refuses to run the activation script, allow it for the current
session with `Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`.

**Windows, Git Bash**
```bash
py -3.15 -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**macOS / Linux**
```bash
python3.15 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

You only need to do this once. After that, activating the environment is enough
whenever you open a new shell, and `deactivate` gets you out of it again.

#### Run a visualization
With the environment active, run whichever script you're interested in:
```bash
python visualizations/logistic_interactive.py
python visualizations/logistic_mandelbrot.py
python visualizations/logistic_zoom.py
```

#### If you run into problems

Two problems have a known cause:

- **"No Qt platform plugin could be initialized"**, or a crash as soon as a window
  should open: you probably have PyQt5 5.15.12, which is broken on Windows.
  `requirements.txt` skips that version, so running
  `pip install -r requirements.txt` again fixes it.
- **`ModuleNotFoundError` from deep inside numba**, about a module you have never
  heard of: numba's cache got mixed up. Delete the `__pycache__` folder next to the
  script and start it again.

For everything else:

0. Google the problem you're running into
1. If it seems to be a problem with **this** code, check if others are having the
   same problem in the "Issues" of the original repository:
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

#### What was fixed here

- **Plots that never came back**
  ([issue #23](https://github.com/jonnyhyman/Chaos/issues/23)). If you switched all
  three plots off and one back on, it came back tiny, about 150 by 100 pixels. Now
  it fills the window again.
- **The animation got stuck at 100 steps**
  ([issue #40](https://github.com/jonnyhyman/Chaos/issues/40)). Raising the limit in
  the code didn't help, because only 100 steps were ever computed. Now you can
  change `self.fmax` in `Widget.__init__` and the animation really runs that long.
- **The initial population** only reacted to the slider. Typing a number works now
  as well.
- **The Play button** stayed on "Pause" after a reset and at the end of the
  animation. Now it goes back to "Play", and pressing it starts from the beginning.

----

## 3D Mandelbrot Set
`python visualizations/logistic_mandelbrot.py`
![Mandelbrot Set within Logistic Map GIF](images/logistic-mandelbrot.gif)

Here we see the Mandelbrot set on the x-y plane, and iterations of the Mandelbrot set in the z axis. This reveals the bifurcation plot beneath the Mandelbrot set!

Final visualization is accomplished by a volume rendering of 1000x1000x1000 voxels, oversampled by 16 to reduce aliasing. At that resolution the visual _does not run in realtime_.

If you would like to see the connection on paper first, look at
[this diagram](https://de.wikipedia.org/wiki/Datei:Verhulst-Mandelbrot-Bifurcation.jpg)
from the German Wikipedia article on the
[Mandelbrot set](https://de.wikipedia.org/wiki/Mandelbrot-Menge). It puts the
bifurcation plot right above the Mandelbrot set, so you can see which bulb belongs
to which fork. The 3D view shows the same thing with both in one space. For the
mathematically inclined: the logistic map `x → r·x·(1 − x)` turns into `z → z² + c`
if you choose `c = r/2 · (1 − r/2)`.

#### Settings in the script

When you start the script, it loads a small ready-made volume and flies the camera
around it. You can change that near the top of the file:

- `generate = True` computes the volume instead of loading it, and overwrites the
  file in `data/`. `D` is the size of the cube, `I` the number of iterations and
  `Omax` the oversampling. The first and the last make it slow very quickly.
- `rec = True` records a movie instead of opening a window. You need `ffmpeg` for
  that. The movie ends up in `frames/`. If `ffmpeg` is missing or fails, your frames
  are still there. (In the original, recording crashed just before the movie was
  made.)

#### "length mismatch", and why the mouse does nothing at first

For about the first half minute the camera flies along a fixed path, and if you turn
or zoom with the mouse, that is undone right away. Then the path ends, and the script
starts printing `length mismatch for elevation` over and over
([issue #50](https://github.com/jonnyhyman/Chaos/issues/50)).

That looks like a crash, but it's harmless. It only means that there is no next
stop on the camera path. From then on you can turn the volume with the mouse as you
like.

If you don't want to wait, set `play = False` near the top of the script, or use the
viewer described next. It was made for looking around.

### Tools for 3D volumes

The tools use the same code for computing and drawing as `logistic_mandelbrot.py`,
so the results match. Every one of them explains its options with `--help`.

#### Looking at a volume: `tools/view_volume.py`

```bash
python tools/view_volume.py              # the preview that comes with the repository
python tools/view_volume.py --list       # what else is in data/
python tools/view_volume.py 500x8        # D=500 with 8x oversampling
python tools/view_volume.py 1000x16 --downsample 2   # too big for your graphics card?
```

`500x8` is short for the file with `D = 500` and 8x oversampling. A path or a unique
part of the file name works too.

| | |
|---|---|
| left button | turn |
| right button or wheel | zoom |
| shift + drag | move |
| `m` | next rendering method |
| `f` / `r` | fit to window / back to the start |
| `+` / `-` | faster / nicer |
| `[` / `]` | contrast |
| `s` | save a screenshot next to the volume |
| `q` | quit |

#### Making a volume: `tools/generate_volume.py`

```bash
python tools/generate_volume.py --dim 500 --oversample 4 --estimate-only
python tools/generate_volume.py --dim 500 --oversample 4 --compress
```

Before it starts, it tells you roughly how long it will take on your computer, and
it refuses if there isn't enough memory. Use `--compress`: the volumes are almost
entirely empty, so the files become tiny.

The file gets the name that `logistic_mandelbrot.py` looks for. Set `D`, `Omax` and
`I` there to the same values and the script picks it up.

To find out how fast your computer is, run it with `--benchmark`. That takes about
ten seconds and works best when nothing else is running.

#### Comparing volumes: `tools/render_levels.py`

```bash
python tools/render_levels.py                      # everything in data/
python tools/render_levels.py 100x1 1000x16        # just these two
python tools/render_levels.py --vram-limit 12      # with a bigger graphics card
```

This puts several volumes next to each other in one picture, all seen from the same
angle. Volumes over 1.4 GB are shrunk first so that they fit on a small graphics
card. If yours has more memory, raise `--vram-limit`.

#### If you want more: napari

[napari](https://napari.org) is a full-blown volume viewer with sliders for
everything. It won't look like the video, but it's great for exploring the data.
Install it in an environment of its own, it brings around a hundred packages along:

```bash
python -m venv napari-venv
napari-venv\Scripts\activate      # or: source napari-venv/bin/activate
pip install "napari[all]"
python -c "import napari, numpy as np; v = np.load('data/fractal_mandelbrot_data500_iter1500_ovs8.npz')['data']; napari.view_image(v, rendering='mip', colormap='turbo', gamma=0.35); napari.run()"
```

The example needs the `500x8` volume, so generate that first. It was tried with
napari 0.8.0 on Python 3.12.

### How good can it look, and what does it cost?

The preview in this repository is tiny: 100 voxels per side and no oversampling. The
video used 1000 voxels per side and 16x oversampling. This is what lies in between:

![Quality levels](images/quality-levels.png)

From about `D = 500` on you can make out the bifurcation plot and the small bulbs
properly.

You don't need a supercomputer for the full quality. On an i9-7920X with 12 cores it
took a quarter of an hour:

| D | O=1 | O=2 | O=4 | O=8 | O=16 |
|---|---|---|---|---|---|
| 500  | 1.1 s | 4.5 s | 15 s | 63 s | |
| 1000 | 4.5 s | 16 s  |      | 4.0 min | 15.4 min |

(The script itself announces hours for that. Don't believe it.)

As a rule of thumb, twice the size or twice the oversampling takes about four times
as long. Only the processor counts here, a fast graphics card doesn't help.

What you will run out of first is memory:

| D | O | memory while computing | file with `--compress` | graphics memory for viewing |
|---|---|---|---|---|
| 250  | 4  | 0.2 GB | 0.9 MB | 0.06 GB |
| 500  | 4  | 1.4 GB | 4.2 MB | 0.5 GB |
| 500  | 8  | 1.4 GB | 5.5 MB | 0.5 GB |
| 750  | 8  | 4.7 GB | 14 MB | 1.6 GB |
| 1000 | 8  | 11.2 GB | 27 MB | 3.7 GB |
| 1000 | 16 | 11.2 GB | 34 MB | 3.7 GB |

If a volume is too big for your graphics card, `--downsample 2` in the viewer cuts
the memory to an eighth.

### Two bugs in the original volume code

Both are fixed here.

**The wrong slice was brightened.** Once the volume is filled, the code goes over
the middle slice a second time, to make the logistic map stand out. With
oversampling it hit the wrong one: at 4x, for example, a slice at a quarter of the
height. It was easy to miss, because the scripts brighten the middle once more when
they draw it.

**Some points counted twice, others not at all.** Every computed point is spread
over the voxels around it. Points exactly halfway between two voxels were either
lost or counted double, and that left a woven pattern on the smooth surfaces. Now
each point counts exactly once.

You will still find fine rings on those surfaces. That is the voxel grid showing
through, and they get finer as `D` grows.

The preview in `data/` is still the original file, so it has the second bug. That is
on purpose: without oversampling, the rings would stand out even more in a corrected
version. If you generated volumes of your own before 2026-12-26, make them again
with `--force`.

One more thing in case you compare files: two runs with the same settings can differ
in a few voxels, because several processor cores sometimes write to the same spot at
once. You won't see it: in a test it was 28 of about 60,000 filled voxels, each off by
less than a thousandth of the brightest one. If you need identical files, use
`--threads 1`.

----

## Logistic Map Zoom
`python visualizations/logistic_zoom.py`
![Logistic Map Zoom GIF](images/logistic-zoom.gif)

- Note: The final version of the visualization used a custom version of Vispy, modified to improve the appearance of axes. I have not released this and don't plan to.

To record a movie, set `record_project = True` near the top of the script. As with
the 3D view, you need `ffmpeg`, and the movie ends up in `frames/`. In the original,
your frames were deleted even when `ffmpeg` had failed. Now they stay.
