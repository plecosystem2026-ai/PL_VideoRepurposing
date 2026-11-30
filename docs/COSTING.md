# Costing

Estimates as of 2026-11-30. **Vendor prices vary between sources, so confirm on the live pricing pages before committing.** The pilot (5 reels) replaces these estimates with measured numbers.

Assumptions: average reel **60 s**, of which **~35 s is the presenter's talking face** (lip-synced). Mandarin script ≈ 250 characters/min ≈ 750 UTF-8 bytes. USD 1 ≈ **RM 4.3** (check the current rate). Internal staff time valued at **RM 20/hr**.

## Unit prices used

| Item | Price | Source |
|---|---|---|
| kie.ai Volcengine video-to-video lip sync | ~US$0.04/s (~US$0.036 with top-up bonus) | [kie.ai](https://kie.ai/volcengine-video-to-video-lip-sync) |
| kie.ai InfiniteTalk | US$0.015/s (480p) · US$0.06/s (720p), 15 s per task | [kie.ai](https://kie.ai/infinitalk) |
| kie.ai billing | ~US$0.005/credit, no subscription, failed tasks free | [kie.ai pricing](https://kie.ai/pricing) |
| sync.so lipsync-2-pro (reference) | US$0.067–0.083/s | [sync.so billing docs](https://sync.so/docs/product/billing) |
| Higgsfield Lipsync Studio | Kling Lipsync ~2 credits / 5 s at 720p; plans ~US$19–129/mo (sources conflict) | [adtestbench](https://adtestbench.com/guides/higgsfield-lipsync/), [voyager.so](https://voyager.so/blog/higgsfield-pricing) |
| Fish Audio S2.1 Pro TTS | ~US$15 / 1M UTF-8 bytes; ASR ~US$0.36/hr; plans ~US$11–15/mo (Plus) | [bitdoze](https://www.bitdoze.com/fish-audio-review/), [costbench](https://costbench.com/software/voice-apis/fish-audio/) |
| MiniMax Speech 2.8 | ~US$60 (Turbo) – 100 (HD) / 1M chars; clone ~US$1.50/voice | [chineseaitools](https://www.chineseaitools.com/en/products/minimax-audio) |
| SiliconFlow (IndexTTS-2 / CosyVoice) | ~US$7.15 / 1M bytes | [SiliconFlow](https://www.siliconflow.com/articles/best-open-source-models-for-voice-cloning) |
| Cloud GPU for inpainting | ~US$0.40–0.80/hr | RunPod-class pricing, estimate |

## 4. Cost of delivering ONE video

### Cash (tools), recommended stack: kie.ai lip sync + Fish Audio voice

| Step | Path A (presenter's own voice) | Path B (Fish Audio clone) |
|---|---|---|
| Transcribe + audio split (local) | US$0 | US$0 |
| Claude: tagging, OCR classify, localization, QC | ~US$0.20 | ~US$0.20 |
| Voice (TTS incl. 3× retakes) | US$0 | ~US$0.05 |
| Lip sync (35 s × ~$0.04 × 1.3 retake buffer) | ~US$1.80 | ~US$1.80 |
| Text removal on cloud GPU (~15–25 min) | US$0.15–0.35 | US$0.15–0.35 |
| **Cash per video** | **≈ US$2.2–2.4 (RM 9–10)** | **≈ US$2.2–2.4 (RM 9–10)** |

If the pilot shows sync.so is needed for quality: add ~US$1.3–2.0 (**RM 15–19 per video**).

### Time (people)

| Role | Path A | Path B |
|---|---|---|
| Native script review | 10–15 min | 10–15 min |
| Presenter VO recording (batched) | 10–15 min | — |
| Editor final QC + small fixes | 15–30 min | 15–30 min |
| **People time per video** | **35–60 min (RM 12–20)** | **25–45 min (RM 8–15)** |

Machine time per video (unattended): ~20–40 min.

### All-in per video

| | Path A | Path B |
|---|---|---|
| **Per reel, all-in (kie.ai)** | **≈ RM 21–30** | **≈ RM 17–25** |
| Per reel, all-in (sync.so fallback) | ≈ RM 27–39 | ≈ RM 23–34 |

If editable project files exist: subtract ~RM 1–2 cash and ~10 min editor time.
If the whole 60 s needs lip sync: add ~RM 4 (kie.ai) or ~RM 8 (sync.so).

## 3. Project cost (time + money)

### One-time setup

| Item | Time | Cash |
|---|---|---|
| Drive sync + access fixes | 0.5 day | RM 0 |
| Pipeline build (steps 1–13, templates, glossary) by Claude with you | 3–5 working days | Existing Claude subscription |
| Voice clone setup (Path B) / recording setup (Path A) | 0.5 day | Path A: lav mic if needed ~RM 100–200 |
| Pilot: 5 reels × test matrix (3 lip-sync engines, 3–4 voices) | 3–4 days | ~RM 150–300 (incl. one month of Higgsfield for benchmarking) |
| **Setup total** | **~1.5–2 weeks** | **~RM 150–500** |

### Monthly while producing

| Service | Per month |
|---|---|
| kie.ai | RM 0 (pay-as-you-go, covered per video) |
| Fish Audio plan (commercial use, Path B) | ~US$11–15 (RM 50–65) |
| RunPod | pay-as-you-go (covered per video) |
| Higgsfield / sync.so | only if the pilot selects them |

### Full batch: 186 reels (recommended stack)

| | Path A | Path B |
|---|---|---|
| Per-video cash × 186 | RM 1,700–1,900 | RM 1,700–1,900 |
| Subscriptions (~2 months) | RM 0 | RM 100–130 |
| Setup + pilot | RM 150–500 | RM 150–300 |
| **Total cash** | **≈ RM 1,850–2,400** | **≈ RM 1,950–2,330** |
| People time | 110–185 hrs | 80–140 hrs |

With the sync.so fallback: total cash ≈ RM 3,000–4,000.

### Timeline

| Phase | Duration |
|---|---|
| Scope confirm + access | 2–3 days |
| Pipeline build | 1 week |
| Pilot (5 reels) + approval | 1 week |
| Batch production at ~8–10 reels/working day | ~4 weeks |
| **Total** | **~6–7 weeks** to all 186. The first approved Mandarin reels are ready at the end of week 2. |

Throughput is limited by human gates (script review + final QC), not machines. A second reviewer roughly halves the batch phase.
