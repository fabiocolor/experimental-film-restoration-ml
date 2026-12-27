---
layout: default
title: "Diffusion Healing"
nav_order: 3
permalink: /diffusion-healing/
redirect_from: 
  - /gap-filling/
description: "Selective diffusion healing for nitrate decay, missing frames and broken emulsion, keeping every surviving pixel and recording every generated one."
---

<span class="kicker">Research area 3</span>

# Diffusion healing

Sometimes part of a film is simply gone. A stretch of nitrate has decayed to nothing, a negative has a gap of fifteen frames while the sound runs on. If you know the tools we use, Phoenix, DIAMANT, PFClean, DRS Nova, you know that two or three frames is about the limit of what they can interpolate, and even those don't look that good. Fifteen frames is out of the question, because the tools only have the frames around the gap to copy from. The information is lost.

So this is the experimental end of the research: can a video model fill the gap? The rule is that everything that survives, in every element of the film, is used first. The model generates only what is missing, it is steered by the movement before and after, and every generated pixel is on record. The point is a reconstruction you cannot tell from the film. Which is also a concern, and the reason this work is part of the Trust in Archives initiative.

<figure class="reveal">
  <video autoplay muted loop playsinline preload="auto" poster="{{ '/images_kebab/examples/knights-of-the-trail-gap826-source.jpg' | relative_url }}">
      <source src="{{ '/media/examples/knights-of-the-trail-gap-reveal.av1.mp4' | relative_url }}" type='video/mp4; codecs="av01.0.08M.08"'>
      <source src="{{ '/media/examples/knights-of-the-trail-gap-reveal.mp4' | relative_url }}" type="video/mp4">
    </video>
  <figcaption><span class="reveal-tag">Reveal</span> <em>Knights of the Trail</em>, nitrate, frames 734–959. The scan plays to its worst frame, holds, and heals: the cowboy, his hands and the bag are the film's in every frame, and only the ruined background is generated. Courtesy of the George Eastman Museum. <a href="{{ '/records/knights-of-the-trail/' | relative_url }}">Record</a></figcaption>
</figure>


Healing applies targeted diffusion fixes to parts of a frame and keeps the rest of the frame as the original picture. Work where diffusion makes the whole frame—creating missing frames out of nothing, or redrawing a completely destroyed image against a synthetic target—belongs to [Diffusion Full Reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }}) (split restated on 7 December 2026). Reference-based resolution/detail enhancement belongs to the new [Diffusion Upscaling]({{ '/diffusion-upscaling/' | relative_url }}) idea. See [project names]({{ '/project-names/' | relative_url }}).

## How it works

When several elements of the same film exist, they are lined up and the undamaged one is chosen frame by frame. For *Knights of the Trail* that was a nitrate print and a diacetate safety copy, and even the safety copy had frames missing, because by the time it was made the nitrate was already going and they cut those parts out. So the shot's timeline becomes a map: which element each frame comes from, and where nothing survives.

Inside the gaps a video model generates the missing picture. The original idea, from before any of these models existed, was a skeleton: follow the movement before the gap and after it, interpolate the movement across it, and put a texture on top. That is basically what happens. H3 wouldn't do it, because in reference mode it wants to modify everything in between, but Wan VACE, an older model, can be bounded by the frames around the gap and fill only that. Everything outside the gap stays original, and fast thin action the model would redraw, a hand, a drumstick, stays the film's wherever the film still carries it. Generated frames and regions are an inference, not a recovery, and the record says exactly where they are.

## Examples

