# AMIA 2026 — final review draft (post-São Paulo update, original 2×2 layout)

**Updated 27 Nov 2026.** Framed explicitly as a two-month update and more advanced follow-up to the FIAT/IFTA São Paulo presentation (8 Oct 2026), presenting the project's **new organization** (classified by surviving film evidence, not model name), **updated criteria** (a demonstrated shot ≠ a repeatable default; full-size motion review + provenance), and the shift from case-by-case experiments toward **one complete, repeatable pipeline** (reproducible ComfyUI kits today → **Restoration Research Lab** open desktop harness). Uses an original 36 × 36 in square-native layout that keeps the FIAT/IFTA poster's design *principles* without copying its template. Nothing printed, sent, published, or merged. No GitHub Actions.

**Repo & branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## Design system & layout

- **Palette (warm matte paper, semantic two-accent restraint):** warm paper ground `#F8F6F1`, deep darkroom charcoal `#14191F`, archival slate-blue `#234B6E` for surviving film evidence, and film-splice crimson `#C93B2B` strictly for model-inferred / generated regions.
- **Structure:** Asymmetric editorial masthead (title, byline, São Paulo follow-up lede + dark updated-criteria card) → semantic legend bar (`New Project Organization · Classified by Surviving Film Evidence`) → **2×2 Exhibition Gallery** of four real approved research cases → **3-column Lower Architecture** (4-step structured local pipeline + replicable ComfyUI kits | **Beyond Case-by-Case**: Restoration Research Lab, repeatable whole-reel color, native healing & separate Diffusion Inpainting, Monochrome Colorization & separate Diffusion Upscaling | dark archival distinction card + 2.5 in QR block) → quiet archival footer.

## Files

- `poster.html` → `poster.pdf`: one page, **36 × 36 in / 2592 × 2592 pt**, `1,011,107` bytes (< 1 MiB). Print-ready actual size for FedEx Office matte paper.
- `poster-preview.png`: `1100 × 1100` PNG rasterized directly from `poster.pdf` (`942,258` bytes).
- `handout.html` → `handout.pdf`: one page, **US Letter / 612 × 792 pt**, `73,626` bytes, styled as a matched companion to the poster.
- `assets/fonts/`: OFL-licensed `Montserrat-700.ttf`, `Montserrat-800.ttf`, `Inter-400.ttf`, `Inter-600.ttf` (with `OFL-Montserrat.txt` and `OFL-Inter.txt`).
- Build command: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium`.
- `assets.json`: exact JIMINU master paths, SHA-256 hashes, native decoded dimensions, exported print dimensions, and approval records for all 11 JPEGs. Zero cropping, grading, retouching, or new AI inference (only Lanczos sizing from verified masters, plus the diagnostic `#C93B2B` repair-support tint on `fdo-mask-1962.jpg`).

## Four real showcase cases (current state of research, 27 Nov 2026)

1. **01 Faded Color Recovery (100% local):** *Counter Attack* (1976), 35mm crowd pan frame 74 — **`T182`** approved 30 Sep 2026 (`1920 × 1440` master). Rebuilt locally on original scan brightness, grain, and detail without a color reference.
2. **02 Shot-Level Color Propagation (100% local):** *Unman, Wittering and Zigo* (1971), choir pan frame 120 (archive.org 35mm trailer reel, `2048 × 1556` master, shown at FIAT/IFTA 2026). Lightweight per-shot model trained locally in ~90 seconds carries stained glass and skin tones across the pan on original brightness.
3. **03 Damage & Missing-Frame Healing (100% local):** *Fatty's Day Off* (Keystone, 1913; Library and Archives Canada / Dawson City collection, IDC 43802) — **`FDO-HEAL-002 q1 r6`** approved 24 Nov 2026 (Hub `c6228d37`, native `1408 × 1024`, Qwen Image Edit 2511 + 3-pass Wan 2.1 VACE 14B). Shows both partial-frame nitrate bloom + exact crimson pixel-record mask (exposure `1962`: `60.5%` bit-identical original pixels kept, `39.5%` generated) and missing-frame whiteout rebuilt from surrounding exposures (`1946`: `99.9%` lost, bridged from `1944` & `1949`).
4. **04 Full Reconstruction (total-loss footage, declared separately):** *Wong Rengifo* 16mm riverbank crowd, frame `k=100` — **`WONGR01-FR-001 r25`** (`960 × 768` DPX quality pass, `approved_with_notes` 25 Nov 2026, Hub `d375c97c`, zero annotations on `k=76..128`). Explicitly separated from recovery; transparently notes that the look reference still used a cloud image model while the video pass ran locally.

