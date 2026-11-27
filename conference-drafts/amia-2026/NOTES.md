# AMIA 2026 — final review draft (original 2×2 layout)

**Updated 27 Nov 2026.** Copy rewritten in the plain, impersonal voice of the FIAT/IFTA and SEAPAVAA material. The positioning (a more advanced follow-up to São Paulo, one repeatable pipeline instead of case-by-case work) shapes the content but is not stated on the poster or handout: no references to São Paulo, "updates", "new organization" or "updated criteria". Case names are plain: Faded Color, Color Through a Whole Shot, Damage and Missing Frames, Rebuilding a Lost Picture. Nothing printed, sent, published, or merged. No GitHub Actions.

**Repo & branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## Design system & layout

- **Palette (warm matte paper, semantic two-accent restraint):** warm paper ground `#F8F6F1`, deep darkroom charcoal `#14191F`, archival slate-blue `#234B6E` for surviving film evidence, and film-splice crimson `#C93B2B` strictly for model-inferred / generated regions.
- **Structure:** Asymmetric editorial masthead (title, byline, lede from the abstract + dark rule card) → legend bar (`Four cases, from faded color to lost picture`) → **2×2 Exhibition Gallery** of four real approved research cases → **3-column Lower Architecture** (4-step structured local pipeline + replicable ComfyUI kits | **Next — From single shots to whole reels**: Restoration Research Lab, repeatable whole-reel color, native healing & separate Diffusion Inpainting, Monochrome Colorization & separate Diffusion Upscaling | dark archival distinction card + 2.5 in QR block) → quiet archival footer.

## Files

- `poster.html` → `poster.pdf`: one page, **36 × 36 in / 2592 × 2592 pt**, `1,011,107` bytes (< 1 MiB). Print-ready actual size for FedEx Office matte paper.
- `poster-preview.png`: `1100 × 1100` PNG rasterized directly from `poster.pdf` (`942,258` bytes).
- `handout.html` → `handout.pdf`: one page, **US Letter / 612 × 792 pt**, `73,626` bytes, styled as a matched companion to the poster.
- `assets/fonts/`: OFL-licensed `Montserrat-700.ttf`, `Montserrat-800.ttf`, `Inter-400.ttf`, `Inter-600.ttf` (with `OFL-Montserrat.txt` and `OFL-Inter.txt`).
- Build command: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium`.
- `assets.json`: exact JIMINU master paths, SHA-256 hashes, native decoded dimensions, exported print dimensions, and approval records for all 11 JPEGs. Zero cropping, grading, retouching, or new AI inference (only Lanczos sizing from verified masters, plus the diagnostic `#C93B2B` repair-support tint on `fdo-mask-1962.jpg`).

## Four cases (27 Nov 2026, second revision)

Fabio asked to drop *Wong Rengifo* (not finished) and to avoid two faded-colour cases. He confirmed that everything cleared for FIAT/IFTA is cleared for AMIA, including the StudioCanal clips (permission email 28 Sep 2026; credit "Footage courtesy of STUDIOCANAL" required).

