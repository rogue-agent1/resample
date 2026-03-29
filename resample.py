#!/usr/bin/env python3
"""resample - Signal resampling with linear and sinc interpolation."""
import sys, math

def linear_resample(signal, new_length):
    if new_length <= 0: return []
    if new_length == 1: return [signal[0]]
    ratio = (len(signal) - 1) / (new_length - 1)
    result = []
    for i in range(new_length):
        pos = i * ratio
        lo = int(pos)
        hi = min(lo + 1, len(signal) - 1)
        frac = pos - lo
        result.append(signal[lo] * (1 - frac) + signal[hi] * frac)
    return result

def sinc_resample(signal, new_length, window=5):
    if new_length <= 0: return []
    ratio = len(signal) / new_length
    result = []
    for i in range(new_length):
        pos = (i + 0.5) * ratio - 0.5
        val = 0
        norm = 0
        lo = max(0, int(pos) - window)
        hi = min(len(signal) - 1, int(pos) + window)
        for j in range(lo, hi + 1):
            x = pos - j
            s = math.sin(math.pi * x) / (math.pi * x) if abs(x) > 1e-9 else 1.0
            val += signal[j] * s
            norm += s
        result.append(val / norm if norm != 0 else 0)
    return result

def test():
    sig = [0, 1, 0, -1, 0, 1, 0, -1]
    up = linear_resample(sig, 16)
    assert len(up) == 16
    assert up[0] == 0 and abs(up[-1] - (-1)) < 1e-9
    down = linear_resample(sig, 4)
    assert len(down) == 4
    # Identity
    same = linear_resample([1, 2, 3, 4], 4)
    for i in range(4):
        assert abs(same[i] - (i+1)) < 1e-9
    sr = sinc_resample([0, 1, 0], 6)
    assert len(sr) == 6
    print("resample: all tests passed")

if __name__ == "__main__":
    test() if "--test" in sys.argv else print("Usage: resample.py --test")
