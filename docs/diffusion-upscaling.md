---
layout: default
title: "Magnetic Tape Upscaling"
nav_order: 6
permalink: /diffusion-upscaling/
description: "Experimental diffusion upscaling scoped strictly to video and magnetic-tape sources, never film. Current status and evidence boundaries."
---

# Magnetic tape diffusion upscaling

Upscaling for video and magnetic-tape sources: material that was recorded or
survives only at standard definition. **It is never used on film material**
(owner ruling, 15 November 2026). On that date the reference-based upscaling
idea defined on 23 October 2026 and the tape upscaling work became this one
line.

A default route has been chosen for testing: a video super-resolution model at
4× with wavelet colour correction. Compared with a fusion of two upscalers it
was preferred on its own, except on text and logos, which need a separate pass.
These are working decisions on test material. No result from this line is
published yet.

The aim is to increase resolution and detail while retaining the video's
content, geometry and movement. A first experiment should declare what the
reference supplies and compare the result against the input and basic scaling,
including checks for invented detail and temporal consistency. These are
proposed evaluation needs, not measured capabilities.

[Diffusion Full Reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }})
makes whole frames: frames created out of nothing, or completely destroyed
images redrawn against a synthetic target. [Diffusion Healing]({{ '/diffusion-healing/' | relative_url }})
applies targeted fixes to parts of a frame and keeps the rest of the original
picture. Upscaling
has its own purpose, even when the same family of models could be involved.

The older Tinterillo work was called diffusion upscaling in the FIAT/IFTA talk.
Those experiments and results belong to Full Reconstruction. The new Upscaling
project inherits none of their qualification or approvals. The old stairs-kit
and media addresses are kept so existing links continue to work. See
[project names]({{ '/project-names/' | relative_url }}).
