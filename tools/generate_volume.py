"""
Generate a triplebrot volume at any resolution, with a runtime estimate first.

logistic_mandelbrot.py can generate its own data by flipping `generate = True`,
but that overwrites the shipped .npz, gives no idea how long it will take, and
immediately opens a render window afterwards. This does the generation on its
own, calibrated against the machine it is running on.

The numba kernels are the unmodified ones from logistic_mandelbrot.py -- see
tools/_kernels.py for how they are lifted out.

Examples
--------
    # what would D=500 with 4x oversampling cost here?
    python tools/generate_volume.py --dim 500 --oversample 4 --estimate-only

    # actually build it
    python tools/generate_volume.py --dim 500 --oversample 4

    # full video quality (needs a lot of RAM -- check the estimate first)
    python tools/generate_volume.py --dim 1000 --oversample 16 --compress

The default output path follows the naming convention logistic_mandelbrot.py
expects, so setting `D` and `Omax` in that script to the same values makes it
pick the new file up.
"""

import argparse
import sys
import time
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import _kernels  # noqa: E402

REPO = Path(__file__).resolve().parent.parent

# Cost model, least-squares fitted on an i9-7920X (12C/24T) over eight real
# runs spanning D=100..1000 and O=1..16, the largest of which took 15 minutes.
# Predicts every one of them within 12%. Both exponents sit just under the
# naive D^2 * O^2 because the mandelbrot mask skips most of the pixel grid.
#
# Fitting these from a handful of *small* runs instead gives roughly 1.68/1.69
# and badly underestimates the expensive end -- at D=1000, O=16 by a factor of
# three. Small runs are dominated by fixed thread-startup cost, which flattens
# the curve. Hence the deliberately large measurement points in benchmark().
#
# Only the shape is reused here; the constant factor is re-measured per machine.
D_EXPONENT = 1.86
O_EXPONENT = 1.92
CALIBRATION_DIM = 100


def human_time(seconds):
    if seconds < 10:
        return f"{seconds:.1f} s"
    if seconds < 90:
        return f"{seconds:.0f} s"
    if seconds < 5400:
        return f"{seconds / 60:.1f} min"
    return f"{seconds / 3600:.1f} h"


def human_bytes(n):
    return f"{n / 1024 ** 3:.2f} GB" if n >= 1024 ** 3 else f"{n / 1024 ** 2:.0f} MB"


def available_ram():
    """Free physical memory in bytes, or None if we cannot tell."""
    try:  # Windows
        import ctypes

        class MemoryStatusEx(ctypes.Structure):
            _fields_ = [
                ("dwLength", ctypes.c_ulong),
                ("dwMemoryLoad", ctypes.c_ulong),
                ("ullTotalPhys", ctypes.c_ulonglong),
                ("ullAvailPhys", ctypes.c_ulonglong),
                ("ullTotalPageFile", ctypes.c_ulonglong),
                ("ullAvailPageFile", ctypes.c_ulonglong),
                ("ullTotalVirtual", ctypes.c_ulonglong),
                ("ullAvailVirtual", ctypes.c_ulonglong),
                ("ullAvailExtendedVirtual", ctypes.c_ulonglong),
            ]

        status = MemoryStatusEx()
        status.dwLength = ctypes.sizeof(MemoryStatusEx)
        if ctypes.windll.kernel32.GlobalMemoryStatusEx(ctypes.byref(status)):
            return status.ullAvailPhys
    except Exception:
        pass

    try:  # Linux
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemAvailable:"):
                return int(line.split()[1]) * 1024
    except Exception:
        pass

    return None


def calibrate(kernels, iters):
    """Time a small reference volume to get this machine's constant factor."""
    print(f"Calibrating on this machine (D={CALIBRATION_DIM}, O=1) ...", flush=True)

    # Compile first at a trivial size; JIT time must not land in the measurement.
    warm = kernels.make_mandelbrot(48, 48, iters)
    kernels.make_triplebrot(warm, 48, 48, 48, iters, oversample=2)

    mask = kernels.make_mandelbrot(CALIBRATION_DIM, CALIBRATION_DIM, iters)
    start = time.perf_counter()
    kernels.make_triplebrot(
        mask, CALIBRATION_DIM, CALIBRATION_DIM, CALIBRATION_DIM, iters, oversample=1
    )
    reference = time.perf_counter() - start

    print(f"  reference run: {reference:.3f} s\n", flush=True)
    return reference


def estimate(reference, dim, oversample, d_exp=D_EXPONENT, o_exp=O_EXPONENT):
    return reference * (dim / CALIBRATION_DIM) ** d_exp * oversample ** o_exp


