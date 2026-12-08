#!/usr/bin/env python3
import argparse
import json
import os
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


def grade(question: str, answer: str, provider_response: str):
    prompt = Path("grader_template.txt").read_text(encoding="utf-8")
    prompt = prompt.replace("{question}", question).replace("{gold}", answer).replace("{answer}", provider_response)

    response = requests.post(
        os.environ["OPENAI_BASE_URL"].rstrip("/") + "/chat/completions",
        headers={"Authorization": f"Bearer {os.environ['OPENAI_API_KEY']}"},
        json={
            "model": os.environ["GRADER_MODEL"],
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0,
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--run", required=True)
    parser.add_argument("--env", default=".env")
    args = parser.parse_args()

    load_env(args.env)
    for result_path in Path(args.run).glob("*/results.jsonl"):
        graded_path = result_path.parent / "graded.jsonl"
        with open(result_path, encoding="utf-8") as src, open(graded_path, "w", encoding="utf-8") as dst:
            for line in src:
                record = json.loads(line)
                question = record.get("question", "")
                gold = record.get("answer", "")
                provider_text = json.dumps(record.get("response"), ensure_ascii=False)
                try:
                    record["grade"] = grade(question, gold, provider_text)
                except Exception as exc:
                    record["grade_error"] = str(exc)
                dst.write(json.dumps(record, ensure_ascii=False) + "\n")
        print("graded ->", graded_path)


if __name__ == "__main__":
    main()