<figure class="pair">
  <span class="pair-labels"><span>Nitrate scan</span><span>Healed</span></span>
  <div class="pair-media pair-video" data-inspect="knights-of-the-trail-gap" data-frames="748,826,871,937">
    <video controls muted playsinline preload="metadata" poster="{{ '/images_kebab/examples/knights-of-the-trail-gap-b-source.jpg' | relative_url }}">
      <source src="{{ '/media/examples/knights-of-the-trail-gap-sbs.av1.mp4' | relative_url }}" type='video/mp4; codecs="av01.0.08M.08"'>
      <source src="{{ '/media/examples/knights-of-the-trail-gap-sbs.mp4' | relative_url }}" type="video/mp4">
    </video>
  </div>
  <figcaption><em>Knights of the Trail</em>, 226 frames. Two frames come from a diacetate copy, 18 are healed with Wan VACE 14B, and the other 206 are the nitrate scan untouched, byte for byte. In the healed frames, 65 per cent of the pixels are still the film's. Courtesy of the George Eastman Museum. <a href="{{ '/records/knights-of-the-trail/' | relative_url }}">Record</a></figcaption>
</figure>

<div class="stage-strip" aria-label="Knights of the Trail, frame 826: scan, healed, and where the pixels were generated">
  <figure>
    <img src="{{ '/images_kebab/examples/knights-of-the-trail-gap826-source.jpg' | relative_url }}" alt="Frame 826 of the nitrate scan: the decay has consumed the middle of the picture" loading="lazy">
    <figcaption><strong>Scan</strong>Frame 826, the worst of the shot.</figcaption>
  </figure>
  <figure>
    <img src="{{ '/images_kebab/examples/knights-of-the-trail-gap826-result.jpg' | relative_url }}" alt="Frame 826 healed: the cowboy at the table, the cabin wall and door complete" loading="lazy">
    <figcaption><strong>Healed</strong>The cowboy is the film's; the wall, door and table are generated.</figcaption>
  </figure>
  <figure>
    <img src="{{ '/images_kebab/examples/knights-of-the-trail-gap826-generated.jpg' | relative_url }}" alt="Frame 826 with the generated pixels tinted red: the background, not the actor" loading="lazy">
    <figcaption><strong>On record</strong>Generated pixels in red. Everything else is original.</figcaption>
  </figure>
</div>

<figure class="pair">
  <div class="pair-media" data-compare="Nitrate scan|Healed">
    <img src="{{ '/images_kebab/examples/knights-of-the-trail-gap748-source.jpg' | relative_url }}" alt="Frame 748 of the nitrate scan: decay down the right-hand side of the cabin" loading="lazy">
    <img src="{{ '/images_kebab/examples/knights-of-the-trail-gap748-result.jpg' | relative_url }}" alt="Frame 748 healed" loading="lazy">
  </div>
  <figcaption><em>Knights of the Trail</em>, frame 748. Drag to compare. Courtesy of the George Eastman Museum.</figcaption>
</figure>

### *Fatty's Day Off* (1913), nitrate

A second nitrate title, approved on 24 November 2026. The decay is marked as a mask, and only the masked area may change. Wan 2.1 VACE 14B heals the decayed edges and the local damage across all 41 frames. Where the people are almost entirely lost (frames 1946 and 1948, and the bloom over the heads in 1962), they are rebuilt from the frames around them: image editing (Qwen Image Edit 2511) first repairs keyframes on a sheet with their intact neighbours, and those keyframes guide the video model; the pier, posts and buildings come from photographed plates of the shot. Outside the mask, every pixel is the scan.

<figure class="pair">
  <span class="pair-labels"><span>Nitrate scan</span><span>Healed</span></span>
  <div class="pair-media pair-video">
    <video controls muted loop playsinline preload="metadata" poster="{{ '/images_kebab/examples/fattys-day-off-sbs-poster.jpg' | relative_url }}">
      <source src="{{ '/media/examples/fattys-day-off-sbs.av1.mp4' | relative_url }}" type='video/mp4; codecs="av01.0.08M.08"'>
      <source src="{{ '/media/examples/fattys-day-off-sbs.mp4' | relative_url }}" type="video/mp4">
    </video>
  </div>
  <figcaption><em>Fatty's Day Off</em>, 41 frames at the scan's full resolution (1408 × 1024), 18 fps. Library and Archives Canada / Dawson City.</figcaption>
</figure>