def benchmark(kernels, iters):
    """Measure this machine's own scaling instead of assuming the fitted one.

    Six runs, about ten seconds: three at increasing D for the resolution
    exponent, three at increasing O for the oversampling exponent.

    The oversampling points are taken at D=300 rather than D=100, and the D
    sweep runs out to 400, on purpose. Both sweeps have to sit far enough above
    the fixed thread-startup cost or the fit comes out too shallow and the
    expensive end of the projection is wildly optimistic -- fitting from D<=200
    and O<=4 underestimates D=1000, O=16 threefold.
    """
    import numba

    print(f"Threads  : {numba.get_num_threads()}")
    print("Run this on an otherwise idle machine. The kernel saturates every\n"
          "core, so anything else running shares the CPU and both the timings\n"
          "and the fitted exponents come out too high.\n")
    print("Warming up the JIT ...", flush=True)
    warm = kernels.make_mandelbrot(48, 48, iters)
    kernels.make_triplebrot(warm, 48, 48, 48, iters, oversample=2)

    def timed(dim, ovs):
        mask = kernels.make_mandelbrot(dim, dim, iters)
        start = time.perf_counter()
        kernels.make_triplebrot(mask, dim, dim, dim, iters, oversample=ovs)
        return time.perf_counter() - start

    OVS_DIM = 300
    dim_points, ovs_points = [], []

    print(f"\nresolution sweep\n{'D':>6} {'O':>4} {'seconds':>10}")
    for dim in (100, 200, 400):
        t = timed(dim, 1)
        dim_points.append((dim, t))
        print(f"{dim:>6} {1:>4} {t:>10.3f}", flush=True)

    print(f"\noversampling sweep\n{'D':>6} {'O':>4} {'seconds':>10}")
    for ovs in (1, 2, 4):
        t = timed(OVS_DIM, ovs)
        ovs_points.append((ovs, t))
        print(f"{OVS_DIM:>6} {ovs:>4} {t:>10.3f}", flush=True)

    reference = dim_points[0][1]

    def fit(points):
        xs = np.log([p[0] for p in points])
        ys = np.log([p[1] for p in points])
        return float(np.polyfit(xs, ys, 1)[0])

    d_exp = fit(dim_points)
    o_exp = fit(ovs_points)

    print(f"\nMeasured on this machine: time grows as D^{d_exp:.2f} * O^{o_exp:.2f}")
    print(f"Reference (D=100, O=1)  : {reference:.3f} s"
          f"   <- the number to compare machines by, lower is faster")
    print(f"\nFor comparison:")
    print(f"  i9-7920X  12C/24T   0.059 s   D^1.86 * O^1.92 (verified against a "
          f"real\n                              D=1000, O=16 run: 15.4 minutes)")
    print(f"  Ryzen 5700G 8C/16T  0.038 s   D^2.00 * O^1.97")
    print(f"Note how the faster reference does not stay ahead: the 5700G leads "
          f"by 1.58x\nat D=100 but only 1.11x at D=300, O=4. Fewer, faster cores "
          f"win while the\nworking set fits in cache; memory bandwidth decides "
          f"once it does not.")

    print(f"\nProjected generation times on this machine:\n")
    header = f"{'D':>6} " + "".join(f"{'O=' + str(o):>12}" for o in (1, 2, 4, 8, 16))
    print(header)
    print("-" * len(header))
    for dim in (250, 500, 750, 1000):
        row = f"{dim:>6} "
        for ovs in (1, 2, 4, 8, 16):
            row += f"{human_time(estimate(reference, dim, ovs, d_exp, o_exp)):>12}"
        print(row)

    print("\nTreat the bottom-right of that table as a lower bound. The sweeps "
          "above\ntop out at D=400 and O=4, and past roughly D=750 the volume "
          "stops fitting\nin cache, which no small run can reveal. On the "
          "reference machine the same\nprojection said 9.5 min for D=1000, "
          "O=16 and the real run took 15.4.")

    print(f"\n{'D':>6} {'peak RAM':>12} {'float32 file':>14}")
    for dim in (250, 500, 750, 1000, 1500):
        print(f"{dim:>6} {human_bytes(dim ** 3 * 8):>12} {human_bytes(dim ** 3 * 4):>14}")
    print("\nPeak RAM is what the kernel needs while running; it always builds\n"
          "float64 regardless of --dtype. Compressed .npz files come out far\n"
          "smaller than the float32 column -- the volume is ~98% zeros.")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Generate a triplebrot volume for logistic_mandelbrot.py",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__.split("Examples\n--------\n")[1],
    )
    parser.add_argument("-D", "--dim", type=int, default=500,
                        help="voxels per side of the volume cube (default: 500)")
    parser.add_argument("-O", "--oversample", type=int, default=1,
                        help="spatial oversampling against aliasing; cost grows "
                             "as O^1.9 (default: 1, the video used 16)")
    parser.add_argument("-I", "--iters", type=int, default=1500,
                        help="mandelbrot iterations (default: 1500)")
    parser.add_argument("-o", "--out", type=Path, default=None,
                        help="output .npz (default: data/fractal_mandelbrot_"
                             "data<D>_iter<I>_ovs<O>.npz, the name the original "
                             "script looks for)")
    parser.add_argument("--dtype", choices=("float32", "float64"), default="float32",
                        help="dtype to store. The GPU downcasts to 32-bit when "
                             "rendering anyway, so float32 halves file and VRAM "
                             "size for free (default: float32)")
    parser.add_argument("--compress", action="store_true",
                        help="write a compressed .npz -- much smaller (the volume "
                             "is ~97%% zeros) but slower to write and to load")
    parser.add_argument("--threads", type=int, default=None,
                        help="limit numba worker threads (default: all cores)")
    parser.add_argument("--estimate-only", action="store_true",
                        help="calibrate and print the estimate, then stop")
    parser.add_argument("--benchmark", action="store_true",
                        help="measure this machine's own scaling (about ten "
                             "seconds) and print a projection table for it, "
                             "then stop. Generates nothing")
    parser.add_argument("-f", "--force", action="store_true",
                        help="overwrite the output file if it exists")
    args = parser.parse_args(argv)

    if args.dim < 8 or args.oversample < 1 or args.iters < 1:
        parser.error("--dim must be >= 8, --oversample and --iters >= 1")

    if args.benchmark:
        if args.threads:
            import numba
            numba.set_num_threads(args.threads)
        benchmark(_kernels.load(), args.iters)
        return 0

    out = args.out or (
        REPO / "data" /
        f"fractal_mandelbrot_data{args.dim}_iter{args.iters}_ovs{args.oversample}.npz"
    )

    if out.exists() and not args.force:
        parser.error(f"{out} already exists -- pass --force to overwrite it")

    if args.threads:
        import numba
        numba.set_num_threads(args.threads)

    import numba
    print(f"Volume   : {args.dim}^3 voxels, {args.iters} iterations, "
          f"oversample {args.oversample}")
    print(f"Threads  : {numba.get_num_threads()}")

    # The kernel always builds float64; a float32 request is a conversion
    # afterwards, so peak memory is set by float64 either way.
    working = args.dim ** 3 * 8
    stored = args.dim ** 3 * (4 if args.dtype == "float32" else 8)
    print(f"Peak RAM : {human_bytes(working)} while generating")
    print(f"On disk  : {human_bytes(stored)} as {args.dtype}"
          f"{' before compression' if args.compress else ''}")

    free = available_ram()
    if free is not None:
        print(f"Free RAM : {human_bytes(free)}")
        needed = working + (stored if args.dtype != "float64" else 0)
        if needed > free * 0.9:
            print(f"\n  Refusing to start: this needs about {human_bytes(needed)} "
                  f"but only {human_bytes(free)} is free.\n"
                  f"  Use a smaller --dim, or free memory first.", file=sys.stderr)
            return 1

    print()
    kernels = _kernels.load()
    reference = calibrate(kernels, args.iters)
    predicted = estimate(reference, args.dim, args.oversample)

    print(f"Estimated generation time: ~{human_time(predicted)}")
    print("  (extrapolated from the reference run; accurate to roughly +/-40%)\n")

    if args.estimate_only:
        print("--estimate-only given, stopping here.")
        return 0

    out.parent.mkdir(parents=True, exist_ok=True)

    start = time.perf_counter()
    print("Building the 2D mandelbrot mask ...", flush=True)
    mask = kernels.make_mandelbrot(args.dim, args.dim, args.iters)
    print(f"  {time.perf_counter() - start:.1f} s", flush=True)

    print("Building the 3D volume (no progress output -- the kernel runs as one "
          "parallel block) ...", flush=True)
    kernel_start = time.perf_counter()
    volume = kernels.make_triplebrot(
        mask, args.dim, args.dim, args.dim, args.iters, oversample=args.oversample
    )
    kernel_time = time.perf_counter() - kernel_start
    print(f"  {human_time(kernel_time)}", flush=True)

    del mask

    if args.dtype == "float32":
        volume = volume.astype(np.float32)

    nonzero = int(np.count_nonzero(volume))
    print(f"\nFilled {nonzero:,} of {volume.size:,} voxels "
          f"({100 * nonzero / volume.size:.2f}%), max value {volume.max():.6g}")

    print(f"Writing {out} ...", flush=True)
    write_start = time.perf_counter()
    saver = np.savez_compressed if args.compress else np.savez
    saver(out, data=volume)
    print(f"  {human_time(time.perf_counter() - write_start)}, "
          f"{human_bytes(out.stat().st_size)} on disk")

    print(f"\nDone in {human_time(time.perf_counter() - start)} total.")

    try:
        shown = out.relative_to(REPO).as_posix()
    except ValueError:  # --out pointed somewhere outside the repo
        shown = str(out)

    print(f"\nView it with:")
    print(f"    python tools/view_volume.py {shown}")
    print(f"or through the original script, by setting these near the top of "
          f"visualizations/logistic_mandelbrot.py:")
    print(f"    D = {args.dim}")
    print(f"    Omax = {args.oversample}")
    print(f"    I = {args.iters}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
