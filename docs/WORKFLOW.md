# Production Workflow

How one Malay reel becomes a Malaysian-Mandarin reel. This is designed for ~186 reels, so every step is either scripted or a short human gate.

## Production decisions (Claude's call)

| Question | Decision | Why |
|---|---|---|
| Lip sync? | **Yes, but only on shots where the presenter's face is talking.** B-roll, hands and product shots stay untouched. | Mandarin timing differs from Malay. Unsynced mouths look obviously dubbed. Syncing only face shots cuts lip-sync spend by about 40–60%. |
| Lip-sync engine | **Primary: kie.ai → Volcengine video-to-video lip sync** (built for dubbing real footage, pay-as-you-go API). **Benchmarks in the pilot:** sync.so lipsync-2-pro (quality reference), Higgsfield Lipsync Studio (Kling Lipsync / Sync), kie.ai InfiniteTalk. | Cheapest per second with an API we can batch. The pilot picks the winner on a blind side-by-side. |
| Voice | **Path A: presenter records Mandarin himself** (preferred). **Path B: voice clone** → primary **Fish Audio S2.1 Pro**. Pilot alternatives: **MiniMax Speech 2.8**, **IndexTTS-2 / CosyVoice** (open source, hosted on SiliconFlow or self-hosted). | A real Malaysian-Mandarin speaker beats any TTS accent. Fish S2.1 led a recent Mandarin benchmark, clones from about 15 s of audio and costs almost nothing per reel. |
| Script | **Localized, not translated.** Claude drafts, a native Malaysian-Chinese staff member approves. | Particles (啦/咯/嘛), local terms, RM pricing, code-switching (brand and model names stay in English). |
| Subtitles | Simplified Chinese, burned in, PhoneLab caption style. | Malaysian Chinese read simplified. TikTok viewers watch muted. |
| Stickers/titles | Erase the original text, then re-render in Chinese with matching style (black banner + red stripe, white heavy outlined type). | Keeps the brand look. Font: Noto Sans SC / Source Han Sans Heavy (OFL, free for commercial use). |
| Quality bar | At phone size in the TikTok feed, a native viewer shouldn't notice it was dubbed. No leftover Malay text. Audio at -14 LUFS. | |

**Not used (per direction):** HeyGen, ElevenLabs.

## Pipeline

```
Drive (Edited Videos)
   │  0. Sync locally
   ▼
1. Ingest & catalogue ──► catalogue.csv (topic, duration, face-time, text density)
2. Split audio ─────────► vocals.wav + music_sfx.wav
3. Transcribe Malay ────► timed transcript (word-level)
4. Map on-screen text ──► text boxes + timing (subs / stickers / logo)
5. Localize script ─────► script_zh.md (timed, char-budgeted)
6. ★ Native review gate
7. Voice ───────────────► zh_vo.wav (Path A recording / Path B Fish Audio clone)
8. Lip sync face shots ─► face segments re-rendered (kie.ai Volcengine)
9. Clean plate ─────────► video with Malay text removed
10. Rebuild graphics ───► Chinese subs + stickers (templated)
11. Mix ────────────────► zh voice + original music/SFX, -14 LUFS
12. Render & QC ────────► auto checks + ★ human final watch
13. Deliver ────────────► Drive /ZH folder + posting sheet
```

### Step details

| # | Step | Tool / engine | Runs on | Human? |
|---|---|---|---|---|
| 0 | Sync shared drive locally | Google Drive for desktop (or `rclone`) | PC | one-time |
| 1 | Walk folders, pick latest `.mp4`, probe duration/fps, extract keyframes, tag topic | Python + `ffmpeg`/`ffprobe`, Claude vision | PC | — |
| 2 | Separate voice from music/SFX | Demucs `htdemucs` (free) | PC (CPU ok) | — |
| 3 | Malay transcript with word timestamps | WhisperX (free, local). Fallback: Fish Audio ASR (~US$0.36/hr) | PC / API | — |
| 4 | Detect burned-in text, classify subtitle / sticker / logo | PaddleOCR + Claude vision | PC | — |
| 5 | Malaysian-Mandarin script, timed to each segment (±10% duration), glossary-driven. Sticker text translated | Claude (glossary in `glossary.md`) | Claude | — |
| 6 | **Script approval** | Google Sheet: original / ZH / notes | — | **Native reviewer, 10–15 min** |
| 7A | Presenter records per-line VO with timing guide | Phone + lav mic, quiet room | — | Presenter, ~10 min/reel (batched) |
| 7B | Clone presenter voice once, then TTS per line, time-fit (atempo ±8%) | **Fish Audio S2.1 Pro** API (alt: MiniMax Speech 2.8, IndexTTS-2) | API | — |
| 8 | Find talking-face shots, lip-sync only those | PySceneDetect + face detection → **kie.ai Volcengine video-to-video lip sync** (alt: sync.so lipsync-2-pro, Higgsfield Lipsync Studio) | API | — |
| 9 | Remove Malay subs/stickers. Solid banners get repainted, complex backgrounds get inpainted | `video-subtitle-remover` (ProPainter/LaMa) on cloud GPU. Alt: kie.ai / promptedit-listed video edit models (Kling / ByteDance object removal) for hard shots | Cloud GPU (RunPod), since the PC has no NVIDIA GPU | — |
| 10 | Render Chinese subs + stickers in PhoneLab style | Remotion templates (or ASS subtitles via `ffmpeg` for simple reels) | PC | — |
| 11 | Mix VO + music/SFX, loudness -14 LUFS | `ffmpeg` (loudnorm) | PC | — |
| 12 | Automated QC: duration, loudness, OCR finds no Latin leftovers, A/V sync. Claude vision spot-check | `ffmpeg`, PaddleOCR, Claude | PC | **Editor final watch, 10–20 min** |
| 13 | Upload `_zh.mp4`, cover, `.srt`, script to Drive, update posting sheet | Drive desktop | PC | — |

