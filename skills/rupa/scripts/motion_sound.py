"""Turn a cue list into a sound track. Offline. Needs numpy and scipy.

Usage: python motion_sound.py cues.json sound.wav [--music track.wav] [--scale 62,64,66,69,71,74,76,78]
"""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, fftconvolve, resample_poly, sosfilt

RATE = 48000
rng = np.random.default_rng(7)  # fixed, so the same cues always give the same file


def clock(length):
    return np.arange(max(1, int(length * RATE))) / RATE


def band(x, low, high):
    return sosfilt(butter(2, [low / (RATE / 2), min(high, RATE * .49) / (RATE / 2)], "band", output="sos"), x)


def fade(t, attack, decay):
    return np.minimum(1, t / attack) * np.exp(-np.maximum(0, t - attack) / decay)


def whoosh(length, low=250, high=3500, peak=.55):
    t = clock(length) / length
    noise = rng.standard_normal(len(t))
    centers = np.geomspace(low, high, 7)
    place = np.where(t < peak, t / peak, 1 - (t - peak) / (1 - peak)) * 6
    swept = sum(band(noise, c * .72, c * 1.4) / np.sqrt(c / 1000) * np.exp(-(place - i) ** 2 / 1.3) for i, c in enumerate(centers))
    return swept * np.where(t < peak, (t / peak) ** 2.2, np.maximum(0, (1 - t) / (1 - peak)) ** 1.6)


def pop(note):
    t, f = clock(.14), 440 * 2 ** ((note - 69) / 12)
    return np.sin(2 * np.pi * f * (t + .9 * (t - .03 * (1 - np.exp(-t / .03))))) * fade(t, .002, .03)


def click():
    t = clock(.16)
    tick = band(rng.standard_normal(len(t)), 1400, 6500) * np.exp(-t / .0035)
    back = np.concatenate([np.zeros(int(.075 * RATE)), tick])[:len(t)] * .55
    return tick + back + .6 * np.sin(2 * np.pi * 190 * t) * np.exp(-t / .018)


def key():
    t, c = clock(.07), rng.uniform(1700, 3300)
    return band(rng.standard_normal(len(t)), c * .6, c * 1.8) * np.exp(-t / .005) + .35 * np.sin(2 * np.pi * 235 * t) * np.exp(-t / .013)


def thud():
    t = clock(.6)  # the 180 Hz part keeps it audible on a phone speaker
    drop = np.sin(2 * np.pi * (52 * t + 3 * (1 - np.exp(-t / .05)))) * np.exp(-t / .16)
    return drop + .5 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / .05) + .15 * band(rng.standard_normal(len(t)), 300, 1500) * np.exp(-t / .012)


def chime(note):
    t, f = clock(1.8), 440 * 2 ** ((note - 69) / 12)
    return sum(g * np.sin(2 * np.pi * f * m * t) * np.exp(-t / d) for m, g, d in ((1, 1, .5), (2.01, .35, .3), (3.9, .12, .12))) * np.minimum(1, t / .003)


def rise(length):
    t = clock(length)
    x = t / length
    tone = np.sin(2 * np.pi * np.cumsum(150 * 2 ** (x * 1.6)) / RATE) * x ** 2.4 * np.minimum(1, (length - t) / .02)
    return .35 * tone + whoosh(length, 300, 7000, .96)


LEVEL = {"whoosh": .4, "pop": .3, "click": .5, "key": .7, "thud": .5, "chime": .26, "rise": .42}


def number(cue, name, default, low, high):
    value = cue.get(name, default)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not low <= value <= high:
        raise ValueError(f"cue at {cue.get('at')}: {name} must be between {low} and {high}")
    return value


def build(data, scale, music=None):
    length = number(data, "length", None, .1, 600)
    total = int(length * RATE)
    dry, send = np.zeros((2, total)), np.zeros((2, total))
    for cue in data["cues"]:
        kind = cue.get("sound")
        if kind not in LEVEL:
            raise ValueError(f"unknown sound {kind!r}, use one of {', '.join(LEVEL)}")
        at, long = number(cue, "at", None, 0, length), number(cue, "length", .6, .05, 10)
        step = int(number(cue, "step", 0, 0, 40))
        note = scale[step % len(scale)] + 12 * (step // len(scale))
        sound = {"whoosh": lambda: whoosh(long), "pop": lambda: pop(note), "click": click, "key": key, "thud": thud,
                 "chime": lambda: chime(note + 12), "rise": lambda: rise(long)}[kind]()
        sound = sound / (np.abs(sound).max() or 1) * LEVEL[kind] * number(cue, "gain", 1, 0, 4)
        angle = (number(cue, "pan", 0, -1, 1) + 1) * np.pi / 4
        start = int(at * RATE)
        n = min(len(sound), total - start)
        placed = np.stack([sound[:n] * np.cos(angle), sound[:n] * np.sin(angle)])
        dry[:, start:start + n] += placed
        send[:, start:start + n] += placed * (.5 if kind == "chime" else .15)
    t = np.arange(int(1.4 * RATE)) / RATE
    room = band(rng.standard_normal(len(t)) * np.exp(-t / .3), 220, 6000)
    room /= np.sqrt((room ** 2).sum())
    effects = dry + np.stack([fftconvolve(c, room)[:total] for c in send]) * .9
    mix = effects
    if music is not None:
        bed = np.zeros((2, total))
        n = min(total, music.shape[1])
        bed[:, :n] = music[:, :n] / (np.abs(music).max() or 1) * .5
        window = np.ones(int(.12 * RATE)) / int(.12 * RATE)
        level = np.convolve(np.abs(effects).max(0), window, "same")
        mix = effects + bed * (1 - .45 * np.clip(level / .12, 0, 1))  # music steps back under effects
    mix = mix * np.minimum(1, (total - np.arange(total)) / RATE / .4)
    peak = np.abs(mix).max()
    return mix / peak * .86 if peak else mix


def load(path):
    rate, x = wavfile.read(path)
    x = x.astype(float) / (np.iinfo(x.dtype).max if np.issubdtype(x.dtype, np.integer) else 1)
    x = np.stack([x, x]) if x.ndim == 1 else x.T[:2]
    return x if rate == RATE else resample_poly(x, RATE, rate, axis=1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("cues", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--music", type=Path, help="WAV you have the right to use")
    parser.add_argument("--scale", default="62,64,66,69,71", help="MIDI notes that pop and chime steps climb through")
    options = parser.parse_args()
    try:
        notes = [int(n) for n in options.scale.split(",")]
        result = build(json.loads(options.cues.read_text(encoding="utf8")), notes, load(options.music) if options.music else None)
    except (OSError, KeyError, ValueError) as error:
        parser.error(str(error))
    wavfile.write(options.output, RATE, (result.T * 32767).astype(np.int16))
    print(f"{options.output.name}: {result.shape[1] / RATE:.2f}s, peak {np.abs(result).max():.2f}")
