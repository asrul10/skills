---
name: gpt-image-2
description: Generate and edit images using OpenAI's gpt-image-2 model via the Image API or Responses API tool
license: MIT
compatibility: opencode
metadata:
  api: openai
  model: gpt-image-2
---

## What I do

- Generate and edit images from text prompts using `gpt-image-2` via two scripts in this directory
- Prompt the user where to save each output image (interactive)
- Support multi-turn editing via previous response IDs or image generation call IDs

## Scripts

### `scripts/generate-image.py` — Image API (single generation/editing)

```
scripts/generate-image.py --prompt "a cat wearing a hat"
scripts/generate-image.py --prompt "edit this" --image-file input.png
scripts/generate-image.py --prompt "a cat" --size 1792x1024 --quality high --format webp
```

Supports: `--model`, `--prompt`, `--size`, `--quality`, `--format`, `--compression`, `--background`, `--image-file`

### `scripts/generate-image-responses.py` — Responses API (conversational, multi-turn)

```
scripts/generate-image-responses.py --prompt "a cat wearing a hat"
scripts/generate-image-responses.py --prompt "make it blue" --prev-response-id resp_abc123
scripts/generate-image-responses.py --prompt "a cat" --action generate
scripts/generate-image-responses.py --prompt "add a scarf" --image-call-id ig_abc123
```

Additional flags: `--action` (auto/generate/edit), `--prev-response-id`, `--image-call-id`, `--tool-choice`

## When to use me

Use this when a user asks to create, generate, draw, or edit an image. Use `generate-image.py` for single prompt-to-image tasks. Use `generate-image-responses.py` when the request is part of a multi-turn conversation or needs iterative editing. The user must have `$OPENAI_API_KEY` set. The scripts expect `pip install openai`.
