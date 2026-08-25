# Chaos
#### Visualizations connecting chaos theory, fractals, and  the logistic map!
###### Written by [Jonny Hyman](https://www.jonnyhyman.com), 2020
###### Local fork of <https://github.com/jonnyhyman/Chaos>, updated to run on Python 3.12 (2026-08-25)

> **What changed in this fork:** dependency floors in `requirements.txt` were
> raised so that all three scripts install and run on Python 3.12 (the original
> pins target Python 3.6–3.10 and have no wheels for 3.12). `matplotlib` is kept
> as a dependency because vispy needs it to resolve the `nipy_spectral_r`
> colormap used by `logistic_mandelbrot.py`. The setup instructions below now
> use a project-local `.venv`, and the image links are relative instead of
> pointing at GitHub. No visualization code was modified.

This code was developed for [this YouTube video from Veritasium](https://www.youtube.com/watch?v=ovJcsL7vyrk)

This is not a library, but rather a collection of standalone scripts! As such, there is a bit of code duplication between scripts.

# Quick start guide

Tested with **Python 3.12** on Windows 11. Python 3.9+ should work; the pinned
dependency floors in `requirements.txt` are what makes 3.12 work (the original
2020 pins predate it).

#### Set up a virtual environment and install the dependencies

**Windows — PowerShell**
```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```
If activation is blocked, allow it for the current session with
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned`.

**Windows — Git Bash**
```bash
py -3.12 -m venv .venv
source .venv/Scripts/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

**macOS / Linux — bash / zsh**
```bash
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

The environment only has to be created once. In every new shell just activate
it again (the `Activate.ps1` / `source ... activate` line). `deactivate` leaves it.

#### Run a visualization
With the environment active, run whichever script you're interested in:
```bash
python logistic_interactive.py
python logistic_mandelbrot.py
python logistic_zoom.py
```
Without activating, call the interpreter directly — `.venv\Scripts\python.exe
logistic_interactive.py` on Windows, `.venv/bin/python logistic_interactive.py`
elsewhere.

#### If you run into problems
0. Google the problem you're running into
1. If it seems to be a problem with **this** code, check if others are having the
   same problem in the "Issues" of the upstream repository:
   <https://github.com/jonnyhyman/Chaos>
2. Post an issue there if no one else has encountered the same thing

----

## Logistic Map - Interactive
`python logistic_interactive.py`
![Interactive](images/logistic-interactive.png)

This visualization creates a cobweb plot, time series graph, and bifurcation plot for visualizing the logistic map. The font pictured is "Avenir Next" which is licensed as part of macOS. Other OSes will see their default font.

#### Shortcuts:
- Spacebar: play/pause
- Backspace: reset view & animation

----

## 3D Mandelbrot Set
`python logistic_mandelbrot.py`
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
`ffmpeg` on your PATH is then needed to turn them into a movie.

----

## Logistic Map Zoom
`python logistic_zoom.py`
![Logistic Map Zoom GIF](images/logistic-zoom.gif)

- Note: The final version of the visualization used a custom version of Vispy, modified to improve the appearance of axes. I have not released this and don't plan to.
- Set `record_project = True` near the top of the script to render frames into
  `frames/` and stitch them with `ffmpeg` instead of playing back live.
