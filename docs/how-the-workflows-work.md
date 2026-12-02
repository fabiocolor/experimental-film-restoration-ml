---
layout: default
title: "How the Workflows Work"
nav_order: 6.5
permalink: /how-the-workflows-work/
---

# How the workflows work
{: .no_toc }

Showing a result on its own makes the process look like magic. It isn't. Each result on this site comes out of a ComfyUI workflow: a graph of small steps, each one doing one thing, with the film's own picture going in on the left and a reviewed result coming out on the right. This page opens those graphs. For each process there is first a diagram of the idea, then the real graph, then the graph group by group.

The screenshots are the graphs as they are, not drawings of them. Some are the published kits, built only from ComfyUI's own nodes, which you can [download]({{ '/downloads/' | relative_url }}) and open. Others are the versions that run on a laptop (a MacBook Pro with Apple silicon), used for demonstrations; they wrap a few steps in nodes of my own that are not published yet, and they use smaller, quantized model weights. A laptop run is a demonstration of the recipe, not a new approval.

1. TOC
{:toc}

## How to read a graph

- **Nodes** are the boxes. Each one does one job: load an image, load a model, encode a prompt, sample, decode, save.
- **Wires** carry data from an output on the right of one node to an input on the left of the next. The colour of a wire tells you what it carries: images, a model, conditioning, a latent.
- **Groups** are the large coloured frames. In these graphs they are numbered and read left to right, one stage of the process each.
- **Notes** are the boxes with text and no wires. They say what the step does and what should and should not happen on the footage.
- Settings sit inside the nodes: model files, prompt, seed, steps, cfg, sampler. ComfyUI writes the whole graph into every image it saves, so a result can be traced back to exactly the graph that made it.

## The idea behind every graph: constraint

These models can do a lot, and that is the problem. Give one a faded frame and a prompt and it will change whatever it likes: faces, edges, objects, grain. In film that is no use. So most of each graph is there to restrict the model, and most of the time goes into finding those restrictions. Three of them come back in every process on this page:

1. **The prompt says what to do and what not to touch.** Image and video models still need text, even when the input is a picture. Here the prompt asks for colour only and for the frame to stay the same.
2. **An edge map holds the geometry.** This is the ControlNet idea. A ControlNet is an extra input the model has been trained to obey, not as content but as a template: here, the edges of the frame. The model reads it as "the picture must keep these lines", so the colour has to sit inside the film's own shapes. Without it, maybe three out of ten runs come out usable; with it, the model behaves.
3. **Only what is needed is taken from the model.** The model works at a reduced size and its frame looks soft and a bit synthetic. So it is never the result. Only its colour is taken and laid onto the scan at the scan's own resolution, which keeps the film's brightness, grain and damage. Colour doesn't need much resolution, so this works well. In healing and reconstruction the same idea is a mask: outside it, every pixel is the scan.

*Counter Attack* (1976), the crowd:

<div class="wf-flow wf-n3">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/whole-shot-3.jpg' | relative_url }}" alt="The edge map" loading="lazy"><figcaption><strong>The edge map</strong> Taken from the scan. It tells the model where the lines are.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-4.jpg' | relative_url }}" alt="The model's frame" loading="lazy"><figcaption><strong>The model's frame</strong> Reduced in size and a bit soft, but its shapes follow the edges.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-5.jpg' | relative_url }}" alt="Only its colour, on the scan" loading="lazy"><figcaption><strong>Only its colour, on the scan</strong> The picture is still the film's.</figcaption></figure></div>
</div>

Then there is time. One good frame is not hard to get. Making every other frame of the shot agree with it, without the geometry drifting, was the difficult part, and with open-weight models on local hardware it only became possible around June 2026. Section 2 shows how.

## 1. Faded colour recovery: one frame

When the faded scan is all that survives, the first step is to make one colour frame for the shot and approve it at full size. *Reptilicus* (1961), a 35mm trailer:

