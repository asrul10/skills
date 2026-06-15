#!/usr/bin/env python3
import argparse
import base64
import json
import os
import sys
from pathlib import Path

try:
    from openai import OpenAI
except ImportError:
    print("Error: openai package not installed. Run: pip install openai", file=sys.stderr)
    sys.exit(1)


def main():
    parser = argparse.ArgumentParser(description="Generate images via Responses API")
    parser.add_argument("--prompt", required=True, help="Text prompt")
    parser.add_argument("--model", default="gpt-5.5")
    parser.add_argument("--action", default="auto", choices=["auto", "generate", "edit"])
    parser.add_argument("--size", default=None)
    parser.add_argument("--quality", default=None, choices=["low", "medium", "high", "auto"])
    parser.add_argument("--format", default=None, choices=["png", "jpeg", "webp", "gif"])
    parser.add_argument("--compression", type=int, default=None, choices=range(0, 101))
    parser.add_argument("--background", default=None, choices=["opaque", "transparent", "auto"])
    parser.add_argument("--prev-response-id", default=None)
    parser.add_argument("--image-call-id", default=None)
    parser.add_argument("--tool-choice", default=None)
    args = parser.parse_args()

    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        print("Error: OPENAI_API_KEY not set", file=sys.stderr)
        sys.exit(1)

    client = OpenAI(api_key=api_key)

    tool_config = {"type": "image_generation", "action": args.action}
    if args.size:
        w, h = args.size.lower().split("x")
        tool_config["size"] = {"width": int(w), "height": int(h)}
    if args.quality:
        tool_config["quality"] = args.quality
    if args.format:
        tool_config["format"] = args.format
    if args.compression is not None:
        tool_config["compression"] = args.compression
    if args.background:
        tool_config["background"] = args.background

    body = {
        "model": args.model,
        "input": args.prompt,
        "tools": [tool_config],
    }
    if args.tool_choice:
        body["tool_choice"] = json.loads(args.tool_choice)
    if args.prev_response_id:
        body["previous_response_id"] = args.prev_response_id
    if args.image_call_id:
        body["input"] = [
            {"role": "user", "content": [{"type": "input_text", "text": args.prompt}]},
            {"type": "image_generation_call", "id": args.image_call_id},
        ]

    response = client.responses.create(**body)

    for output in response.output:
        if output.type == "image_generation_call" and output.result:
            data = base64.b64decode(output.result)
            while True:
                path = input("Save image as: ").strip()
                if path:
                    break
                print("Path cannot be empty.")
            Path(path).write_bytes(data)
            print(f"Saved: {path}")
            if hasattr(output, "revised_prompt") and output.revised_prompt:
                print(f"Revised prompt: {output.revised_prompt}")
            print(f"Image call ID: {output.id}")


if __name__ == "__main__":
    main()
