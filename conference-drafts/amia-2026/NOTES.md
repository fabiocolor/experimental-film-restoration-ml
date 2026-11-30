# AMIA 2026 poster and handout (process layout)

**Poster approved by Fabio on 29 Nov 2026 at `20beac2`.** The handout was rebuilt to match it the same day and is waiting for his review.

**Updated 29 Nov 2026.** Rebuilt after Fabio's review of `68937a3`, adjusted after his review of `3eab998`, then renamed after his note on `90003b2`. Nothing printed, sent, published or merged. No GitHub Actions.

**Repo and branch:** `fabiocolor/experimental-film-restoration-ml`, branch `drafts/amia-2026-poster-handout` (PR #21).

## What changed on 29 Nov, and why

Fabio's notes on `68937a3`:

1. The session and venue line at the top is useless information. **Removed.**
2. The "From the film / Generated" legend and the color-coded captions over-explain. **Removed.**
3. The color chart was so small it looked like a mistake. **It is now a full tile.**
4. The "whole shot" text box and the small graph did not represent the real work in ComfyUI. **Replaced** by the real whole-shot steps and by his own ComfyUI screenshot taken after a run.
5. The design felt "overly AI". **Restyled** on his FIAT/IFTA deck: white page, blue heading tabs and rules, stills on black, one sans-serif (Inter). The dark cards, numbered badges, crimson accents and Montserrat are gone.
6. The wording should follow his talks and the `fabio-voice` skill. **The copy is his slide and abstract lines**, shortened, with US spelling.
7. Since the laptop will play the before and after, the poster should show the processes instead. **The four before/after examples became five process rows.**

**First person.** Three lines kept "I", "my" and "us" from his slides until the fifth pass. He asked for a neutral voice on the poster, so they are gone (see below).

## Second pass, 29 Nov (his notes on `3eab998`)

1. "Open AI models" read like OpenAI, the company. **Now "open-weight models".**
2. The ComfyUI graph is not needed. **Removed.** The nitrate and gap rows now have five stills each, like the others.
3. The edge maps were too faint to show the control at work. **The lines are thickened for print** (a max filter on the real control images; the geometry is unchanged).
4. The rights and "research tests" disclosure in the footer is not needed. **Removed.** The sources line stays, because STUDIOCANAL requires its credit.
5. *Counter Attack* should not carry two rows. **Row 1 is now *Reptilicus* (1961)**, the published single-frame example with the color chart.
6. The colors should be AMIA's. **Taken from AMIA's own 2026 poster sheet** (the PDF Laura Rooney emailed on 15 Nov): heading red-orange `#CC3C20` for the tabs and rules, and a strip across the top in its banner colors: yellow `#F9BF36`, indigo `#240C54`, violet `#5907A7`, magenta `#D33E86`, orange `#F59441`. His AMIA 2024 deck (white page, orange underlines) is the same family. AMIA's logo and banner artwork are not used.

## Third pass, 29 Nov (his note on `90003b2`)

"Diffusion upscaling" is a retired name for the *El Tinterillo* work, and the other rows carried generic names. **Each row now carries its current project name**, as recorded in `docs/project-names.md` (23 Oct 2026):

| Row | Was | Now |
| --- | --- | --- |
| 1 | Color recovery: one frame | Faded Color Recovery: one frame |
| 2 | Color recovery: the whole shot | Faded Color Recovery: the whole shot (the text now names Temporal CbCr) |
| 3 | Diffusion upscaling | Diffusion Full Reconstruction |
| 4 | Reconstruction of nitrate damage | Diffusion Healing: nitrate decay |
| 5 | Reconstruction of a 15-frame gap | Diffusion Healing: a 15-frame gap |

"Next" now says "the healed and reconstructed shots". Fabio said "diffusion for reconstruction"; the repo's recorded name is "Diffusion Full Reconstruction", so that is what the poster uses.

## Fourth pass, 29 Nov (his notes on `91e8494`)

1. The line "The before and after of each shot plays on the laptop." is over-explanation. **Removed.**
2. The gap tile showed the held frame from the restored master. To show the gap itself, **it is now a black frame**, labelled "The gap: 15 missing frames". `pp-held-031.jpg` is no longer on the poster.

## Fifth pass, 29 Nov (his note on `23a4ab5`)

The opening paragraph should sound neutral on a poster, not like him speaking, and "a year of my tests" does not belong there. **The poster now has no first person**: the paragraph ends "Open-weight models make it possible to approach problems that were not technically or financially feasible before. They work with the scan as it is, as one pipeline on a local machine.", and row 1 says "the first step is to create one".

## Handout, rebuilt 29 Nov after the poster was approved

The 27 Nov handout still had everything Fabio removed from the poster: the session and venue line (twice), "Open AI models", generic case names, the rights disclosure, and the old colors and fonts. **It is now the approved poster on one Letter page**, with no new wording:

- The same title, name line, rule and opening paragraph.
- The same five process rows, with the same text, names, models and stills. Each still prints 0.87 in wide.
- The same "What worked", "What still needs to improve" and "Next".
- "Published openly" with QR links and his email (three QRs at first; one since the second pass below).
- The same sources line, with the STUDIOCANAL credit.

Smallest type is 6.5 pt (still labels and the sources line); body text is 7.6 pt. `handout.pdf` is the print copy: its stills are resampled to 300 ppi at printed size, and the file is about 0.55 MB.

## Handout, second pass 29 Nov: one QR, and a tri-fold option

Fabio's notes on the one-page handout: one QR is enough, and a tri-fold could carry more if the cost is low.

- **One QR.** Both versions now carry only the site QR, the same one as the poster.
- **`handout.html` (one page)** keeps the approved poster text only. The QR sits in the closing row, as on the poster.
- **`brochure.html` (tri-fold)** is Letter landscape, two sides, folded in three. Its first version repeated the poster; see the third pass below.

## Handout, third pass 29 Nov: the tri-fold stops repeating the poster

Fabio's notes on the first tri-fold:

1. License information means nothing to most people. **Removed.**
2. Whether something has been tested privately is not for print. **The Comfy Cloud line is removed.**
3. "So small archives and nonprofits can use them themselves" over-explains. **Removed** from the tri-fold and the one-page handout. The approved poster still has it.
4. The flap repeated the poster and the talk word for word. **Rewritten from his site**, which is how he writes about the research online.
5. The inside repeated the poster's examples. **It now shows results, not processes, with examples the poster does not use.**

What the tri-fold is now:

- **Cover:** title, name line, the rule, and the *Counter Attack* waterfront as faded scan and recovered color.
- **Inside flap:** three short paragraphs from the site's home page, and the *Obsession* ballroom.
- **Inside, two blocks to a panel:** Faded Color Recovery (*Counter Attack* quarry, *Juggernaut* trailer), Temporal CbCr (*Candy Candy*), Diffusion Healing (*Fatty's Day Off*, frame 1948, not shown before), Diffusion Full Reconstruction (Wong flute players, *El Tinterillo* shot FG02), Black-and-White Colorization (*The General*, two shots), and "Where things stand".
- **Back:** "Run it yourself" (three hardware lines), the QR, and the sources line.

**Where the text comes from.** The area paragraphs are the ones on the site's home page (`docs/index.md`), with US spelling. "Where things stand" and the hardware lines are from `docs/research-status.md`. One clause was changed: the site says "for the archives that can't afford the commercial route"; the flap says "for film restoration", because of note 3.

**Stills.** All `ex-*` files are copies of stills already published on the site (`docs/images_kebab/examples`); the two *The General* pairs have the black side bars cropped. `fdo-source-1948` and `fdo-rebuilt-1948` are a new frame from the same approved *Fatty's Day Off* test. *Poison Pen* is not on the tri-fold, so it carries no STUDIOCANAL credit. (Superseded by the fourth pass below: *Knights of the Trail* is now used, and the *Fatty's Day Off* frame is gone.)

**Cost, checked 29 Nov.** FedEx's brochure page lists 50 brochures at about $47 to $53. Third-party guides put a single-sided color Letter copy at about $0.60 to $0.80. No official per-copy list was found, so confirm on the order page. FedEx prints uploaded brochure files with a small margin, not to the edge; both layouts keep 0.3 in or more clear on every side.

**Two things left as they were, for Fabio to decide:**

- The approved poster still says "so small archives and nonprofits can use them themselves".
- The site's home page and "Where things stand" page still say the Comfy Cloud run is planned and not yet tested.

## Handout, fourth pass 29 Nov: his second notes on the tri-fold, then a council review

Fabio's notes on `e9fb5fb`, and what changed:

1. **Flap opener** ("Independent research, done alongside commercial restoration work…") did not say anything a reader needs. **Replaced.** The flap now expands the poster's argument in two blocks, "What is new" and "The risk, and the rule", in the poster's neutral tone, with facts from the site.
2. **"Run it yourself" wasted space and was boring.** **Rebuilt** as five numbered steps for the single-frame kit, with the kit's three inputs and its result as stills. The kit's test frame is now also the cover frame (*Counter Attack*, waterfront, frame 7).
3. **Diffusion Healing needed a film that is not on the poster.** Fabio chose *Knights of the Trail* (frame 826, "Courtesy of the George Eastman Museum"), lifting his earlier exclusion for the tri-fold only. *Fatty's Day Off* is no longer on the tri-fold.
4. **Colorization must read as an informed guess, not a recovery.** **Reworded:** nothing is recovered, every color is an informed guess, the stock narrows which colors are plausible.
5. **"There is no free compute…"** works as a talking point, not in print. **Removed** from the tri-fold (the approved poster keeps its own version).
6. **Blank areas inside the panels.** **Closed:** spare space is shared between the blocks of each panel, and "Where things stand" gained two points from the site (small faces and lips; fast, thin movement).

**Council (one pass, on `265a243`).** Gemini 4 Neon and GPT-6.2 Astra each judged the tri-fold "mostly" a good representation of the research and "mostly" a good companion to the poster. Corrections applied after checking them against the site:

- *Candy Candy* was learned in CopyCat in Nuke, not by the 90-second adapter; the caption now says so (both reviewers).
- *El Tinterillo* FG02 was rebuilt from the print, the telecine and one look reference; caption and sources line now say so.
- Back panel: 32 GB of RAM, "on a recent card", Python for whole shots, and "on an RTX 5090" for the 20 to 45 minutes.
- Flap text is the same size as the other panels; the sources line is 7 pt and darker.

Left for Fabio (judgment, not error):

- "put back what was actually lost" on the flap (his own site sentence) reads to one reviewer as claiming generated picture is the original.
- The cover rule and "None of it is one click" repeat the poster.
- Balanced-source recovery (*Folgers*) is absent; *Juggernaut* prints dark. One reviewer would swap them.
- Both colorization pairs are *The General*; one could be another 1920s title.
- One reviewer wanted "The picture is untouched" cut from colorization. The record for *The General* says the source brightness was kept exactly, so it is true for the stills shown, though the site notes the stock-response route can change brightness.
- The edge-map still is mostly black at this size.

## Handout, fifth pass 30 Nov: his third notes on the tri-fold (wording)

Fabio's notes on `4527340`, and what changed. He also said the phrasing "doesn't really convey the same voice that I have in my research, not in my repos", so the new wording comes from his FIAT/IFTA 2026 talk script, not from the site.

1. **Flap claimed recovery** ("put back what was actually lost"). His point: the models make an educated guess based on references to the film; it is not a recovery in the true sense. **Rewritten** under "An educated guess, not a recovery": the usual tools mask, and these models do not recover either.
2. **"The risk, and the rule"** (title and paragraph) did not say what he wants to say and was not his voice. **Replaced** by "Keep the surviving picture", built from his talk lines (the models want to change everything; color goes on the scan's own brightness so the grain and the dirt stay; generated picture stays inside the damage).
3. **"Nothing is automatic"** is not true as written. His point: there is always a human in the loop and it needs care and supervision, but once set up it works well on its own. **Reworded** that way.
4. **Diffusion Healing named Phoenix and DIAMANT.** No other restoration software is to be named. **Replaced** by "Optical flow can bridge two or three missing frames".
5. **Diffusion Full Reconstruction:** the synthetic look is an artifact of the current open-weight models, not a fixed property. **Reworded** that way; later models may get closer to the film.
6. **Colorization:** information right, wording not his. **Reworded** with a concrete case (orthochromatic stock almost blind to red) and "up to a point".

Also changed, not marked by him: "None of it is one click…" in "Where things stand" repeated the poster and sat badly beside note 3, so it is now the cost in time (keep 50 frames of a 200-frame run). The line about tools interpolating two or three frames moved from the flap to Diffusion Healing.

Not changed: the stills. The council's suggested swaps (*Folgers* for *Juggernaut*, a second 1920s title for one *The General* pair) are still open. The approved poster and the public site keep their own wording, including the site's "put back what was actually lost", "Nothing is automatic" and "Phoenix or DIAMANT".

## Handouts, sixth pass 30 Nov: repo and research wording

Fabio asked to rewrite the handouts (`brochure.html` and `handout.html` — leaving the approved `poster.html` untouched) in the wording used across the repositories and research (`luma`, `chroma`, `synthetic reference`, `teacher frames`, `Temporal CbCr`, `Canny edge map`, `optical flow`, `provenance`, `human-in-the-loop`, `orthochromatic`/`panchromatic` spectral responses), removing the choppy, hyper-literal phrasing and over-explanations from pass 5 while keeping all factual corrections from 29–30 Nov (educated guess/inference rather than recovery, human-in-the-loop rather than "nothing is automatic", no other restoration software named, synthetic texture as a current open-weight model artifact, stock-informed colorization as an informed guess). Both `brochure.pdf` and `handout.pdf` rebuilt with zero overflow and under 1 MiB; `poster.html` and `poster.pdf` remain unchanged.

## What AMIA asks for

- **Size:** "The space provided for each poster is 3'Hx3'L." From *AMIA 2026 - Poster Session Information.pdf*, emailed to Fabio by Laura Rooney on 15 Nov 2026. The older website FAQ says 20 × 30 in up to 30 × 40 in; the 2026 sheet is the current one, so 36 × 36 in stands.
- **Display:** boards are provided, two posters per board, one shared six-foot table, no electricity. Posters come down the same day. Handouts and a laptop demo are welcome.
- **Content:** AMIA gives no rules on sections, word count or type size. The call says only that "information is summarized using texts and images", and the FAQ that "well-designed posters convey important points and ideas quickly". Its accessibility guidance for presenters asks for larger type, high contrast, no all-caps and little jargon.

## Layout

- **Header:** title, name line, the rule ("Whatever survives in the film is evidence. The models only fill what is lost."), and one paragraph.
- **The processes:** five rows. Each has a short text on the left and its real step stills on the right, joined by "+" and "→".
  1. Faded Color Recovery, one frame (*Reptilicus* trailer, beach): scan + color chart + edges → the model's frame → color only, on the original scan.
  2. Faded Color Recovery, the whole shot (*Counter Attack*, crowd, T182): scan + approved color frame + edges of every frame → the video model's output → color only, on the original scan.
  3. Diffusion Full Reconstruction (*El Tinterillo*, stairs frame 400): 16mm print + telecine → hybrid of both + synthetic reference → result (Q47).
  4. Diffusion Healing, nitrate decay (*Fatty's Day Off*): frame 1962, scan + damage marked in red → result; frame 1946, a frame lost to decay → rebuilt from the frames around it.
  5. Diffusion Healing, a 15-frame gap (*Poison Pen*): last frame before the gap, a black frame for the gap, first frame after the gap → movement carried through → generated frame.
- **Closing:** what worked, what still needs to improve, next, published openly with the QR.

## Text and image balance (from `validation.json`)

| | `fc438dc` | `68937a3` | now |
| --- | --- | --- | --- |
| Words on the poster | 515 | about 559 | about 596 |
| Image area | 39% | 34% | 38% |

Smallest type is 18.5 pt (footer). Body text is 21.5–23.5 pt.

## Files

- `poster.html` → `poster-print.pdf` and `poster.pdf`: one page, 36 × 36 in (2592 × 2592 pt).
  - `poster-print.pdf` keeps the stills as exported. It is over the repo's 1 MiB guard, so it is ignored by Git and stays local.
  - `poster.pdf` is the committed review copy: the same page with stills resampled to 110 ppi.
- `poster-preview.png`: 1100 × 1100, rasterized from `poster.pdf`.
- `handout.html` → `handout.pdf`: one Letter page (612 × 792 pt), built from the approved poster text. Stills at 300 ppi.
- `handout-preview.png`: 850 × 1100, rasterized from `handout.pdf`.
- `brochure.html` → `brochure.pdf`: two pages, 11 × 8.5 in (outside, inside). Stills at 300 ppi. Previews: `brochure-outside.jpg`, `brochure-inside.jpg`.
- Build: `TMPDIR=/tmp python build.py --chromium /usr/bin/chromium` (the tools are in `~/agent-work/amia-2026-tools`).
- `assets.json`: source path, SHA-256 and approval or publication record for every still.

## Stills

No new inference was run. The stills added on 29 Nov come from the sources of Fabio's FIAT/IFTA 2026 deck (`60_TALKS/Conferences/2026/FIAT 2026 Research Talk Handoff 2026-09-30/deck-v2`):

- `shot-*`: the T182 *Counter Attack* crowd frames behind his "Optimizing the Process" slide. `shot-color.jpg` is the brightness of the scan with the color of the video model's registered output, the same arithmetic as the slide.
- `stairs-*`: the four stills behind his "Diffusion Upscaling" slide (frame 400), cropped to the same 4:3 window, plus frame 400 of the approved Q47 result.
- `gap-before.jpg`: the last surviving frame before the *Poison Pen* gap, from his "Diffusion Reconstruction" slide.
- `gap-after.jpg`: the first surviving frame after the gap, from the same slide.
- `comfyui-after-run.jpg`: his ComfyUI screenshot from the last slide of the talk. No longer on the poster.

The `rep-*` stills are the five published stages of the *Reptilicus* beach example in this repository (`docs/images_kebab/seapavaa2026/originals/reptilicus_beach`), and `step-2-chart` is the same chart file. The *Fatty's Day Off* and *Poison Pen* pose and result stills are the 27 Nov exports from the approved masters.

Not on the poster any more, but still in `assets/`: `counter-*-074`, `tint-*`, `graph-*`, `unman-*`, `wong-*`, `fdo-source-1944`, `step-1`, `step-2-edges`, `step-3`, `step-4`, `comfyui-after-run`, `pp-held-031`.

## Effective print resolution (print copy)

Every tile prints at 5.18 × 3.89 in.

| Still | Pixels wide | ppi |
| --- | --- | --- |
| `rep-scan`, `rep-edges`, `rep-color` | 1100 | 212 |
| `rep-model` | 1184 | 229 |
| `step-2-chart` | 333 | **64** |
| `shot-scan`, `shot-reference`, `shot-edges` | 1100 | 212 |
| `shot-model`, `shot-color` | 768 | **148** |
| `stairs-16mm`, `stairs-telecine`, `stairs-hybrid` | 1100 | 212 |
| `stairs-reference`, `stairs-result` | 576 | **111** |
| `fdo-source-1962`, `fdo-mask-1962`, `fdo-healed-1962`, `fdo-source-1946`, `fdo-rebuilt-1946` | 1408 | 272 |
| `gap-before`, `gap-after` | 1100 | 212 |
| `pp-pose-031`, `pp-rebuilt-031` | 1554 | 300 |

**Below 150 ppi:**

- The color chart, 64 ppi. It is a 333-pixel blur by design, so nothing is lost.
- The video model's frames, 148 ppi. 768 × 576 is the size the model works at.
- The *El Tinterillo* reference and result, 111 ppi. The approved result exists only at 768 × 432. It was 72 ppi in the last layout.

**Print stills, 29 Nov.** After the poster was approved, the *Fatty's Day Off* stills and the *Poison Pen* movement and generated frames were exported again from the same masters at JPEG q92 (they were q64–72). Same frames and crops; the rebuilt poster preview matches the approved one. `poster-print.pdf` is now about 4.0 MB.

## Open questions for Fabio

1. *El Tinterillo*: its year, director or credit line.
2. Nitrate row: no model is named, because the public docs do not say which one made this result.

Resolved 27 Nov 2026 (Fabio): no further clearance needed for *Poison Pen* or *Fatty's Day Off*, including AMIA's online posting; the handout's QR links are final.
