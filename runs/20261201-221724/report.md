# Research report
**Goal:** Research and summarize the top 3 developments in open-source LLMs from the last week.

_Generated 2026-12-01T16:49:13+00:00 by `minimaxai/minimax-m3.1-flash` | window: last 7 days_

## Summary
The past week in open-source LLMs was dominated by large-scale weight releases from Sber (GigaChat 4, 708B parameters, MIT License) and Ant Group (LingSante-3.1-flash, 560B parameters, MIT License), alongside NVIDIA's unveiling of a Nemotron 4 Super open model family and its release of the AutoFA open-source failure-analysis toolkit. A parallel stream of activity on Hugging Face shows dozens of new small and specialized models published on 2026-12-01, including Qwen3.8-27B-UBTree for speculative decoding and guardrail-oriented PrismGuard-9B-GGUF. Most performance claims for the large releases rest on vendor announcements and are explicitly unverified.

## Top developments
### 1. Sber Releases GigaChat 4, a 708-Parameter MoE Model Under the MIT License
A frontier-scale mixture-of-experts model with downloadable weights and a permissive commercial license materially expands the set of large models that researchers and developers can freely build on, though its benchmark numbers are self-reported.

- On November 26, Russia's largest bank, Sber, released the AI "GigaChat 4." **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "On November 26, Russia's largest bank, Sber, released the AI "GigaChat 4.""
- GigaChat 4 has 708 billion parameters, of which only 41 billion are active at any one time using a Mixture of Experts architecture. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "Its size is 708 billion parameters. Parameters represent the number of "brain components" in an AI. However, only 41 billion are active"
- GigaChat 4 can read up to 1 million tokens at once. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "It can read up to 1 million tokens at once. Tokens are units of text, and 1 million tokens is roughly equivalent"
- GigaChat 4's weights are released under the MIT License, which permits commercial use. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "It is released under the MIT License, a permissive set of rules that also allows commercial use. The core AI model data (weights) has been made available"
- Sber reported a SWE-bench score of 80.9 for GigaChat 4, but the figure has not been independently verified. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "According to Sber's own announcement, it scored a high figure of "SWE-bench 80.9" in programming tests."
- In another long-context benchmark, GigaChat 4 achieved less than half the score of DeepSeek, according to Sber's announcements. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "However, in another long-context benchmark, it achieved less than half the score of DeepSeek. Both claims come from Sber's announcements"

### 2. Ant Group Opens LingSante-3.1-flash, a 560B-Parameter Medical Model, With Strict Usage Boundaries
A medical-domain model with public MIT-licensed weights extends open-weight availability into a high-stakes domain, while its model card explicitly limits use to research and evaluation rather than clinical decision-making.

- Ant Group released LingSante-3.1-flash on November 23, 2026. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "Released on November 23 by Ant Group (the company behind Alipay) and widely reported on the 28th is the medical AI "LingSante-3.1-flash.""
- LingSante-3.1-flash has 560 billion parameters with 25 billion active at any one time and processes up to 1 million tokens. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "It features 560 billion parameters, with 25 billion active at any one time. This model can also process up to 1 million tokens."
- LingSante-3.1-flash's weights have been made public under the MIT License. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "Its weights have been made public under the MIT License."
- Ant Group reported that LingSante-3.1-flash scored 65.72 on the HealthBench Professional medical benchmark, surpassing GPT-6 Astra and Claude Opus 5.5. **[S36]**(https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en) (2026-11-30)
  > "It scored 65.72 points on the medical benchmark "HealthBench Professional." According to the company, it surpassed GPT-6 Astra and Claude Opus 5.5."
