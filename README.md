# Flowda API Benchmark 2026

Open benchmark of web search and data extraction APIs for AI agents. Flowda is compared against Firecrawl, Tavily, Context.dev, Exa, Bright Data, Jina AI, and Oxylabs.

This repo is inspired by [cloro-dev/web-search-api-benchmark](https://github.com/cloro-dev/web-search-api-benchmark). The structure and benchmark idea are reused, but the implementation and content here are written for Flowda.

## Providers
| Provider | Category | Example endpoint source |
|---|---|---|
| Flowda | Web search / extraction | configurable |
| Firecrawl | Web crawl / extraction | https://api.firecrawl.dev |
| Tavily | Web search | https://api.tavily.com |
| Context.dev | Web context / search | configurable |
| Exa | Neural search | https://api.exa.ai |
| Bright Data | Web data / scraping | configurable |
| Jina AI | Reader / search | https://r.jina.ai |
| Oxylabs | Web scraping / data | configurable |

## Status
This is an initial scaffold. Real benchmark results will be added after provider runs are completed.

## Run
```bash
cp .env.example .env
pip install requests
python benchmark.py --input data/questions.jsonl --providers flowda firecrawl
python grade.py --run runs/latest
```

## Provider configuration
Each provider is configured through environment variables. See `.env.example`.

At minimum, most providers need:

- the API key
- the endpoint, if the provider does not have a fixed endpoint in `providers.json`
- a JSON payload template, if the provider uses a non-default request shape

## Dataset format
`data/questions.jsonl` uses one JSON object per line:

```json
{"id": "q1", "question": "What is the capital of France?", "answer": "Paris"}
```

## Output layout
Each run is stored under `runs/<timestamp>/<provider>/`:

- `results.jsonl` – raw provider result and latency for each question
- `graded.jsonl` – grader output after evaluation
- `report.md` – generated summary
