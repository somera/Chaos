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

# Cost model, fitted on an i9-7920X (12C/24T). Both exponents came out well
# below the naive D^2 * O^2 because larger runs amortise thread startup and the
# mandelbrot mask skips most of the pixel grid. Only the shape is reused here --
# the constant factor is re-measured on every run by _calibrate().
D_EXPONENT = 1.83
O_EXPONENT = 1.82
CALIBRATION_DIM = 100


def human_time(seconds):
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


def estimate(reference, dim, oversample):
    return (
        reference
        * (dim / CALIBRATION_DIM) ** D_EXPONENT
        * oversample ** O_EXPONENT
    )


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
                             "as O^1.8 (default: 1, the video used 16)")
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
    parser.add_argument("-f", "--force", action="store_true",
                        help="overwrite the output file if it exists")
    args = parser.parse_args(argv)

    if args.dim < 8 or args.oversample < 1 or args.iters < 1:
        parser.error("--dim must be >= 8, --oversample and --iters >= 1")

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
          f"logistic_mandelbrot.py:")
    print(f"    D = {args.dim}")
    print(f"    Omax = {args.oversample}")
    print(f"    I = {args.iters}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
