# PhoneLab Video Repurposing: Malay → Malaysian-Mandarin

> Project overview and single source of truth. Last updated: 2026-11-30.
> Status: **Planning. Awaiting scope confirmation (see [Open decisions](#open-decisions)).**

## What this project is

PhoneLab has 2 years of short-form reels (Dec 2024 to Nov 2026) that were scripted, shot and edited **for the Malay-speaking market on TikTok**. The spoken dialogue, burned-in subtitles and on-screen stickers/titles all target that audience.

**Goal:** take the existing reels and rebuild each one as a **Malaysian-Mandarin** version for Chinese-speaking Malaysians on TikTok. We **reuse the same footage** and replace the language layer:

| Layer | Original (Malay market) | Rebuilt (Mandarin market) |
|---|---|---|
| Spoken dialogue | Malay voice-over / talking head | Malaysian-Mandarin dub (presenter's own recording, or a Fish Audio clone of his voice) |
| Mouth movement | Matches Malay | Lip-synced to Mandarin on face shots |
| Subtitles (burned in) | Malay | Simplified Chinese (Malaysia uses simplified) |
| Stickers / titles / callouts | Malay / English text | Chinese text, same visual style |
| Music / SFX / B-roll | — | Kept as-is |

The **script is localized, not literally translated**. It uses Malaysian-Mandarin vocabulary and tone (e.g. 啦/咯 particles, local terms, RM pricing), and gets a native review before anything is voiced.

Production approach, tools and quality bar: Claude's call, documented in [docs/WORKFLOW.md](docs/WORKFLOW.md).

## Source material

- **Google Drive:** shared drive **"Video Repurposing" → "Edited Videos"** (folder ID `1HK_RYSRu0XU3eA6DCmwXdXC9vlefolQF`)
- 24 monthly folders × 8 reels (9 in Mar 2026 and Oct 2026) = **194 reels**
- **186 have a finished `.mp4`**. 8 have only a cover image (see [docs/INVENTORY.md](docs/INVENTORY.md))
- Each reel folder: cover `.jpg` + vertical 9:16 `.mp4`
- Two landscape "TV Size" compilations (out of scope unless requested)

## Documents

| Doc | Contents |
|---|---|
| [docs/WORKFLOW.md](docs/WORKFLOW.md) | End-to-end pipeline, tools, engines, third parties, Claude skills used |
| [docs/COSTING.md](docs/COSTING.md) | Setup cost, per-video cost (time + money), full-batch estimate |
| [docs/INVENTORY.md](docs/INVENTORY.md) | Drive structure, missing files, naming quirks |

## Open decisions

These must be answered before the pilot. They change the workflow and the cost.

1. **Voice source.** Can the presenter record the Mandarin lines himself (best authenticity), or do we AI-clone his voice (needs his **written consent**), or use a stock Mandarin voice?
2. **Editable project files.** Do the CapCut/Premiere project files still exist? If yes, we swap text in the project instead of erasing burned-in text from the final video. That is cleaner and cheaper.
3. **Subtitle style.** Chinese only, or bilingual (Chinese + Malay/English)?
4. **Scope and order.** All 186, or a pilot of 5, then top performers first?
5. **Posting target.** Same TikTok account or a new Chinese-market account? (This affects end cards and CTAs.)
6. **Outdated content.** Older reels may show old prices or promos. Should the script be updated during localization?

## Milestones

| # | Milestone | Exit criteria |
|---|---|---|
| M0 | Scope confirmed | Open decisions answered |
| M1 | Access & ingest | Drive synced locally, inventory/catalogue generated |
| M2 | Pilot (5 reels) | 5 finished Mandarin reels approved by PhoneLab, per-video cost measured |
| M3 | Template lock | Sticker/subtitle templates, voice settings, glossary frozen |
| M4 | Batch production | All in-scope reels delivered in weekly batches |
| M5 | Handover | Deliverables on Drive, posting schedule, runbook |

## Deliverables per reel

- `<month>/<reel>/ZH/<name>_zh.mp4`: 1080×1920, ready for TikTok
- `<name>_zh.jpg`: localized cover
- `<name>_zh.srt`: subtitle file (also burned in)
- `<name>_script.md`: Malay transcript → Mandarin script, with reviewer sign-off
