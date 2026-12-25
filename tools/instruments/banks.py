"""Builds the sound files of the eight recorded instruments from CC0 recordings.

    banks.py fetch            get the recordings that are missing
    banks.py build [id ...]   write <id>.opus and <id>.json into their folder in instruments
    banks.py check [id ...]   decode what was written, measure it, write README.md and sources.txt here
    banks.py hear [id ...]    play a short phrase of each into target/instruments/work/hear/<id>.wav

<id>.opus holds all recordings of an instrument one after the other, 48,000 Hz stereo (the flute, the fiddle and the guitar in one channel); <id>.json says where each
one lies: root (its pitch in semitones), velocity (the highest velocity it is used for), start, end and loop in
samples, gain, and for the drums the pitch that plays it. The engine turns a note's velocity into loudness itself
(velocity ^ 1.5, for the flute and the fiddle velocity), so the layers of one pitch are equally loud here and
differ only in their tone.
"""
import json, os, re, subprocess, sys
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from urllib.parse import quote
import numpy as np, soundfile as sf, soxr
from scipy.signal import butter, lfilter, oaconvolve, sosfilt, sosfiltfilt

RATE = 48000
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
PACKS = os.path.join(ROOT, 'target/instruments/recordings/')
BANKS = os.path.join(ROOT, 'instruments')
def bank(name, end):
    """A file of an instrument: `acoustic-drums/acousticDrums.opus`."""
    folder = os.path.join(BANKS, re.sub('[A-Z]', lambda one: '-' + one.group().lower(), name)); os.makedirs(folder, exist_ok=True); return f'{folder}/{name}.{end}'
WORK = os.path.join(ROOT, 'target/instruments/work')  # can be thrown away; `check` needs what `build` left there
BITRATE = {1: '96k', 2: '128k'}
# The two microphones of the flute were so near that their mean is hollow and differs from note to note. One of them is taken,
# the same for all notes: the one with more of its energy in the first two partials (left 0.79, right 0.75).
# The guitar was recorded with one.
# So were those of the fiddle: their mean is 4 to 10 dB weaker than either, and flutters. `fiddle` says which one for each take.
ONE = {'flute': 0, 'guitar': 0, 'erhu': 0}
BEFORE = 96          # 2 ms are kept before the attack
QUIET = 3840         # 80 ms of silence between two recordings
CURVE = 1.5          # the engine's velocity curve; that of the flute and the fiddle is 1
KEEP = .08           # how much of the player's own pitch wander stays
AFTER = 4096         # samples after a loop's end that go on like its start
FRAME = 960          # a frame of the codec

# ---------------------------------------------------------------- where the recordings come from

VCSL = ('sgossner/VCSL', 'master'); VSCO = ('sgossner/VSCO-2-CE', 'master')
DRUMS = ('sfzinstruments/virtuosity_drums', 'master')
BASS = ('sfzinstruments/karoryfer.black-and-blue-basses', 'main'); ERHU = ('sfzinstruments/aliexpress-erhu', 'main'); GUITAR = ('freepats/spanish-classical-guitar', 'main')

def origin(local):
    """The repository, its branch and the path there of a recording; a `#` in a name is an `s` here."""
    folder, name = local.split('/', 1); sharp = re.sub(r'(^|_)([A-G])s(\d)', r'\1\2#\3', name)
    if folder == 'piano': return (*VCSL, 'Chordophones/Zithers/Grand Piano, Steinway B/Sus/' + sharp)
    if folder == 'zither': return (*VCSL, 'Chordophones/Zithers/Dan Tranh/Normal/' + sharp)
    if folder == 'strings':
        where = 'Violin Section/susVib/' if name.startswith('Vln') else 'Viola Section/susvib/' if name.startswith('Viola') else 'Cello Section/susvib/'
        return (*VSCO, 'Strings/' + where + sharp)
    if folder == 'flute': return (*VSCO, f'Woodwinds/Flute/{name.split("_")[1]}/{sharp}')
    if folder == 'bass': return (*BASS, 'Samples/darkblack/reg/' + name)
    if folder == 'erhu': return (*ERHU, name)
    if folder == 'guitar': return (*GUITAR, 'samples/' + re.sub(r'^([A-G])s', r'\1#', name))
    if name.startswith('Tamb'): return (*DRUMS, 'Samples/perc/mid/tambourine/' + name)
    if name.startswith('LShaker'): return (*DRUMS, 'Samples/perc/mid/shaker/' + name)
    mic, piece = name.split('_')[:2]; return (*DRUMS, f'Samples/{mic}/{piece}/{name}')

LICENCE = 'LICENSE.vcsl'
def address(local):
    if local == LICENCE: return 'https://raw.githubusercontent.com/sgossner/VCSL/master/LICENSE'
    repo, branch, path = origin(local); return f'https://raw.githubusercontent.com/{repo}/{branch}/{quote(path)}'

def fetch():
    want = [f for f in [LICENCE, *sorted({f for make in INSTRUMENTS.values() for z in make() for f in z['files']})] if not os.path.exists(PACKS + f)]
    def get(f):
        os.makedirs(os.path.dirname(PACKS + f), exist_ok=True); part = PACKS + f + '.part'
        done = subprocess.run(['curl', '-sf', '--retry', '4', '-m', '240', '-o', part, address(f)]).returncode == 0
        if done: os.replace(part, PACKS + f)
        return f, done
    with ThreadPoolExecutor(28) as pool:
        for f, done in pool.map(get, want): print('got' if done else 'FAILED', f)

# ---------------------------------------------------------------- hearing

NAMES = {'c': 0, 'd': 2, 'e': 4, 'f': 5, 'g': 7, 'a': 9, 'b': 11}
def midi(name):
    letter, sign, octave = re.fullmatch(r'([A-Ga-g])([s#b]?)(-?\d)', name).groups()
    return NAMES[letter.lower()] + (sign in ('s', '#') and sign != '') - (sign == 'b') + 12 * (int(octave) + 1)