**Where this is going next (4-part roadmap):**
1. Full-reel color generalization across scenes and reels (raw faded and pre-balanced sources).
2. Native-resolution healing and two-stage tear reconstruction with film-true cadence beyond ~10-second windows.
3. Stock-informed monochrome colorization (15 public-domain 1920s shots tested, including *The General*).
4. **Restoration Research Lab** — one open, local-first desktop workstation harness (in active development) combining timeline layer stacks, an AI assistant, ComfyUI execution, and human review gates.

## Still provenance and effective print resolution

| Asset | Work & frame | Master source | Exported px | Print size (in) | Effective PPI |
| --- | --- | --- | --- | --- | --- |
| `counter-source-074.jpg` | *Counter Attack* (1976), f74 scan | `1920 × 1440` PNG | `1360 × 1020` | `8.31 × 6.24` | **163.6 ppi** |
| `counter-result-074.jpg` | *Counter Attack* (1976), f74 color | `1920 × 1440` MKV | `1360 × 1020` | `8.31 × 6.24` | **163.6 ppi** |
| `unman-source-120.jpg` | *Unman, Wittering and Zigo* (1971), f120 scan | `2048 × 1556` PNG | `1360 × 1033` | `8.31 × 6.32` | **163.6 ppi** |
| `unman-result-120.jpg` | *Unman, Wittering and Zigo* (1971), f120 color | `2048 × 1556` MP4 | `1360 × 1033` | `8.31 × 6.32` | **163.6 ppi** |
| `fdo-source-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 scan | `1408 × 1024` PNG | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-healed-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 healed | `1408 × 1024` PNG | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-mask-1962.jpg` | *Fatty's Day Off* (1913), exp 1962 mask overlay | `1408 × 1024` PNG | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-source-1946.jpg` | *Fatty's Day Off* (1913), exp 1946 whiteout | `1408 × 1024` PNG | `880 × 640` | `4.03 × 2.93` | **218.4 ppi** |
| `fdo-rebuilt-1946.jpg` | *Fatty's Day Off* (1913), exp 1946 rebuilt | `1408 × 1024` PNG | `880 × 640` | `4.03 × 2.93` | **218.4 ppi** |
| `wong-source-100.jpg` | *Wong Rengifo* 16mm crowd, f100 scan | `960 × 768` MP4 | `960 × 768` | `6.00 × 4.80` | **160.1 ppi** |
| `wong-rebuilt-100.jpg` | *Wong Rengifo* 16mm crowd, f100 rebuilt | `960 × 768` MP4 | `960 × 768` | `6.00 × 4.80` | **160.1 ppi** |

- **Stills below 150 ppi:** None (`0`).
- **Omitted by policy:** StudioCanal / client footage (*Poison Pen*, *For Better, For Worse*, *Knockabout*), *Knights of the Trail* (view-only permission), *Mission Kill*, Prelinger B&W colorizations.

## Open questions for Fabio before printing

1. **LAC exhibition clearance for *Fatty's Day Off* (1913):** Confirm the Library and Archives Canada / Dawson City copy (1913 US public domain by date) is cleared for the printed poster and AMIA's public online PNG posting.
2. **Keep *Wong Rengifo* riverbank crowd (`r25`) as Case 04?** Confirm keeping `WONGR01-FR-001 r25` frame `k=100` (with its disclosed cloud look-reference note) to showcase Full Reconstruction at `160.1 ppi`, or say if you prefer swapping Case 04 to *The General* (1926, 100% local monochrome colorization) so all four visual cases are 100% local end-to-end.
3. **Handout public code links:** The four pillar research repositories remain private on GitHub; confirm the three current public QR links (`experimental-film-restoration-ml`, `/downloads/`, `/fiat-ifta-2026-companion/`) are final.
4. **Contact email & optional native-res local PDF:** Confirm keeping `info@fabiocolor.com` in the bottom QR block (with exact byline `Fabio P. Bedoya Huerta · Independent research in film restoration` at top), and whether you want an uncompressed local-only FedEx PDF exported outside Git using full unresized masters.
