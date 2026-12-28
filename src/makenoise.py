import itertools
import random
import numpy as np
import soundfile

def generate_mono():
    for i in itertools.count():
        yield from np.linspace(start=i, stop=i+1, endpoint=False)
    return

def generate_bool():
    yield from itertools.cycle([0.05, 0.1])

def generate_song():
    yield from soundfile.read("../data/play")[0]

def generate():
    s1 = generate_mono()
    s2 = generate_bool()
    for xi, xs in enumerate(zip(s1, s2), start=1):
        yield sum(xs) / xi