def dB(x): return 20 * np.log10(np.maximum(x, 1e-9))
def smooth(x, seconds):
    """A running mean with a round window; the ends are held."""
    n = max(3, int(seconds * RATE) | 1); w = np.hanning(n + 2)[1:-1]; w /= w.sum()
    pad = np.pad(x, n // 2, 'edge'); return oaconvolve(pad, w, 'valid')
def strength(x, seconds):
    """The level of a stereo sound as it goes on."""
    return np.sqrt(np.maximum(smooth((x ** 2).mean(1), seconds), 0))
def bright(x):
    """The high shelf of K-weighting (ITU-R BS.1770 at 48,000 Hz): the ear takes what is above 2 kHz about 4 dB louder."""
    return lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, .73248077421585], x, axis=0)
def weighted(x):
    """The whole of K-weighting: the shelf, and less of the lowest."""
    return lfilter([1, -2, 1], [1, -1.99004745483398, .99007225036621], bright(x), axis=0)
def loudness(x, a, b):
    """K-weighted level in dB between two times."""
    w = weighted(x[:int((b + .1) * RATE)])[int(a * RATE):int(b * RATE)]; return 10 * np.log10((w ** 2).mean() * 2 + 1e-12)
def heard(x, near):
    """The pitch of a struck string in semitones: the mean of its partials, each as important as it is loud."""
    hertz = 440 * 2 ** ((near - 69) / 12); a = int(.06 * RATE); n = min(len(x) - a, int(np.clip(30 / hertz, .35, 1.2) * RATE)); w = weighted(x.mean(1))[a:a + n]
    size = 1 << 20; s = np.abs(np.fft.rfft(w * np.hanning(n), size)); step = RATE / size
    def peak(f, wide):
        i, j = int(f * 2 ** (-wide / 1200) / step), int(f * 2 ** (wide / 1200) / step) + 1; k = i + int(s[i:j].argmax()); return k * step, s[k]
    first = [peak(hertz * k, 70) for k in range(1, 5)]; k = int(np.argmax([v for _, v in first])); off = 1200 * np.log2(first[k][0] / (k + 1) / hertz)
    found = [(1200 * np.log2(f / k / hertz), v) for k in range(1, 11) if hertz * k < 5000 for f, v in [peak(hertz * k * 2 ** (off / 1200), 35)]]
    cents, power = np.array(found).T; middle = cents[power.argmax()]; ok = np.abs(cents - middle) < 25
    return near + float((cents * power)[ok].sum() / power[ok].sum()) / 100
def wander(x, pitch, window):
    """How many cents a held sound is off `pitch`, for every sample: the turning of its first partials, measured together."""
    m = x.mean(1); hertz = 440 * 2 ** ((pitch - 69) / 12); n = int(2 * RATE / hertz) | 1; w = np.hanning(n + 2)[1:-1]; w /= w.sum()
    t = np.arange(len(m)) / RATE; total = weight = 0
    for k in range(1, 7):
        if hertz * k > 9000: break
        z = oaconvolve(m * np.exp(-2j * np.pi * hertz * k * t), w, 'same'); c = z[1:] * z[:-1].conj(); c = np.append(c, c[-1])
        c = smooth(c.real, window) + 1j * smooth(c.imag, window)
        total = total + np.angle(c) * RATE / (2 * np.pi * k * hertz) * np.abs(c) * k; weight = weight + np.abs(c) * k
    return 1200 * np.log2(1 + total / (weight + 1e-20)), weight

# ---------------------------------------------------------------- working on one recording

def load(files, side=None):
    """The recordings of one hit added up, (path, level), stereo at 48,000 Hz."""
    out = 0
    for path, level in files.items():
        x, rate = sf.read(PACKS + path, dtype='float64', always_2d=True); own = ONE.get(path.split('/')[0]); side = own if side is None else side; x = np.repeat(x if side is None else x[:, [side]], 2, 1) if side is not None or x.shape[1] == 1 else x[:, :2]
        out = out + (x if rate == RATE else soxr.resample(x, rate, RATE, 'VHQ')) * level
    return out
def read(x, at):
    """The sound at fractional places: four times as dense first, then a cubic."""
    x = soxr.resample(x, RATE, 4 * RATE, 'VHQ'); at = at * 4; i = np.floor(at).astype(np.int64); t = (at - i)[:, None]
    a, b, c, d = (x[np.clip(i + k, 0, len(x) - 1)] for k in (-1, 0, 1, 2))
    return b + .5 * t * (c - a + t * (2 * a - 5 * b + 4 * c - d + t * (3 * (b - c) + d - a)))
def fade_in(x, n): x[:n] *= (.5 - .5 * np.cos(np.pi * (np.arange(n) + .5) / n))[:, None]
def fade_out(x, n): x[-n:] *= (.5 + .5 * np.cos(np.pi * (np.arange(n) + .5) / n))[:, None]
def attack(x):
    """The first sample that belongs to the hit."""
    m = np.abs(x).max(1); return int(np.argmax(m > .025 * m[:int(1.5 * RATE)].max()))

def struck(z):
    """Plucked, struck and hit: from the attack to where it is no longer missed."""
    x = sosfilt(butter(2, z.get('floor', 20), 'high', fs=RATE, output='sos'), load(z['files']), axis=0)
    turn = z.get('turn', 0) if 'pitch' in z else z['root'] - heard(x[attack(x):], z['root'])     # the strings are put exactly on their pitch
    if turn: x = read(x, np.arange(int(len(x) / 2 ** (turn / 12)) - 2) * 2 ** (turn / 12))
    m = np.abs(x).max(1)
    first = attack(x)
    if 'rise' in z: first = max(first, int(m.argmax()) - int(z['rise'] * RATE))   # a shaken one comes slowly: not later than this
    x = x[max(0, first - BEFORE):].copy(); fade_in(x, BEFORE - 24)
    level = dB(strength(x, .05)); over = np.flatnonzero(level > level.max() - 62)
    n = min(len(x), int(z['long'] * RATE), int(over[-1]) + int(.05 * RATE)); x = x[:n]; fade_out(x, int(min(z.get('fade', .4) * n / RATE, 2) * RATE))
    return x, None

