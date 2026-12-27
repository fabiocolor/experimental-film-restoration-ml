---
layout: default
title: "Free film restoration tools"
nav_order: 6
permalink: /tools/
tools_lang: en
description: "Five free, open-source film restoration tools and a practical workflow for small archives: gate weave, flicker, single-frame dust and dirt, and faded colour on 16mm and 35mm scans."
redirect_from:
  - /tools/faded-balancer/
  - /dirt-removal/
---

# Free film restoration tools

<p class="text-small text-grey-dk-100">Also available in <a href="{{ '/tools/es/' | relative_url }}">Español</a>.</p>

Five free, open-source tools for common problems in 16mm, 35mm and Super 8 film scans, built for small archives, educators and independent preservation work. Each has its own repository, with downloads and instructions.

Keep the original preservation scan untouched and work on a copy. These tools fix mechanical weave, flicker, transient dust and surviving dye fade without inventing picture detail. Where dye or picture is completely gone, see the [experimental machine-learning workflows]({{ '/research-status/' | relative_url }}), which are documented separately.

## Which tool for which problem

In a typical small-archive pass, run only the steps the scan actually needs, in this order:

- **The picture weaves, jumps or rocks in the gate:** [FilmGate Stabilizer](https://github.com/fabiocolor/FilmGate-Stabilizer) follows the sprocket holes, frame lines or picture edges and holds the frame still, with optional rotation and shrunk-frame height correction. The main plugin needs at least one film border or perforation visible in the scan; experimental SceneLock is included for shots with no readable border.
- **The brightness or colour flickers:** [Fabiocolor Deflicker](https://github.com/fabiocolor/fabiocolor-deflicker) evens out exposure and printing flicker across frames, then puts the original film grain and fine detail back. It needs a supported graphics card (no CPU fallback). On a Mac it needs Apple silicon.
- **Dust, specks and dirt on single frames:** [Advanced Dirt Removal](https://github.com/fabiocolor/Advanced-Dirt-Removal) fills one-frame specks (and held/repeated frames such as 16 or 18 fps on a 24 fps timeline) from neighbouring frames. Optional built-in AI models only protect real moving detail (**Auto recovery**) and propose one-frame dirt masks (**Dirt check** / **Find dirt**); they do not generate new picture. Persistent multi-frame scratches and static gate hairs are left alone. Interlaced video must be deinterlaced first. This native OFX plugin and `adr` command-line tool supersede the older DaVinci Resolve / Fusion macro.
- **A colour print has faded to pink, red, magenta or yellow:** [Faded Balancer Pro](https://github.com/fabiocolor/Faded-Balancer-OFX) balances surviving one- and two-channel dye fade in optical density, with shared reel memory, reference-still matching and `.cube` export. It works in both DaVinci Resolve Free and Studio as well as other OFX hosts. It can't bring back a dye that has faded completely into scanner noise; for that, see [faded colour recovery]({{ '/colour-recovery/' | relative_url }}) or [Temporal CbCr]({{ '/temporal-cbcr/' | relative_url }}).
- **The same fading, with full manual channel control in Resolve Studio:** [Faded Balancer DCTL](https://github.com/fabiocolor/Faded-Balancer-DCTL) is a single plain-text file for DaVinci Resolve Studio 19.1 or later (it does not run in the free version of Resolve). It gave the *Candy Candy* scan its neutral balance before it went into Nuke. It still gets bug fixes, while new features go into Faded Balancer Pro.

## Where they run

The first four are OpenFX (OFX) plugins for macOS, Windows and Linux. They load in DaVinci Resolve, Nuke, Natron, Filmworkz Phoenix / Nucoda, DIAMANT-Film DustBuster+ and other OFX hosts; each repository lists the exact hosts and versions tested. The free version of DaVinci Resolve loads OFX plugins too, though release testing so far has been on Resolve Studio 21. Faded Balancer DCTL requires Resolve Studio. Premiere Pro and After Effects do not load OFX plugins.

FilmGate Stabilizer (`fgs_cli`), Fabiocolor Deflicker (`fabiocolor-deflicker`) and Advanced Dirt Removal (`adr`) also ship as standalone command-line tools for DPX and OpenEXR sequences, without a host.

Installers are unsigned; every release includes `SHA256SUMS` and manual installation instructions.

## Licence

The source code of all five tools is MIT. The bundled AI models inside Advanced Dirt Removal (`recovery-model.bin` and `figue-model.bin`, used only for auto recovery and dirt detection) are CC BY-NC 4.0, for non-commercial use.