<div class="wf-flow wf-n5">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/single-frame-1.jpg' | relative_url }}" alt="The faded scan" loading="lazy"><figcaption><strong>The faded scan</strong> As it was scanned.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/single-frame-2.jpg' | relative_url }}" alt="Colour chart" loading="lazy"><figcaption><strong>Colour chart</strong> Softly blurred: it guides the colour and gives the model nothing else to copy.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/single-frame-3.jpg' | relative_url }}" alt="Edges" loading="lazy"><figcaption><strong>Edges</strong> A hard Canny edge map that holds the geometry.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/single-frame-4.jpg' | relative_url }}" alt="The model's frame" loading="lazy"><figcaption><strong>The model's frame</strong> Qwen Image Edit 2511 proposes a colour frame at a reduced size.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/single-frame-5.jpg' | relative_url }}" alt="Colour only, on the original scan" loading="lazy"><figcaption><strong>Colour only, on the original scan</strong> Only its colour is kept; brightness, grain and damage are the scan's.</figcaption></figure></div>
</div>

The model's frame is a proposal, not the result. Only its colour is taken and laid onto the scan's own brightness.

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/single-frame-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-graph.jpg' | relative_url }}" alt="The published single-frame graph in ComfyUI, five groups from inputs to the composite" loading="lazy"></a><figcaption>The published single-frame graph, shown with its test frame from <em>Counter Attack</em>: 38 built-in nodes in five groups. <a href="{{ '/images_kebab/workflows/single-frame-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

<div class="wf-steps">
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/single-frame-step1.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-step1.jpg' | relative_url }}" alt="Step 1 of the graph: Inputs" loading="lazy"></a><p><strong>1 · Inputs</strong> The faded frame, the soft colour chart and the edge map. There is also an edge detector inside the graph, for your own frames.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/single-frame-step2.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-step2.jpg' | relative_url }}" alt="Step 2 of the graph: Models" loading="lazy"></a><p><strong>2 · Models</strong> Qwen Image Edit 2511, its text encoder and VAE, with the Lightning LoRA so that a frame takes four steps.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/single-frame-step3.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-step3.jpg' | relative_url }}" alt="Step 3 of the graph: Conditioning" loading="lazy"></a><p><strong>3 · Conditioning</strong> The prompt asks for colour only and for the frame to stay the same. Scan, chart and edges go in as reference images 1, 2 and 3.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/single-frame-step4.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-step4.jpg' | relative_url }}" alt="Step 4 of the graph: Sampling" loading="lazy"></a><p><strong>4 · Sampling</strong> Four steps, cfg 0.9, a fixed seed. The raw model frame is saved for inspection.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/single-frame-step5.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/single-frame-step5.jpg' | relative_url }}" alt="Step 5 of the graph: Composite on the source brightness" loading="lazy"></a><p><strong>5 · Composite on the source brightness</strong> The model's colour (U and V) is joined to the scan's brightness (Y), at the scan's full size. In deep shadows, where generated colour is unreliable, the colour fades to neutral.</p></div>
</div>

Run it yourself: [single-frame kit]({{ '/downloads/colour-recovery-single-frame/' | relative_url }}), in Comfy Cloud or on a local card.

## 2. Faded colour recovery: the whole shot

One good frame is a thumbnail. A restoration needs the whole shot to agree with itself. *Counter Attack* (1976), 385 frames:

<div class="wf-flow wf-n5">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/whole-shot-1.jpg' | relative_url }}" alt="The faded scan" loading="lazy"><figcaption><strong>The faded scan</strong> Every frame of the shot.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-2.jpg' | relative_url }}" alt="Approved colour frame" loading="lazy"><figcaption><strong>Approved colour frame</strong> Made and approved first, as in section 1.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-3.jpg' | relative_url }}" alt="Edges of every frame" loading="lazy"><figcaption><strong>Edges of every frame</strong> They hold the motion and the geometry.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-4.jpg' | relative_url }}" alt="The video model's output" loading="lazy"><figcaption><strong>The video model's output</strong> MiniMax H3 carries the colour through the shot.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/whole-shot-5.jpg' | relative_url }}" alt="Colour only, on the original scan" loading="lazy"><figcaption><strong>Colour only, on the original scan</strong> The Temporal CbCr adapter colours every frame on the scan's brightness.</figcaption></figure></div>
</div>