def bands(x, hop):
    """The spectrum in third octaves every `hop` samples, in dB."""
    n = 4096; m = np.pad(x.mean(1), n // 2); frames = np.stack([m[i:i + n] for i in range(0, len(m) - n, hop)]) * np.hanning(n)
    s = np.abs(np.fft.rfft(frames)) ** 2; f = np.fft.rfftfreq(n, 1 / RATE); edges = 60 * 2 ** (np.arange(0, 26) / 3)
    return 10 * np.log10(np.stack([s[:, (f >= a) & (f < b)].sum(1) for a, b in zip(edges, edges[1:])], 1) + 1e-9)
def find_loop(x, first, last, cross):
    """Two places that sound alike in the `cross` samples before each: in their spectrum and in their wave. They lie whole
    frames of the codec apart, so that it makes the same small errors at both and the seam stays clean."""
    hop = 480; s = bands(x, hop); s = np.maximum(s, s.max() - 50); weight = np.maximum(0, s.mean(0) - s.mean(0).max() + 40); weight /= weight.sum()
    k = cross // hop; m = x.mean(1); best = None
    for a in range(first + cross, last - int(.8 * RATE), hop):
        for b in range(a + 40 * FRAME, min(last, a + 100 * FRAME) + 1, FRAME):
            u, v = m[a - cross:a], m[b - cross:b]; like = float(u @ v / np.sqrt((u @ u) * (v @ v) + 1e-12)); i, j = a // hop, b // hop
            far = float((np.abs(s[i - k:i] - s[j - k:j]) * weight).sum(1).mean()); cost = far + 3 * (1 - like) + .4 * (2 - (b - a) / RATE)
            if best is None or cost < best[0]: best = cost, a, b, like, far
    if best is None: raise ValueError('no room for a loop')
    return best[1:]

def steady(raw, pitch, begins, window):
    """The recording at exactly `pitch`, its wander taken out but for a small part. What is left over is measured and taken out again."""
    along = np.arange(len(raw)); out = kept = None; x, u = raw, along.astype(float)
    for _ in range(4):
        cents, weight = wander(x, pitch, window); sure = weight > weight.max() * .003; sure[:int(u[begins])] = False; i = np.flatnonzero(sure)
        here = np.interp(u, i, cents[i])                                 # along the raw recording
        if out is None: mean = np.average(cents[i], weights=np.sqrt(weight[i])); kept = KEEP * (here - mean); out = here - kept
        else: out = out + here - kept
        u = np.concatenate([[0], np.cumsum(2 ** (out[:-1] / 1200))]); x = read(raw, np.interp(np.arange(int(u[-1])), u, along))
    return x

def held(z):
    """Bowed and blown: steady in pitch and level after its own start, then a loop."""
    pitch, solo = z['root'], z['solo']; hertz = 440 * 2 ** ((pitch - 69) / 12)
    raw = sosfiltfilt(butter(2, .6 * hertz, 'high', fs=RATE, output='sos'), load(z['files'], z.get('side')), axis=0)
    if 'partials' in z: raw = shaped(raw, hertz, z['partials'])
    m = np.sqrt((raw ** 2).mean(0)); raw = raw * m.mean() / m          # both sides equally loud: the notes do not jump about the room
    level = strength(raw, .1); body = np.median(level[level > .3 * level.max()])
    begins = int(np.argmax(level > body * 10 ** ((-6 if solo else -10) / 20)))
    x = steady(raw, pitch, begins, .03 if solo else .3)
    # the level
    for window in ((.12, .06) if solo else (.25, .15)):
        level = strength(bright(x), window); body = np.median(level[level > .3 * level.max()]); begins = int(np.argmax(level > body * 10 ** ((-6 if solo else -10) / 20)))
        ends = int(np.flatnonzero(level > .5 * body)[-1]); even = level.copy(); even[:begins] = level[begins]; x = x * (body / np.maximum(even, .2 * body))[:, None] ** (1 if window > .1 else .7)
    fast = strength(bright(x), .01); quiet = np.flatnonzero(fast[:begins] < body * 10 ** (-32 / 20)); first = int(quiet[-1]) if len(quiet) else 0
    first = max(first, begins - int(z['rise'] * RATE)); x = x[first:].copy(); begins -= first; ends -= first; fade_in(x, 480)
    cross = int((.22 if solo else .4) * RATE); last = min(ends - int(.1 * RATE), begins + int(z['long'] * RATE), len(x) - AFTER - 500)
    a, b, *_ = find_loop(x, begins + int((.1 if solo else .25) * RATE), last, cross)
    # the crossfade: equal power, and the level put right where the two sides help or fight each other; it is over two frames before the end
    c, d = a - 2 * FRAME, b - 2 * FRAME; cross -= 2 * FRAME
    t = np.pi / 2 * (np.arange(cross) + .5)[:, None] / cross; old, new = x[d - cross:d], x[c - cross:c]; mixed = old * np.cos(t) + new * np.sin(t)
    want = smooth((old ** 2).mean(1), .06) * np.cos(t[:, 0]) ** 2 + smooth((new ** 2).mean(1), .06) * np.sin(t[:, 0]) ** 2
    even = np.sqrt(want / (smooth((mixed ** 2).mean(1), .06) + 1e-12)); edge = np.minimum(1, np.minimum(np.arange(cross), np.arange(cross)[::-1]) / (.02 * RATE))
    x[d - cross:d] = mixed * (1 + (np.clip(even, .6, 1.6) - 1) * edge)[:, None]; x[d:b] = x[c:a]
    tail = x[a:a + AFTER + 240].copy(); fade_out(tail, 240)
    return np.concatenate([x[:b], tail]), [a, b]

# ---------------------------------------------------------------- the eight instruments

def one(root, velocity, files, **more): return {'root': root, 'velocity': velocity, 'files': files if isinstance(files, dict) else {files: 1.}, **more}

def notes(names, shift, low=0, high=127):
    """(name, pitch) of note names; makers count octaves differently, `shift` puts it right."""
    return [(n, midi(n) + shift) for n in names.split() if low <= midi(n) + shift <= high]

def piano():
    names = 'As0 ' + ' '.join(f'C{o} E{o} Gs{o}' for o in range(1, 8))
    return [one(p, velocity, f'piano/JHPiano_Sus_Close_{n}_vl{layer}_rr1.wav', long=float(np.interp(p, [21, 60, 104], [7, 4.6, 1.8])), fade=.5) for velocity, layer in ((.55, 2), (1, 3)) for n, p in notes(names, 0)]
def electricBass():
    return [one(p, velocity, f'bass/darkblack_{n}_{layer}_rr{r}.wav', long=float(np.interp(p, [28, 60], [3, 2])), fade=.4, floor=24)
            for velocity, layer in ((.65, 'mf'), (1, 'f')) for n, p in notes('e2 g2 bb2 db3 e3 g3 bb3 db4 e4 g4 bb4', -12) for r in (1, 2)]
def zither():
    return [one(p, velocity, f"zither/{'b2' if (n, layer) == ('B2', 'mf') else n}_{layer}_1.wav", long=float(np.interp(p, [47, 83], [4, 1.8])), fade=.5, floor=40)
            for velocity, layer in ((.55, 'mf'), (1, 'f')) for n, p in notes('B1 Cs2 Ds2 Fs2 Gs2 B2 Cs3 Ds3 Fs3 Gs3 B3 Cs4 Ds4 Fs4 Gs4 B4', 12)]
def strings():
    cello, viola, violin = notes('C1 E1 G1 B1 D2', 12), notes('E2 G2 B2', 12), notes('D3 Fs3 A3 C4 E4 G4 B4 D5', 12)
    take = [(p, f'strings/susvib_{n}_v1_1.wav') for n, p in cello] + [(p, f'strings/ViolaEns_susvib_{n}_v1_1.wav') for n, p in viola] + [(p, f'strings/VlnEns_susVib_{n}_v1.wav') for n, p in violin]
    return [one(p, 1, f, solo=False, rise=.2, long=2.9) for p, f in take]
def flute():
    return [one(p, 1, f'flute/LDFlute_susvib_{n}_v1_1.wav', solo=True, rise=.09, long=2.2) for n, p in notes('C3 E3 A3 C4 E4 A4 C5 E5 A5', 12)]
def guitar():
    names = 'E2 F2 G2 A2 B2 C3 D3 E3 F3 G3 A3 B3 C4 D4 E4 F4 G4 A4 B4 C5 D5 E5 G5 A5 B5 C6'
    return [one(p, 1, f'guitar/{n}.flac', long=float(np.interp(p, [40, 60, 84], [4.2, 3, 1.2])), fade=.5, floor=50) for n, p in notes(names, 0)]
def fiddle():
    # Bowed over the fingerboard. The recordings of the normal bow (`sus`) were heard as a whistle on high notes and are left out. Of each take the microphone (L, R)
    # that holds pitch and level, up to two takes a note; what is missing did not hold them on either.
    takes = 'd5:R2 eb5:R1 e5:R1,R2 f5:R1,R2 gb5:R1,R2 g5:L1,R2 ab5:R1,R2 a5:R1,R2 bb5:R2 b5:R1,R2 c6:R1 db6:R1,R2 d6:R1,R2 eb6:L1,R2 e6:R2 f6:R1,R2 gb6:R1,R2 g6:R1,R2 ab6:R1,R2 a6:R1 bb6:R1,R2 b6:L1,R2 c7:R2 d7:R1'
    return [one(p, 1, f'erhu/Samples/st/erhu_{n}_st_rr{t[1]}.wav', side='LR'.index(t[0]), solo=True, rise=.1, long=1.9)
            for n, used in (one_.split(':') for one_ in takes.split()) for _, p in notes(n, -12) for t in used.split(',')]

def acousticDrums():
    """One General MIDI pitch a piece; `peak` is what a hit of velocity 0.8 reaches, in dBFS."""
    out = []; tops = (.25, .5, .75, 1.)
    def piece(pitch, layers, **more):
        for i, files in enumerate(layers): out.extend({'root': pitch, 'pitch': pitch, 'velocity': more.get('tops', tops)[i] if len(layers) > 1 else 1., 'files': f if isinstance(f, dict) else {f: 1.}, 'fade': .5, **{k: v for k, v in more.items() if k != 'tops'}} for f in files)
    eight = (.14, .28, .42, .55, .68, .8, .9, 1.)
    def of(name, count, tops):
        """Recorded from soft to loud in many steps: two neighbours for each layer."""
        k = [round(.5 * (a + b) ** .9 * 2 ** .1 * (count - 1)) for a, b in zip((0, *tops), tops)]; return [[f'drums/{name}_vl{max(1, i)}.flac', f'drums/{name}_vl{max(1, i) + 1}.flac'] for i in k]
    piece(36, [[{f'drums/mid_kick_snoff_vl{i}_rr{r}.flac': 1., f'drums/kickmic_kick_snoff_vl{i}_rr{r}.flac': .8} for r in range(1, 5)] for i in range(1, 5)], long=.7, peak=-8)
    piece(37, of('mid_snare_crossstick', 16, tops), long=.4, peak=-13)
    piece(38, of('mid_snare_center', 36, eight), long=.7, peak=-8, tops=eight)
    for pitch, turn in ((41, -2), (43, 0), (45, 2.5)): piece(pitch, [[f[0]] for f in of('mid_ltom_center', 16, tops)], long=1.4, peak=-10, turn=turn)
    for pitch, turn in ((47, -2.5), (48, 0), (50, 2.5)): piece(pitch, [[f[0]] for f in of('mid_htom_center', 16, tops)], long=1.1, peak=-10, turn=turn)
    piece(42, [[f'drums/mid_hh_closed_vl{i}_rr{r}.flac' for r in range(1, 5)] for i in range(1, 5)], long=.35, peak=-19)
    piece(44, [[f'drums/mid_hh_pedal_vl{i}_rr{r}.flac' for r in range(1, 4)] for i in range(1, 4)], long=.35, peak=-22, tops=(.35, .7, 1.))
    piece(46, [[f'drums/mid_hh_half_vl{i}_rr{r}.flac' for r in range(1, 4)] for i in range(1, 5)], long=.9, peak=-18)
    piece(49, [[f'drums/mid_crash_crash_vl{i}_rr{r}.flac' for r in range(1, 3)] for i in range(1, 4)], long=3, peak=-13, tops=(.45, .75, 1.))
    piece(51, [[f'drums/mid_ride_ride_vl{i}_rr{r}.flac' for r in range(1, 3)] for i in range(1, 4)], long=2, peak=-18, tops=(.4, .75, 1.))
    piece(54, [[f'drums/Tamb1_Shake_rr{r}_Mid.wav' for r in (1, 3, 5, 7)]], long=.5, peak=-19, rise=.012)
    piece(82, [[f'drums/LShaker_Shake1D_rr{r}_Mid.wav' for r in (1, 2, 4, 5)]], long=.4, peak=-22, rise=.03)
    return out

INSTRUMENTS = {'piano': piano, 'electricBass': electricBass, 'acousticDrums': acousticDrums, 'strings': strings, 'flute': flute, 'fiddle': fiddle, 'zither': zither, 'guitar': guitar}
MIDDLE = {'piano': (48, 76), 'electricBass': (33, 50), 'strings': (52, 79), 'flute': (69, 88), 'fiddle': (66, 78), 'zither': (54, 74), 'guitar': (48, 72)}
STEP = {'piano': .6, 'electricBass': .9}     # dB between the layers, the median of the recordings. The makers of the zither's set each file to a peak of its layer: that says nothing
SLOPE = {'piano': .5, 'electricBass': .3, 'zither': .4, 'guitar': .4}   # how much of the natural fall of loudness along the range stays

PARTIALS = 12; LIFT = {'fiddle': 2.}   # dB the upper partials of the highest notes get

# ---------------------------------------------------------------- putting them together

def loud(x, z, loop):
    """How loud a recording is, in dB: a held note by its loop, a string that dies away by its first 0.4 s, a drum by its first 0.3 s."""
    if 'pitch' in z: return loudness(x, 0, .3)
    a, b = loop or (0, int(.4 * RATE)); return 10 * np.log10((bright(x[:b])[a:] ** 2).mean())
def work(z):
    """One recording made ready: (sound, loop, pitch, loudness). Each is stored with its peak at -3 dBFS."""
    try: x, loop = held(z) if 'solo' in z else struck(z)
    except Exception as e: raise RuntimeError(f"{list(z['files'])}: {e}") from e
    x = x * (.7 / np.abs(x).max())
    return x, loop, float(z['root']), loud(x, z, loop)

def partials(x, z, loop):
    """The level of each partial of a held note, in dB beside the whole."""
    m = x[loop[0]:loop[1], 0]; s = np.abs(np.fft.rfft(m * np.hanning(len(m)))) ** 2; step = RATE / len(m); hertz = 440 * 2 ** ((z['root'] - 69) / 12)
    level = np.array([s[int(hertz * k * .97 / step):int(hertz * k * 1.03 / step) + 2].sum() for k in range(1, PARTIALS + 1)]); return 10 * np.log10(level / level.sum() + 1e-7)
def even(name, zones, made):
    """Recordings of one instrument side by side, some hollow and some full: each is brought near the mean of those around it, partial by partial, and to an
    even fall of the tone, for the body of this one rings at 850 Hz so loudly that the partial that meets it is all one hears. High ones get more of their upper partials, which this bow takes from them."""
    of = np.array([partials(m[0], z, m[1]) for z, m in zip(zones, made)]); root = np.array([m[2] for m in made]); out = []
    hertz = np.log2(440 * 2 ** ((root[:, None] - 69) / 12) * np.arange(1, PARTIALS + 1) / 1000); line = np.polyfit(hertz.ravel(), of.ravel(), 2)     # how the tone falls towards high frequencies
    for z, own, high in zip(zones, of, hertz):
        near = np.exp(-.5 * ((root - z['root']) / 2.5) ** 2); want = 10 * np.log10((10 ** (of / 10) * near[:, None]).sum(0) / near.sum()); want = .4 * want + .6 * np.polyval(line, high); want[1:] += LIFT[name] * np.clip((z['root'] - 72) / 10, 0, 1)
        out.append({**z, 'partials': np.clip(want - own, -14, 10)})
    return out
def shaped(x, hertz, gain):
    """A sound with so many dB more of each partial, and what is between them in a line."""
    f = np.fft.rfftfreq(2048, 1 / RATE); fir = np.fft.irfft(10 ** (np.interp(f, hertz * np.arange(1, len(gain) + 1), gain) / 20)); fir = np.roll(fir, 1024) * np.hanning(2048)
    return oaconvolve(x, fir[:, None], axes=0)[1024:1024 + len(x)]

def build(name):
    zones = INSTRUMENTS[name]()
    with ProcessPoolExecutor(6) as pool: made = list(pool.map(work, zones))
    if name in LIFT:
        # Once more from the start, so that pitch and level are held for the sound as it is then.
        with ProcessPoolExecutor(6) as pool: made = list(pool.map(work, even(name, zones, made)))
    level = np.array([m[3] for m in made]); peak = np.array([dB(np.abs(m[0]).max()) for m in made]); root = np.array([m[2] for m in made])
    if name == 'acousticDrums':
        # The layers of a piece are equally loud, its variants keep a little of their difference, and the whole is put to its peak.
        want = level.copy(); shift = np.zeros(len(zones))
        for p in {z['pitch'] for z in zones}:
            mine = [i for i, z in enumerate(zones) if z['pitch'] == p]
            shift[mine] = -level[mine]; shift[mine] += zones[mine[0]]['peak'] - np.median((peak + shift)[mine]) - 20 * CURVE * np.log10(.8)
    else:
        line = np.polyval(np.polyfit(root, level, 1), root); want = (line - line.mean()) * SLOPE.get(name, 0) + np.array([STEP.get(name, 0) * (z['velocity'] == 1) for z in zones]); shift = want - level
        low, high = MIDDLE[name]; middle = (root >= low) & (root <= high); shift += -12 - np.median((peak + shift)[middle]) - 20 * CURVE * np.log10(.8)
        shift = np.minimum(shift, -1 - peak)          # the highest strings are all attack: even at full velocity none goes over full scale
    order = sorted(range(len(zones)), key=lambda i: (zones[i].get('pitch', 0), round(root[i]), zones[i]['velocity'], i)); at = QUIET; parts = [np.zeros((QUIET, 2))]; out = []; used = []
    for i in order:
        x, loop, pitch, _ = made[i]; end = len(x) - (240 if loop else 0); z = {'root': round(pitch, 2), 'velocity': zones[i]['velocity'], 'start': at, 'end': at + end}
        if loop: z['loop'] = [at + loop[0], at + loop[1]]
        z['gain'] = round(10 ** (shift[i] / 20), 4)
        if 'pitch' in zones[i]: z['pitch'] = zones[i]['pitch']
        out.append(z); used.append(list(zones[i]['files'])); parts += [x, np.zeros((QUIET, 2))]; at += len(x) + QUIET
    whole = np.concatenate(parts).astype(np.float32); channels = 1 if list(zones[0]['files'])[0].split('/')[0] in ONE else 2; wav = f'{WORK}/{name}.wav'; os.makedirs(WORK, exist_ok=True); sf.write(wav, whole[:, :channels], RATE, subtype='FLOAT')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', wav, '-map_metadata', '-1', '-fflags', '+bitexact', '-flags:a', '+bitexact', '-c:a', 'libopus', '-b:a', BITRATE[channels], '-vbr', 'on', '-application', 'audio', bank(name, 'opus')], check=True)
    if 'loop' in out[0]:
        # Around both ends of a loop the sound is the same for a while. It is closed where the decoded sound is most the same.
        x = decoded(name)
        for z in out:
            a, b = z['loop']; reach = np.arange(-FRAME, FRAME); apart = np.abs(x[b + reach[0] - 6:b + reach[-1] + 7] - x[a + reach[0] - 6:a + reach[-1] + 7]).max(1)
            near = np.lib.stride_tricks.sliding_window_view(apart, 13).max(1); k = int(reach[near.argmin()]); z['loop'] = [a + k, b + k]
    with open(bank(name, 'json'), 'w') as f: f.write('{"zones": [\n' + ',\n'.join('  ' + json.dumps(z) for z in out) + '\n]}\n')
    json.dump(used, open(f'{WORK}/{name}.used.json', 'w'))
    print(f'{name}: {len(out)} zones, {len(whole) / RATE:.1f} s, {os.path.getsize(bank(name, "opus")) // 1000} KB', flush=True)

# ---------------------------------------------------------------- measuring what was written

def decoded(name):
    """The file as a player gets it, its own number of channels; one channel is put on both sides at full level (ffmpeg's `-ac 2` would take 3 dB off)."""
    channels = int(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=channels', '-of', 'csv=p=0', bank(name, 'opus')], check=True, capture_output=True).stdout)
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', bank(name, 'opus'), '-f', 'f32le', '-ar', str(RATE), '-'], check=True, capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).reshape(-1, channels).astype(np.float64); return np.repeat(x, 2, 1) if channels == 1 else x
def seam(x, loop, pitch, solo):
    """The loop gone round six times: steps in level (dB) and pitch (cents) at the seam, and how much sharper a corner it has than the loop elsewhere."""
    a, b = loop; long = b - a; y = np.concatenate([x[:b]] + [x[a:b]] * 6 + [x[a:a + 2048]]); at = [b + long * k for k in range(6)]
    level = dB(strength(weighted(y), .1)); wide = int((.05 if solo else .1) * RATE); steps = [abs(level[i - wide:i].mean() - level[i:i + wide].mean()) for i in at]
    cents, _ = wander(y, pitch, .06 if solo else .3); turn = [abs(np.median(cents[i - wide:i]) - np.median(cents[i:i + wide])) for i in at[:-1]]
    corner = np.abs(np.diff(y, 3, axis=0)).max(1); usual = np.percentile(corner[a:b - 200], 99.9); click = max(corner[i - 4:i + 2].max() for i in at) / usual
    round_ = strength(weighted(y), .2)[b:b + 4 * long]; return max(steps), max(turn), click, float(np.ptp(dB(round_)))
def check(name):
    """One row of the table, and what is wrong."""
    x = decoded(name); zones = json.load(open(bank(name, 'json')))['zones']; before = sf.read(f'{WORK}/{name}.wav', dtype='float64', always_2d=True)[0]; before = np.repeat(before, 2, 1) if before.shape[1] == 1 else before; wrong = []; tune = [0.]; seams = [(0., 0., 0., 0.)]; late = []; levels = {}
    if abs(len(x) - len(before)) > 1: wrong.append(f'{len(x)} samples, not {len(before)}')
    held_ = 'loop' in zones[0]
    for z in zones:
        what = f"{z['root']}/{z['velocity']}"; y = x[z['start']:z['end']]; was = before[z['start']:z['end']]
        n = int(.06 * RATE); u, v = y[:n].mean(1), was[:n].mean(1); c = oaconvolve(np.pad(u, 480), v[::-1], 'valid'); late.append(abs(int(np.argmax(c)) - 480) / 48)
        if late[-1] > 3: wrong.append(f'{what} begins {late[-1]:.1f} ms off')
        if np.abs(x[z['start'] - 1920:z['start'] - 960]).max() > .005 or np.abs(x[z['end'] + 1200:z['end'] + 2400]).max() > .005: wrong.append(f'{what} has no silence around it')
        if np.abs(y[:8]).max() > .02: wrong.append(f'{what} starts with a click')
        if 'pitch' not in z:
            if held_:
                cents, w = wander(y, z['root'], .06); i = slice(int(.15 * RATE), z['loop'][1] - z['start']); off = float(np.average(cents[i], weights=np.sqrt(w[i])))
            else: off = 100 * (heard(y, round(z['root'])) - z['root'])
            tune.append(off)
            if abs(off) > 4: wrong.append(f'{what} is {off:.1f} cents off')
        if held_:
            s = seam(y, [i - z['start'] for i in z['loop']], z['root'], name != 'strings'); seams.append(s)
            if s[0] > 1 or s[1] > 3 or s[2] > 1.5: wrong.append(f'{what} loop: step {s[0]:.2f} dB, {s[1]:.1f} cents, corner {s[2]:.2f}')
            if np.abs(dB(np.sqrt((x[z['loop'][1]:z['loop'][1] + 2048] ** 2).mean())) - dB(np.sqrt((x[z['loop'][0]:z['loop'][0] + 2048] ** 2).mean()))) > .3: wrong.append(f'{what} does not go on after the loop as it begins')
        levels.setdefault(z.get('pitch', z['root']), {}).setdefault(z['velocity'], []).append(loud(y, z, [i - z['start'] for i in z['loop']] if held_ else None) + dB(z['gain']))
    peak = np.abs(x).max()
    if peak >= 1: wrong.append(f'peak {peak:.2f}')
    middle = {p: {v: float(np.mean(l)) for v, l in of.items()} for p, of in levels.items()}; both = [of for of in middle.values() if len(of) > 1]
    between = max([max(of.values()) - min(of.values()) for of in both], default=0.)                      # from layer to layer
    next_ = 0. if 'pitch' in zones[0] else max(abs(middle[p][v] - middle[q][v]) for v in {z['velocity'] for z in zones} for r in [sorted(p for p in middle if v in middle[p])] for p, q in zip(r, r[1:]))
    if held_:
        every = [l for of in levels.values() for v in of.values() for l in v]
        if max(every) - min(every) > .5: wrong.append(f'held parts are {max(every) - min(every):.2f} dB apart')
    if next_ > 1.5: wrong.append(f'a step of {next_:.1f} dB between neighbours')
    size = os.path.getsize(bank(name, 'opus')); s = np.array(seams).max(0)
    row = f"| `{name}` | {len(zones)} | {len(x) / RATE:.1f} | {size / 1000:.0f} | {size * 8 / (len(x) / RATE) / 1000:.0f} | {peak:.2f} | {max(late):.1f} | {'-' if 'pitch' in zones[0] else f'{max(map(abs, tune)):.1f}'} | " + (f'{s[0]:.2f} dB, {s[1]:.1f} cents, corner {s[2]:.2f}' if held_ else '-') + (' | -' if 'pitch' in zones[0] else f' | {next_:.2f} dB') + f' | {between:.2f} dB |'
    return row, wrong, len(x) / RATE, size

DONE = {
    'piano': 'Two velocities (`vl2`, `vl3`), a note every four semitones. Put on the semitone by a few cents, cut at 7 s in the bass to 1.8 s at the top with a long fade.',
    'electricBass': 'Two velocities (`mf`, `f`) with two takes each, a note every three semitones; recorded in one channel. Put on the semitone, cut at 3 to 2 s with a fade.',
    'acousticDrums': 'The `mid` microphones of the kit; for the kick the microphone inside it (`kickmic`) is added at 0.8. The two toms are turned by -2, 0 and +2.5 semitones to make six. Snare, cross stick and toms were recorded in many steps from soft to loud: neighbouring steps serve as layers and as variants. Tambourine and shaker begin close to their loudest moment. `peak` of each piece is in `banks.py`.',
    'strings': 'Cello section up to 50, viola section 52 to 59, violin section from 62, the soft recordings (`v1`). Both channels equally loud, pitch wander taken out but for 8 %, loudness levelled, starts cut to at most 0.2 s before the tone is there, looped. The highest recording is 86; above it that one is transposed.',
    'flute': 'One channel: the left microphone throughout. The recordings with light vibrato (`susvib`); the vibrato is taken out with the pitch wander (8 % stays) and with the levelling. Looped.',
    'fiddle': 'The soft bow over the fingerboard (`st`), up to two takes of every semitone, one velocity: in a blind comparison the normal bow (`sus`) was heard as an electronic whistle on high notes. One channel: of each take the microphone that holds pitch and level best (`takes` in `banks.py`), for the two partly cancel when they are added. Pitch wander taken out but for 8 %, loudness levelled, starts cut to at most 0.1 s before the tone is there, looped. Some takes are hollow and some full: the partials of each are brought to the mean of the notes around it and to an even fall towards high frequencies, without the ring of the body at 850 Hz (at most 10 dB up and 14 down), and those above the first rise by up to 2 dB towards the highest notes.',
    'zither': 'Dan Tranh, plucked without vibrato, `mf` and `f`, all 16 strings; recorded in one channel. Put on the semitone, cut at 4 s in the bass to 1.8 s at the top with a fade.',
    'guitar': 'Nylon strings, plucked; one velocity and one channel, as recorded. Put on the semitone, cut at 4.2 s in the bass to 1.2 s at the top with a fade.'}
def readme(rows, seconds, size):
    """Everything about the files: what was measured, what was done, where each recording comes from, and its licence."""
    out = ['# Recorded instruments', '', 'Made by `banks.py` (Python with numpy, scipy, soundfile and soxr; ffmpeg) from recordings under CC0 1.0. `banks.py fetch` gets them again (or `sources.txt`: address, tab, file), `banks.py build` makes the files, `banks.py check` measures them and writes this page.', '',
           '## Measured', '', f'Decoded with ffmpeg. All together {seconds:.0f} s, {size / 1e6:.1f} MB.', '', '`flute.opus`, `fiddle.opus` and `guitar.opus` have **one channel**, the others two. `gain` is meant for that channel as it is, put on both sides at full level; `ffmpeg -ac 2` gives the same positions but makes both sides 3 dB weaker. The flute was recorded with two microphones so near that their mean cancels by 1 to 3 dB, differently from note to note; so one is used, the left, the same for all notes: it has more of its energy in the first two partials.', '', 'Positions are samples per channel at 48,000 Hz of the decoded sound after the pre-skip, as ffmpeg and browsers give it. All zones of one pitch have exactly the same `root`; for the drums `root` equals `pitch`. At least 2,048 samples after the end of a loop go on like its start.', '',
           '| id | zones | seconds | KB | kbit/s | highest sample | starts off, ms | worst tuning, cents | worst loop seam: level, pitch, corner | root to root | layer to layer |', '| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |', *[r[0] for r in rows], '',
           'A loop is gone round six times. *Corner* is the sharpest bend of the wave at the seam against the 99.9th percentile of the bends inside the loop: about 1 is no click. *Root to root* and *layer to layer* are the greatest steps in loudness after `gain` (held notes: the loop; struck notes: the first 0.4 s; drums: the first 0.3 s).', '']
    notes = [f'- `{n}`: {w}' for n, r in zip(INSTRUMENTS, rows) for w in r[1]]
    if notes: out += ['Outside the limits of the check:', '', *notes, '']
    out += ['## Gain and velocity', '', 'The engine multiplies by velocity ^ 1.5, for the flute and the fiddle by velocity. After `gain`, which is worked out for velocity ^ 1.5, a note of velocity 0.8 in the middle of the range peaks at about -12 dBFS, kick and snare at -8 dBFS; the curve of the flute and the fiddle adds 1 dB to theirs. Held notes have the same loudness (RMS of the loop after the high shelf of K-weighting) in all zones and layers. Struck notes are level from root to root over their first 0.4 s; the louder layer stays as much louder as in the recordings (median: piano 0.6 dB, bass 0.9 dB; the files of the zither were set to fixed peaks by their maker, its layers are equal here).', '',
            '## Sources', '', '| Repository | Branch | Licence file | Used for |', '| --- | --- | --- | --- |']
    for (repo, branch), file, use in ((VCSL, 'LICENSE', 'piano, zither'), (VSCO, 'LICENSE', 'strings, flute'), (DRUMS, 'LICENSE', 'acousticDrums'), (BASS, 'license', 'electricBass'), (ERHU, 'LICENSE', 'fiddle'), (GUITAR, 'LICENSE', 'guitar')):
        out.append(f'| [{repo}](https://github.com/{repo}) | {branch} | [{file}](https://github.com/{repo}/blob/{branch}/{file}): CC0 1.0 | {use} |')
    addresses = [f'{address(LICENCE)}\t{LICENCE}']
    for name in INSTRUMENTS:
        out += ['', f'## {name}', '', DONE[name], '', '| root | velocity | start | recording |', '| --- | --- | --- | --- |']
        for z, files in zip(json.load(open(bank(name, 'json')))['zones'], json.load(open(f'{WORK}/{name}.used.json'))):
            out.append(f"| {z['root']:g} | {z['velocity']} | {z['start']} | " + ' + '.join(f'`{origin(f)[2]}`' for f in files) + ' |'); addresses += [f'{address(f)}\t{f}' for f in files]
    out += ['', '## Licence', '', 'All six repositories carry CC0 1.0 Universal; the text of VSCO-2-CE lacks only the opening notice. The text:', '', '```text', open(PACKS + LICENCE).read().strip(), '```']
    open(f'{HERE}/README.md', 'w').write('\n'.join(out) + '\n'); open(f'{HERE}/sources.txt', 'w').write('\n'.join(dict.fromkeys(addresses)) + '\n')

def hear(name):
    """A short phrase as the engine would play it: every semitone of the range soft and then loud, and a tune."""
    x = decoded(name); zones = json.load(open(bank(name, 'json')))['zones']; drums = 'pitch' in zones[0]; low, high = min(z['root'] for z in zones), max(z['root'] for z in zones)
    scale = sorted({z['pitch'] for z in zones}) if drums else [low + i * (2 if high - low > 40 else 1) for i in range(int((high - low) / (2 if high - low > 40 else 1)) + 1)]
    notes = []; at = .1; middle = scale[len(scale) // 2]
    for v in (.5, .9):
        for p in scale: notes.append((at, .3, p, v)); at += .34
        at += .4
    for step, long in ((0, .8), (3, .4), (5, .4), (7, 1.2), (5, .4), (3, .4), (0, .4), (-2, .4), (0, 3.)): notes.append((at, long, middle + (0 if drums else step), .75)); at += long + .02
    out = np.zeros((int((at + 1.5) * RATE), 2)); turn = 0
    for at, long, p, v in notes:
        near = min({abs(z['root'] - p) for z in zones}); mine = [z for z in zones if abs(z['root'] - p) == near]; mine = [z for z in mine if z['root'] == mine[0]['root']]
        top = min((z['velocity'] for z in mine if z['velocity'] >= v), default=1); mine = [z for z in mine if z['velocity'] == top]; z = mine[turn % len(mine)]; turn += 1
        n = int((long + .15) * RATE) if not drums else z['end'] - z['start'] - 8; pos = z['start'] + np.arange(n) * 2 ** ((p - z['root']) / 12)
        if 'loop' in z: a, b = z['loop']; pos = np.where(pos >= b, a + (pos - b) % (b - a), pos)
        n = int(min(n, np.argmax(pos > z['end'] - 4) or n)); i = np.floor(pos[:n]).astype(int); t = (pos[:n] - i)[:, None]; y = x[i] * (1 - t) + x[i + 1] * t
        if not drums: y = y * np.minimum(1, np.maximum(0, (long + .15 - np.arange(n) / RATE) / .15))[:, None]
        k = int(at * RATE); out[k:k + n] += y * z['gain'] * v ** CURVE
    os.makedirs(f'{WORK}/hear', exist_ok=True); sf.write(f'{WORK}/hear/{name}.wav', out.astype(np.float32), RATE); print(name, f'{len(out) / RATE:.0f} s, peak {np.abs(out).max():.2f}')

if __name__ == '__main__':
    what, names = sys.argv[1], sys.argv[2:] or list(INSTRUMENTS)
    if what == 'fetch': fetch()
    if what == 'build':
        for name in names: build(name)
    if what == 'check':
        with ProcessPoolExecutor(6) as pool:
            rows = list(pool.map(check, names))
        for row, wrong, _, _ in rows: print(row, *wrong, sep='\n    ')
        if names == list(INSTRUMENTS): readme(rows, sum(r[2] for r in rows), sum(r[3] for r in rows))
    if what == 'hear':
        for name in names: hear(name)
