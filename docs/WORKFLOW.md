# Production Workflow

Summary of the playbook's pipeline (Chapters 04–07), with engine choices updated 2026-11-30: **no HeyGen or ElevenLabs**. Prefer kie.ai, Fish Audio, Higgsfield and similar.
Updated 2026-12-01: clean masters exist in the PhoneLab office, so S7 runs only for reels without one. Jason reviews at G1 and G2, and the directors sign off in weekly batches (G3) before anything is posted.

## Language rule

**All production output is in Simplified Chinese (简体中文):** scripts, burned-in subtitles, stickers and title cards, covers, RedNote titles, body and hashtags, the glossary, and Fish Audio scripts and emotion tags (e.g. `[压低声音，像在讲秘密]`).
`tools/fish-audio-kit/` is a third-party guide written in Traditional Chinese, and its sample prompt asks for Traditional replies. Use it as a reference only, and convert any tags or samples to Simplified before production use.

## Pipeline

```
S1 Ingest ─ S2 Analyse ─ S3 Transcribe ─ S4 Localise ─ ★G1 Script review
   ─ S5 Voice ─ S6 Lip-sync ─ S7 Clean plate ─ S8 Re-caption ─ S9 Package
   ─ ★G2 Final QA ─ ★G3 Directors' sign-off ─ S10 Publish (manual, RedNote Creator Centre)
```
S1–S9 are automated; S7 is skipped when a clean master exists. G1–G3 are human checks. S10 is manual.

| Stage | What | Engine (Standard tier) | Gate |
|---|---|---|---|
| S1 Ingest | Masters dropped in `01_INBOX`, hashed, job ID, tracker row | Drive change feed + ffprobe | Reject < 8 Mbps or TikTok watermark → `NEED_MASTER` |
| S2 Analyse | Shots, shot type A–F, face %, text layers L1–L5 | PySceneDetect, MediaPipe, PaddleOCR, Claude vision | OCR conf < 0.7 → flagged for G1 |
| S3 Transcribe | Voice/music split, Malay ASR with word times + speakers | Demucs, Whisper large-v3 (self-host) | WPS outside 1.5–4.5 → re-run |
| S4 Localise | MY-Mandarin script timed to slots (±10%), caption set, RedNote title/body/tags | Claude Sonnet 5.5, cached glossary + style guide | — |
| **G1** | Jason (Mandarin reviewer) approves script (5–8 min) | Review tab in tracker sheet | Wrong price/warranty claim = hard block |
| S5 Voice | Presenter's Mandarin voice, fitted per segment, mixed over music bed at -14 LUFS | **Fish Audio S2.1 Pro** clone (alt: MiniMax Speech 2.8; Economy: CosyVoice/IndexTTS-2). Or the presenter self-records | Stretch > ±12% → back to S4 |
| S6 Lip-sync | Type A shots only: crop face → lip-sync crop → feather-blend into 1080p | **kie.ai InfiniteTalk 480p on face crop** (~US$0.015/s). Alt: kie.ai Volcengine v2v lip sync (~US$0.04/s), LatentSync (fal). Premium: InfiniteTalk 720p / sync.so lipsync-2-pro | SyncNet score low → retry that shot at higher tier |
| S7 Clean plate | **Skipped when a clean master exists.** Otherwise: mask text glyphs + shadow, temporal inpaint. Skip opaque L2 cards | ProPainter on cloud GPU (Modal/RunPod) | 0 Latin chars left in old text boxes |
| S8 Re-caption | Chinese layers in PhoneLab style (L2 title, L3 typewriter, L4 word-pop) | Remotion templates. Noto Sans SC Black / Alibaba PuHuiTi Heavy | Keep the bottom 18% clear (RedNote UI) |
| S9 Package | 3:4 cover (1080×1440), ≤20-char title, 150–400-char body, 5–8 hashtags, AI declaration | Claude + Remotion | No phone numbers/URLs in the body |
| **G2** | Jason: final QA (5–10 min), checklist; Fix codes VOICE/SYNC/RESIDUE/CAPTION/COVER re-run only that stage | Tracker | — |
| **G3** | Directors' sign-off, weekly batch (~2–3 min per reel) | Tracker | Nothing is posted without it |
| S10 Publish | Manual upload, scheduled 1–2/day, AI declaration on, log URL | RedNote Creator Centre | No posting bots |

**Shot routing:** A frontal talking (lip-sync) · B small/side face (dub, no sync) · C B-roll (VO continues) · D screen recording (keep UI text) · E full-screen text (rebuild template) · F second speaker (own clone or subtitles).

## Tiers

| Tier | Voice | Lip-sync | Text removal | Use for |
|---|---|---|---|---|
| Economy | Fish Audio / CosyVoice | none | Clean master (ProPainter if none) | Backlog, B-roll-heavy, evergreen |
| **Standard** (default) | Fish Audio (or MiniMax) clone | InfiniteTalk 480p face-crop | Clean master (ProPainter if none) | Most reels |
| Premium | Best voice from bake-off | InfiniteTalk 720p / sync.so lipsync-2-pro, all face shots | + manual touch-up | Flagship / campaign |

## Providers (updated)

| Provider | Role | Status |
|---|---|---|
| **kie.ai** | Default lip-sync (InfiniteTalk 480p/720p, Volcengine v2v), access to Kling/ByteDance edit models. Pay-as-you-go, failed tasks free | Primary |
| **Fish Audio** | Voice clone + Mandarin TTS (S2.1 Pro ~US$15/1M bytes ≈ US$0.01/reel); led a recent Mandarin TTS benchmark | Primary voice |
| MiniMax Speech 2.8 | Voice alternative | Bake-off |
| Higgsfield | UI creator studio (Speak/Lipsync Studio), monthly credits | Manual hero pieces only |
| promptedit.com | Template hub + Premiere plugin listing third-party models. Not a dubbing engine | Only if the editor works in Premiere |
| fal.ai | LatentSync / alternate lip-sync + erase models | Fallback |
| Modal (or RunPod) | Orchestrator + GPU stages (ProPainter, OCR) | Hosting |
| sync.so | Premium lip-sync reference | Optional |
| ~~HeyGen, ElevenLabs~~ | — | Dropped per direction |

Open-source: Whisper, Demucs, PaddleOCR, MediaPipe, ProPainter, CosyVoice 2, LatentSync/MuseTalk, PySceneDetect, Remotion.

## Claude skills used

`ecc:video-editing` · `ecc:remotion-video-creation` · `ecc:fal-ai-media` · `ecc:videodb` · `ecc:cost-aware-llm-pipeline` · `ecc:prompt-caching-strategy` · `ecc:brand-voice` · `searchfit-seo:content-translation` · `ecc:content-engine` · `loop` / `ecc:continuous-agent-loop` · `anthropic-skills:xlsx` · `ecc:verification-loop` · `claude-in-chrome` (Drive/Higgsfield while connectors are down)

## Drive layout for production

```
01_INBOX/  02_WORK/<job>/  03_REVIEW/  04_READY/  05_POSTED/  00_SYSTEM/ (glossary, style guide, voices, templates, consent)
```
Job status: `QUEUED → ANALYSING → SCRIPT_READY → SCRIPT_APPROVED → RENDERING → QA_READY → APPROVED → SIGNED_OFF → SCHEDULED → POSTED` (+ `NEED_MASTER`, `FIX_REQUESTED`, `FAILED`, `BUDGET_HOLD`).