So there are two stages. A video model spreads the approved colour across the shot, about ten seconds at a time and at a reduced size. Then the frames that pass review teach a small model, the Temporal CbCr adapter, which colours every frame at full resolution and keeps it steady.

### Stage 1: the video model

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/h3-controlnet-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/h3-controlnet-graph.jpg' | relative_url }}" alt="The published H3 graph with the Fun ControlNet" loading="lazy"></a><figcaption>The published graph from the <a href="{{ '/downloads/faded-colour-recovery-t185/' | relative_url }}">balanced-source kit</a>: MiniMax H3 in reference-to-video mode takes the approved frame as its picture, and Alibaba's Fun ControlNet holds it to the edge map of every frame. A 124-frame section at 768 × 576 takes 20 to 45 minutes on a 24 GB card. <a href="{{ '/images_kebab/workflows/h3-controlnet-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

### Stage 2: teaching the adapter

This graph explains how the adapters are made, with real teaching pairs from three films.

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/temporal-cbcr-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-graph.jpg' | relative_url }}" alt="A graph explaining how Temporal CbCr adapters are made, in six groups" loading="lazy"></a><figcaption>How a Temporal CbCr adapter is made (laptop graph). <a href="{{ '/images_kebab/workflows/temporal-cbcr-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

<div class="wf-steps">
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step1.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step1.jpg' | relative_url }}" alt="Step 1 of the graph: Photographed pairs" loading="lazy"></a><p><strong>1 · Photographed pairs</strong> With a historical reference, the teacher is real: <em>Frontier Experience</em> learned from 926 aligned pairs with a telecine.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step2.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step2.jpg' | relative_url }}" alt="Step 2 of the graph: Generated teachers" loading="lazy"></a><p><strong>2 · Generated teachers</strong> Without one, the teacher is generated. These teach a colour interpretation; they are not historical colour.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step3.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step3.jpg' | relative_url }}" alt="Step 3 of the graph: H3 recoveries" loading="lazy"></a><p><strong>3 · H3 recoveries</strong> <em>Counter Attack</em> learned from 278 frames of the H3 stage that passed review.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step4.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step4.jpg' | relative_url }}" alt="Step 4 of the graph: Prepare trustworthy pairs" loading="lazy"></a><p><strong>4 · Prepare trustworthy pairs</strong> Each teacher is matched to its frame in timing and geometry and checked for wrong colour. Only real consecutive runs of frames are kept.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step5.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step5.jpg' | relative_url }}" alt="Step 5 of the graph: Learn colour through motion" loading="lazy"></a><p><strong>5 · Learn colour through motion</strong> A small recurrent model learns only the two colour channels, Cb and Cr, from eight-frame sequences. The scan's brightness stays the authority.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/temporal-cbcr-step6.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/temporal-cbcr-step6.jpg' | relative_url }}" alt="Step 6 of the graph: Validate, review and use" loading="lazy"></a><p><strong>6 · Validate, review and use</strong> Held-out frames first, then the whole shot in motion. A saved checkpoint is not an approval; playback review decides.</p></div>
</div>

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/counter-attack-adapter-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/counter-attack-adapter-graph.jpg' | relative_url }}" alt="The laptop graph that runs the approved Counter Attack adapter on the shot" loading="lazy"></a><figcaption>And the adapter at work: on the laptop, the approved <em>Counter Attack</em> adapter colours all 385 frames. No diffusion run is needed for each frame. <a href="{{ '/images_kebab/workflows/counter-attack-adapter-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

More on [faded colour recovery]({{ '/colour-recovery/' | relative_url }}) and [Temporal CbCr]({{ '/temporal-cbcr/' | relative_url }}).

