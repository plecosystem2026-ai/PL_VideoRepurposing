# Costing

Based on the playbook (Ch. 08), updated 2026-12-01 for later decisions: providers changed (no HeyGen/ElevenLabs), clean masters exist in the PhoneLab office, and Jason reviews (G1 + G2). These figures match [report.html](report.html). Indicative list prices as of Nov 2026. **The Week-1 bake-off replaces these with measured numbers.**
Assumptions: 60 s reel, ~60% face-on footage (~36 s of frontal talking), ~250 Chinese characters of speech, US$1 ≈ RM 4.4, staff RM 20/hr.

## Per stage, per 60 s reel (US$)

| Stage | Standard choice | ≈ per reel |
|---|---|---|
| S3 ASR | Whisper large-v3 self-host | 0.002 |
| S4 Localise | Claude Sonnet 5.5 (cached glossary) | 0.03 |
| S5 Voice | Fish Audio S2.1 Pro | 0.01–0.03 |
| S6 Lip-sync | kie.ai InfiniteTalk 480p face-crop (~36 s × $0.015 + retries) | 0.55–0.90 |
| S7 Clean plate | Skipped with a clean master. Otherwise ProPainter on GPU (~5–10 GPU-min) | 0 (0.10–0.40) |
| S2+S8 Analyse/render | OCR, faces, Remotion | 0.03–0.10 |
| **Total AI** | with clean masters (without) | **≈ 0.60–1.10 (0.70–1.50)** |

Alternatives: kie.ai Volcengine v2v full-frame lip-sync ~US$1.3–1.9/reel · InfiniteTalk 720p ~US$2.2–3.6 · sync.so lipsync-2-pro ~US$2.4–3.9.

## Cost of delivering one reel

| Tier | AI cost | Machine time | Staff time | **All-in (AI + staff)** |
|---|---|---|---|---|
| Economy (no lip-sync) | RM 0.3–1 | 8–12 min | ~17 min | **≈ RM 6–7** |
| **Standard (default)** | **RM 3–5** | 12–20 min | ~20 min | **≈ RM 9–12** |
| Premium | RM 15–31 | 15–30 min | ~28 min | ≈ RM 25–40 |
| Reference: freelance editor + translator | — | — | 2–4 h | RM 120–300 |

Staff time = Jason's G1 script check 5–8 min + G2 final QA 5–10 min + posting ~3 min. Directors' G3 sign-off (~2–3 min per reel, in weekly batches) is not costed.
Without a clean master: add RM 0.5–2 per reel for S7.
If the presenter self-records instead of cloning: add ~10 min (≈ RM 3) per reel and drop the clone.

## Project cost (time + money)

### One-time setup (~2 weeks)

| Item | Effort | Cash |
|---|---|---|
| Orchestrator, adapters, tracker sheet | 3–4 days | — |
| Caption/title/cover templates (L2–L4) | 2 days | — |
| Glossary + MY-Mandarin style guide | 1 day + reviewer | — |
| Voice clone + consent + test reads | 0.5 day | — |
| Bake-off: 3 reels × 3 tiers | 1 day | ~US$30 (RM 130) |
| Pilot: 10 reels + tuning | 2 days | ~US$15 (RM 70) |

### Monthly running

| Item | US$/month |
|---|---|
| Modal compute (orchestrator + GPU) | 0–40 |
| kie.ai / fal.ai credits | pay-as-you-go |
| Anthropic API | pay-as-you-go |
| Fish Audio paid plan (needed for commercial use) | ~11–15 |
| Google Drive storage for masters | check quota |
| Higgsfield / sync.so | optional, only for hero pieces |

### Backlog: 186 reels, Standard tier

| | |
|---|---|
| AI cost | 186 × RM 3–5 ≈ **RM 560–930** |
| Fixed (setup credits + ~2 months of Modal/Fish) | ≈ RM 300–700 |
| **Total cash** | **≈ RM 0.9–1.6k** |
| Staff time | 186 × ~20 min ≈ **62 hours** (+ ~2 h/week operator) |

### Timeline

| Week | |
|---|---|
| 0 | Prep: move clean masters to Drive, client consent, accounts |
| 1 | Bake-off |
| 2 | Build |
| 3 | Pilot (10 reels → directors review → 5 posted) |
| 4–5 | Backlog in nightly batches of 20 (~2 weeks), weekly director batches |
| **Total** | **~5–6 weeks** to clear the backlog. Posting at 1–2/day gives 3–6 months of RedNote content |

Ongoing: new reels (~8/month) are processed automatically, at ≈ RM 75–100/month in AI + staff time.
