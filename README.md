# Kition Resources

Kition Resources: the open fonts and the recordings of instruments that the kits of Kition use.

[Kition](https://kition.ai) · [Developer docs](https://developer.kition.ai)

A folder `<kind>/<name>/` is one resource: its files, their license, and a `resource.json` that says its
version and whose it is. It is one npm package, `@kition/resource-<kind>-<name>`. A kit names the ones it
uses in its `kit.json`, and kition-base's `tools/resources.mjs` writes their files, each with its SHA-256,
into the kit's `resources.lock.json` from a checkout of this repository next to the kit,
`../kition-resources` (or `KITION_RESOURCES_DIR`). A kit keeps no resource in its own repository or its
packages, and a computer keeps each file once for every kit
([kit resources](https://github.com/KitionPkg/kition-base/blob/main/docs/standards/kit-resources.md)).

| Folder | What is in it |
| --- | --- |
| `fonts/` | Fonts, listed in [`fonts/manifest.txt`](fonts/manifest.txt) |
| `instruments/` | Recordings of instruments: a sound file, and a table of what lies where in it |

To add one, make its folder with the files, the text of their license and `resource.json`, and add its
rows here. Raise the `version` in `resource.json` when a file of the folder changes, and only then.

## Publishing

The workflow [Publish](.github/workflows/publish.yml), started by hand, publishes on npm what npm lacks of
these folders. A new or changed resource is published before the kits that use it.

## Fonts

| Family | Styles | For | License |
| --- | --- | --- | --- |
| Smiley Sans | Oblique | Simplified Chinese display titles | [OFL-1.1](fonts/smiley-sans/OFL.txt) |
| Screen Sans SC | Regular, Bold | Simplified Chinese, GB 2312 subset of IBM Plex Sans SC | [OFL-1.1](fonts/screen-sans-sc/OFL.txt) |
| Droid Sans Fallback | Regular | Simplified and Traditional Chinese, Japanese kana (sans) | [Apache-2.0](fonts/droid-sans-fallback/LICENSE) |
| Inter | Regular (variable: weight, optical size) | Latin, Cyrillic, Greek (sans) | [OFL-1.1](fonts/inter/OFL.txt) |
| Lora | Regular (variable: weight) | Latin, Cyrillic (serif) | [OFL-1.1](fonts/lora/OFL.txt) |
| JetBrains Mono | Regular (variable: weight) | Latin, Cyrillic (monospace) | [OFL-1.1](fonts/jetbrains-mono/OFL.txt) |
| Bricolage Grotesque | Regular (variable: weight, width, optical size) | Latin (display sans) | [OFL-1.1](fonts/bricolage-grotesque/OFL.txt) |
| Carlito | Regular, Bold, Italic, Bold Italic | Latin; metric-compatible with Calibri | [OFL-1.1](fonts/carlito/OFL.txt) |
| Caladea | Regular, Bold, Italic, Bold Italic | Latin; metric-compatible with Cambria | [OFL-1.1](fonts/caladea/OFL.txt) |
| Arimo | Regular, Italic (variable: weight) | Latin; metric-compatible with Arial | [OFL-1.1](fonts/arimo/OFL.txt) |
| Tinos | Regular, Bold, Italic, Bold Italic | Latin; metric-compatible with Times New Roman | [OFL-1.1](fonts/tinos/OFL.txt) |
| Cousine | Regular, Bold, Italic, Bold Italic | Latin; metric-compatible with Courier New | [OFL-1.1](fonts/cousine/OFL.txt) |
| Noto Color Emoji | Regular (COLRv1: color layers and gradients) | Emoji, in color | [OFL-1.1](fonts/noto-color-emoji/OFL.txt) |
| Ma Shan Zheng | Regular | Simplified Chinese, all of GB 2312 (Kai: brush regular script, heavy) | [OFL-1.1](fonts/ma-shan-zheng/OFL.txt) |
| BIZ UDPGothic | Regular | Japanese (sans, proportional kana; Gothic) | [OFL-1.1](fonts/biz-udpgothic/OFL.txt) |
| BIZ UDMincho | Regular | Japanese, with half-width katakana (serif; Mincho) | [OFL-1.1](fonts/biz-udmincho/OFL.txt) |
| Shippori Mincho | Regular | Japanese document text, without half-width katakana (old-style serif; Mincho) | [OFL-1.1](fonts/shippori-mincho/OFL.txt) |
| Noto Sans Arabic | Regular (variable: weight, width) | Arabic, Persian, Urdu (sans) | [OFL-1.1](fonts/noto-sans-arabic/OFL.txt) |
| Noto Sans Symbols 2 | Regular | Signs: stars, arrows, check marks, geometric shapes, chess, cards | [OFL-1.1](fonts/noto-sans-symbols-2/OFL.txt) |
| Noto Sans Symbols | Regular (variable: weight) | Signs: numbers in circles and parentheses, technical signs, Roman numerals | [OFL-1.1](fonts/noto-sans-symbols/OFL.txt) |
| Noto Sans Math | Regular | Formulas: mathematical signs and letters, with the measures formulas are set by (`MATH` table) | [OFL-1.1](fonts/noto-sans-math/OFL.txt) |
| Noto Sans Thai | Regular (variable: weight, width) | Thai (sans) | [OFL-1.1](fonts/noto-sans-thai/OFL.txt) |
| Noto Sans Devanagari | Regular (variable: weight, width) | Hindi, Marathi, Nepali and other languages in Devanagari (sans) | [OFL-1.1](fonts/noto-sans-devanagari/OFL.txt) |
| NanumGothic | Regular | Korean Hangul, all 11,172 syllables; no Hanja (sans) | [OFL-1.1](fonts/nanum-gothic/OFL.txt) |
| Inter (static) | Regular, Medium, Semi Bold, Bold, Italic: one file each, for an engine that reads no variable font | Latin, Cyrillic, Greek (sans) | [OFL-1.1](fonts/inter-static/OFL.txt) |
| JetBrains Mono (static) | Regular | Latin, Cyrillic, Greek (monospace) | [OFL-1.1](fonts/jetbrains-mono-static/OFL.txt) |
| Noto Serif | Regular | Latin, Cyrillic, Greek (serif) | [OFL-1.1](fonts/noto-serif/OFL.txt) |
| Noto Sans SC | Regular | Simplified Chinese (sans), for Photo and Design | [OFL-1.1](fonts/noto-sans-sc/OFL.txt) |
| Source Sans 3 | Regular, Italic, Semibold, Bold | Latin, Cyrillic, Greek (sans), for the default styles of Doc | [OFL-1.1](fonts/source-sans-3/OFL.txt) |
| Source Serif 4 | Regular, Italic, Semibold, Bold, Bold Italic | Latin, Cyrillic, Greek (serif), for Doc and Design | [OFL-1.1](fonts/source-serif-4/OFL.txt) |

Each font's license file sits next to it in `fonts/<family>/`; Droid Sans Fallback also keeps its
upstream `NOTICE`. `fonts/manifest.txt` lists every font file, one per line, with its family, style,
scripts, license, license file, SHA-256 and pinned source (its header comment names the fields).
[ATTRIBUTION.md](ATTRIBUTION.md) names each font's authors and the exact source it came from.

The metric-compatible families stand in for fonts documents name but the kits may not ship:
each has its original's advance widths, so text breaks into the same lines.

Ma Shan Zheng is the only Chinese Kai (楷体) face here. No Chinese Song (宋体) or FangSong (仿宋) face
meets the rules below. LXGW WenKai and Zhuque Fangsong are left out because their READMEs say they
draw on Source Han letterforms. Hanazono Mincho's OFL option reserves its name, and its file does not
state a license. Google Fonts' only Simplified Chinese serif is Noto Serif SC (Source Han Serif).

The Japanese faces are BIZ UDPGothic and BIZ UDMincho, drawn by Type Bank and Morisawa, and
Shippori Mincho, drawn by FONTDASU. Shippori Mincho is an exception to the no-Adobe rule below
(owner decision, 2026-11-17): its kana are FONTDASU's own, but its kanji come from Genryu Mincho, which
is derived from Adobe's Source Han Serif. It has no half-width katakana; BIZ UDMincho has them.

The Korean face is NanumGothic (Nanum Gothic), drawn by Sandoll Communications for NHN (now Naver).
Its license description names NHN instead of the license, so its OFL comes from the `OFL.txt` beside
it; the license test lists that exception by file. The OFL reserves the name "NanumGothic" (and
"Nanum"), so a modified or subset copy must be renamed.

## Instruments

| Folder | What plays | Made from | License |
| --- | --- | --- | --- |
| `piano`, `zither` | A grand piano; a zither | [sgossner/VCSL](https://github.com/sgossner/VCSL) | CC0-1.0 |
| `strings`, `flute` | A string section; a flute | [sgossner/VSCO-2-CE](https://github.com/sgossner/VSCO-2-CE) | CC0-1.0 |
| `acoustic-drums` | A drum kit | [sfzinstruments/virtuosity_drums](https://github.com/sfzinstruments/virtuosity_drums) | CC0-1.0 |
| `electric-bass` | An electric bass | [sfzinstruments/karoryfer.black-and-blue-basses](https://github.com/sfzinstruments/karoryfer.black-and-blue-basses) | CC0-1.0 |
| `fiddle` | A two-string fiddle | [sfzinstruments/aliexpress-erhu](https://github.com/sfzinstruments/aliexpress-erhu) | CC0-1.0 |
| `guitar` | A classical guitar | [freepats/spanish-classical-guitar](https://github.com/freepats/spanish-classical-guitar) | CC0-1.0 |

[`tools/instruments`](tools/instruments/README.md) makes them from those recordings and measures them.

## Rules

- Only open licenses whose terms are proven by the source: Apache-2.0, OFL-1.1, or MIT for a font, CC0-1.0 for
  a recording.
- Nothing from Adobe or derived from its designs, but for these four, each by the owner's decision: Shippori
  Mincho, Noto Sans SC (which Photo and Design use), Source Sans 3 (which Doc uses) and Source Serif 4 (which Doc
  and Design use). So no Source Han and no Noto CJK, which is Source Han renamed. The test that checks names lists the
  four by file and name. A kit that wants none of them names none.
- Every font has a manifest line, its license file next to it, and an attribution row.

## Build and test

```sh
cargo test
```

The tests check every font's checksum, license, family name, permitted Adobe credits and script coverage,
and that every folder is whole. Every Simplified Chinese face covers all 3,755 characters of GB 2312 level 1.

<!-- kition-family:begin (generated by kition-base from templates/community/repositories.json, its family; edit the data there, not this text) -->
## The Kition family

Kition is the open pro suite for AI: 16 kits, editors that people and AI agents use on the same files, and the products around them ([all repositories](https://github.com/KitionAI)).

| Product | What it is | Links |
| --- | --- | --- |
| Kition Desktop | The open pro suite for AI: 16 editors and an agent in one desktop app | [GitHub](https://github.com/KitionAI/kition) · [kition.ai](https://kition.ai) |
| Kition Showcase | Sample files for every kit | [GitHub](https://github.com/KitionAI/kition-showcase) · [kition.ai/showcase](https://kition.ai/showcase) |
| Kition SDK | Put Kition's editors in your product, and give the same files to your AI agent | [GitHub](https://github.com/KitionAI/kition-sdk) · [developer.kition.ai](https://developer.kition.ai) |
| `kition` command line | Install kits on demand and run them for your agent: `npx @kition/cli` | [developer.kition.ai](https://developer.kition.ai) · [Guide](https://github.com/KitionAI/kition-sdk/blob/main/docs/sdk/cli.md) |
| Kition One | A self-hosted team workspace built on Kition's kits, with real-time co-editing; in development | [one.kition.ai](https://one.kition.ai) |
| Kit Harness Protocol (KHP) | The open protocol by which an AI agent uses a kit | [GitHub](https://github.com/kitharness/kitharness) · [kitharness.org](https://kitharness.org) |
| Kition Base | What Kition's kits are built on: the engine contract, the data model, the protocols and the editor | [GitHub](https://github.com/KitionPkg/kition-base) |
| Kition Tessera | The design system for kits | [GitHub](https://github.com/KitionAI/kition-tessera) · [tessera.kition.ai](https://tessera.kition.ai) |
| Kition Universe | A 3D map of the kits and what they make | [GitHub](https://github.com/KitionAI/kition-universe) · [universe.kition.ai](https://universe.kition.ai) |
| **Kition Resources** | The open fonts and the recordings of instruments the editors use | [GitHub](https://github.com/KitionAI/kition-resources) |

| Product line | Kits |
| --- | --- |
| Office | [Note](https://github.com/KitionAI/kition-note) · [Table](https://github.com/KitionAI/kition-table) · [Board](https://github.com/KitionAI/kition-board) · [Doc](https://github.com/KitionAI/kition-doc) · [Sheet](https://github.com/KitionAI/kition-sheet) · [Slide](https://github.com/KitionAI/kition-slide) · [PDF](https://github.com/KitionAI/kition-pdf) · [HTML](https://github.com/KitionAI/kition-html) |
| Design | [Photo](https://github.com/KitionAI/kition-photo) · [Design](https://github.com/KitionAI/kition-design) · [Mockup](https://github.com/KitionAI/kition-mockup) |
| Media | [Film](https://github.com/KitionAI/kition-film) · [Motion](https://github.com/KitionAI/kition-motion) · [Music](https://github.com/KitionAI/kition-music) |
| Engineering | [CAD](https://github.com/KitionAI/kition-cad) · [Scene](https://github.com/KitionAI/kition-scene) |
<!-- kition-family:end -->

## License

The code is Apache-2.0 ([LICENSE](LICENSE)). Each resource keeps its own license, linked in the tables
above: Droid Sans Fallback is Apache-2.0, every other font is the SIL Open Font License 1.1, and the
recordings are CC0 1.0.
