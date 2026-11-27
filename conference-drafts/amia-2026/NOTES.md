# AMIA 2026 — review-ready poster & handout draft

**Updated 27 Nov 2026** (supersedes the 15 Nov working draft `19d11845`). For Fabio’s final review before print/upload. No printing, email, AMIA upload, site deployment, Review Hub upload, or merge. No GitHub Actions. This directory stays outside the published site’s `docs/` root.

**Repo & branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## Files

- `poster.html` → `poster.pdf`: one page, **36 × 36 in / 2592 × 2592 pt**, `973,353` bytes (< 1 MiB). Print-ready actual size for FedEx Office matte paper.
- `poster-preview.png`: `1200 × 1200` PNG rasterized directly from `poster.pdf`.
- `handout.html` → `handout.pdf`: one page, **US Letter / 612 × 792 pt**, `68,447` bytes.
- Build command: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium` (using `requirements.txt` and Noto Sans). `urls.json` supplies QR destinations. `build.py` checks overflow, image loading, minimum poster text (`>= 24 pt`), exact PDF dimensions, and effective PPI of every raster still at print size.
- `assets.json`: exact master paths on JIMINU, SHA-256 hashes, native decoded dimensions, exported print dimensions, and approval records for all 10 JPEGs. Zero cropping, grading, retouching, or new AI inference (only Lanczos sizing from verified masters, plus the diagnostic support-mask overlay on `fdo-mask-1962.jpg`).

## What changed from commit `19d11845` (resolution of all 8 open points)

1. **Removed WORKING DRAFT stamps:** Removed from `poster.html`, `handout.html`, HTML `<title>` tags, and the handout footer. Added Omni William Penn and Poster Session II (`Fri 4 Dec · 12:00–2:00 PM`) to the header/footer.
2. **Added real damage & missing-frame healing example:** Replaced *El Tinterillo* Q47 on the poster with Fabio’s newly approved native-resolution local healing baseline **`FDO-HEAL-002 q1 r6`** (*Fatty’s Day Off*, Keystone, 1913; Library and Archives Canada / Dawson City collection, IDC 43802), approved 24 Nov 2026 (Hub `c6228d37`, rev 1, zero annotations). Demonstrates both partial-frame nitrate bloom healing + exact pixel-level provenance mask (exposure `1962`: `60.5%` bit-identical scan pixels kept, `39.5%` generated) and missing-frame reconstruction from surrounding exposures (exposure `1946`: `99.9%` whiteout rebuilt locally from neighbors `1944` & `1949`).
3. **Resolved ChatGPT Images / “Local” tension:** Because *Fatty’s Day Off* (`FDO-HEAL-002`) ran end-to-end on local open-weight models (Qwen Image Edit 2511 + Wan 2.1 VACE 14B via ComfyUI/CWC), **every visual on the poster is now 100% local**. Full reconstruction remains explained in text on both the poster and handout as a separate editorial choice. (Open question to Fabio: confirm keeping *El Tinterillo* off the poster vs. re-adding it as a smaller third example with its cloud-reference and `768 × 432` caveats.)
4. **Replaced internal jargon with plain language:** Removed `T182`, `Q47`, `H3 + Fun ControlNet`, `Temporal CbCr`, `luma`/`chroma`, and `Hard Canny` from poster and handout copy, replacing them with plain archival descriptions (original brightness/grain vs. inferred color, crisp edge outlines from the scan, open-weight video model, lightweight per-shot color-matching model). Internal run IDs remain only here and in `assets.json`.
5. **Standardized to US spelling:** Converted all `colour` / `colourization` / `rasterised` spellings to US English (`color`, `colorization`, `rasterized`) across `poster.html` and `handout.html` to match the submitted v3 abstract and AMIA.
6. **Cleaned handout voice and code-link placeholder:** Changed `"What I am trying to do"` to `"Scope and goal"` (neutral, impersonal voice throughout both documents — zero first-person pronouns). Removed the dashed `"PUBLIC CODE URLS TO CONFIRM"` placeholder; kept the three verified public QR links (public repository, downloadable kits, São Paulo talk companion) and flagged whether any private pillar repo will be opened before 4 Dec.
7. **Re-exported stills above 150 ppi:** Re-exported *Counter Attack* directly from the verified `1920 × 1440` masters (`1344 × 1008` → **`199.1 ppi`** at `6.75 × 5.06 in`) and *Fatty’s Day Off* directly from the verified `1408 × 1024` native frames (`1122 × 816` → **`170.9 ppi`** at `6.57 × 4.78 in`). Zero stills fall below 150 ppi while `poster.pdf` remains below the repository’s 1 MiB guard (`973,353` bytes). *(If Fabio wants an even larger local FedEx upload copy outside Git, the same build script can render from native `1920 × 1440` / `1408 × 1024` frames at `284 ppi` / `214 ppi`, producing a ~1.48 MiB PDF.)*
8. **Exact name line:** Set poster byline to `Fabio P. Bedoya Huerta · Independent research in film restoration` verbatim; placed `info@fabiocolor.com` in the bottom contact band.

## Still provenance and effective print resolution

| Asset | Work & frame | Master source | Exported px | Print size (in) | Effective PPI | Approval |
| --- | --- | --- | --- | --- | --- | --- |
| `counter-source-074.jpg` | *Counter Attack* (1976), f74 scan | `1920 × 1440` PNG | `1344 × 1008` | `6.75 × 5.06` | **199.1 ppi** | T182, 30 Sep 2026 |
| `counter-result-074.jpg` | *Counter Attack* (1976), f74 color | `1920 × 1440` MKV | `1344 × 1008` | `6.75 × 5.06` | **199.1 ppi** | T182, 30 Sep 2026 |
| `counter-source-112.jpg` | *Counter Attack* (1976), f112 scan | `1920 × 1440` PNG | `1344 × 1008` | `6.75 × 5.06` | **199.1 ppi** | T182, 30 Sep 2026 |
| `counter-result-112.jpg` | *Counter Attack* (1976), f112 color | `1920 × 1440` MKV | `1344 × 1008` | `6.75 × 5.06` | **199.1 ppi** | T182, 30 Sep 2026 |
| `fdo-source-1962.jpg` | *Fatty’s Day Off* (1913), exp 1962 scan | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |
| `fdo-healed-1962.jpg` | *Fatty’s Day Off* (1913), exp 1962 healed | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |
| `fdo-mask-1962.jpg` | *Fatty’s Day Off* (1913), exp 1962 mask overlay | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |
| `fdo-neighbor-1944.jpg` | *Fatty’s Day Off* (1913), exp 1944 neighbor | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |
| `fdo-source-1946.jpg` | *Fatty’s Day Off* (1913), exp 1946 whiteout | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |
| `fdo-rebuilt-1946.jpg` | *Fatty’s Day Off* (1913), exp 1946 rebuilt | `1408 × 1024` PNG | `1122 × 816` | `6.57 × 4.78` | **170.9 ppi** | FDO-HEAL-002 q1 r6, 24 Nov 2026 |

**Omitted by policy:** StudioCanal / client footage (*Poison Pen*, *For Better, For Worse*, *Knockabout*), *Knights of the Trail* (view-only permission), *Mission Kill*, Prelinger B&W colorizations.

## Open questions for Fabio before printing

1. **LAC exhibition clearance for *Fatty’s Day Off* (1913):** Although the 1913 US Keystone film is public domain by publication date and `FDO-HEAL-002 q1 r6` is approved for research, the research record keeps public exhibition clearance of the Library and Archives Canada copy separate. Confirm it is cleared for the printed poster and AMIA’s public online PNG posting.
2. ***El Tinterillo* off the poster:** Confirm keeping *El Tinterillo* off the poster so every poster image is 100% local and `≥ 170 ppi`, or say if it should return as a smaller third example with its ChatGPT Images and `768 × 432` caveats.
3. **Public code links on the handout:** The four pillar research repositories remain private on GitHub; the handout currently links only to the three live public resources (public workflow repo, download kits, São Paulo talk). Confirm whether those three links are final or if another repository will be made public before 4 Dec.
4. **Contact email & print file size:** Confirm keeping `info@fabiocolor.com` in the bottom closing band (while the top byline matches `Fabio P. Bedoya Huerta · Independent research in film restoration` verbatim), and whether you want a separate uncompressed ~1.5 MiB FedEx-upload PDF built from the full `1920 × 1440` / `1408 × 1024` frames (`284 / 214 ppi`) outside Git.