1. **01 Faded Color:** *Counter Attack* (1976), frame 74 — T182, approved 30 Sep 2026.
2. **02 Missing Frames:** *Poison Pen* (1939, StudioCanal) — PP-SYNTH-013 B (the talk's "PP013B"), gap-only Wan VACE fill on the UHD final-master-derived base, approved 22 Sep 2026 (Hub `d19e4028`). 63-frame window (DPX 20832–20894); gap = window frames 24–38 (15 frames), covered by holds in the restored master. The card shows frame 31 three ways: the restored master (frozen; identical to frame 23), the approved scan-coordinate pose skeleton actually given to the model (PP-MOTION-001 v3, `~/pp013_b/inputs/approved_pose.mp4`, mapped with the recorded inverse place-in `crop=768:432:0:72`, scale ×5), and the placed-in result (`~/pp013_b/out/place_in_B/PP013_place_in_B_R03_20832-20894_inverse.mov`, 3840 × 2160). Below them, a 63-cell timeline marks frames 24–38. Research test, not the StudioCanal master.
3. **03 Nitrate Damage:** *Fatty's Day Off* (1913, LAC / Dawson City) — FDO-HEAL-002 q1 r6, approved 24 Nov 2026: frame 1962 bloom + mask, frame 1946 rebuilt from 1944 and 1949, with intact frame 1944 shown beside it (from `plates_native.zip::plate_1944.png`).
4. **04 Rebuilding a Lost Picture:** *El Tinterillo* stairs — Q47, approved 26 Sep 2026, 624 frames at 768 × 432. Frame 80, shown as one large pair (frame 280 exported but not used). Source: `stairs_SOURCE_FG01_624f_768x432.mp4` (talk handoff) and the approved FFV1 master (`tinterillo_stairs_q47_seamblend_f0001_f0624_24fps_768x432_ffv1.mkv`, SHA-256 matches the approval record), collected from RESTORE3 onto JIMINU. Look references from ChatGPT Images, disclosed on the poster and handout.

*Unman, Wittering and Zigo* and *Wong Rengifo* were removed. Their JPEGs stay in `assets/` until Fabio approves the final poster.

## Effective print resolution (from validation.json)

| Asset | Exported px | Print size (in) | Effective PPI |
| --- | --- | --- | --- |
| `counter-source-074.jpg` | `1360 × 1020` | `8.31 × 6.24` | **163.6 ppi** |
| `counter-result-074.jpg` | `1360 × 1020` | `8.31 × 6.24` | **163.6 ppi** |
| `pp-held-031.jpg` | `1100 × 803` | `5.50 × 4.02` | **199.9 ppi** |
| `pp-pose-031.jpg` | `1100 × 803` | `5.50 × 4.02` | **199.9 ppi** |
| `pp-rebuilt-031.jpg` | `1100 × 803` | `5.50 × 4.02` | **199.9 ppi** |
| `fdo-source-1962.jpg` | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-healed-1962.jpg` | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-mask-1962.jpg` | `1024 × 745` | `5.50 × 4.00` | **186.1 ppi** |
| `fdo-source-1944.jpg` | `880 × 640` | `5.50 × 4.00` | **159.9 ppi** |
| `fdo-source-1946.jpg` | `880 × 640` | `5.50 × 4.00` | **159.9 ppi** |
| `fdo-rebuilt-1946.jpg` | `880 × 640` | `5.50 × 4.00` | **159.9 ppi** |
| `tint-source-080.jpg` | `598 × 432` | `8.31 × 6.01` | **71.9 ppi** |
| `tint-rebuilt-080.jpg` | `598 × 432` | `8.31 × 6.01` | **71.9 ppi** |

- **Below 150 ppi:** `tint-source-080.jpg` and `tint-rebuilt-080.jpg` at **71.9 ppi**. Fabio asked (27 Nov) for *El Tinterillo* to fill the card like *Counter Attack*; the approved result only exists at 768 × 432 (598 px wide after removing the film border), so it prints soft at this size by design. Everything else is 159.9 ppi or more.

## Open questions for Fabio before printing

1. *El Tinterillo*: year, director or credit line for the footer.

Resolved 27 Nov 2026 (Fabio): no further clearance needed for *Poison Pen* or *Fatty's Day Off*, including AMIA's online posting; the three handout QR links (repository, downloads, FIAT/IFTA talk page) are final.

## ComfyUI graph screenshots (27 Nov 2026)

The lower section shows two published graphs, unedited, as ComfyUI draws them: `docs/downloads/colour-recovery-single-frame/graphs/colour-recovery-single-frame-fp8mixed.json` (case 01) and `docs/downloads/upscaling-stairs/graphs/stairs_w1_h3_ref2va_ui.json` (case 04). There is no published *Poison Pen* graph, so none is shown for case 02.

How they were captured: a throwaway CPU-only ComfyUI 0.46.0 (commit `c450ed2`) in `~/agent-work/amia-comfy-render`, bound to 127.0.0.1:8199, opened each graph in Chromium at 2× scale. No models were loaded and nothing was run. Empty placeholder files with the exact model names, plus the kits' own inputs (`source.png`, `chart.png`, `control.png`, `w1_reference_*.png`, and `w1_source.mp4` from the `examples-2026-10` release), stopped ComfyUI from flagging missing files. Menus, the minimap and dialogs were hidden with CSS; the graph was fitted to the view, then cropped to its content. The numbered badges are HTML overlays, placed from ComfyUI's own group and node coordinates. Scripts: scratchpad `shoot2.py` and `labels.json` (not committed).

To keep `poster.pdf` under the repo's 1 MiB guard, graph and *Poison Pen* JPEGs are at q64–72 and `fdo-source-1944.jpg` at q66. For a FedEx print copy, rebuild outside Git from higher-quality exports.