## 3. Diffusion Full Reconstruction

*El Tinterillo* survives only as a damaged 16mm print and a soft, cropped telecine. The stairs, 624 frames:

<div class="wf-flow wf-n5">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/full-recon-1.jpg' | relative_url }}" alt="Surviving 16mm print" loading="lazy"><figcaption><strong>Surviving 16mm print</strong> Damaged, but the full picture.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/full-recon-2.jpg' | relative_url }}" alt="Surviving telecine" loading="lazy"><figcaption><strong>Surviving telecine</strong> Soft and cropped, but cleaner.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/full-recon-3.jpg' | relative_url }}" alt="Hybrid of both" loading="lazy"><figcaption><strong>Hybrid of both</strong> One motion guide from the two.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/full-recon-4.jpg' | relative_url }}" alt="Synthetic reference" loading="lazy"><figcaption><strong>Synthetic reference</strong> A still that sets the look; made with an image model.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/full-recon-5.jpg' | relative_url }}" alt="Result" loading="lazy"><figcaption><strong>Result</strong> MiniMax H3 rebuilds the shot.</figcaption></figure></div>
</div>

The hybrid decides the timing, the camera, every silhouette and the architecture. The reference stills decide only the appearance. The model rebuilds the picture between the two, so the result is a reconstruction, with detail the film no longer holds, and it is labelled as one.

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/stairs-h3-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/stairs-h3-graph.jpg' | relative_url }}" alt="The published stairs graph for MiniMax H3" loading="lazy"></a><figcaption>The published stairs graph, window 1 of 4: the hybrid window is the motion control and three reference stills are the appearance. H3 reconstructs 243 frames at 768 × 432, and the four windows are blended into the shot. From the <a href="{{ '/downloads/upscaling-stairs/' | relative_url }}">stairs kit</a>. <a href="{{ '/images_kebab/workflows/stairs-h3-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

The same route on another shot of the reel, as it runs on the laptop:

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-graph.jpg' | relative_url }}" alt="The laptop graph for El Tinterillo shot FG06, five groups" loading="lazy"></a><figcaption><em>El Tinterillo</em>, shot FG06 (laptop graph). <a href="{{ '/images_kebab/workflows/tinterillo-fg06-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

<div class="wf-steps">
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-step1.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-step1.jpg' | relative_url }}" alt="Step 1 of the graph: Read the movement" loading="lazy"></a><p><strong>1 · Read the movement</strong> All 124 original frames of the passage at 24 fps, and three approved appearance guides.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-step2.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-step2.jpg' | relative_url }}" alt="Step 2 of the graph: Combine the guides" loading="lazy"></a><p><strong>2 · Combine the guides</strong> The H3 reference builder takes the movement video, the three guides and the description of the scene.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-step3.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-step3.jpg' | relative_url }}" alt="Step 3 of the graph: Reconstruct the passage" loading="lazy"></a><p><strong>3 · Reconstruct the passage</strong> MiniMax H3, with the original seed and 20 steps. The five seconds are generated as one trajectory.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-step4.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-step4.jpg' | relative_url }}" alt="Step 4 of the graph: Decode the frames" loading="lazy"></a><p><strong>4 · Decode the frames</strong> The H3 video decoder returns every frame in order. No grade, retiming or pixel repair is added.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/tinterillo-fg06-step5.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/tinterillo-fg06-step5.jpg' | relative_url }}" alt="Step 5 of the graph: Save the new video" loading="lazy"></a><p><strong>5 · Save the new video</strong> The passage is saved at 24 fps for review.</p></div>
</div>

More on [Diffusion Full Reconstruction]({{ '/diffusion-full-reconstruction/' | relative_url }}).

## 4. Diffusion Healing

Healing is for shots where most of the picture survives. Everything that survives is used first, and the model fills only a declared mask. *Knights of the Trail*, nitrate, frame 826:

