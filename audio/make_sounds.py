"""Gera os efeitos sonoros e a música de fundo do jogo (estilo 8 bits).

Uso: python make_sounds.py
Saída: arquivos .wav nesta mesma pasta (44,1 kHz, 16 bits, mono).
Tudo é sintetizado aqui, sem samples externos.
"""

import os
import wave

import numpy as np

SR = 44100
OUT = os.path.dirname(os.path.abspath(__file__))

NOTES = {"C": -9, "C#": -8, "D": -7, "D#": -6, "E": -5, "F": -4,
         "F#": -3, "G": -2, "G#": -1, "A": 0, "A#": 1, "B": 2}


def freq(name):
    """'A4' -> 440.0, 'C#5' -> ..."""
    note, octave = name[:-1], int(name[-1])
    return 440.0 * 2 ** ((NOTES[note] + 12 * (octave - 4)) / 12)


# ---------- osciladores ----------

def phase(f, n):
    """Fase acumulada (aceita frequência constante ou array)."""
    f = np.broadcast_to(np.asarray(f, dtype=float), (n,))
    return np.cumsum(f) / SR


def square(f, n, duty=0.5):
    return np.where((phase(f, n) % 1.0) < duty, 1.0, -1.0)


def triangle(f, n):
    p = phase(f, n) % 1.0
    return 4 * np.abs(p - 0.5) - 1


def noise(n, seed=0):
    return np.random.default_rng(seed).uniform(-1, 1, n)


def envelope(n, attack=0.005, release=0.03, decay=None):
    """Ataque/soltura curtos para evitar estalos; decay opcional exponencial."""
    env = np.ones(n)
    a = min(int(attack * SR), n)
    r = min(int(release * SR), n)
    if a:
        env[:a] = np.linspace(0, 1, a)
    if r:
        env[-r:] *= np.linspace(1, 0, r)
    if decay:
        env *= np.exp(-np.arange(n) / (decay * SR))
    return env


def seconds(s):
    return int(s * SR)


