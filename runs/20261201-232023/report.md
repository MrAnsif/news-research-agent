# Research report
**Goal:** Research and summarize the top 3 developments in open-source LLMs from the last week.

_Generated 2026-12-01T17:51:42+00:00 by `minimaxai/minimax-m3.1-flash` | window: last 7 days_

## Summary
The strongest development this week is NVIDIA's announcement of a broad open-model portfolio spanning enterprise agents, robotics, autonomous driving and healthcare, with Nemotron 4 Super slated for early 2027. A second theme is the proliferation of open tooling and datasets that make open-weight models cheaper and easier to run, including Japanese pretraining corpora and low-cost RL training. A third theme is the growing policy and commercial debate over open-weight versus proprietary AI, with reporting on Washington scrutiny and enterprise supply-chain strategy.

## Top developments
### 1. NVIDIA announces a wide slate of open models, led by Nemotron 4 Super
A single vendor is pushing open models across agentic coding, enterprise decision-making, robotics, autonomous driving and biology, which broadens the competitive surface for open-weight releases and signals continued large-scale investment in the open model ecosystem.

- NVIDIA announced new open models and tools spanning enterprise platforms, financial services, robotics, autonomous vehicles and healthcare. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "NVIDIA today announced new open models and tools to advance U.S. technology leadership across virtually every domain"
- Nemotron 4 Super is claimed to generate tokens five times faster than its class while maintaining frontier accuracy on agentic tasks. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "delivers the highest efficiency in its class to generate tokens 5x faster with frontier accuracy for agentic tasks"
- Nemotron 4 Super is planned to debut first in the new Nemotron 4 open model family in early 2027. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "will be the first to debut in the new Nemotron 4 open model family, coming in early 2027"
- NVIDIA introduced Nemotron 3.5 Decision as a new open, post-trainable model for fast agent and application decisions. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "NVIDIA Nemotron 3.5 Decision, a new open, post-trainable decision model, makes fast, accurate choices"
- NVIDIA released the CodonFM 5B open model for digital biology through NVIDIA BioNeMo. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "the NVIDIA CodonFM 5B open model, available through NVIDIA BioNeMo, unlocks new therapeutic designs"
- GR00T 2 is described as an open frontier world action model for robotics built on NVIDIA Cosmos. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "GR00T 2 — an open frontier world action model built on NVIDIA Cosmos — helps robots learn dexterous skills"
- Alpamayo 2 Edge extends autonomous mobility to industrial vehicles, humanoids, mobile robots and quadrupeds. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "NVIDIA Alpamayo 2 Edge brings autonomous mobility beyond passenger cars to industrial vehicles, humanoids, mobile robots and quadrupeds"
- The Model Risk Bench framework was introduced with contributions from Microsoft and other ecosystem partners. **[S37]**(https://nvidianews.nvidia.com/news/nvidia-open-models-advance-frontier-for-enterprises-and-industries) (2026-12-01)
  > "New Model Risk Bench, drawing on contributions from Microsoft and broader ecosystem partners, equips enterprises with a framework"

### 2. Open tooling and datasets lower the cost of building and running open-weight models
Community projects released this week target practical bottlenecks in the open-weight ecosystem: training cost, data availability for non-English languages, and running models locally on consumer hardware.

- PocketRL is an open repository for RL training that reportedly trains a 7B model on a single RTX 5090 in under eight hours for $4.71. **[S9]**(https://github.com/dualverse-ai/pocketrl) (2026-11-30)
  > "A 7B model trains on a single RTX 5090 in less than 8 hours, at a cost of $4.71"
- PocketRL claims to reduce memory use from 113 GiB to 18 GiB. **[S9]**(https://github.com/dualverse-ai/pocketrl) (2026-11-30)
  > "PocketRL uses two ideas to bring memory use from 113 GiB down to 18 GiB"
- PocketRL is reported to scale to a 27B model on four RTX 5090 GPUs at a cost of $23.53. **[S9]**(https://github.com/dualverse-ai/pocketrl) (2026-11-30)
  > "It scales up to a 27B model, which fits on four 5090s and trains for only $23.53"
- Two open Japanese pretraining datasets, ClimbLab-Ja and ClimbMix-Ja, were built by adapting NVIDIA's Nemotron-CLIMB pipeline. **[S8]**(https://kantahayashiai.github.io/posts/climblab-ja-and-climbmix-ja/) (2026-11-30)
  > "I adapted NVIDIA's Nemotron-CLIMB pipeline to build two open Japanese pretraining datasets"
- The Japanese datasets are reported to contain roughly 361B tokens for ClimbLab-Ja and 115B tokens for ClimbMix-Ja. **[S8]**(https://kantahayashiai.github.io/posts/climblab-ja-and-climbmix-ja/) (2026-11-30)
  > "(ClimbLab-Ja ~361B tokens & ClimbMix-Ja ~115B tokens)"
- The author says filtering and optimizing the data mixture improved token efficiency relative to the original dataset. **[S8]**(https://kantahayashiai.github.io/posts/climblab-ja-and-climbmix-ja/) (2026-11-30)
  > "By filtering and optimizing the data mixture, I was able to improve token efficiency a lot"
- WebBrain is an open-source browser agent that runs against local LLMs via Ollama and llama.cpp. **[S4]**(https://github.com/webbrain-one/webbrain) (2026-11-29)
  > "WebBrain – Open-source browser agent for local LLMs (Ollama, llama.cpp)"
- An audit of 32 open-source apps found that 26 paid for LLM tokens they did not need. **[S5]**(https://lmwarden.com/leanprompt/audits/) (2026-11-28)
  > "We audited 32 open-source apps; 26 pay for LLM tokens they don't need"

### 3. Open-weight AI becomes a policy and enterprise-strategy battleground
Open-weight models are increasingly framed not just as a technical choice but as a matter of national technology leadership and supply-chain risk, which could shape regulation and enterprise procurement.

- Reuters reported that Huang's return to Nvidia brought the open-weight AI debate to the forefront in Washington. **[S11]**(https://news.google.com/rss/articles/CBMiugFBVV95cUxQcE80eU84aDZfY24tLUhfMURrVFZHdkt3UHZuNjcxOXA3MUdWU0ZXUV9Od0d2QUJUWVFtZEN4X19BekxhdUFzcUNlVFYtZVdiMHgtTEFPQWtxU2xIS2NwUW1HVzJkUjNRS2tiMkJEa1ltcG42enk0czYyQXNjN0xibUd1SFNGU3pzd1diLWxDcFlmUVVqUmRoNVJ5VzVDNUVmMDJNRmxTY2dJSjJ3MGk4UUNhTk9DaGNLQ1E?oc=5) (2026-11-24)
  > "Huang's return to Nvidia brings open-weight AI debate to forefront in Washington"
- Ant Group unveiled open-weight medical AI models. **[S12]**(https://news.google.com/rss/articles/CBMipwFBVV95cUxNSjIzaWlxUy1FUmQtUHZkQlRLbzlqaXliUHJMLTBsOUlva3I0dFphQVFNcmI1WnpJRjdxQVZ4b0dKWU0zMkJJNDNIS2JxTThZaTU2ZTZ0eFpmbU5NblBDbnBkY055NWJmNldVck5YQ04ySU8wVDZFWXcwM2NlM0VjNGxDZC1fN1R1am1yV1I3QTJ5YmFwSFFGMFZuZlJsdnRiVW1vQ3J3UQ?oc=5) (2026-11-30)
  > "Ant Group unveils open-weight medical AI models and more briefs"
- Logistics Viewpoints argued that supply chains need a hybrid strategy combining open-weight and proprietary AI. **[S13]**(https://news.google.com/rss/articles/CBMivAFBVV95cUxQTWxlc1ZnaWtnaUN2dkJlQ3BzZEhoNmVpcFBtLTNpNTBKUDNKMzRPR29jMGxaZ0FWNWp3MXo3bVh1MmphbnF3Z2RXaGZPVEZmeTk4WnRNTHNpUTNnUE5nNndHaGs3NVFBTDNXWnZiM3NzcTF2bEdjY0FSdmQtdFRWR3ZPNm5xYlR2R0dNckhpaGprcEo2czIwZWZoNTgxRlEzckM0SVZhTWczMXNUUmRGRDRxQm03NlJSTDFJVA?oc=5) (2026-11-30)
  > "Open-Weight vs. Proprietary AI: Why Supply Chains Need a Hybrid Model Strategy"

## Verification audit
19 of 19 claims passed automatic quote verification.

## Agent trace
**Plan**
- Interpretation: Identify and summarize the three most significant open-source LLM releases or developments announced between roughly 2026-11-24 and 2026-12-01.
- planned `hn_search`: Find community-discussed open LLM releases: query 'open LLM', days 7
- planned `bing_news`: Get news headlines with fetchable URLs: query 'open source LLM', days 7
- planned `google_news`: Broaden coverage across outlets: query 'open-weight model', days 7
- planned `hf_models`: List trending new text-generation models with licenses: query 'llama', days 7
- planned `hf_models`: Check other popular open model families: query 'qwen', days 7
- planned `arxiv_search`: Surface relevant research: query 'open LLM', days 7
- planned `fetch_article`: Read full details on the top 2-3 candidates from HN/Bing source_ids

**Steps executed**
1. OK - hn_search(query='open LLM', days='7') -> 10 item(s): S1, S2, S3, S4, S5, S6, S7, S8, S9, S10
2. FAIL - bing_news(query='open source LLM', days='7') returned 0 results
3. FAIL - bing_news(query='open weights', days='7') returned 0 results
4. OK - google_news(query='open-weight model', days='7') -> 10 item(s): S11, S12, S13, S14, S15, S16, S17, S18, S19, S20
5. FAIL - bing_news(query='Nemotron', days='7') returned 0 results
6. FAIL - bing_news(query='LLM', days='7') returned 0 results
7. OK - hf_models(query='LingSante', days='7') -> 2 item(s): S21, S22
8. OK - hf_models(query='Nemotron', days='7') -> 8 item(s): S23, S24, S25, S26, S27, S28, S29, S30
9. OK - hn_search(query='Nemotron', days='7') -> 8 item(s): S31, S32, S33, S31, S8, S34, S35, S36
10. OK - fetch_article(url='https://nvidianews.nvidia.com/news/nvidia-open-models-advanc') -> 1 item(s): S37

**Failures and recovery**
- step 2 `bing_news` empty: 0 results -> recovered by step 4: google_news
- step 3 `bing_news` empty: 0 results -> recovered by step 4: google_news
- step 5 `bing_news` empty: 0 results -> recovered by step 7: hf_models
- step 6 `bing_news` empty: 0 results -> recovered by step 7: hf_models

## Limitations
- Four news-search tool calls returned zero results, so coverage of the week is incomplete and skewed toward Hacker News submissions and a single NVIDIA press release.
- Most evidence items are Hacker News titles and short excerpts with very low engagement (often 0-3 points), so community interest in most projects is minimal.
- Several key sources (S11, S12, S13) are headline-only Google News RSS entries with no article body, so their claims could not be verified beyond the headlines.
- Performance and cost figures for PocketRL, Nemotron 4 Super and the Japanese datasets are self-reported by the projects or vendors and were not independently corroborated in the available evidence.
- No evidence was found on major model releases from other leading open-weight labs such as Meta, Mistral, Alibaba or DeepSeek during the period.
- The NVIDIA article text is truncated mid-sentence, so additional details of the announcement may be missing.
