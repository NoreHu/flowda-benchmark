#!/usr/bin/env python3
import argparse
import json
import os
import time
from pathlib import Path

import requests


def load_env(path: str | None):
    if not path:
        return
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ.setdefault(key.strip(), value.strip())


def search(provider: str, query: str):
    with open("providers.json", encoding="utf-8") as f:
        cfg = json.load(f)[provider]

    endpoint = os.getenv(cfg.get("endpoint_env", ""), cfg.get("endpoint"))
    api_key = os.getenv(cfg.get("api_key_env", ""))
    payload_template = os.getenv(cfg.get("payload_template_env", ""), '{"query": "{query}"}')

    if not endpoint:
        raise ValueError(f"{provider}: missing endpoint")
    if not api_key:
        raise ValueError(f"{provider}: missing API key")

    payload = json.loads(payload_template.replace("{query}", query.replace('"', '\\"')))
    headers = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    started = time.perf_counter()
    response = requests.post(endpoint, headers=headers, json=payload, timeout=30)
    elapsed = time.perf_counter() - started
    response.raise_for_status()
    return {
        "status_code": response.status_code,
        "latency_s": round(elapsed, 4),
        "response": response.json(),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--providers", nargs="+", required=True)
    parser.add_argument("--out", default=None)
    parser.add_argument("--env", default=".env")
    args = parser.parse_args()

    load_env(args.env)
    run_dir = Path(args.out or time.strftime("runs/%Y-%m-%d-%H%M%S"))
    run_dir.mkdir(parents=True, exist_ok=True)

    questions = [json.loads(line) for line in open(args.input, encoding="utf-8") if line.strip()]

    for provider in args.providers:
        provider_dir = run_dir / provider
        provider_dir.mkdir(parents=True, exist_ok=True)
        with open(provider_dir / "results.jsonl", "w", encoding="utf-8") as out:
            for item in questions:
                record = {"id": item["id"], "question": item["question"], "provider": provider}
                try:
                    record.update(search(provider, item["question"]))
                except Exception as exc:
                    record.update({"error": str(exc), "status_code": None, "latency_s": None})
                out.write(json.dumps(record, ensure_ascii=False) + "\n")
        print(provider, "->", provider_dir / "results.jsonl")


if __name__ == "__main__":
    main()
