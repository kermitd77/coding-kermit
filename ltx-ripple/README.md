# Change 1 picture, AI redoes the whole video (LTX 2.5 + Ripple)

Free ComfyUI workflow from the Coding Kermit video. It takes the movement from your video and the looks from your picture.

**Download:** open [coding_kermit_ripple.json](coding_kermit_ripple.json), click the download button, then drag the file into ComfyUI.

## 1. Files you need

| File | Folder inside `ComfyUI/models` | Where |
|---|---|---|
| `ltx-2.5-22b-distilled-transformer-nvfp4.safetensors` | `diffusion_models` | [Lightricks/LTX-2.5](https://huggingface.co/Lightricks/LTX-2.5) |
| `gemma4-12b-with-proj-ltx-2.5-comfy-int8-convrot.safetensors` | `text_encoders` | same page |
| `ltx-2.5-video-vae-bf16.safetensors` | `vae` | same page |
| `ltx-2.5-audio-vae-bf16.safetensors` | `vae` | same page |
| Ripple LoRA (`LTX25_Ripple_v11.safetensors`) | `loras` | [WepeNerd/LTX-Ripple](https://huggingface.co/WepeNerd/LTX-Ripple) |

The LTX page asks you to sign in to Hugging Face and accept the licence before it lets you download.

If a box turns red, install the missing nodes with ComfyUI Manager. We used **ComfyUI-LTXVideo** and **ComfyUI-KJNodes**.

## 2. Three steps
1. Save the first frame of your video as a picture.
2. Change that picture in any editor (we used FLUX.2 Klein 4B). Keep the character about the same size and in the same place. Draw every body part the video moves: a walk needs knees.
3. In ComfyUI fill in the four orange boxes: **your video**, **your new first picture**, **one line saying what is in the picture**, and **Ripple** (leave it at 1.35). Press Run.

Two example first pictures are in this folder.

## 3. The number that matters: Ripple strength

| Strength | What we got (one run each, same seed) |
|---|---|
| 0.70 | new picture for 1 frame, then the old video came back |
| 1.00 | character held, but the fire stayed realistic |
| **1.35** | everything matched. The Ripple page recommends this too |
| 2.00 | still our character, weaker walk |
| 3.00 | character hardly moved |

Old video leaks back in? Go up a little. Character goes stiff? Come down.

## 4. Settings in the file
- 704 x 1280, 121 frames, 30 fps (about 4 seconds). Keep the frame count at a multiple of 8, plus 1. Change it in all three places: the empty video box, the empty audio box and "Get Image from Batch".
- For a longer video, start the next part from the last frame of the one before.
- With the 4-bit (NVFP4) model, use the "bypass" LoRA loader that is already in the file. With the normal loader the LoRA did nothing for us.
- Tested on one card only: RTX 5070 Ti, 16 GB, with 32 GB of RAM. One clip took about 1.5 to 2.5 minutes.

## 5. What it can't do
Signs, words and numbers get mangled. Make only the character on plain sky, cut it out (we used BiRefNet) and put it in front of a still picture.

## Credits and licences
- The walk comes from a reel by Maya Nazarova: https://www.instagram.com/reel/Dg-7ht_IWeB/ . The reel itself is not included here. Use your own video, or ask first.
- LTX 2.5 is by Lightricks and Ripple is by WepeNerd, both under the LTX-2.x Community License. Companies with 10 million dollars or more in yearly revenue need a paid licence. Read it before commercial use.
- The workflow file and this text: MIT, like the rest of this repository.
