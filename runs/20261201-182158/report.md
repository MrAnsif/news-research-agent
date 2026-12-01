# Research report
**Goal:** Research and summarize the top 3 developments in open-source LLMs from the last week.

_Generated 2026-12-01T12:54:26+00:00 by `minimaxai/minimax-m3.1-flash` | window: last 7 days_

## Summary
The clearest open-source LLM development of the past week is Sber's release of GigaChat 4, a 708B-parameter MIT-licensed open-weights model that Sber says matches leading Chinese and European open models on agentic and coding benchmarks, though no independent evaluation exists yet. A second development is Ant Group's release of the open-weight LingSante-3.1-flash medical model, whose model card explicitly limits it to research rather than clinical decision-making. A third, thinner thread is Tencent's Hy4, an open model whose team published a Reddit AMA, plus a broader signal that sovereignty and data residency are becoming the differentiator for Arabic-language LLMs.

## Top developments
### 1. Sber releases GigaChat 4, a 708B-parameter MIT-licensed open-weights model from Russia
It is the first Russian model reported to be benchmarked in the same range as leading Chinese and European open-weight models, and the MIT license permits unrestricted commercial use of the weights. However, all published scores are Sber's own and no independent evaluator has tested it.

- Sber released GigaChat 4, an open-weights model with 708 billion parameters, under the MIT license. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "Sber, Russia’s largest bank, has released GigaChat 4, a 708-billion-parameter open-weights model."
- The flagship checkpoint GigaChat4-708B-A41B is published on Hugging Face under the MIT license, which permits commercial use. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "The flagship model, GigaChat4-708B-A41B, is on Hugging Face under the MIT license, which permits commercial use."
- Sber unveiled the model on November 26 at its AI Journey conference in Moscow, alongside a smaller 37-billion-parameter sibling. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "Sber unveiled it on November 26 at AI Journey, its annual AI conference in Moscow, along with a smaller 37-billion-parameter sibling."
- The model weights, model card, and technical report were uploaded to Hugging Face on the day of the unveiling. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "the weights went up the same day on Hugging Face along with a model card and a technical report"
- GigaChat 4 combines a Mixture-of-Experts architecture with DeepSeek Sparse Attention and Gated DeltaNet, with 708B total and 41B active parameters per token. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "It combines a Mixture-of-Experts (MoE) architecture with DeepSeek Sparse Attention (DSA) and Gated DeltaNet (GDN) with 708B total parameters and 41B active parameters per token"
- The model card describes GigaChat 4 as a flagship hybrid model of the GigaChat family. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "GigaChat 4 is the flagship hybrid model of the GigaChat family."
- Sber benchmarks GigaChat 4 against DeepSeek V4 Flash, GLM-5.3, Qwen 3.5 397B, and Mistral Large 4. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "Sber benchmarks it directly against DeepSeek V4 Flash, Z.ai’s GLM-5.3, Alibaba’s Qwen 3.5 397B, and Mistral Large 4."
- On several coding and agentic tests, GigaChat 4 lands in the same range as those models and beats them on a couple. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "On several coding and agentic tests, GigaChat 4 lands in the same range as those models, and on a couple it beats them."
- GigaChat 4 leads all models in Sber's comparison on the BFCL v4 function-calling benchmark. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "It leads every model in Sber’s comparison on BFCL v4, which measures function calling"
- All published GigaChat 4 benchmark scores are Sber's own, and no independent evaluator has tested the model. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "these are all Sber’s own numbers. No independent evaluator has tested GigaChat 4 yet."
- Sber did not compare GigaChat 4 against top open-weight models such as Kimi K3 or Qwen 3.8. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "Sber also didn’t compare it against the very top of the open-weights field, such as Kimi K3 or Qwen 3.8."
- GigaChat 4 is a single checkpoint that can answer in instant mode or reason at length, selectable per request, whereas GigaChat 3.5 shipped these as separate models. **[S37]**(https://officechai.com/ai/russias-sber-releases-gigachat-4-matches-deepseek-v4-flash-glm-5-3-on-some-benchmarks/) (2026-11-27)
  > "a single checkpoint that can answer quickly in “instant” mode or think at length in “reasoning” mode, selected per request"
- Both GigaChat 4 and its smaller sibling accept up to 1 million tokens of context at once. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "Both GigaChat 4 and its smaller sibling take in up to 1 million tokens at once"
- Sber says GigaChat 4 runs 40% faster than its predecessor. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "Sber says the model runs 40% faster than its predecessor."
- The technical report states the pretraining corpus contains approximately 15.35 trillion tokens with a pretraining target of 20T tokens. **[S35]**(https://indianstartupnews.com/news/russias-largest-bank-sber-unveils-gigachat-4-ai-model-that-can-solve-complex-tasks-autonomously-12848345) (2026-11-28)
  > "contains approximately 15.35 trillion tokens, with a pretraining target of 20T tokens"

### 2. Ant Group releases open-weight LingSante-3.1-flash for medical research, with explicit non-clinical limits
It is a large open-weight domain model (560B total parameters, 25B active per token) whose model card draws hard boundaries around clinical use, making it a notable example of an open model shipping with usage guardrails rather than clinical claims.

- Ant Group released LingSante-3.1-flash as an open-weight Mixture-of-Experts model with 560B total parameters and 25B activations per token. **[S11]**(https://news.google.com/rss/articles/CBMimAFBVV95cUxOZ2s0YzMxMkMzVnRGLTJ4Q2VmaElBQ2dLaGlLakR6TDJiOTZPaGpCTEtLbmFqQkVZWlNjLWQ0Rlh2enZ3WElfMkdFRHBrTmIxaTB6eWVkSTU2RXFEVE5fSmV3WHc1VjFVNG91Z3hMdDdTM29MWm1Ud3pOTEE0azFweG5TV3pVSUZvUnJtZl8zWFRGRW5wQm9lVNIBmAFBVV95cUxOZ2s0YzMxMkMzVnRGLTJ4Q2VmaElBQ2dLaGlLakR6TDJiOTZPaGpCTEtLbmFqQkVZWlNjLWQ0Rlh2enZ3WElfMkdFRHBrTmIxaTB6eWVkSTU2RXFEVE5fSmV3WHc1VjFVNG91Z3hMdDdTM29MWm1Ud3pOTEE0azFweG5TV3pVSUZvUnJtZl8zWFRGRW5wQm9lVA?oc=5) (2026-11-28)
  > "Ant Group Releases LingSante-3.1-flash: An Open-Weight MoE Model with 560B Total Parameters and 25B Activations per Token"
- Ant Group has released LingSante, a suite of AI models designed for medical and healthcare applications, with LingSante-3.1-flash as the core model. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Ant Group has released "LingSante," a suite of AI models designed for medical and healthcare applications."
- The model card states the model is intended for research and evaluation purposes and is not a medical device. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Intended for research and evaluation purposes; not a medical device"
- The model card states the model must not be used as the sole basis for diagnosis, prescription, or treatment. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Must not be used as the sole basis for diagnosis, prescription, or treatment"
- The model card warns that outputs may contain errors or outdated information and that search exhaustiveness is not guaranteed. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Outputs may contain errors or outdated information"
- The model card requires that critical operations receive human approval. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Critical operations require human approval"
- The author concludes LingSante-3.1-flash is suited to preliminary research, extraction, and organization rather than judgment. **[S36]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "LingSante-3.1-flash is not an "AI to entrust with judgments," but an "AI to entrust with preliminary research, extraction, and organization.""

### 3. Tencent's open model Hy4 draws attention via a team AMA, while sovereignty emerges as an Arabic-LLM differentiator
Tencent's Hy4 appears to be an open release whose team publicly discussed its design tradeoffs, and commentary argues that data residency and dialect coverage are becoming the real moat for Arabic-language models. Both threads are thin on verifiable technical detail in the available evidence.

- Tencent's AI team answered Reddit questions about its Hy4 model, including why a model sometimes spends too long thinking and what was hardest to build. **[S9]**(https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions/) (2026-11-26)
  > "Why does an AI model sometimes spend too long thinking? What was the hardest part of building Hy4?"
- The Hy4 Reddit AMA followed the release of an open model. **[S9]**(https://www.tencent.com/inside-hy4-tencents-ai-team-answers-reddits-questions/) (2026-11-26)
  > "After releasing the open"
- Commentary argues that data residency and spoken dialects have become the real moat for Arabic-language models such as Falcon and Jais. **[S6]**(https://enterpriseam.com/menaplus/2026/11/30/why-sovereignty-may-become-the-big-pitch-for-arabic-language-llms/) (2026-11-29)
  > "Falcon and Jais were built on a language gap frontier labs have largely closed, turning data residency and spoken dialects into their real moat"

## Conflicting information
- **Whether GigaChat 4's benchmark results are independently validated** (S35, S37): S35 notes that all published scores are Sber's own, measured against DeepSeek V4 Flash, DeepSeek 4.1, GLM-5.3, Qwen 3.5 397B and Mistral 4 Large. S37 likewise states these are all Sber's own numbers and that no independent evaluator has tested GigaChat 4 yet, while also noting Sber did not compare against top open-weight models such as Kimi K3 or Qwen 3.8.
- **Parameter naming of the GigaChat 4 flagship checkpoint** (S35, S37): S35 describes the model as having 708B total parameters and 41B active parameters per token, while S37 names the flagship checkpoint 'GigaChat4-708B-A41B'. The two are consistent in substance but use different naming conventions.

## Verification audit
25 of 25 claims passed automatic quote verification.

## Agent trace
**Plan**
- Interpretation: Identify and summarize the three most significant open-source LLM releases or developments announced between roughly 2026-11-24 and 2026-12-01.
- planned `hn_search`: Find community-discussed open-source LLM releases: query 'open LLM', days 7
- planned `bing_news`: Get news headlines with fetchable URLs on open-weight model launches: query 'open source LLM', days 7
- planned `google_news`: Broaden coverage across outlets for major model announcements: query 'open-weight model', days 7
- planned `hf_models`: List newly created text-generation models ranked by likes with license tags: query 'llama', days 7
- planned `arxiv_search`: Capture notable research developments in open LLM training and evaluation: query 'open LLM', days 7
- planned `fetch_article`: Read full text of the top 2-3 candidate stories (source_ids from bing_news/hn_search) to verify details, benchmarks, and licenses

**Steps executed**
1. FAIL - hn_search(query='open LLM', days='7') FAILED: Timeout: injected failure: simulated read timeout
2. OK - bing_news(query='open source LLM', days='7') -> 10 item(s): S1, S2, S3, S4, S5, S6, S7, S8, S9, S10
3. OK - google_news(query='open-weight model release', days='7') -> 10 item(s): S11, S12, S13, S14, S15, S16, S17, S18, S19, S20
4. OK - bing_news(query='LingSante-3.1-flash', days='7') -> 10 item(s): S21, S22, S23, S24, S25, S26, S27, S28, S29, S30
5. OK - bing_news(query='GigaChat 4 708B open weights', days='7') -> 5 item(s): S31, S32, S33, S34, S25
6. OK - fetch_article(url='https://indianstartupnews.com/news/russias-largest-bank-sber') -> 1 item(s): S35
7. OK - fetch_article(url='https://note.com/unikoukokun/n/n6df9bf10f248?hl=en') -> 1 item(s): S36
8. FAIL - fetch_article(source_id='S23') FAILED: HTTPError: 403 Client Error: Forbidden for url: https://www.marktechpost.com/2026/11/26/tencent-dfly2-speculative-decoding-sparse-models/
9. OK - fetch_article(url='https://officechai.com/ai/russias-sber-releases-gigachat-4-m') -> 1 item(s): S37
10. OK - bing_news(query='Mistral Clipstral', days='7') -> 10 item(s): S38, S39, S40, S41, S42, S43, S44, S45, S46, S47

**Failures and recovery**
- step 1 `hn_search` error: Timeout: injected failure: simulated read timeout -> recovered by step 2: bing_news
- step 8 `fetch_article` error: HTTPError: 403 Client Error: Forbidden for url: https://www.marktechpost.com/2026/11/26/tencent-dfly2-speculative-decoding-sparse-models/ -> recovered by step 9: fetch_article

## Limitations
- The Hacker News search timed out during research, so coverage of the week may be incomplete.
- A fetch of the MarkTechPost article on Tencent's DFly2 speculative decoding and sparse models failed with HTTP 403, so that development could not be verified or included.
- The MarkTechPost item on LingSante-3.1-flash (S11) is available only as a headline with no body text, so its parameter and architecture details could not be corroborated beyond the title.
- GigaChat 4 benchmark figures are self-reported by Sber and have not been independently evaluated; no independent leaderboard placement is confirmed in the evidence.
- The Hy4 item (S9) is truncated and provides no technical specifications, parameter counts, or license details for the model.
- The Arabic-language sovereignty item (S6) is a headline-level commentary piece with no specific model release details.
- Several search results in the evidence set (e.g., Anthropic IPO, AWS bugfinder, OpenRouter alternatives, GitHub secret rotation) are not open-source LLM developments and were excluded.
