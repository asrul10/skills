#!/usr/bin/env python3
import argparse
import base64
import os
import sys
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("Error: openai package not installed. Run: pip install openai", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Generate images via OpenAI Image API")
    parser.add_argument("--prompt", required=True, help="Text prompt")
    parser.add_argument("--model", default="gpt-image-2")
    parser.add_argument("--size", default=None)
    parser.add_argument("--quality", default=None, choices=["low", "medium", "high", "auto"])
    parser.add_argument("--format", default=None, choices=["png", "jpeg", "webp", "gif"])
    parser.add_argument("--compression", type=int, default=None, choices=range(0, 101))
    parser.add_argument("--background", default=None, choices=["opaque", "transparent", "auto"])
    parser.add_argument("--image-file", default=None, help="Input image for editing")
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    client = OpenAI(api_key=api_key)

    kwargs = {"model": args.model, "prompt": args.prompt}

    if args.size:
        kwargs["size"] = args.size
    if args.quality:
        kwargs["quality"] = args.quality
    if args.format:
        kwargs["format"] = args.format
    if args.compression is not None:
        kwargs["compression"] = args.compression
    if args.background:
        kwargs["background"] = args.background
    if args.image_file:
        img_path = Path(args.image_file)
        if img_path.exists():
            import mimetypes
            mime = mimetypes.guess_type(str(img_path))[0] or "image/png"
            b64 = base64.b64encode(img_path.read_bytes()).decode()
            kwargs["image"] = f"data:{mime};base64,{b64}"
        else:
            kwargs["image"] = args.image_file

    result = client.images.generate(**kwargs)

    for i, item in enumerate(result.data):
        if item.b64_json:
            data = base64.b64decode(item.b64_json)
            while True:
                path = input(f"Save image {i+1} as: ").strip()
                if path:
                    break
                print("Path cannot be empty.")
            Path(path).write_bytes(data)
            print(f"Saved: {path}")
        if hasattr(item, "revised_prompt") and item.revised_prompt:
            print(f"Revised prompt: {item.revised_prompt}")


if __name__ == "__main__":
    main()