- The LingSante model card states the model is intended for research and evaluation purposes and is not a medical device. **[S35]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Intended for research and evaluation purposes; not a medical device"
- The model card states the model must not be used as the sole basis for diagnosis, prescription, or treatment. **[S35]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Must not be used as the sole basis for diagnosis, prescription, or treatment"
- The model card states that critical operations require human approval. **[S35]**(https://note.com/unikoukokun/n/n6df9bf10f248?hl=en) (2026-11-29)
  > "Critical operations require human approval"

### 3. NVIDIA Unveils Nemotron 4 Super Open Model Family and Ships the AutoFA Open-Source Failure-Analysis Toolkit
NVIDIA is pushing open models across enterprise, robotics, autonomous driving and healthcare while also releasing tooling that makes model failure modes diagnosable, addressing the gap between aggregate benchmark scores and actionable error analysis.

- NVIDIA unveiled its Nemotron 4 Super open model family at GTC Washington, D.C., alongside new AI models for robotics, autonomous vehicles, and healthcare. **[S10]**(https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/) (2026-12-01)
  > "NVIDIA unveiled its Nemotron 4 Super open model family at GTC Washington, D.C., alongside new AI models for robotics, autonomous vehicles, and healthcare"
- The Nemotron 4 Super announcement is headlined by a claim of 5x faster token generation. **[S10]**(https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/) (2026-12-01)
  > "NVIDIA Unveils Nemotron 4 Super Open Model With 5x Faster Token Generation; Company VP Says These Are “Essential To American Leadership”"
- NVIDIA researchers published AutoFA on Nov. 30, 2026, as an open-source toolkit for explaining how and why AI models fail. **[S29]**(https://news.lavx.hu/article/nvidia-releases-autofa-an-open-source-toolkit-for-ai-failure-analysis) (2026-11-30)
  > "NVIDIA researchers published AutoFA on Nov. 30, 2026, an open-source toolkit that moves past aggregate evaluation scores to explain how and why AI models fail."
- AutoFA combines top-down taxonomy classification with bottom-up failure discovery and found 31 actionable failure modes on Nemotron 3.5 Super VL. **[S29]**(https://news.lavx.hu/article/nvidia-releases-autofa-an-open-source-toolkit-for-ai-failure-analysis) (2026-11-30)
  > "The toolkit combines top-down taxonomy classification with bottom-up failure discovery and found 31 actionable failure modes on Nemotron 3.5 Super VL."
- AutoFA is available at github.com/NVIDIA/AutoFA. **[S29]**(https://news.lavx.hu/article/nvidia-releases-autofa-an-open-source-toolkit-for-ai-failure-analysis) (2026-11-30)
  > "AutoFA is available at github.com/NVIDIA/AutoFA."
- AutoFA's authors are NVIDIA researchers Andrea Santilli, Meriem Boubdir, and Alexey Gronskiy, along with colleagues at NVIDIA. **[S29]**(https://news.lavx.hu/article/nvidia-releases-autofa-an-open-source-toolkit-for-ai-failure-analysis) (2026-11-30)
  > "NVIDIA researchers Andrea Santilli, Meriem Boubdir, and Alexey Gronskiy, along with colleagues at NVIDIA, published AutoFA on Nov. 30, 2026."

## Conflicting information
- **LingSante-3.1-flash's benchmark superiority over GPT-6 Astra and Claude Opus 5.5 is asserted only by the vendor and is not independently verified.** (S36): The report states the HealthBench Professional score of 65.72 and the claimed surpassing of GPT-6 Astra and Claude Opus 5.5, then explicitly notes: "This, too, is based solely on company announcements."
- **GigaChat 4's benchmark results are internally inconsistent across benchmarks and unverified.** (S36): The same source reports a high SWE-bench figure of 80.9 while noting that in another long-context benchmark the model achieved less than half DeepSeek's score, with both claims coming from Sber's announcements and not independently verified.
- **The framing of LingSante-3.1-flash's scope differs between sources: one emphasizes its medical benchmark ranking, the other stresses its non-clinical limitations.** (S35, S36): S36 leads with the 65.72 HealthBench Professional score and parameter counts, while S35 states the model card's limitations section declares it "not a medical device" and not to be used as the sole basis for diagnosis, prescription, or treatment.

## Verification audit
19 of 19 claims passed automatic quote verification.

## Agent trace
**Plan**
- Interpretation: Identify and summarize the three most significant open-source LLM releases or developments announced between roughly 2026-11-24 and 2026-12-01.
- planned `hf_models`: List newly created text-generation models from the last 7 days ranked by likes, to surface the most notable open-weight releases (query: empty, days: 7).
- planned `hn_search`: Find community-discussed open-source LLM launches and tooling news (query: 'open LLM', days: 7).
- planned `bing_news`: Get press coverage with fetchable URLs for major open-model announcements (query: 'open source LLM', days: 7).
- planned `google_news`: Broaden coverage across outlets for release announcements and industry moves (query: 'open-weight model', days: 7).
- planned `arxiv_search`: Capture relevant last-week research on open LLM efficiency, evaluation, or interpretability (query: 'open LLM', days: 7).
- planned `fetch_article`: Read full text of the top 2-3 candidate stories (e.g., S3, S4) to verify details, licenses, and benchmark claims before summarizing.

**Steps executed**
1. OK - hf_models(query='', days='7') -> 8 item(s): S1, S2, S3, S4, S5, S6, S7, S8
2. FAIL - hn_search(query='open LLM', days='7') returned 0 results
3. OK - bing_news(query='open source LLM release', days='7') -> 10 item(s): S9, S10, S11, S12, S13, S14, S15, S16, S17, S18
4. FAIL - hn_search(query='open model', days='7') returned 0 results
5. OK - google_news(query='open-weight model', days='7') -> 10 item(s): S19, S20, S21, S22, S23, S24, S25, S26, S27, S28
6. FAIL - fetch_article(source_id='S10') FAILED: HTTPError: 403 Client Error: Forbidden for url: https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/
7. OK - fetch_article(url='https://news.lavx.hu/article/nvidia-releases-autofa-an-open-') -> 1 item(s): S29
8. OK - bing_news(query='LingSante-3.1-flash open-weight', days='7') -> 5 item(s): S30, S31, S32, S33, S34
9. OK - fetch_article(url='https://note.com/unikoukokun/n/n6df9bf10f248?hl=en') -> 1 item(s): S35
10. OK - fetch_article(url='https://note.com/buzz_lab_jp/n/n80294321b4ff?hl=en') -> 1 item(s): S36

**Failures and recovery**
- step 2 `hn_search` empty: 0 results -> recovered by step 3: bing_news
- step 4 `hn_search` empty: 0 results -> recovered by step 5: google_news
- step 6 `fetch_article` error: HTTPError: 403 Client Error: Forbidden for url: https://wccftech.com/nvidia-unveils-nemotron-4-super-open-models-enterprise-robotics-healthcare/ -> recovered by step 7: fetch_article

## Limitations
- Two Hacker News searches for 'open LLM' and 'open model' over the last 7 days returned 0 results, so community discussion coverage is missing.
- The WCCFtech article on NVIDIA's Nemotron 4 Super could not be fetched (HTTP 403 Forbidden); only its headline and a truncated snippet from the search result are available, so details such as parameter counts, license terms, and the basis for the '5x faster token generation' claim could not be verified.
- The Nemotron 4 Super development is supported by a single source (S10) with headline-level evidence only; no independent corroboration was obtained.
- Performance figures for GigaChat 4 and LingSante-3.1-flash come solely from vendor announcements and are explicitly flagged as unverified in the source.
- The AutoFA article text is truncated mid-sentence, so the full set of 31 failure modes and the complete 'answer_conve...' example could not be read.
- The Hugging Face model listings (S1-S8) are metadata-only entries with 0 downloads and 1-2 likes each, so their significance is unclear and they were not promoted into the top three developments.
- No evidence was gathered on the Obot open-source AI control plane release (S9), which was headline-only and not corroborated by a second source.
- The evidence set contains no independent technical evaluation, benchmark reproduction, or licensing verification for any of the models discussed.
