#!/usr/bin/env python3
"""Analyze uncompressed PCM WAV files for peak dBFS, clipping, RMS, and loop seam delta (stdlib only)."""

from __future__ import annotations

import argparse
import math
import struct
import sys
import wave
from pathlib import Path


def read_samples(path: Path) -> tuple[int, int, list[float]]:
    with wave.open(str(path), "rb") as wf:
        ch = wf.getnchannels()
        sw = wf.getsampwidth()
        sr = wf.getframerate()
        nframes = wf.getnframes()
        raw = wf.readframes(nframes)
    if sw != 2:
        raise ValueError(f"Only 16-bit PCM WAV supported (got {sw * 8}-bit)")
    total = nframes * ch
    ints = struct.unpack(f"<{total}h", raw)
    # Mix down to normalized mono float in [-1, 1] for analysis.
    if ch == 1:
        samples = [v / 32768.0 for v in ints]
    else:
        samples = [sum(ints[i : i + ch]) / (ch * 32768.0) for i in range(0, total, ch)]
    return sr, ch, samples


def main() -> int:
    parser = argparse.ArgumentParser(description="Analyze WAV loudness, clipping, and loop seam continuity.")
    parser.add_argument("wav_file", help="Path to 16-bit PCM WAV file")
    parser.add_argument("--check-loop", action="store_true", help="Fail if loop seam jump > 0.08")
    args = parser.parse_args()

    sr, ch, samples = read_samples(Path(args.wav_file))
    if not samples:
        print("ERROR: empty WAV file", file=sys.stderr)
        return 2

    peak = max(abs(s) for s in samples)
    peak_db = 20.0 * math.log10(max(peak, 1e-9))
    rms = math.sqrt(sum(s * s for s in samples) / len(samples))
    rms_db = 20.0 * math.log10(max(rms, 1e-9))
    clipped = sum(1 for s in samples if abs(s) >= 0.999)
    seam = abs(samples[0] - samples[-1])

    status = "OK"
    issues: list[str] = []
    if clipped > 0:
        issues.append(f"{clipped} clipped samples")
    if peak_db > -0.3:
        issues.append(f"peak too hot ({peak_db:.2f} dBFS > -0.3)")
    if args.check_loop and seam > 0.08:
        issues.append(f"loop seam jump too large ({seam:.3f} > 0.08)")

    if issues:
        status = "FAIL"
    print(f"[{status}] {Path(args.wav_file).name}  sr={sr}Hz ch={ch} dur={len(samples)/sr:.2f}s peak={peak_db:.2f}dBFS rms={rms_db:.2f}dBFS clipped={clipped} seam={seam:.4f}")
    for msg in issues:
        print(f"  - {msg}", file=sys.stderr)
    return 1 if issues else 0


if __name__ == "__main__":
    raise SystemExit(main())
