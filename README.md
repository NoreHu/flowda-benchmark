# Flowda API Benchmark 2026

Open benchmark of AI web scraping and extraction APIs. Flowda is compared against Firecrawl, Tavily, Context.dev, Exa, Bright Data, Jina AI, and Oxylabs.

This repo is inspired by [cloro-dev/web-search-api-benchmark](https://github.com/cloro-dev/web-search-api-benchmark). The structure and benchmark idea are reused, but the implementation and content here are written for Flowda.

## Public test context
In June 2026, a public AI scraping benchmark re-checked pricing pages and re-ran a standard Hacker News top-stories test.

| Tool | Score | Cost per 1M pages | Takeaway |
|---|---:|---:|---|
| Flowda | — | — | Our product. Adds a benchmark reference for reliable extraction and cost efficiency. |
| Firecrawl | 10/10 | $666 | Best LLM-ready content tool. 1 credit per page for scrape/crawl. Extract is token-metered at 15 tokens per credit. |
| ScrapeGraphAI | 10/10 | $2,000 | SmartScraper 10 credits/page; Markdownify 2 credits/page. Bundles proxy rotation and anti-bot, but harder to debug on hard targets. |
| Skrape.ai | 9.5/10 | $5,000 | Schema-first developer experience. 1 credit HTML-to-Markdown; 5 credits AI extraction. |
| Crawl4AI | 7/10 | varies | Best open-source option; Playwright plus local LLMs. |
| Scrapy-LLM | 4/10 | varies | Useful mainly inside existing Scrapy codebases. |
| LLM Scraper | 3/10 | varies | Node plus Playwright experiments. |
| AutoScraper | 1/10 | varies | Training-data-driven extraction, unstable. |

Cost reality check at scale, roughly per 1M pages:

- Firecrawl scrape/crawl: ~$599 on the Scale plan
- ScrapeGraphAI Markdownify: ~$3,400/yr effective
- Skrape.ai Markdown: ~$5,000 on Pro
- Open source + GPT-4o mini: ~$480 in LLM fees alone, plus infra/proxies on top
- Firecrawl Extract can balloon to tens of thousands per million pages depending on page length

## Practical positioning
- Firecrawl is the strongest LLM-ready content tool.
- ScrapeGraphAI bundles proxy rotation and anti-bot, but becomes harder to debug on genuinely hard targets.
- Bright Data's Unlocker is best when the target is the bottleneck, not the extraction.
- Apify is the ecosystem play, not the cheapest option.
- Browse AI is the best no-code option for non-technical teams.
- Scrapy + Playwright remains the backbone for 100k+ page workloads.
- Most "AI scrapers" still need fetching, anti-bot handling, proxy rotation, retries, and parsing underneath the AI layer.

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