def save(name, data, peak=0.8):
    data = data / (np.max(np.abs(data)) or 1) * peak
    pcm = (data * 32767).astype("<i2")
    path = os.path.join(OUT, name + ".wav")
    with wave.open(path, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(pcm.tobytes())
    print(f"{name}.wav  {len(data) / SR:.2f}s")


def tone(f, dur, wave_fn=square, decay=None, **kw):
    n = seconds(dur)
    return wave_fn(f, n, **kw) * envelope(n, decay=decay)


# ---------- efeitos ----------

def snd_coin():
    # "plim" clássico: nota curta e depois uma mais aguda que decai
    a = tone(freq("B5"), 0.07, duty=0.5)
    b = tone(freq("E6"), 0.30, duty=0.5, decay=0.10)
    return np.concatenate([a, b])


def snd_hit():
    # imposto: varredura grave descendo + ruído
    n = seconds(0.35)
    f = np.linspace(320, 70, n)
    body = square(f, n, duty=0.5) * 0.7 + noise(n, 1) * 0.35
    return body * envelope(n, decay=0.14)


def snd_lose():
    # dinheiro caiu no chão: queda curta e mais suave
    n = seconds(0.22)
    f = np.linspace(520, 200, n)
    return triangle(f, n) * envelope(n, decay=0.10)


def snd_heart():
    # vida extra: arpejo subindo
    notes = ["C5", "E5", "G5", "C6", "E6"]
    parts = [tone(freq(x), 0.065, duty=0.25) for x in notes[:-1]]
    parts.append(tone(freq(notes[-1]), 0.25, duty=0.25, decay=0.12))
    return np.concatenate(parts)


def snd_jump():
    n = seconds(0.16)
    f = np.linspace(260, 640, n)
    return square(f, n, duty=0.5) * envelope(n, release=0.06)


def snd_gameover():
    # jingle descendo, terminando numa nota longa e grave
    seq = [("G4", 0.16), ("F#4", 0.16), ("F4", 0.16), ("E4", 0.30),
           ("D#4", 0.16), ("D4", 0.16), ("C#4", 0.16), ("C4", 0.9)]
    parts = []
    for i, (name, d) in enumerate(seq):
        last = i == len(seq) - 1
        lead = tone(freq(name), d, duty=0.5, decay=0.5 if last else None)
        bass = tone(freq(name) / 2, d, wave_fn=triangle, decay=0.5 if last else None)
        parts.append(lead * 0.6 + bass * 0.6)
    return np.concatenate(parts)


# ---------- música ----------

BPM = 150
EIGHTH = 60 / BPM / 2          # duração de uma colcheia (s)
BAR = 8                        # colcheias por compasso

# Melodia: (nota, colcheias). "R" = pausa. 16 compassos.
MELODY = [
    # A — C Am F G C Am F G
    ("E5", 1), ("G5", 1), ("C6", 2), ("G5", 1), ("E5", 1), ("G5", 2),
    ("A5", 2), ("G5", 1), ("E5", 1), ("C5", 2), ("E5", 2),
    ("F5", 1), ("A5", 1), ("C6", 2), ("A5", 1), ("F5", 1), ("A5", 2),
    ("G5", 2), ("B5", 1), ("D6", 1), ("B5", 2), ("G5", 2),
    ("E5", 1), ("G5", 1), ("C6", 2), ("G5", 1), ("E5", 1), ("G5", 2),
    ("A5", 1), ("C6", 1), ("E6", 2), ("D6", 1), ("C6", 1), ("A5", 2),
    ("F5", 2), ("A5", 1), ("C6", 1), ("D6", 2), ("C6", 1), ("A5", 1),
    ("B5", 2), ("G5", 2), ("D5", 2), ("R", 2),
    # B — F G Em Am F G C G
    ("C6", 2), ("A5", 2), ("F5", 2), ("A5", 2),
    ("B5", 2), ("D6", 2), ("B5", 1), ("A5", 1), ("G5", 2),
    ("E5", 1), ("G5", 1), ("B5", 2), ("G5", 1), ("E5", 1), ("G5", 2),
    ("A5", 2), ("C6", 2), ("E6", 4),
    ("F6", 2), ("E6", 1), ("D6", 1), ("C6", 2), ("A5", 2),
    ("D6", 2), ("C6", 1), ("B5", 1), ("G5", 2), ("B5", 2),
    ("C6", 2), ("G5", 1), ("E5", 1), ("G5", 2), ("E5", 2),
    ("D5", 2), ("G5", 2), ("B5", 2), ("D6", 2),
]

CHORDS = ["C", "A", "F", "G", "C", "A", "F", "G",
          "F", "G", "E", "A", "F", "G", "C", "G"]


def mus_game():
    bars = len(CHORDS)
    total = seconds(bars * BAR * EIGHTH)
    mix = np.zeros(total)

    def add(sig, start):
        # soma com "wrap" no fim, para o loop não ter emenda
        idx = (np.arange(len(sig)) + start) % total
        np.add.at(mix, idx, sig)

    step = lambda k: int(round(k * EIGHTH * SR))

    # melodia (quadrada 25%, um pouco de decay para soar "plucked")
    pos = 0
    for name, length in MELODY:
        if name != "R":
            n = step(length) - seconds(0.01)
            sig = square(freq(name), n, duty=0.25) * envelope(n, release=0.02, decay=0.6)
            add(sig * 0.30, step(pos))
        pos += length
    assert pos == bars * BAR, f"melodia tem {pos} colcheias, esperado {bars * BAR}"

    # baixo (triangular, alternando fundamental e oitava)
    for b, root in enumerate(CHORDS):
        for k in range(BAR):
            octave = 2 if k % 2 == 0 else 3
            n = step(1) - seconds(0.01)
            sig = triangle(freq(f"{root}{octave}"), n) * envelope(n, release=0.02)
            add(sig * 0.45, step(b * BAR + k))

    # bateria
    for b in range(bars):
        for k in range(BAR):
            t = step(b * BAR + k)
            if k in (0, 4):  # bumbo nos tempos 1 e 3
                n = seconds(0.12)
                kick = np.sin(2 * np.pi * phase(np.linspace(140, 45, n), n))
                add(kick * envelope(n, decay=0.05) * 0.55, t)
            if k in (2, 6):  # caixa nos tempos 2 e 4
                n = seconds(0.10)
                add(noise(n, b * 8 + k) * envelope(n, decay=0.04) * 0.22, t)
            if k % 2 == 1:  # chimbal nos contratempos
                n = seconds(0.03)
                hat = np.diff(noise(n + 1, 1000 + b * 8 + k))  # "agudiza" o ruído
                add(hat * envelope(n, decay=0.012) * 0.10, t)

    return mix


if __name__ == "__main__":
    save("snd_coin", snd_coin())
    save("snd_hit", snd_hit())
    save("snd_lose", snd_lose())
    save("snd_heart", snd_heart())
    save("snd_jump", snd_jump(), peak=0.6)
    save("snd_gameover", snd_gameover())
    save("mus_game", mus_game(), peak=0.7)