**Shortcut if the editable CapCut/Premiere projects exist:** skip step 9 and most of step 10. Swap the text layers in the project and export. That is cleaner and cheaper, so ask the editor first.

## Third-party services

| Service | Used for | Billing | Verdict |
|---|---|---|---|
| **kie.ai** | Lip sync (Volcengine v2v ~US$0.04/s; InfiniteTalk 720p ~US$0.06/s). Also gateway to Kling/ByteDance video-edit models | Credits ~US$0.005 each, **no subscription, failed tasks not charged** | **Primary lip-sync route** |
| **Fish Audio** | Voice clone + Mandarin TTS (S2.1 Pro ~US$15 per 1M UTF-8 bytes), ASR | Pay-as-you-go API. Paid plan for commercial rights | **Primary voice (Path B)** |
| **Higgsfield** | Lipsync Studio (Kling Lipsync, Sync, Speak), translate + voice track | Monthly credit plans (~US$19–129/mo, sources conflict) | Pilot benchmark. UI-driven, so weaker for 186-reel batch automation |
| **sync.so** | lipsync-2-pro (~US$0.067–0.083/s) | Plan + usage | Quality reference in the pilot. Fallback if kie.ai quality falls short |
| **MiniMax Speech 2.8** | Mandarin TTS + cloning (~US$60–100 per 1M chars, ~US$1.50 per clone) | API | Voice alternative |
| **SiliconFlow** | Hosted IndexTTS-2 / CosyVoice (~US$7.15 per 1M bytes) | API | Voice alternative (open models) |
| **promptedit.com** | Template hub + Premiere Pro plugin (MOGRTs, SFX, LUTs) listing third-party AI video models | Account | **Not a dubbing engine.** Useful only if the editor works in Premiere and wants sticker templates |
| **RunPod** (or similar) | GPU for text inpainting | Pay-as-you-go | Needed (no local NVIDIA GPU) |
| **Google Drive for desktop** | Local access to source + delivery | Existing Workspace | Needed |

Open-source (free): ffmpeg, Demucs, WhisperX, PaddleOCR, PySceneDetect, video-subtitle-remover, Remotion (free for small companies, so check the licence threshold), Noto Sans SC.

## Claude Code skills / plugins used

| Skill / plugin | Role |
|---|---|
| `ecc:video-editing` | ffmpeg pipeline, cutting, mixing, rendering |
| `ecc:remotion-video-creation` | Chinese sticker/subtitle templates |
| `ecc:fal-ai-media` | Fallback gateway for lip-sync models |
| `claude-in-chrome` | Drive browsing; Higgsfield UI benchmark runs |
| Higgsfield MCP connector (already in this Claude setup, needs auth) | Optional: drive Higgsfield from Claude |
| Google Drive connector | Direct Drive access once its OAuth issue is fixed |
| `superpowers:writing-plans` / `ecc:verification-loop` | Pipeline build plan + QC loop |
| Claude (vision + language) | Topic tagging, text classification, localization, frame QC |

## Pilot test matrix (5 reels)

| Test | Candidates | Judged by |
|---|---|---|
| Voice | Presenter's own recording · Fish S2.1 clone · MiniMax 2.8 clone · IndexTTS-2 clone | Blind listen by 3 Malaysian-Chinese staff: "sounds local?", "sounds like him?" |
| Lip sync | kie.ai Volcengine · sync.so lipsync-2-pro · Higgsfield (Kling Lipsync) | Side-by-side on phone, cost per second |
| Text removal | video-subtitle-remover · kie.ai/ByteDance edit model | Artifacts at phone size |

## Risks

| Risk | Mitigation |
|---|---|
| TTS sounds mainland, not Malaysian | Prefer Path A. Otherwise, localized wording + native review + blind listening test |
| Cheaper lip sync (kie.ai) visibly worse than sync.so | Pilot decides. Budget shows both |
| Aggregator dependency (kie.ai availability/terms) | Same models are reachable via fal.ai / direct vendors; the pipeline abstracts the provider |
| Mandarin lines longer or shorter than Malay | Char budget per segment, light time-stretch, trim B-roll by a few frames |
| Inpainting artifacts on busy backgrounds | Repaint solid banners instead. AI edit model or manual CapCut fix for the few bad shots |
| Voice-clone consent / likeness | Written consent from the presenter before any cloning |
| Outdated prices/promos in old reels | Reviewer flags them in step 6 |
| Music licensing | Reels reuse TikTok library tracks. Repost on TikTok only unless the tracks are cleared |