<div class="stage-strip" aria-label="Fatty's Day Off: scan, mask and healed frame 1962; frame 1946 lost and rebuilt">
  <figure>
    <img src="{{ '/images_kebab/examples/fattys-day-off-source-1962.jpg' | relative_url }}" alt="Frame 1962 of the nitrate scan: decay over the heads and the edges of the picture" loading="lazy">
    <figcaption><strong>Scan</strong>Frame 1962. Decay over the heads and edges.</figcaption>
  </figure>
  <figure>
    <img src="{{ '/images_kebab/examples/fattys-day-off-mask-1962.jpg' | relative_url }}" alt="Frame 1962 with the decay marked in red" loading="lazy">
    <figcaption><strong>Mask</strong>The damage, marked in red. Only here may pixels change.</figcaption>
  </figure>
  <figure>
    <img src="{{ '/images_kebab/examples/fattys-day-off-healed-1962.jpg' | relative_url }}" alt="Frame 1962 healed" loading="lazy">
    <figcaption><strong>Healed</strong>Outside the mask, the scan.</figcaption>
  </figure>
</div>

<figure class="pair">
  <div class="pair-media" data-compare="Lost to decay|Rebuilt">
    <img src="{{ '/images_kebab/examples/fattys-day-off-source-1946.jpg' | relative_url }}" alt="Frame 1946 of the nitrate scan: almost nothing of the picture survives" loading="lazy">
    <img src="{{ '/images_kebab/examples/fattys-day-off-rebuilt-1946.jpg' | relative_url }}" alt="Frame 1946 rebuilt from the frames around it" loading="lazy">
  </div>
  <figcaption><em>Fatty's Day Off</em>, frame 1946, almost entirely lost and rebuilt from the frames around it. Drag to compare. Library and Archives Canada / Dawson City.</figcaption>
</figure>

## What works and what doesn't

The *Knights of the Trail* shot went through six versions, each one closer to the rule that what moves stays the film's. If that shot were shown on its own, could you tell which part is generated? Probably not, and that is the point. Gaps where whole frames are missing, such as fifteen blank frames in a camera negative, are classed as [full reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }}), because those frames are made from nothing (split restated on 7 December 2026).

The Wong flute players shot, where the emulsion breaks up across the whole frame, is regenerated as a whole and is now on the [full reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }}) page (classified there by the owner on 11 November 2026). Healing tests on a public-domain nitrate title, *Fatty's Day Off*, began in October, paused on 25 October when testing moved into the research application, and resumed in November; the shot above was approved on 24 November 2026. Working size is the general limit right now. These models run at around 768 × 560 and about ten seconds at a time, so shots are done in overlapping windows and the original-resolution pass is a separate, final step.

None of this is a one-click application. It is a lot of curation, a lot of iterations, and the models don't always agree with each other, so it is closer to a VFX job done case by case than to a filter. And a search for public-domain footage with loss on this scale, through 847 films in public archives, found none, which is why these examples come from collections rather than from the trailer reel used elsewhere on the site.

## Downloads

The Knights of the Trail material is shown by courtesy of the George Eastman Museum and is not offered for download. The second-pass kit and the Wong flute players files are on the [full reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }}) page.

## Sources and references

<ul class="refs">
  <li><em>Knights of the Trail</em>: nitrate elements and a safety copy, George Eastman Museum. Shown by courtesy of the Museum.</li>
  <li>Wan 2.1 VACE 14B, Wan team, Alibaba (<a href="https://github.com/ali-vilab/VACE">VACE</a>, <a href="https://github.com/Wan-Video/Wan2.1">Wan 2.1</a>).</li>
  <li>MiniMax H3, MiniMax (<a href="https://huggingface.co/MiniMaxAI/MiniMax-H3">model card</a>); Fun ControlNet for H3, Alibaba PAI (<a href="https://huggingface.co/alibaba-pai/MiniMax-H3-Fun-Controlnet-Union">model card</a>).</li>
  <li>Fabio Bedoya, <em>The Current Limits of AI in Film Restoration and How They May Be Surpassed</em>, FIAT/IFTA World Conference, São Paulo, October 2026 (<a href="{{ '/fiat-ifta-2026-companion/' | relative_url }}">companion page</a>).</li>
</ul>