<div class="wf-flow wf-n3">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/healing-1.jpg' | relative_url }}" alt="The nitrate scan" loading="lazy"><figcaption><strong>The nitrate scan</strong> Decay has eaten the middle of the picture.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/healing-2.jpg' | relative_url }}" alt="Generated picture" loading="lazy"><figcaption><strong>Generated picture</strong> Wan VACE, guided by the frames around it.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/healing-3.jpg' | relative_url }}" alt="Healed" loading="lazy"><figcaption><strong>Healed</strong> Only the damaged area is replaced; the actor stays the film's.</figcaption></figure></div>
</div>

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/knights-healing-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-graph.jpg' | relative_url }}" alt="The laptop healing graph for Knights of the Trail, five groups" loading="lazy"></a><figcaption>The healing graph on the laptop, repairing two damaged frames inside a 33-frame clip. <a href="{{ '/images_kebab/workflows/knights-healing-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

<div class="wf-steps">
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/knights-healing-step1.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-step1.jpg' | relative_url }}" alt="Step 1 of the graph: Context and mask" loading="lazy"></a><p><strong>1 · Context and mask</strong> Five real frames around the damage guide the model. A reference shows the photographed scene, and the mask marks where the picture may change.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/knights-healing-step2.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-step2.jpg' | relative_url }}" alt="Step 2 of the graph: Prepare VACE" loading="lazy"></a><p><strong>2 · Prepare VACE</strong> The scene description, the surrounding frames and the damage mask are prepared for Wan VACE 14B.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/knights-healing-step3.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-step3.jpg' | relative_url }}" alt="Step 3 of the graph: Reconstruct" loading="lazy"></a><p><strong>3 · Reconstruct</strong> VACE generates five neighbouring frames at 640 × 512: seed 0, 20 steps, CFG 3.5.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/knights-healing-step4.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-step4.jpg' | relative_url }}" alt="Step 4 of the graph: Return to the original footage" loading="lazy"></a><p><strong>4 · Return to the original footage</strong> The proposal goes back into its original place in time. The photographed motion around it is untouched.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/knights-healing-step5.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/knights-healing-step5.jpg' | relative_url }}" alt="Step 5 of the graph: Preserve and save" loading="lazy"></a><p><strong>5 · Preserve and save</strong> Only the masked damage is replaced. The surviving person, hands and bag stay the scan's, and so do the scratches inside the protected areas.</p></div>
</div>

The same rule on a second nitrate title, *Fatty's Day Off* (1913), approved on 24 November 2026. Here the damage is marked as a mask first, image editing (Qwen Image Edit 2511) repairs the frames that still carry most of the picture, and Wan VACE rebuilds a frame that is almost entirely lost from the frames around it. Frame 1962:

<div class="wf-flow wf-n3">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/healing-fdo-1.jpg' | relative_url }}" alt="The nitrate scan" loading="lazy"><figcaption><strong>The nitrate scan</strong> Decay over the heads and edges.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/healing-fdo-2.jpg' | relative_url }}" alt="The damage, marked in red" loading="lazy"><figcaption><strong>The damage, marked in red</strong> Only here may pixels change.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/healing-fdo-3.jpg' | relative_url }}" alt="Healed" loading="lazy"><figcaption><strong>Healed</strong> Outside the mask, the scan.</figcaption></figure></div>
</div>

More on [Diffusion Healing]({{ '/diffusion-healing/' | relative_url }}).

## 5. Black-and-white colourization

Colour for films shot in black and white. The colour is an interpretation, and the picture stays the film's. *The General* (1926), the garden:

<div class="wf-flow wf-n3">
  <div class="wf-item"><figure><img src="{{ '/images_kebab/workflows/bw-1.jpg' | relative_url }}" alt="The black-and-white scan" loading="lazy"><figcaption><strong>The black-and-white scan</strong> The picture, the movement and the brightness.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">+</span><figure><img src="{{ '/images_kebab/workflows/bw-2.jpg' | relative_url }}" alt="Same-shot palette" loading="lazy"><figcaption><strong>Same-shot palette</strong> A colour still for this shot, an informed interpretation.</figcaption></figure></div>
  <div class="wf-item"><span class="wf-op" aria-hidden="true">→</span><figure><img src="{{ '/images_kebab/workflows/bw-3.jpg' | relative_url }}" alt="Result" loading="lazy"><figcaption><strong>Result</strong> H3 proposes the colour; only the colour is laid on the original.</figcaption></figure></div>
