# AMIA 2026 poster: review draft (year-of-research layout)

**Updated 28 Nov 2026.** Restructured after Fabio's review of `fc438dc`: the two ComfyUI graph screenshots had taken over the lower third, and the poster showed four cases rather than the year's research. Nothing printed, sent, published or merged. No GitHub Actions.

**Repo and branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## What AMIA asks for

- **Size:** "The space provided for each poster is 3'Hx3'L." From *AMIA 2026 - Poster Session Information.pdf*, emailed to Fabio by Laura Rooney on 15 Nov 2026. The older website FAQ says 20 × 30 in up to 30 × 40 in; the 2026 sheet is the current one, so 36 × 36 in stands.
- **Display:** boards are provided, two posters per board, one shared six-foot table, no electricity. Posters come down the same day.
- **Content:** AMIA gives no rules on sections, word count or type size. The call says only that "information is summarized using texts and images", and the FAQ that "well-designed posters convey important points and ideas quickly". Its accessibility guidance for presenters asks for larger type, high contrast, no all-caps and little jargon.
- **Used here as a yardstick (not AMIA's):** 300–800 words, and roughly 40% figures, 20% text, 40% space (NYU Libraries, UC Davis poster guides).

## Layout

Fabio, 28 Nov: black-and-white colorization (*The General*) and faded color with a second copy (*Candy Candy*) are not used. Both were removed, with their stills.

- Header: title, name line, one-sentence summary that says this is a year of tests, and the rule.
- **A year of research, in four examples** (two rows of two):
  1. Faded color: *Counter Attack*, frame 74 (T182).
  2. A picture beyond repair: *El Tinterillo* stairs, frame 80 (Q47).
  3. Nitrate damage: *Fatty's Day Off*, frame 1962, with a bar for the 60.5% / 39.5% split.
  4. Missing frames: *Poison Pen*, window frame 31, with the 63-frame timeline.
- **How it's done** (full width): one *Counter Attack* frame in four real stills (scan, edge map with the chart, the model's frame, color on the scan), a text card for the whole-shot steps, then the single-frame ComfyUI graph at 6.2 in wide.
- **Closing band:** published openly (19 example records, 4 kits), what it takes, what is still open, QR and contact.

Dropped from `fc438dc`: the *El Tinterillo* graph screenshot, the second *Fatty's Day Off* row (frames 1944/1946), the separate "Next" list, and all-caps labels.

## Wording (28 Nov, second pass)

Fabio: the copy over-explained and did not sound like him. The "From the film / Generated" two-column boxes, the 60.5% / 39.5% bar, frame counts and the hardware list are gone. Each example now has one short paragraph, and the lines are his own where one exists:

- FIAT/IFTA slides: "Digital restoration was never about recovery. It was always about masking."; "working with the scan as it is"; "One good frame is a thumbnail. A restoration needs the whole shot to agree with itself."; "There is no free compute, even if you own the computer."; "none of it is one click. It takes patience, and a restorer to decide what is acceptable"; "what is generated is declared"; "The edges keep the model on the film".
- Abstract v3: "Whatever survives in the film is evidence. The models only fill what is lost."; "small archives and nonprofits can use them themselves".

Still impersonal, no first person, US spelling.

## Text and image balance (from `validation.json`)

| | `19d11845` | `fc438dc` | now |
| --- | --- | --- | --- |
| Words on the poster | 378 | 515 | about 559 |
| Image area | n/a | 39% | 34% |

The first two word counts are a plain HTML count; the current one is the build's own count of visible text. Smallest type is 18 pt (graph step badges); body text is 20–25 pt.

## Files

- `poster.html` → `poster-print.pdf` and `poster.pdf`: one page, 36 × 36 in (2592 × 2592 pt).
  - `poster-print.pdf` keeps the stills as exported. It is over the repo's 1 MiB guard, so it is ignored by Git and stays local.
  - `poster.pdf` is the committed review copy: the same page with stills resampled to 140 ppi.
- `poster-preview.png`: 1100 × 1100, rasterized from `poster.pdf`.
- `handout.html` → `handout.pdf`: unchanged. It still says "Four cases" and needs the same restructure once the poster is approved.
- Build: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium` (the tools are in `~/agent-work/amia-2026-tools`).
- `assets.json`: source path, SHA-256 and approval or publication record for every still.

## Stills

Cases 01–04 use the stills exported from the approved masters on JIMINU (see `assets.json`). The step stills come from this repository's own `docs/images_kebab/seapavaa2026/originals/fanji_garden/01–05`, already public on the website, resized to 940 px wide, with no new inference.

The graph screenshot is the one made on 27 Nov: a CPU-only ComfyUI 0.46.0 with no models loaded opened `docs/downloads/colour-recovery-single-frame/graphs/colour-recovery-single-frame-fp8mixed.json`; nothing was run. The numbered badges are HTML overlays.

## Effective print resolution (print copy)

| Still | Pixels | Print size (in) | ppi |
| --- | --- | --- | --- |
| `counter-source-074`, `counter-result-074` | 1360 × 1020 | 8.30 × 6.23 | 164 |
| `tint-source-080`, `tint-rebuilt-080` | 598 × 432 | 8.30 × 6.00 | **72** |
| `fdo-source-1962`, `fdo-healed-1962`, `fdo-mask-1962` | 1024 × 745 | 5.50 × 4.00 | 186 |
| `pp-held-031`, `pp-pose-031`, `pp-rebuilt-031` | 1100 × 803 | 5.50 × 4.01 | 200 |
| `step-1` to `step-4` | 940 × 705 | 5.15 × 3.86 | 183 |
| `graph-colour-single` | 1500 × 934 | 6.20 × 3.86 | 242 |

**Below 150 ppi:** only the *El Tinterillo* pair, at 72 ppi. Fabio asked on 27 Nov for it to fill its card like *Counter Attack*; the approved result exists only at 768 × 432. At 4 in wide it would reach 150 ppi.

For the FedEx copy, `fdo-*`, `pp-*` and the graph are still the q64–72 files made on 27 Nov to fit the old size limit. Re-export them from the masters before printing.

## Open questions for Fabio

1. *El Tinterillo*: keep it large at 72 ppi, or smaller and sharp? And its year, director or credit line.
2. The handout still follows the earlier layout and wording. Update it to match?

Resolved 27 Nov 2026 (Fabio): no further clearance needed for *Poison Pen* or *Fatty's Day Off*, including AMIA's online posting; the handout's QR links are final.
