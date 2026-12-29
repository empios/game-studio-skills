#!/usr/bin/env python3
"""Minimal local ComfyUI API batch runner (loopback only, stdlib Python)."""

from __future__ import annotations

import argparse
import copy
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path
from typing import Any


def patch_workflow(workflow: dict[str, Any], prompt_text: str, negative_text: str | None, seed: int) -> dict[str, Any]:
    wf = copy.deepcopy(workflow)
    patched_seed = False
    patched_pos = False
    for node_id, node in wf.items():
        if not isinstance(node, dict):
            continue
        inputs = node.get("inputs", {})
        ctype = str(node.get("class_type", ""))
        if not isinstance(inputs, dict):
            continue
        if "seed" in inputs and isinstance(inputs["seed"], (int, float)):
            inputs["seed"] = int(seed)
            patched_seed = True
        if "noise_seed" in inputs and isinstance(inputs["noise_seed"], (int, float)):
            inputs["noise_seed"] = int(seed)
            patched_seed = True
        if ctype == "CLIPTextEncode" and "text" in inputs and isinstance(inputs["text"], str):
            title = str(node.get("_meta", {}).get("title", "")).lower()
            if "neg" in title and negative_text is not None:
                inputs["text"] = negative_text
            elif not patched_pos and "neg" not in title:
                inputs["text"] = prompt_text
                patched_pos = True
    if not patched_seed:
        print("WARN: no seed/noise_seed input found in workflow JSON", file=sys.stderr)
    if not patched_pos:
        print("WARN: no positive CLIPTextEncode text input patched", file=sys.stderr)
    return wf


def http_json(url: str, payload: dict[str, Any] | None = None) -> dict[str, Any]:
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    headers = {"Content-Type": "application/json"} if data else {}
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data else "GET")
    with urllib.request.urlopen(req, timeout=30) as resp:
        return json.loads(resp.read().decode("utf-8"))


def main() -> int:
    parser = argparse.ArgumentParser(description="Submit seeded batch jobs to local ComfyUI API.")
    parser.add_argument("--server", default="http://127.0.0.1:8188", help="Loopback ComfyUI URL")
    parser.add_argument("--workflow", required=True, help="ComfyUI workflow exported in API JSON format")
    parser.add_argument("--prompt", required=True, help="Positive prompt text")
    parser.add_argument("--negative", default=None, help="Optional negative prompt text")
    parser.add_argument("--seed", type=int, default=1000, help="Base seed (incremented per run)")
    parser.add_argument("--count", type=int, default=1, help="Number of seeded runs")
    parser.add_argument("--out", default="./out/comfyui", help="Directory for outputs & run metadata")
    parser.add_argument("--dry-run", action="store_true", help="Validate & emit run metadata without calling ComfyUI")
    args = parser.parse_args()

    parsed = urllib.parse.urlparse(args.server)
    if parsed.hostname not in ("127.0.0.1", "localhost", "::1"):
        print("ERROR: refusing non-loopback ComfyUI server URL for safety.", file=sys.stderr)
        return 2

    wf_path = Path(args.workflow)
    workflow = json.loads(wf_path.read_text(encoding="utf-8"))
    if not isinstance(workflow, dict) or not workflow:
        print("ERROR: workflow JSON must be a non-empty object.", file=sys.stderr)
        return 2

    out_dir = Path(args.out)
    runs_meta: list[dict[str, Any]] = []
    for i in range(max(1, args.count)):
        run_seed = args.seed + i
        patched = patch_workflow(workflow, args.prompt, args.negative, run_seed)
        meta: dict[str, Any] = {
            "index": i,
            "seed": run_seed,
            "workflow": str(wf_path),
            "prompt": args.prompt,
            "negative": args.negative,
            "nodes": len(patched),
        }
        if args.dry_run:
            meta["status"] = "DRY-RUN"
            runs_meta.append(meta)
            print(f"[DRY-RUN] run={i} seed={run_seed} nodes={len(patched)} workflow={wf_path.name}")
            continue

        out_dir.mkdir(parents=True, exist_ok=True)
        try:
            resp = http_json(f"{args.server.rstrip('/')}/prompt", {"prompt": patched})
        except urllib.error.URLError as exc:
            print(f"ERROR: cannot reach ComfyUI at {args.server}: {exc}", file=sys.stderr)
            return 1
        prompt_id = resp.get("prompt_id")
        meta["prompt_id"] = prompt_id
        if prompt_id:
            # Poll history for completion (max 120s per image).
            deadline = time.time() + 120
            while time.time() < deadline:
                hist = http_json(f"{args.server.rstrip('/')}/history/{prompt_id}")
                if prompt_id in hist:
                    meta["outputs"] = hist[prompt_id].get("outputs", {})
                    break
                time.sleep(1.5)
        runs_meta.append(meta)
        print(f"SUBMITTED run={i} seed={run_seed} prompt_id={prompt_id}")

    if not args.dry_run:
        out_dir.mkdir(parents=True, exist_ok=True)
        meta_path = out_dir / "batch.run.json"
        meta_path.write_text(json.dumps({"server": args.server, "runs": runs_meta}, indent=2) + "\n", encoding="utf-8")
        print(f"WROTE metadata: {meta_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
