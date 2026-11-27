# AMIA 2026 — final review draft (FIAT/IFTA design system)

**Updated 27 Nov 2026.** Redesigned from scratch using the FIAT/IFTA São Paulo poster's design language (warm archival paper `#F4EEE4`, near-black ink `#1D1918`, vermilion-orange `#FF4A1A` / `#C8380E`, `Montserrat 800/700` + `Inter 600/400`, top/bottom edge bands, split ink/orange provenance bars, 4-step process strip, hatched archival record table, and vertical roadmap with orange diamond gates). Nothing printed, sent, published, or merged. No GitHub Actions.

**Repo & branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## Files

- `poster.html` → `poster.pdf`: one page, **36 × 36 in / 2592 × 2592 pt**, `992,180` bytes (< 1 MiB). Print-ready actual size for FedEx Office matte paper.
- `poster-preview.png`: `1200 × 1200` PNG rasterized directly from `poster.pdf` (`867,890` bytes).
- `handout.html` → `handout.pdf`: one page, **US Letter / 612 × 792 pt**, `78,092` bytes, styled as a matched companion to the poster.
- `assets/fonts/`: OFL-licensed `Montserrat-700.ttf`, `Montserrat-800.ttf`, `Inter-400.ttf`, `Inter-600.ttf` (with `OFL-Montserrat.txt` and `OFL-Inter.txt`) from the FIAT/IFTA poster package.
- Build command: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium`.
- `assets.json`: exact JIMINU master paths, SHA-256 hashes, native decoded dimensions, exported print dimensions, and approval records for all 11 JPEGs. Zero cropping, grading, retouching, or new AI inference (only Lanczos sizing from verified masters, plus the diagnostic `#FF4A1A` repair-support tint on `fdo-mask-1962.jpg`).

## Four real showcase cases (current state of research, 27 Nov 2026)

1. **Selective damage & missing-frame healing (hero strip, 100% local):** *Fatty's Day Off* (Keystone, 1913; Library and Archives Canada / Dawson City collection, IDC 43802) — **`FDO-HEAL-002 q1 r6`** approved 24 Nov 2026 (Hub `c6228d37`, native `1408 × 1024`, Qwen Image Edit 2511 + 3-pass Wan 2.1 VACE 14B). Shows both partial-frame nitrate bloom + exact orange pixel-record mask (exposure `1962`: `60.5%` bit-identical original pixels kept, `39.5%` generated) and missing-frame whiteout rebuilt from surrounding exposures (`1946`: `99.9%` lost, bridged from `1944` & `1949`).
2. **Faded color recovery without a reference (100% local):** *Counter Attack* (1976), crowd pan frame 74 — **`T182`** approved 30 Sep 2026 (`1920 × 1440` master). Rebuilt locally on original scan brightness, grain, and detail.
3. **Shot-level color propagation (100% local):** *Unman, Wittering and Zigo* (1971), choir pan frame 120 (archive.org 35mm trailer reel, `2048 × 1556` master, shown at FIAT/IFTA 2026). Lightweight per-shot model trained locally in ~90 seconds carries stained glass and skin tones across the pan on original brightness.
4. **Full reconstruction (total-loss footage, declared separately):** *Wong Rengifo* 16mm riverbank crowd, frame `k=100` — **`WONGR01-FR-001 r25`** (`960 × 768` DPX quality pass, `approved_with_notes` 25 Nov 2026, Hub `d375c97c`, zero annotations on the second half `k=76..128`). Explicitly labeled as reconstruction; transparently notes that the look reference still used a cloud image model while the video pass ran locally.

**Where this is going next (vertical roadmap):**
1. Full-reel color generalization (scenes, reels, and whole films; raw faded and pre-balanced sources).
2. Native-resolution healing and two-stage tear reconstruction with film-true cadence.
3. Stock-informed monochrome colorization (15 public-domain 1920s shots tested, including *The General*).
4. **Restoration Research Lab** — one open, local-first desktop workstation harness bringing timeline layer stacks, an AI assistant, ComfyUI execution, and human review gates together in-house.

