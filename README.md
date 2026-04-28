# CWK Batch Selector 🎯

A ComfyUI custom node that **pauses** the workflow when a batch of images arrives, lets you **pick which image(s) to keep**, and then resumes downstream execution. Press **Re‑Generate** to re‑run the upstream batch instead.

![status](https://img.shields.io/badge/ComfyUI-custom%20node-89b4fa)

## Features
- Pause‑and‑pick UI rendered directly inside the node (no modal popups).
- Multi‑select (Send forwards an `IMAGE` batch + matching `LATENT` batch).
- **Re‑Generate** button re‑queues the prompt to roll a new batch upstream.
- **Cancel** stops the run cleanly.
- Batch size of 1 is auto‑passed through (no UI shown).
- Double‑click an image to zoom; arrow keys / on‑screen arrows to flip.

## Installation
**ComfyUI‑Manager** *(recommended once published)* → search `CWK Batch Selector`.

**Manual:**
```bash
cd ComfyUI/custom_nodes
git clone https://github.com/cowneko/CWK_Batch_Selector.git
```
Restart ComfyUI.

## Inputs / Outputs
| Port      | Type    | Notes                                      |
|-----------|---------|--------------------------------------------|
| `images`  | IMAGE   | Required. The batch to choose from.        |
| `latents` | LATENT  | Optional. Forwarded for the same indices.  |
| `images`  | IMAGE   | Output. Only the selected images.          |
| `latents` | LATENT  | Output. Matching latents (if provided).    |
| `indexes` | STRING  | Comma‑separated indices of the selection.  |

## License
MIT © cowneko