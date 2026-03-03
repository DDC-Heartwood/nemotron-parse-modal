"""Client for Nemotron Parse on Modal.

Usage:
    python client.py document.png
    python client.py document.png --strip
"""

import base64
import os
import re
import sys
from pathlib import Path

import httpx
from dotenv import load_dotenv

load_dotenv()

# Modal endpoint URL — printed by `modal deploy serve.py`
BASE_URL = os.getenv("NEMOTRON_URL")

# Modal proxy auth (set these if you enable requires_proxy_auth)
MODAL_KEY = os.getenv("MODAL_KEY")
MODAL_SECRET = os.getenv("MODAL_SECRET")

# Task prompts from NVIDIA docs (model always produces coordinates/classes)
TASKS = {
    # Full: bounding boxes + class labels + markdown + no-text detection
    "full": "</s><s><predict_bbox><predict_classes><output_markdown><predict_no_text_in_pic>",
}

# Pattern matching coordinate tags <x_0.1234><y_0.5678> and class tags <class_Foo>
_TAGS_RE = re.compile(r"<x_[\d.]+>|<y_[\d.]+>|<class_[^>]+>")

MODEL_NAME = "nvidia/NVIDIA-Nemotron-Parse-v1.2"


def strip_tags(text: str) -> str:
    """Remove coordinate and class tags, returning clean markdown."""
    return _TAGS_RE.sub("", text)


def parse_document(image_path: str) -> str:
    if not BASE_URL:
        print("Set NEMOTRON_URL to your Modal endpoint URL.", file=sys.stderr)
        sys.exit(1)

    with open(image_path, "rb") as f:
        b64 = base64.b64encode(f.read()).decode()

    ext = image_path.rsplit(".", 1)[-1].lower()
    mime_map = {"png": "image/png", "jpg": "image/jpeg", "jpeg": "image/jpeg", "tiff": "image/tiff"}
    mime = mime_map.get(ext, "image/png")

    headers: dict[str, str] = {}
    if MODAL_KEY and MODAL_SECRET:
        headers["Modal-Key"] = MODAL_KEY
        headers["Modal-Secret"] = MODAL_SECRET

    resp = httpx.post(
        f"{BASE_URL}/v1/chat/completions",
        json={
            "model": MODEL_NAME,
            "messages": [
                {
                    "role": "user",
                    "content": [
                        {"type": "text", "text": TASKS["full"]},
                        {"type": "image_url", "image_url": {"url": f"data:{mime};base64,{b64}"}},
                    ],
                }
            ],
            "max_tokens": 8994,
            "temperature": 0.0,
            "repetition_penalty": 1.1,
            "top_k": 1,
            "skip_special_tokens": False,
        },
        headers=headers,
        timeout=600,  # first request can take ~5min (cold start + model load)
        follow_redirects=True,
    )
    resp.raise_for_status()
    return resp.json()["choices"][0]["message"]["content"]


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Parse a document image via Nemotron Parse.")
    parser.add_argument("image", help="Path to the input image")
    parser.add_argument("-o", "--output", help="Output path (default: <image>.txt)")
    parser.add_argument("-s", "--strip", action="store_true",
                        help="Strip coordinate/class tags from output (clean markdown)")
    args = parser.parse_args()

    result = parse_document(args.image)
    if args.strip:
        result = strip_tags(result)

    out_path = Path(args.output) if args.output else Path(args.image).with_suffix(".txt")
    out_path.write_text(result)
    print(f"Saved to {out_path}")