## Still provenance and effective print resolution

| Asset | Work & frame | Master source | Exported px | Print size (in) | Effective PPI |
| --- | --- | --- | --- | --- | --- |
| `fdo-source-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 scan | `1408 × 1024` PNG | `1122 × 816` | `6.68 × 4.86` | **168.0 ppi** |
| `fdo-healed-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 healed | `1408 × 1024` PNG | `1122 × 816` | `6.68 × 4.86` | **168.0 ppi** |
| `fdo-mask-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 mask overlay | `1408 × 1024` PNG | `1122 × 816` | `6.68 × 4.86` | **168.0 ppi** |
| `fdo-source-1946.jpg` | *Fatty's Day Off* (1913), exp 1946 whiteout | `1408 × 1024` PNG | `1122 × 816` | `6.70 × 4.87` | **167.5 ppi** |
| `fdo-rebuilt-1946.jpg` | *Fatty's Day Off* (1913), exp 1946 rebuilt | `1408 × 1024` PNG | `1122 × 816` | `6.70 × 4.87` | **167.5 ppi** |
| `counter-source-074.jpg` | *Counter Attack* (1976), f74 scan | `1920 × 1440` PNG | `1080 × 810` | `5.51 × 4.13` | **195.9 ppi** |
| `counter-result-074.jpg` | *Counter Attack* (1976), f74 color | `1920 × 1440` MKV | `1080 × 810` | `5.51 × 4.13` | **195.9 ppi** |
| `unman-source-120.jpg` | *Unman, Wittering and Zigo* (1971), f120 scan | `2048 × 1556` PNG | `1080 × 820` | `5.51 × 4.18` | **195.9 ppi** |
| `unman-result-120.jpg` | *Unman, Wittering and Zigo* (1971), f120 color | `2048 × 1556` MP4 | `1080 × 820` | `5.51 × 4.18` | **195.9 ppi** |
| `wong-source-100.jpg` | *Wong Rengifo* 16mm crowd, f100 scan | `960 × 768` MP4 | `960 × 768` | `5.51 × 4.41` | **174.2 ppi** |
| `wong-rebuilt-100.jpg` | *Wong Rengifo* 16mm crowd, f100 rebuilt | `960 × 768` MP4 | `960 × 768` | `5.51 × 4.41` | **174.2 ppi** |

- **Stills below 150 ppi:** None (`0`).
- **Omitted by policy:** StudioCanal / client footage (*Poison Pen*, *For Better, For Worse*, *Knockabout*), *Knights of the Trail* (view-only permission), *Mission Kill*, Prelinger B&W colorizations.

## Open questions for Fabio before printing

1. **LAC exhibition clearance for *Fatty's Day Off* (1913):** Confirm the Library and Archives Canada / Dawson City copy (1913 US public domain by date) is cleared for the printed poster and AMIA's public online PNG posting.
2. **Keep *Wong Rengifo* riverbank crowd (`r25`) as Case 4?** Confirm keeping `WONGR01-FR-001 r25` frame `k=100` (with its disclosed cloud look-reference note) to showcase Full Reconstruction at `174 ppi`, or say if you prefer swapping Case 4 to *The General* (1926, 100% local monochrome colorization) so all four visual cases are 100% local end-to-end.
3. **Handout public code links:** The four pillar research repositories remain private on GitHub; confirm the three current public QR links (`experimental-film-restoration-ml`, `/downloads/`, `/fiat-ifta-2026-companion/`) are final.
4. **Contact email & optional native-res local PDF:** Confirm keeping `info@fabiocolor.com` in the bottom QR block (with exact byline `Fabio P. Bedoya Huerta · Independent research in film restoration` at top), and whether you want an uncompressed local-only FedEx PDF exported outside Git using full unresized masters.
