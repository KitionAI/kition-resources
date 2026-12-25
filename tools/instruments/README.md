# Recorded instruments

Made by `banks.py` (Python with numpy, scipy, soundfile and soxr; ffmpeg) from recordings under CC0 1.0. `banks.py fetch` gets them again (or `sources.txt`: address, tab, file), `banks.py build` makes the files, `banks.py check` measures them and writes this page.

## Measured

Decoded with ffmpeg. All together 737 s, 11.7 MB.

`flute.opus`, `fiddle.opus` and `guitar.opus` have **one channel**, the others two. `gain` is meant for that channel as it is, put on both sides at full level; `ffmpeg -ac 2` gives the same positions but makes both sides 3 dB weaker. The flute was recorded with two microphones so near that their mean cancels by 1 to 3 dB, differently from note to note; so one is used, the left, the same for all notes: it has more of its energy in the first two partials.

Positions are samples per channel at 48,000 Hz of the decoded sound after the pre-skip, as ffmpeg and browsers give it. All zones of one pitch have exactly the same `root`; for the drums `root` equals `pitch`. At least 2,048 samples after the end of a loop go on like its start.

| id | zones | seconds | KB | kbit/s | highest sample | starts off, ms | worst tuning, cents | worst loop seam: level, pitch, corner | root to root | layer to layer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `piano` | 44 | 199.2 | 3576 | 144 | 0.72 | 0.0 | 1.9 | - | 0.21 dB | 0.67 dB |
| `electricBass` | 44 | 115.0 | 1562 | 109 | 0.73 | 0.0 | 0.3 | - | 0.18 dB | 0.97 dB |
| `acousticDrums` | 121 | 118.5 | 1822 | 123 | 0.79 | 0.1 | - | - | - | 0.61 dB |
| `strings` | 16 | 41.1 | 783 | 152 | 0.72 | 0.0 | 1.6 | 0.35 dB, 1.2 cents, corner 1.59 | 0.01 dB | 0.00 dB |
| `flute` | 9 | 19.6 | 288 | 118 | 0.71 | 0.0 | 0.1 | 0.50 dB, 1.3 cents, corner 0.59 | 0.01 dB | 0.00 dB |
| `fiddle` | 40 | 76.8 | 1093 | 114 | 0.73 | 0.0 | 3.6 | 0.45 dB, 2.9 cents, corner 0.92 | 0.02 dB | 0.00 dB |
| `zither` | 32 | 96.2 | 1589 | 132 | 0.73 | 0.0 | 1.4 | - | 0.13 dB | 0.09 dB |
| `guitar` | 26 | 70.5 | 1019 | 116 | 0.73 | 0.0 | 0.4 | - | 0.14 dB | 0.00 dB |

A loop is gone round six times. *Corner* is the sharpest bend of the wave at the seam against the 99.9th percentile of the bends inside the loop: about 1 is no click. *Root to root* and *layer to layer* are the greatest steps in loudness after `gain` (held notes: the loop; struck notes: the first 0.4 s; drums: the first 0.3 s).

Outside the limits of the check:

- `piano`: 48.0/1 starts with a click
- `acousticDrums`: 54.0/1.0 starts with a click
- `acousticDrums`: 54.0/1.0 starts with a click
- `strings`: 36.0/1 loop: step 0.08 dB, 1.2 cents, corner 1.52
- `strings`: 52.0/1 loop: step 0.10 dB, 0.3 cents, corner 1.59

## Gain and velocity

The engine multiplies by velocity ^ 1.5, for the flute and the fiddle by velocity. After `gain`, which is worked out for velocity ^ 1.5, a note of velocity 0.8 in the middle of the range peaks at about -12 dBFS, kick and snare at -8 dBFS; the curve of the flute and the fiddle adds 1 dB to theirs. Held notes have the same loudness (RMS of the loop after the high shelf of K-weighting) in all zones and layers. Struck notes are level from root to root over their first 0.4 s; the louder layer stays as much louder as in the recordings (median: piano 0.6 dB, bass 0.9 dB; the files of the zither were set to fixed peaks by their maker, its layers are equal here).

## Sources

