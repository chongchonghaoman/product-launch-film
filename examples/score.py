"""Make Huefold's 124 BPM stereo score and mux it with the silent render."""
import json
from pathlib import Path
import subprocess
import sys
import numpy as np

RATE, LENGTH = 48_000, 18
BEAT = 60 / 124
SONG = np.zeros((RATE * LENGTH, 2), dtype=np.float64)
RNG = np.random.default_rng(124)
TAU = 2 * np.pi


def timebase(duration):
    return np.arange(round(RATE * duration)) / RATE


def add(at, samples, pan=0):
    start = round(at * RATE)
    count = min(len(samples), len(SONG) - start)
    if count <= 0:
        return
    spread = np.sqrt([(1 - pan) / 2, (1 + pan) / 2])
    SONG[start:start + count] += samples[:count, None] * spread


def hz(midi):
    return 440 * 2 ** ((midi - 69) / 12)


def bell(at, midi, gain=.17, pan=0, decay=.28):
    t = timebase(decay * 6)
    phase = TAU * hz(midi) * t
    tone = (np.sin(phase + .33 * np.sin(2 * phase) * np.exp(-t * 20))
            + .15 * np.sin(2.006 * phase) + .055 * np.sin(3.98 * phase))
    tone *= gain * (1 - np.exp(-t * 650)) * np.exp(-t / decay)
    add(at, tone, pan)
    add(at + .75 * BEAT, tone * .16, -.8 * pan)
    add(at + 1.5 * BEAT, tone * .08, .75 * pan)


def chord(at, notes, duration, gain=.057):
    t = timebase(duration + .7)
    env = np.minimum(1, t / .23) * np.clip((duration + .7 - t) / .85, 0, 1)
    for i, note in enumerate(notes):
        for side in (-1, 1):
            f = hz(note) + side * (.25 + i * .06)
            tone = np.sin(TAU * f * t + .16 * np.sin(9 * t + i))
            tone += .1 * np.sin(TAU * f * 2 * t)
            add(at, gain * env * tone, .6 * side)


def kick(at, gain):
    t = timebase(.45)
    phase = TAU * (49 * t + 2.6 * (1 - np.exp(-44 * t)))
    add(at, gain * np.sin(phase) * np.exp(-11 * t) * (1 - np.exp(-900 * t)))


def hat(at, gain, pan=0, decay=.026):
    t = timebase(decay * 7)
    highs = np.diff(RNG.normal(size=len(t) + 1))
    add(at, gain * highs * np.exp(-t / decay), pan)


def sweep(at, span, pan, gain):
    t = timebase(span)
    noise = np.convolve(RNG.normal(size=len(t)), np.ones(12) / 12, mode='same')
    window = np.sin(np.pi * t / span) ** 2
    add(at, gain * window * (noise + .11 * np.sin(TAU * (470 * t + 890 * t**2 / span))), pan)


def compose():
    # The downbeat at the opening of the dark iris is the tempo anchor.
    origin = 10.42 - 21 * BEAT
    for i, notes, beats in [(0, [50, 57, 61, 66, 76], 5), (5, [45, 52, 59, 61, 64], 4),
                            (9, [43, 50, 54, 59, 69], 4), (13, [47, 54, 57, 62, 69], 4),
                            (17, [45, 52, 59, 64, 69], 3), (21, [35, 47, 54, 62, 69], 4),
                            (25, [43, 50, 54, 59, 62], 4), (29, [45, 52, 57, 61, 71], 4)]:
        chord(origin + i * BEAT, notes, beats * BEAT)
    motif = [74, 81, 78, 76, 73, 76, 69, 71, 74, 78, 76, 81, 78, 74, 71, 69]
    for i in range(33):
        at = origin + i * BEAT
        if i == 20:
            continue
        if i in (0, 3) or i > 4:
            kick(at, .40 if i < 21 else .68)
        if i < 20:
            if i % 4 != 3:
                bell(at, motif[i % 16], .105, .27 * (-1)**i)
            if i > 4 and i % 3:
                bell(at + .5 * BEAT, motif[(i + 3) % 16], .064, -.36, .12)
        else:
            t = timebase(.38)
            note = [35, 43, 45][(i - 21) // 4]
            add(at + .055, .34 * np.sin(TAU * hz(note) * t) * np.sin(np.pi * t / .38)**2)
            bell(at + .5 * BEAT, motif[(i + 6) % 16] - 12, .117, .34, .18)
            if i % 2 == 0:
                for dt in (0, .012, .021):
                    hat(at + dt, .047, .08, .043)
        if i >= 4:
            hat(at + .5 * BEAT, .038, .36)
            hat(at + .75 * BEAT, .012, -.4, .014)
    sweep(1.93, .58, -.43, .14)
    sweep(2.47, 1.42, .23, .081)
    for i, note in enumerate([62, 69, 73, 76, 81]):
        bell(2.56 + .193 * i, note, .18, -.3 + .15 * i, .18)
    sweep(5.63, .58, .25, .14)
    hat(7.54, .12, .05, .012)
    for i, note in enumerate([74, 78, 81]):
        bell(7.73 + .234 * i, note, .18, .22, .22)
    sweep(10.07, .74, 0, .31)
    kick(10.70, .41)
    sweep(11.58, .59, .11, .15)
    sweep(12.76, .87, -.26, .13)
    chord(16.59, [38, 50, 57, 61, 66], 1.04, .072)
    kick(16.63, .46)
    for i, note in enumerate([62, 69, 76, 78]):
        bell(16.62 + i * .115, note, .21, -.36 + .24 * i, .41)
    SONG[-14400:] *= np.linspace(1, 0, 14400)[:, None] ** 1.5
    return (SONG / np.max(np.abs(SONG)) * .9).astype('<f4').tobytes()


def mux(source, output):
    if not source.is_file() or output.exists():
        raise SystemExit('Supply an existing silent MP4 and an unused output path.')
    sound = compose()
    raw = ['-f', 'f32le', '-ar', str(RATE), '-ac', '2', '-i', 'pipe:0']
    target = 'loudnorm=I=-14:TP=-1.5:LRA=11'
    report = subprocess.run(
        ['ffmpeg', '-hide_banner', *raw, '-af', target + ':print_format=json', '-f', 'null', '-'],
        input=sound, capture_output=True, check=True).stderr.decode('utf-8', 'replace')
    values = json.loads(report[report.rindex('{'):report.rindex('}') + 1])
    target += (f":measured_I={values['input_i']}:measured_LRA={values['input_lra']}"
               f":measured_TP={values['input_tp']}:measured_thresh={values['input_thresh']}"
               f":offset={values['target_offset']}:linear=true")
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-n', '-i', str(source), *raw,
                    '-map', '0:v:0', '-map', '1:a:0', '-c:v', 'copy', '-af', target,
                    '-c:a', 'aac', '-b:a', '320k', '-ar', str(RATE), '-ac', '2',
                    '-movflags', '+faststart', '-t', str(LENGTH), str(output)],
                   input=sound, check=True)
    print('Saved', output)


if __name__ == '__main__':
    if len(sys.argv) != 3:
        raise SystemExit('Usage: python score.py huefold-silent.mp4 huefold.mp4')
    mux(Path(sys.argv[1]), Path(sys.argv[2]))