</div>

<figure class="wf-graph"><a href="{{ '/images_kebab/workflows/general-garden-graph.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-graph.jpg' | relative_url }}" alt="The laptop graph for The General, garden scene, five groups" loading="lazy"></a><figcaption><em>The General</em>, the garden (laptop graph). <a href="{{ '/images_kebab/workflows/general-garden-graph.jpg' | relative_url }}">Open full size</a>.</figcaption></figure>

<div class="wf-steps">
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/general-garden-step1.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-step1.jpg' | relative_url }}" alt="Step 1 of the graph: Clip and palette" loading="lazy"></a><p><strong>1 · Clip and palette</strong> A small copy of the clip guides the motion. The palette suggests skin, clothing, plants and materials.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/general-garden-step2.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-step2.jpg' | relative_url }}" alt="Step 2 of the graph: Prepare H3" loading="lazy"></a><p><strong>2 · Prepare H3</strong> The model is loaded and the prompt tells H3 to keep the geometry, timing and movement of the source.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/general-garden-step3.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-step3.jpg' | relative_url }}" alt="Step 3 of the graph: Generate colour" loading="lazy"></a><p><strong>3 · Generate colour</strong> H3 generates a colour video, 124 real frames. This stage takes the longest.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/general-garden-step4.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-step4.jpg' | relative_url }}" alt="Step 4 of the graph: Keep the original picture" loading="lazy"></a><p><strong>4 · Keep the original picture</strong> The original master supplies brightness, detail and timing. The new colour is registered to it and kept consistent as the shot moves.</p></div>
  <div class="wf-item"><a href="{{ '/images_kebab/workflows/general-garden-step5.jpg' | relative_url }}"><img src="{{ '/images_kebab/workflows/general-garden-step5.jpg' | relative_url }}" alt="Step 5 of the graph: Save and review" loading="lazy"></a><p><strong>5 · Save and review</strong> Check moving faces, hands, objects that enter, and whether the colour holds through the shot.</p></div>
</div>

More on [black-and-white colourization]({{ '/black-and-white-colourization/' | relative_url }}).

## Questions from the workshop

**Which models?** Qwen Image Edit (2511) for single frames, MiniMax H3 with Alibaba's Fun ControlNet for whole shots, and Wan 2.1 VACE for healing and gaps. Most open-weight image and video models right now come from Chinese companies. They are general-purpose models made to create and edit images, so the work is in constraining them to restoration.

**Why open-weight models, run locally?** Three reasons. Cloud services for these models are expensive at the scale of a whole shot or a whole film. Many of them restrict what footage you can upload, and client footage often can't leave the building anyway. And you need a lot of trial and error, which only works when the pipeline is yours. Small tests on cloud services are fine.

**What does it cost?** The hardware and the electricity. Once you have a capable GPU, a run costs nothing per frame, only time. See [where things stand]({{ '/research-status/' | relative_url }}#hardware) for what each area needs.

**Did you train your own model?** I tried, and it didn't work out: a lot of time and money for nothing usable. The exception is the small [Temporal CbCr]({{ '/temporal-cbcr/' | relative_url }}) adapter, which is trained for one shot in minutes.

**Will it always look like this?** Probably not. The graphs are complicated because ComfyUI gives you every control at once. In the end most people should only see the input and the output, with the graph underneath. Until then, this page is the graph.

## What the graphs don't show

The graphs are one run. Around each of them sits the work that decides whether a result is any good: choosing and aligning the material, reviewing every result at full size and in motion, sending it back, and writing down what the model did. None of it is one click. Every example has a [record]({{ '/records/' | relative_url }}) with its source, models and settings.