| Repository | Branch | Licence file | Used for |
| --- | --- | --- | --- |
| [sgossner/VCSL](https://github.com/sgossner/VCSL) | master | [LICENSE](https://github.com/sgossner/VCSL/blob/master/LICENSE): CC0 1.0 | piano, zither |
| [sgossner/VSCO-2-CE](https://github.com/sgossner/VSCO-2-CE) | master | [LICENSE](https://github.com/sgossner/VSCO-2-CE/blob/master/LICENSE): CC0 1.0 | strings, flute |
| [sfzinstruments/virtuosity_drums](https://github.com/sfzinstruments/virtuosity_drums) | master | [LICENSE](https://github.com/sfzinstruments/virtuosity_drums/blob/master/LICENSE): CC0 1.0 | acousticDrums |
| [sfzinstruments/karoryfer.black-and-blue-basses](https://github.com/sfzinstruments/karoryfer.black-and-blue-basses) | main | [license](https://github.com/sfzinstruments/karoryfer.black-and-blue-basses/blob/main/license): CC0 1.0 | electricBass |
| [sfzinstruments/aliexpress-erhu](https://github.com/sfzinstruments/aliexpress-erhu) | main | [LICENSE](https://github.com/sfzinstruments/aliexpress-erhu/blob/main/LICENSE): CC0 1.0 | fiddle |
| [freepats/spanish-classical-guitar](https://github.com/freepats/spanish-classical-guitar) | main | [LICENSE](https://github.com/freepats/spanish-classical-guitar/blob/main/LICENSE): CC0 1.0 | guitar |

## piano

Two velocities (`vl2`, `vl3`), a note every four semitones. Put on the semitone by a few cents, cut at 7 s in the bass to 1.8 s at the top with a long fade.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 22 | 0.55 | 3840 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_A#0_vl2_rr1.wav` |
| 22 | 1 | 340726 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_A#0_vl3_rr1.wav` |
| 24 | 0.55 | 677612 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C1_vl2_rr1.wav` |
| 24 | 1 | 1008590 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C1_vl3_rr1.wav` |
| 28 | 0.55 | 1339568 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E1_vl2_rr1.wav` |
| 28 | 1 | 1658731 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E1_vl3_rr1.wav` |
| 32 | 0.55 | 1977894 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#1_vl2_rr1.wav` |
| 32 | 1 | 2285241 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#1_vl3_rr1.wav` |
| 36 | 0.55 | 2592588 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C2_vl2_rr1.wav` |
| 36 | 1 | 2888120 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C2_vl3_rr1.wav` |
| 40 | 0.55 | 3183652 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E2_vl2_rr1.wav` |
| 40 | 1 | 3467368 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E2_vl3_rr1.wav` |
| 44 | 0.55 | 3751084 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#2_vl2_rr1.wav` |
| 44 | 1 | 4022985 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#2_vl3_rr1.wav` |
| 48 | 0.55 | 4294886 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C3_vl2_rr1.wav` |
| 48 | 1 | 4554972 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C3_vl3_rr1.wav` |
| 52 | 0.55 | 4815058 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E3_vl2_rr1.wav` |
| 52 | 1 | 5063328 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E3_vl3_rr1.wav` |
| 56 | 0.55 | 5311598 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#3_vl2_rr1.wav` |
| 56 | 1 | 5548053 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#3_vl3_rr1.wav` |
| 60 | 0.55 | 5784508 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C4_vl2_rr1.wav` |
| 60 | 1 | 6009147 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C4_vl3_rr1.wav` |
| 64 | 0.55 | 6233786 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E4_vl2_rr1.wav` |
| 64 | 1 | 6446207 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E4_vl3_rr1.wav` |
| 68 | 0.55 | 6658628 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#4_vl2_rr1.wav` |
| 68 | 1 | 6858831 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#4_vl3_rr1.wav` |
| 72 | 0.55 | 7059034 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C5_vl2_rr1.wav` |
| 72 | 1 | 7247019 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C5_vl3_rr1.wav` |
| 76 | 0.55 | 7435004 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E5_vl2_rr1.wav` |
| 76 | 1 | 7610771 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E5_vl3_rr1.wav` |
| 80 | 0.55 | 7786538 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#5_vl2_rr1.wav` |
| 80 | 1 | 7950087 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#5_vl3_rr1.wav` |
| 84 | 0.55 | 8113636 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C6_vl2_rr1.wav` |
| 84 | 1 | 8264966 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C6_vl3_rr1.wav` |
| 88 | 0.55 | 8416296 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E6_vl2_rr1.wav` |
| 88 | 1 | 8555408 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E6_vl3_rr1.wav` |
| 92 | 0.55 | 8694520 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#6_vl2_rr1.wav` |
| 92 | 1 | 8821414 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#6_vl3_rr1.wav` |
| 96 | 0.55 | 8948308 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C7_vl2_rr1.wav` |
| 96 | 1 | 9062984 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_C7_vl3_rr1.wav` |
| 100 | 0.55 | 9177660 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E7_vl2_rr1.wav` |
| 100 | 1 | 9280118 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_E7_vl3_rr1.wav` |
| 104 | 0.55 | 9382576 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#7_vl2_rr1.wav` |
| 104 | 1 | 9472816 | `Chordophones/Zithers/Grand Piano, Steinway B/Sus/JHPiano_Sus_Close_G#7_vl3_rr1.wav` |

## electricBass

Two velocities (`mf`, `f`) with two takes each, a note every three semitones; recorded in one channel. Put on the semitone, cut at 3 to 2 s with a fade.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 28 | 0.65 | 3840 | `Samples/darkblack/reg/darkblack_e2_mf_rr1.wav` |
| 28 | 0.65 | 151680 | `Samples/darkblack/reg/darkblack_e2_mf_rr2.wav` |
| 28 | 1 | 299520 | `Samples/darkblack/reg/darkblack_e2_f_rr1.wav` |
| 28 | 1 | 447360 | `Samples/darkblack/reg/darkblack_e2_f_rr2.wav` |
| 31 | 0.65 | 595200 | `Samples/darkblack/reg/darkblack_g2_mf_rr1.wav` |
| 31 | 0.65 | 738540 | `Samples/darkblack/reg/darkblack_g2_mf_rr2.wav` |
| 31 | 1 | 881880 | `Samples/darkblack/reg/darkblack_g2_f_rr1.wav` |
| 31 | 1 | 1025220 | `Samples/darkblack/reg/darkblack_g2_f_rr2.wav` |
| 34 | 0.65 | 1168560 | `Samples/darkblack/reg/darkblack_bb2_mf_rr1.wav` |
| 34 | 0.65 | 1307400 | `Samples/darkblack/reg/darkblack_bb2_mf_rr2.wav` |
| 34 | 1 | 1446240 | `Samples/darkblack/reg/darkblack_bb2_f_rr1.wav` |
| 34 | 1 | 1585080 | `Samples/darkblack/reg/darkblack_bb2_f_rr2.wav` |
| 37 | 0.65 | 1723920 | `Samples/darkblack/reg/darkblack_db3_mf_rr1.wav` |
| 37 | 0.65 | 1858260 | `Samples/darkblack/reg/darkblack_db3_mf_rr2.wav` |
| 37 | 1 | 1992600 | `Samples/darkblack/reg/darkblack_db3_f_rr1.wav` |
| 37 | 1 | 2126940 | `Samples/darkblack/reg/darkblack_db3_f_rr2.wav` |
| 40 | 0.65 | 2261280 | `Samples/darkblack/reg/darkblack_e3_mf_rr1.wav` |
| 40 | 0.65 | 2391120 | `Samples/darkblack/reg/darkblack_e3_mf_rr2.wav` |
| 40 | 1 | 2520960 | `Samples/darkblack/reg/darkblack_e3_f_rr1.wav` |
| 40 | 1 | 2650800 | `Samples/darkblack/reg/darkblack_e3_f_rr2.wav` |
| 43 | 0.65 | 2780640 | `Samples/darkblack/reg/darkblack_g3_mf_rr1.wav` |
| 43 | 0.65 | 2905980 | `Samples/darkblack/reg/darkblack_g3_mf_rr2.wav` |
| 43 | 1 | 3031320 | `Samples/darkblack/reg/darkblack_g3_f_rr1.wav` |
| 43 | 1 | 3156660 | `Samples/darkblack/reg/darkblack_g3_f_rr2.wav` |
| 46 | 0.65 | 3282000 | `Samples/darkblack/reg/darkblack_bb3_mf_rr1.wav` |
| 46 | 0.65 | 3402840 | `Samples/darkblack/reg/darkblack_bb3_mf_rr2.wav` |
| 46 | 1 | 3523680 | `Samples/darkblack/reg/darkblack_bb3_f_rr1.wav` |
| 46 | 1 | 3644520 | `Samples/darkblack/reg/darkblack_bb3_f_rr2.wav` |
| 49 | 0.65 | 3765360 | `Samples/darkblack/reg/darkblack_db4_mf_rr1.wav` |
| 49 | 0.65 | 3881700 | `Samples/darkblack/reg/darkblack_db4_mf_rr2.wav` |
| 49 | 1 | 3998040 | `Samples/darkblack/reg/darkblack_db4_f_rr1.wav` |
| 49 | 1 | 4114380 | `Samples/darkblack/reg/darkblack_db4_f_rr2.wav` |
| 52 | 0.65 | 4230720 | `Samples/darkblack/reg/darkblack_e4_mf_rr1.wav` |
| 52 | 0.65 | 4342560 | `Samples/darkblack/reg/darkblack_e4_mf_rr2.wav` |
| 52 | 1 | 4454400 | `Samples/darkblack/reg/darkblack_e4_f_rr1.wav` |
| 52 | 1 | 4566240 | `Samples/darkblack/reg/darkblack_e4_f_rr2.wav` |
| 55 | 0.65 | 4678080 | `Samples/darkblack/reg/darkblack_g4_mf_rr1.wav` |
| 55 | 0.65 | 4785420 | `Samples/darkblack/reg/darkblack_g4_mf_rr2.wav` |
| 55 | 1 | 4892760 | `Samples/darkblack/reg/darkblack_g4_f_rr1.wav` |
| 55 | 1 | 5000100 | `Samples/darkblack/reg/darkblack_g4_f_rr2.wav` |
| 58 | 0.65 | 5107440 | `Samples/darkblack/reg/darkblack_bb4_mf_rr1.wav` |
| 58 | 0.65 | 5210280 | `Samples/darkblack/reg/darkblack_bb4_mf_rr2.wav` |
| 58 | 1 | 5313120 | `Samples/darkblack/reg/darkblack_bb4_f_rr1.wav` |
| 58 | 1 | 5415960 | `Samples/darkblack/reg/darkblack_bb4_f_rr2.wav` |

## acousticDrums

The `mid` microphones of the kit; for the kick the microphone inside it (`kickmic`) is added at 0.8. The two toms are turned by -2, 0 and +2.5 semitones to make six. Snare, cross stick and toms were recorded in many steps from soft to loud: neighbouring steps serve as layers and as variants. Tambourine and shaker begin close to their loudest moment. `peak` of each piece is in `banks.py`.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 36 | 0.25 | 3840 | `Samples/mid/kick/mid_kick_snoff_vl1_rr1.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl1_rr1.flac` |
| 36 | 0.25 | 41280 | `Samples/mid/kick/mid_kick_snoff_vl1_rr2.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl1_rr2.flac` |
| 36 | 0.25 | 78720 | `Samples/mid/kick/mid_kick_snoff_vl1_rr3.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl1_rr3.flac` |
| 36 | 0.25 | 116160 | `Samples/mid/kick/mid_kick_snoff_vl1_rr4.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl1_rr4.flac` |
| 36 | 0.5 | 153600 | `Samples/mid/kick/mid_kick_snoff_vl2_rr1.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl2_rr1.flac` |
| 36 | 0.5 | 191040 | `Samples/mid/kick/mid_kick_snoff_vl2_rr2.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl2_rr2.flac` |
| 36 | 0.5 | 228480 | `Samples/mid/kick/mid_kick_snoff_vl2_rr3.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl2_rr3.flac` |
| 36 | 0.5 | 265920 | `Samples/mid/kick/mid_kick_snoff_vl2_rr4.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl2_rr4.flac` |
| 36 | 0.75 | 303360 | `Samples/mid/kick/mid_kick_snoff_vl3_rr1.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl3_rr1.flac` |
| 36 | 0.75 | 340800 | `Samples/mid/kick/mid_kick_snoff_vl3_rr2.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl3_rr2.flac` |
| 36 | 0.75 | 378240 | `Samples/mid/kick/mid_kick_snoff_vl3_rr3.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl3_rr3.flac` |
| 36 | 0.75 | 415680 | `Samples/mid/kick/mid_kick_snoff_vl3_rr4.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl3_rr4.flac` |
| 36 | 1.0 | 453120 | `Samples/mid/kick/mid_kick_snoff_vl4_rr1.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl4_rr1.flac` |
| 36 | 1.0 | 490560 | `Samples/mid/kick/mid_kick_snoff_vl4_rr2.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl4_rr2.flac` |
| 36 | 1.0 | 528000 | `Samples/mid/kick/mid_kick_snoff_vl4_rr3.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl4_rr3.flac` |
| 36 | 1.0 | 565440 | `Samples/mid/kick/mid_kick_snoff_vl4_rr4.flac` + `Samples/kickmic/kick/kickmic_kick_snoff_vl4_rr4.flac` |
| 37 | 0.25 | 602880 | `Samples/mid/snare/mid_snare_crossstick_vl2.flac` |
| 37 | 0.25 | 625920 | `Samples/mid/snare/mid_snare_crossstick_vl3.flac` |
| 37 | 0.5 | 648960 | `Samples/mid/snare/mid_snare_crossstick_vl6.flac` |
| 37 | 0.5 | 672000 | `Samples/mid/snare/mid_snare_crossstick_vl7.flac` |
| 37 | 0.75 | 695040 | `Samples/mid/snare/mid_snare_crossstick_vl10.flac` |
| 37 | 0.75 | 718080 | `Samples/mid/snare/mid_snare_crossstick_vl11.flac` |
| 37 | 1.0 | 741120 | `Samples/mid/snare/mid_snare_crossstick_vl13.flac` |
| 37 | 1.0 | 764160 | `Samples/mid/snare/mid_snare_crossstick_vl14.flac` |
| 38 | 0.14 | 787200 | `Samples/mid/snare/mid_snare_center_vl3.flac` |
| 38 | 0.14 | 824640 | `Samples/mid/snare/mid_snare_center_vl4.flac` |
| 38 | 0.28 | 862080 | `Samples/mid/snare/mid_snare_center_vl9.flac` |
| 38 | 0.28 | 899520 | `Samples/mid/snare/mid_snare_center_vl10.flac` |
| 38 | 0.42 | 936960 | `Samples/mid/snare/mid_snare_center_vl14.flac` |
| 38 | 0.42 | 974400 | `Samples/mid/snare/mid_snare_center_vl15.flac` |
| 38 | 0.55 | 1011840 | `Samples/mid/snare/mid_snare_center_vl18.flac` |
| 38 | 0.55 | 1049280 | `Samples/mid/snare/mid_snare_center_vl19.flac` |
| 38 | 0.68 | 1086720 | `Samples/mid/snare/mid_snare_center_vl23.flac` |
| 38 | 0.68 | 1124160 | `Samples/mid/snare/mid_snare_center_vl24.flac` |
| 38 | 0.8 | 1161600 | `Samples/mid/snare/mid_snare_center_vl27.flac` |
| 38 | 0.8 | 1199040 | `Samples/mid/snare/mid_snare_center_vl28.flac` |
| 38 | 0.9 | 1236480 | `Samples/mid/snare/mid_snare_center_vl30.flac` |
| 38 | 0.9 | 1273920 | `Samples/mid/snare/mid_snare_center_vl31.flac` |
| 38 | 1.0 | 1311360 | `Samples/mid/snare/mid_snare_center_vl33.flac` |
| 38 | 1.0 | 1348800 | `Samples/mid/snare/mid_snare_center_vl34.flac` |
| 41 | 0.25 | 1386240 | `Samples/mid/ltom/mid_ltom_center_vl2.flac` |
| 41 | 0.5 | 1457280 | `Samples/mid/ltom/mid_ltom_center_vl6.flac` |
| 41 | 0.75 | 1528320 | `Samples/mid/ltom/mid_ltom_center_vl10.flac` |
| 41 | 1.0 | 1599360 | `Samples/mid/ltom/mid_ltom_center_vl13.flac` |
| 42 | 0.25 | 1670400 | `Samples/mid/hh/mid_hh_closed_vl1_rr1.flac` |
| 42 | 0.25 | 1691040 | `Samples/mid/hh/mid_hh_closed_vl1_rr2.flac` |
| 42 | 0.25 | 1711680 | `Samples/mid/hh/mid_hh_closed_vl1_rr3.flac` |
| 42 | 0.25 | 1732320 | `Samples/mid/hh/mid_hh_closed_vl1_rr4.flac` |
| 42 | 0.5 | 1752960 | `Samples/mid/hh/mid_hh_closed_vl2_rr1.flac` |
| 42 | 0.5 | 1773600 | `Samples/mid/hh/mid_hh_closed_vl2_rr2.flac` |
| 42 | 0.5 | 1794240 | `Samples/mid/hh/mid_hh_closed_vl2_rr3.flac` |
| 42 | 0.5 | 1814880 | `Samples/mid/hh/mid_hh_closed_vl2_rr4.flac` |
| 42 | 0.75 | 1835520 | `Samples/mid/hh/mid_hh_closed_vl3_rr1.flac` |
| 42 | 0.75 | 1856160 | `Samples/mid/hh/mid_hh_closed_vl3_rr2.flac` |
| 42 | 0.75 | 1876800 | `Samples/mid/hh/mid_hh_closed_vl3_rr3.flac` |
| 42 | 0.75 | 1897440 | `Samples/mid/hh/mid_hh_closed_vl3_rr4.flac` |
| 42 | 1.0 | 1918080 | `Samples/mid/hh/mid_hh_closed_vl4_rr1.flac` |
| 42 | 1.0 | 1938720 | `Samples/mid/hh/mid_hh_closed_vl4_rr2.flac` |
| 42 | 1.0 | 1959360 | `Samples/mid/hh/mid_hh_closed_vl4_rr3.flac` |
| 42 | 1.0 | 1980000 | `Samples/mid/hh/mid_hh_closed_vl4_rr4.flac` |
| 43 | 0.25 | 2000640 | `Samples/mid/ltom/mid_ltom_center_vl2.flac` |
| 43 | 0.5 | 2071680 | `Samples/mid/ltom/mid_ltom_center_vl6.flac` |
| 43 | 0.75 | 2142720 | `Samples/mid/ltom/mid_ltom_center_vl10.flac` |
| 43 | 1.0 | 2213760 | `Samples/mid/ltom/mid_ltom_center_vl13.flac` |
| 44 | 0.35 | 2284800 | `Samples/mid/hh/mid_hh_pedal_vl1_rr1.flac` |
| 44 | 0.35 | 2305440 | `Samples/mid/hh/mid_hh_pedal_vl1_rr2.flac` |
| 44 | 0.35 | 2326080 | `Samples/mid/hh/mid_hh_pedal_vl1_rr3.flac` |
| 44 | 0.7 | 2346720 | `Samples/mid/hh/mid_hh_pedal_vl2_rr1.flac` |
| 44 | 0.7 | 2367360 | `Samples/mid/hh/mid_hh_pedal_vl2_rr2.flac` |
| 44 | 0.7 | 2388000 | `Samples/mid/hh/mid_hh_pedal_vl2_rr3.flac` |
| 44 | 1.0 | 2408640 | `Samples/mid/hh/mid_hh_pedal_vl3_rr1.flac` |
| 44 | 1.0 | 2429280 | `Samples/mid/hh/mid_hh_pedal_vl3_rr2.flac` |
| 44 | 1.0 | 2449920 | `Samples/mid/hh/mid_hh_pedal_vl3_rr3.flac` |
| 45 | 0.25 | 2470560 | `Samples/mid/ltom/mid_ltom_center_vl2.flac` |
| 45 | 0.5 | 2541600 | `Samples/mid/ltom/mid_ltom_center_vl6.flac` |
| 45 | 0.75 | 2612640 | `Samples/mid/ltom/mid_ltom_center_vl10.flac` |
| 45 | 1.0 | 2683680 | `Samples/mid/ltom/mid_ltom_center_vl13.flac` |
| 46 | 0.25 | 2754720 | `Samples/mid/hh/mid_hh_half_vl1_rr1.flac` |
| 46 | 0.25 | 2801760 | `Samples/mid/hh/mid_hh_half_vl1_rr2.flac` |
| 46 | 0.25 | 2848800 | `Samples/mid/hh/mid_hh_half_vl1_rr3.flac` |
| 46 | 0.5 | 2895840 | `Samples/mid/hh/mid_hh_half_vl2_rr1.flac` |
| 46 | 0.5 | 2942880 | `Samples/mid/hh/mid_hh_half_vl2_rr2.flac` |
| 46 | 0.5 | 2989920 | `Samples/mid/hh/mid_hh_half_vl2_rr3.flac` |
| 46 | 0.75 | 3036960 | `Samples/mid/hh/mid_hh_half_vl3_rr1.flac` |
| 46 | 0.75 | 3084000 | `Samples/mid/hh/mid_hh_half_vl3_rr2.flac` |
| 46 | 0.75 | 3131040 | `Samples/mid/hh/mid_hh_half_vl3_rr3.flac` |
| 46 | 1.0 | 3178080 | `Samples/mid/hh/mid_hh_half_vl4_rr1.flac` |
| 46 | 1.0 | 3225120 | `Samples/mid/hh/mid_hh_half_vl4_rr2.flac` |
| 46 | 1.0 | 3272160 | `Samples/mid/hh/mid_hh_half_vl4_rr3.flac` |
| 47 | 0.25 | 3319200 | `Samples/mid/htom/mid_htom_center_vl2.flac` |
| 47 | 0.5 | 3375840 | `Samples/mid/htom/mid_htom_center_vl6.flac` |
| 47 | 0.75 | 3432480 | `Samples/mid/htom/mid_htom_center_vl10.flac` |
| 47 | 1.0 | 3489120 | `Samples/mid/htom/mid_htom_center_vl13.flac` |
| 48 | 0.25 | 3545760 | `Samples/mid/htom/mid_htom_center_vl2.flac` |
| 48 | 0.5 | 3602400 | `Samples/mid/htom/mid_htom_center_vl6.flac` |
| 48 | 0.75 | 3659040 | `Samples/mid/htom/mid_htom_center_vl10.flac` |
| 48 | 1.0 | 3715680 | `Samples/mid/htom/mid_htom_center_vl13.flac` |
| 49 | 0.45 | 3772320 | `Samples/mid/crash/mid_crash_crash_vl1_rr1.flac` |
| 49 | 0.45 | 3920160 | `Samples/mid/crash/mid_crash_crash_vl1_rr2.flac` |
| 49 | 0.75 | 4068000 | `Samples/mid/crash/mid_crash_crash_vl2_rr1.flac` |
| 49 | 0.75 | 4215840 | `Samples/mid/crash/mid_crash_crash_vl2_rr2.flac` |
| 49 | 1.0 | 4363680 | `Samples/mid/crash/mid_crash_crash_vl3_rr1.flac` |
| 49 | 1.0 | 4511520 | `Samples/mid/crash/mid_crash_crash_vl3_rr2.flac` |
| 50 | 0.25 | 4659360 | `Samples/mid/htom/mid_htom_center_vl2.flac` |
| 50 | 0.5 | 4716000 | `Samples/mid/htom/mid_htom_center_vl6.flac` |
| 50 | 0.75 | 4772640 | `Samples/mid/htom/mid_htom_center_vl10.flac` |
| 50 | 1.0 | 4829280 | `Samples/mid/htom/mid_htom_center_vl13.flac` |
| 51 | 0.4 | 4885920 | `Samples/mid/ride/mid_ride_ride_vl1_rr1.flac` |
| 51 | 0.4 | 4985760 | `Samples/mid/ride/mid_ride_ride_vl1_rr2.flac` |
| 51 | 0.75 | 5085600 | `Samples/mid/ride/mid_ride_ride_vl2_rr1.flac` |
| 51 | 0.75 | 5185440 | `Samples/mid/ride/mid_ride_ride_vl2_rr2.flac` |
| 51 | 1.0 | 5285280 | `Samples/mid/ride/mid_ride_ride_vl3_rr1.flac` |
| 51 | 1.0 | 5385120 | `Samples/mid/ride/mid_ride_ride_vl3_rr2.flac` |
| 54 | 1.0 | 5484960 | `Samples/perc/mid/tambourine/Tamb1_Shake_rr1_Mid.wav` |
| 54 | 1.0 | 5512800 | `Samples/perc/mid/tambourine/Tamb1_Shake_rr3_Mid.wav` |
| 54 | 1.0 | 5540640 | `Samples/perc/mid/tambourine/Tamb1_Shake_rr5_Mid.wav` |
| 54 | 1.0 | 5568480 | `Samples/perc/mid/tambourine/Tamb1_Shake_rr7_Mid.wav` |
| 82 | 1.0 | 5596320 | `Samples/perc/mid/shaker/LShaker_Shake1D_rr1_Mid.wav` |
| 82 | 1.0 | 5619360 | `Samples/perc/mid/shaker/LShaker_Shake1D_rr2_Mid.wav` |
| 82 | 1.0 | 5642400 | `Samples/perc/mid/shaker/LShaker_Shake1D_rr4_Mid.wav` |
| 82 | 1.0 | 5665440 | `Samples/perc/mid/shaker/LShaker_Shake1D_rr5_Mid.wav` |

## strings

Cello section up to 50, viola section 52 to 59, violin section from 62, the soft recordings (`v1`). Both channels equally loud, pitch wander taken out but for 8 %, loudness levelled, starts cut to at most 0.2 s before the tone is there, looped. The highest recording is 86; above it that one is transposed.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 36 | 1 | 3840 | `Strings/Cello Section/susvib/susvib_C1_v1_1.wav` |
| 40 | 1 | 121646 | `Strings/Cello Section/susvib/susvib_E1_v1_1.wav` |
| 43 | 1 | 207727 | `Strings/Cello Section/susvib/susvib_G1_v1_1.wav` |
| 47 | 1 | 301597 | `Strings/Cello Section/susvib/susvib_B1_v1_1.wav` |
| 50 | 1 | 403552 | `Strings/Cello Section/susvib/susvib_D2_v1_1.wav` |
| 52 | 1 | 533709 | `Strings/Viola Section/susvib/ViolaEns_susvib_E2_v1_1.wav` |
| 55 | 1 | 674090 | `Strings/Viola Section/susvib/ViolaEns_susvib_G2_v1_1.wav` |
| 59 | 1 | 778638 | `Strings/Viola Section/susvib/ViolaEns_susvib_B2_v1_1.wav` |
| 62 | 1 | 911212 | `Strings/Violin Section/susVib/VlnEns_susVib_D3_v1.wav` |
| 66 | 1 | 1011779 | `Strings/Violin Section/susVib/VlnEns_susVib_F#3_v1.wav` |
| 69 | 1 | 1117959 | `Strings/Violin Section/susVib/VlnEns_susVib_A3_v1.wav` |
| 72 | 1 | 1268215 | `Strings/Violin Section/susVib/VlnEns_susVib_C4_v1.wav` |
| 76 | 1 | 1404986 | `Strings/Violin Section/susVib/VlnEns_susVib_E4_v1.wav` |
| 79 | 1 | 1549486 | `Strings/Violin Section/susVib/VlnEns_susVib_G4_v1.wav` |
| 83 | 1 | 1668994 | `Strings/Violin Section/susVib/VlnEns_susVib_B4_v1.wav` |
| 86 | 1 | 1825490 | `Strings/Violin Section/susVib/VlnEns_susVib_D5_v1.wav` |

## flute

One channel: the left microphone throughout. The recordings with light vibrato (`susvib`); the vibrato is taken out with the pitch wander (8 % stays) and with the levelling. Looped.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 60 | 1 | 3840 | `Woodwinds/Flute/susvib/LDFlute_susvib_C3_v1_1.wav` |
| 64 | 1 | 120976 | `Woodwinds/Flute/susvib/LDFlute_susvib_E3_v1_1.wav` |
| 69 | 1 | 233792 | `Woodwinds/Flute/susvib/LDFlute_susvib_A3_v1_1.wav` |
| 72 | 1 | 330230 | `Woodwinds/Flute/susvib/LDFlute_susvib_C4_v1_1.wav` |
| 76 | 1 | 445017 | `Woodwinds/Flute/susvib/LDFlute_susvib_E4_v1_1.wav` |
| 81 | 1 | 560500 | `Woodwinds/Flute/susvib/LDFlute_susvib_A4_v1_1.wav` |
| 84 | 1 | 676026 | `Woodwinds/Flute/susvib/LDFlute_susvib_C5_v1_1.wav` |
| 88 | 1 | 747901 | `Woodwinds/Flute/susvib/LDFlute_susvib_E5_v1_1.wav` |
| 93 | 1 | 859489 | `Woodwinds/Flute/susvib/LDFlute_susvib_A5_v1_1.wav` |

## fiddle

The soft bow over the fingerboard (`st`), up to two takes of every semitone, one velocity: in a blind comparison the normal bow (`sus`) was heard as an electronic whistle on high notes. One channel: of each take the microphone that holds pitch and level best (`takes` in `banks.py`), for the two partly cancel when they are added. Pitch wander taken out but for 8 %, loudness levelled, starts cut to at most 0.1 s before the tone is there, looped. Some takes are hollow and some full: the partials of each are brought to the mean of the notes around it and to an even fall towards high frequencies, without the ring of the body at 850 Hz (at most 10 dB up and 14 down), and those above the first rise by up to 2 dB towards the highest notes.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 62 | 1 | 3840 | `Samples/st/erhu_d5_st_rr2.wav` |
| 63 | 1 | 74959 | `Samples/st/erhu_eb5_st_rr1.wav` |
| 64 | 1 | 173785 | `Samples/st/erhu_e5_st_rr1.wav` |
| 64 | 1 | 265973 | `Samples/st/erhu_e5_st_rr2.wav` |
| 65 | 1 | 362010 | `Samples/st/erhu_f5_st_rr1.wav` |
| 65 | 1 | 460893 | `Samples/st/erhu_f5_st_rr2.wav` |
| 66 | 1 | 560914 | `Samples/st/erhu_gb5_st_rr1.wav` |
| 66 | 1 | 649118 | `Samples/st/erhu_gb5_st_rr2.wav` |
| 67 | 1 | 749086 | `Samples/st/erhu_g5_st_rr1.wav` |
| 67 | 1 | 818633 | `Samples/st/erhu_g5_st_rr2.wav` |
| 68 | 1 | 916101 | `Samples/st/erhu_ab5_st_rr1.wav` |
| 68 | 1 | 1016082 | `Samples/st/erhu_ab5_st_rr2.wav` |
| 69 | 1 | 1116898 | `Samples/st/erhu_a5_st_rr1.wav` |
| 69 | 1 | 1192687 | `Samples/st/erhu_a5_st_rr2.wav` |
| 70 | 1 | 1295728 | `Samples/st/erhu_bb5_st_rr2.wav` |
| 71 | 1 | 1399904 | `Samples/st/erhu_b5_st_rr1.wav` |
| 71 | 1 | 1489200 | `Samples/st/erhu_b5_st_rr2.wav` |
| 72 | 1 | 1567936 | `Samples/st/erhu_c6_st_rr1.wav` |
| 73 | 1 | 1665392 | `Samples/st/erhu_db6_st_rr1.wav` |
| 73 | 1 | 1766688 | `Samples/st/erhu_db6_st_rr2.wav` |
| 74 | 1 | 1868787 | `Samples/st/erhu_d6_st_rr1.wav` |
| 74 | 1 | 1968163 | `Samples/st/erhu_d6_st_rr2.wav` |
| 75 | 1 | 2071859 | `Samples/st/erhu_eb6_st_rr1.wav` |
| 75 | 1 | 2150595 | `Samples/st/erhu_eb6_st_rr2.wav` |
| 76 | 1 | 2246131 | `Samples/st/erhu_e6_st_rr2.wav` |
| 77 | 1 | 2347907 | `Samples/st/erhu_f6_st_rr1.wav` |
| 77 | 1 | 2443923 | `Samples/st/erhu_f6_st_rr2.wav` |
| 78 | 1 | 2527459 | `Samples/st/erhu_gb6_st_rr1.wav` |
| 78 | 1 | 2618932 | `Samples/st/erhu_gb6_st_rr2.wav` |
| 79 | 1 | 2709319 | `Samples/st/erhu_g6_st_rr1.wav` |
| 79 | 1 | 2805335 | `Samples/st/erhu_g6_st_rr2.wav` |
| 80 | 1 | 2903751 | `Samples/st/erhu_ab6_st_rr1.wav` |
| 80 | 1 | 3000247 | `Samples/st/erhu_ab6_st_rr2.wav` |
| 81 | 1 | 3100909 | `Samples/st/erhu_a6_st_rr1.wav` |
| 82 | 1 | 3186845 | `Samples/st/erhu_bb6_st_rr1.wav` |
| 82 | 1 | 3280795 | `Samples/st/erhu_bb6_st_rr2.wav` |
| 83 | 1 | 3352677 | `Samples/st/erhu_b6_st_rr1.wav` |
| 83 | 1 | 3453973 | `Samples/st/erhu_b6_st_rr2.wav` |
| 84 | 1 | 3534741 | `Samples/st/erhu_c7_st_rr2.wav` |
| 86 | 1 | 3610597 | `Samples/st/erhu_d7_st_rr1.wav` |

## zither

Dan Tranh, plucked without vibrato, `mf` and `f`, all 16 strings; recorded in one channel. Put on the semitone, cut at 4 s in the bass to 1.8 s at the top with a fade.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 47 | 0.55 | 3840 | `Chordophones/Zithers/Dan Tranh/Normal/B1_mf_1.wav` |
| 47 | 1 | 199680 | `Chordophones/Zithers/Dan Tranh/Normal/B1_f_1.wav` |
| 49 | 0.55 | 395520 | `Chordophones/Zithers/Dan Tranh/Normal/C#2_mf_1.wav` |
| 49 | 1 | 585493 | `Chordophones/Zithers/Dan Tranh/Normal/C#2_f_1.wav` |
| 51 | 0.55 | 775466 | `Chordophones/Zithers/Dan Tranh/Normal/D#2_mf_1.wav` |
| 51 | 1 | 959572 | `Chordophones/Zithers/Dan Tranh/Normal/D#2_f_1.wav` |
| 54 | 0.55 | 1143678 | `Chordophones/Zithers/Dan Tranh/Normal/F#2_mf_1.wav` |
| 54 | 1 | 1318984 | `Chordophones/Zithers/Dan Tranh/Normal/F#2_f_1.wav` |
| 56 | 0.55 | 1494290 | `Chordophones/Zithers/Dan Tranh/Normal/G#2_mf_1.wav` |
| 56 | 1 | 1663730 | `Chordophones/Zithers/Dan Tranh/Normal/G#2_f_1.wav` |
| 59 | 0.55 | 1833170 | `Chordophones/Zithers/Dan Tranh/Normal/b2_mf_1.wav` |
| 59 | 1 | 1993810 | `Chordophones/Zithers/Dan Tranh/Normal/B2_f_1.wav` |
| 61 | 0.55 | 2154450 | `Chordophones/Zithers/Dan Tranh/Normal/C#3_mf_1.wav` |
| 61 | 1 | 2309223 | `Chordophones/Zithers/Dan Tranh/Normal/C#3_f_1.wav` |
| 63 | 0.55 | 2463996 | `Chordophones/Zithers/Dan Tranh/Normal/D#3_mf_1.wav` |
| 63 | 1 | 2612902 | `Chordophones/Zithers/Dan Tranh/Normal/D#3_f_1.wav` |
| 66 | 0.55 | 2761808 | `Chordophones/Zithers/Dan Tranh/Normal/F#3_mf_1.wav` |
| 66 | 1 | 2901914 | `Chordophones/Zithers/Dan Tranh/Normal/F#3_f_1.wav` |
| 68 | 0.55 | 3042020 | `Chordophones/Zithers/Dan Tranh/Normal/G#3_mf_1.wav` |
| 68 | 1 | 3176260 | `Chordophones/Zithers/Dan Tranh/Normal/G#3_f_1.wav` |
| 71 | 0.55 | 3310500 | `Chordophones/Zithers/Dan Tranh/Normal/B3_mf_1.wav` |
| 71 | 1 | 3435940 | `Chordophones/Zithers/Dan Tranh/Normal/B3_f_1.wav` |
| 73 | 0.55 | 3561380 | `Chordophones/Zithers/Dan Tranh/Normal/C#4_mf_1.wav` |
| 73 | 1 | 3680953 | `Chordophones/Zithers/Dan Tranh/Normal/C#4_f_1.wav` |
| 75 | 0.55 | 3800526 | `Chordophones/Zithers/Dan Tranh/Normal/D#4_mf_1.wav` |
| 75 | 1 | 3914232 | `Chordophones/Zithers/Dan Tranh/Normal/D#4_f_1.wav` |
| 78 | 0.55 | 4027938 | `Chordophones/Zithers/Dan Tranh/Normal/F#4_mf_1.wav` |
| 78 | 1 | 4132844 | `Chordophones/Zithers/Dan Tranh/Normal/F#4_f_1.wav` |
| 80 | 0.55 | 4237750 | `Chordophones/Zithers/Dan Tranh/Normal/G#4_mf_1.wav` |
| 80 | 1 | 4336789 | `Chordophones/Zithers/Dan Tranh/Normal/G#4_f_1.wav` |
| 83 | 0.55 | 4435828 | `Chordophones/Zithers/Dan Tranh/Normal/B4_mf_1.wav` |
| 83 | 1 | 4526068 | `Chordophones/Zithers/Dan Tranh/Normal/B4_f_1.wav` |

## guitar

Nylon strings, plucked; one velocity and one channel, as recorded. Put on the semitone, cut at 4.2 s in the bass to 1.2 s at the top with a fade.

| root | velocity | start | recording |
| --- | --- | --- | --- |
| 40 | 1 | 3840 | `samples/E2.flac` |
| 41 | 1 | 209280 | `samples/F2.flac` |
| 43 | 1 | 411840 | `samples/G2.flac` |
| 45 | 1 | 608640 | `samples/A2.flac` |
| 47 | 1 | 799680 | `samples/B2.flac` |
| 48 | 1 | 984960 | `samples/C3.flac` |
| 50 | 1 | 1167360 | `samples/D3.flac` |
| 52 | 1 | 1344000 | `samples/E3.flac` |
| 53 | 1 | 1514880 | `samples/F3.flac` |
| 55 | 1 | 1682880 | `samples/G3.flac` |
| 57 | 1 | 1845120 | `samples/A3.flac` |
| 59 | 1 | 1966834 | `samples/B3.flac` |
| 60 | 1 | 2079982 | `samples/C4.flac` |
| 62 | 1 | 2196915 | `samples/D4.flac` |
| 64 | 1 | 2337555 | `samples/E4.flac` |
| 65 | 1 | 2470995 | `samples/F4.flac` |
| 67 | 1 | 2600835 | `samples/G4.flac` |
| 69 | 1 | 2719045 | `samples/A4.flac` |
| 71 | 1 | 2834485 | `samples/B4.flac` |
| 72 | 1 | 2929528 | `samples/C5.flac` |
| 74 | 1 | 3008843 | `samples/D5.flac` |
| 76 | 1 | 3072785 | `samples/E5.flac` |
| 79 | 1 | 3141091 | `samples/G5.flac` |
| 81 | 1 | 3213247 | `samples/A5.flac` |
| 83 | 1 | 3285487 | `samples/B5.flac` |
| 84 | 1 | 3336493 | `samples/C6.flac` |

## Licence

All six repositories carry CC0 1.0 Universal; the text of VSCO-2-CE lacks only the opening notice. The text:

```text
Creative Commons Legal Code

CC0 1.0 Universal

    CREATIVE COMMONS CORPORATION IS NOT A LAW FIRM AND DOES NOT PROVIDE
    LEGAL SERVICES. DISTRIBUTION OF THIS DOCUMENT DOES NOT CREATE AN
    ATTORNEY-CLIENT RELATIONSHIP. CREATIVE COMMONS PROVIDES THIS
    INFORMATION ON AN "AS-IS" BASIS. CREATIVE COMMONS MAKES NO WARRANTIES
    REGARDING THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS
    PROVIDED HEREUNDER, AND DISCLAIMS LIABILITY FOR DAMAGES RESULTING FROM
    THE USE OF THIS DOCUMENT OR THE INFORMATION OR WORKS PROVIDED
    HEREUNDER.

Statement of Purpose

The laws of most jurisdictions throughout the world automatically confer
exclusive Copyright and Related Rights (defined below) upon the creator
and subsequent owner(s) (each and all, an "owner") of an original work of
authorship and/or a database (each, a "Work").

Certain owners wish to permanently relinquish those rights to a Work for
the purpose of contributing to a commons of creative, cultural and
scientific works ("Commons") that the public can reliably and without fear
of later claims of infringement build upon, modify, incorporate in other
works, reuse and redistribute as freely as possible in any form whatsoever
and for any purposes, including without limitation commercial purposes.
These owners may contribute to the Commons to promote the ideal of a free
culture and the further production of creative, cultural and scientific
works, or to gain reputation or greater distribution for their Work in
part through the use and efforts of others.

For these and/or other purposes and motivations, and without any
expectation of additional consideration or compensation, the person
associating CC0 with a Work (the "Affirmer"), to the extent that he or she
is an owner of Copyright and Related Rights in the Work, voluntarily
elects to apply CC0 to the Work and publicly distribute the Work under its
terms, with knowledge of his or her Copyright and Related Rights in the
Work and the meaning and intended legal effect of CC0 on those rights.

1. Copyright and Related Rights. A Work made available under CC0 may be
protected by copyright and related or neighboring rights ("Copyright and
Related Rights"). Copyright and Related Rights include, but are not
limited to, the following:

  i. the right to reproduce, adapt, distribute, perform, display,
     communicate, and translate a Work;
 ii. moral rights retained by the original author(s) and/or performer(s);
iii. publicity and privacy rights pertaining to a person's image or
     likeness depicted in a Work;
 iv. rights protecting against unfair competition in regards to a Work,
     subject to the limitations in paragraph 4(a), below;
  v. rights protecting the extraction, dissemination, use and reuse of data
     in a Work;
 vi. database rights (such as those arising under Directive 96/9/EC of the
     European Parliament and of the Council of 11 March 1996 on the legal
     protection of databases, and under any national implementation
     thereof, including any amended or successor version of such
     directive); and
vii. other similar, equivalent or corresponding rights throughout the
     world based on applicable law or treaty, and any national
     implementations thereof.

2. Waiver. To the greatest extent permitted by, but not in contravention
of, applicable law, Affirmer hereby overtly, fully, permanently,
irrevocably and unconditionally waives, abandons, and surrenders all of
Affirmer's Copyright and Related Rights and associated claims and causes
of action, whether now known or unknown (including existing as well as
future claims and causes of action), in the Work (i) in all territories
worldwide, (ii) for the maximum duration provided by applicable law or
treaty (including future time extensions), (iii) in any current or future
medium and for any number of copies, and (iv) for any purpose whatsoever,
including without limitation commercial, advertising or promotional
purposes (the "Waiver"). Affirmer makes the Waiver for the benefit of each
member of the public at large and to the detriment of Affirmer's heirs and
successors, fully intending that such Waiver shall not be subject to
revocation, rescission, cancellation, termination, or any other legal or
equitable action to disrupt the quiet enjoyment of the Work by the public
as contemplated by Affirmer's express Statement of Purpose.

3. Public License Fallback. Should any part of the Waiver for any reason
be judged legally invalid or ineffective under applicable law, then the
Waiver shall be preserved to the maximum extent permitted taking into
account Affirmer's express Statement of Purpose. In addition, to the
extent the Waiver is so judged Affirmer hereby grants to each affected
person a royalty-free, non transferable, non sublicensable, non exclusive,
irrevocable and unconditional license to exercise Affirmer's Copyright and
Related Rights in the Work (i) in all territories worldwide, (ii) for the
maximum duration provided by applicable law or treaty (including future
time extensions), (iii) in any current or future medium and for any number
of copies, and (iv) for any purpose whatsoever, including without
limitation commercial, advertising or promotional purposes (the
"License"). The License shall be deemed effective as of the date CC0 was
applied by Affirmer to the Work. Should any part of the License for any
reason be judged legally invalid or ineffective under applicable law, such
partial invalidity or ineffectiveness shall not invalidate the remainder
of the License, and in such case Affirmer hereby affirms that he or she
will not (i) exercise any of his or her remaining Copyright and Related
Rights in the Work or (ii) assert any associated claims and causes of
action with respect to the Work, in either case contrary to Affirmer's
express Statement of Purpose.

4. Limitations and Disclaimers.

 a. No trademark or patent rights held by Affirmer are waived, abandoned,
    surrendered, licensed or otherwise affected by this document.
 b. Affirmer offers the Work as-is and makes no representations or
    warranties of any kind concerning the Work, express, implied,
    statutory or otherwise, including without limitation warranties of
    title, merchantability, fitness for a particular purpose, non
    infringement, or the absence of latent or other defects, accuracy, or
    the present or absence of errors, whether or not discoverable, all to
    the greatest extent permissible under applicable law.
 c. Affirmer disclaims responsibility for clearing rights of other persons
    that may apply to the Work or any use thereof, including without
    limitation any person's Copyright and Related Rights in the Work.
    Further, Affirmer disclaims responsibility for obtaining any necessary
    consents, permissions or other rights required for any use of the
    Work.
 d. Affirmer understands and acknowledges that Creative Commons is not a
    party to this document and has no duty or obligation with respect to
    this CC0 or use of the Work.
```
