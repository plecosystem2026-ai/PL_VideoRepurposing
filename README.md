# PhoneLab Video Repurposing: Malay TikTok → Malaysian-Mandarin RedNote

> Project overview and single source of truth. Last updated: 2026-12-01.
> Repo: https://github.com/plecosystem2026-ai/PL_VideoRepurposing
> Status: **Planning. Awaiting Phase-0 decisions (see [Open decisions](#open-decisions)).**

## Canonical design doc

**PhoneLab RedNote Repurposing Playbook** (24 Nov 2026, 9 chapters: overview, asset audit, strategy, workflow, automation, SOPs, tooling, costing, roadmap).
**Location: [PLAYBOOK.html](PLAYBOOK.html) in this folder** (open it in a browser; images are embedded). Its editable source, with `{{IMG:…}}` image placeholders, is [docs/playbook.template.html](docs/playbook.template.html).
Original shared copy: Google Drive → *Shared with me* → `02_PhoneLab / VidRepurposing / PhoneLab RedNote Repurposing Playbook.html`
(folder `1ki0iY0xP_dl3LcwTriMW4QPobpehTdtl`, opens under the second Google account, `/u/1/`).
The same folder holds `fish-audio-claude-kit-1118.zip`. It has been reviewed and saved in [tools/fish-audio-kit/](tools/fish-audio-kit/) as a reference (third-party, Traditional Chinese).

This repo summarises the playbook, adds the verified source inventory, and tracks changes. If the two disagree, the playbook wins unless this README says otherwise.

**Changed since the playbook (decided 2026-11-30):**
- **Clean masters** (text-free) exist in the PhoneLab office, so the text-erasing step (S7) runs only for reels without one. Costs in [docs/COSTING.md](docs/COSTING.md) assume clean masters.
- **Reviewer:** Jason checks the script (G1) and does final QA (G2). The **directors** sign off in weekly batches (G3) before anything is posted.
- **Presenter = the client.** Voice and face consent come from the client in one signed form.
- **Output language:** Simplified Chinese only.
- **Dropped:** HeyGen and ElevenLabs.

## What this project is

PhoneLab has 2 years of short-form reels (Dec 2024 to Nov 2026). An external video team scripted, shot and edited them **for the Malay-speaking market on TikTok**: Malay speech, English/Malay burned-in captions, title cards and stickers.

**Goal:** reuse the same footage and rebuild each reel as a **Malaysian-Mandarin** post for **Xiaohongshu (RedNote)**:

| Layer | Original (Malay TikTok) | Rebuilt (Mandarin RedNote) |
|---|---|---|
| Speech | Bahasa Melayu | Malaysian Mandarin, in the presenter's own voice (self-recorded, or a consented clone) |
| Mouth | Matches Malay | Lip-synced on frontal talking shots only |
| L1 Logo bug | PhoneLab™ top-left | Kept |
| L2 Title card (opaque black box, red bars) | English | Rebuilt from a Chinese template (no inpainting) |
| L3 Typewriter question card | English | Inpainted, re-typed in Chinese with the same cursor animation |
| L4 Word-pop subtitles | English caps | Inpainted, re-captioned 4–8 Chinese chars per pop |
| L5 Emoji / stickers | — | Kept, re-placed if they overlap new text |
| Music / B-roll | — | Kept |
| Packaging | TikTok caption | RedNote 3:4 cover, ≤20-char title, body, hashtags, AI-content declaration |

Note: on-screen text is **English while the speech is Malay**, so two sources get localized: ASR (audio) and OCR (on-screen text).
The script is **localized, not translated**: Malaysian-Mandarin wording (e.g. 屏幕爆了, 充不到电, 来我们店看看咯), RM prices, model names in English. Jason approves it.

## Source material

- Shared drive **"Video Repurposing" → "Edited Videos"** (`1HK_RYSRu0XU3eA6DCmwXdXC9vlefolQF`)
- 24 monthly folders, **194 reels, 186 with a finished `.mp4`** (see [docs/INVENTORY.md](docs/INVENTORY.md))
- Note: the playbook's pipeline expects **masters ≥ 8 Mbps**. Check that these Drive files are masters (1125×2000) and not TikTok re-downloads.

## Documents

| Doc | Contents |
|---|---|
| [PLAYBOOK.html](PLAYBOOK.html) | Full design: layer map, shot routing A–F, 12-stage pipeline, automation, SOPs, tooling, costing calculator, roadmap |
| [docs/playbook.template.html](docs/playbook.template.html) | Playbook source with image placeholders |
| [tools/text_swap_demo.py](tools/text_swap_demo.py) | Text-swap demo from the 24 Nov cloud session |
| [docs/WORKFLOW.md](docs/WORKFLOW.md) | Pipeline summary + engine choices (kie.ai, Fish Audio, etc.) |
| [docs/COSTING.md](docs/COSTING.md) | Tiered per-reel cost, batch cost, timeline |
| [docs/INVENTORY.md](docs/INVENTORY.md) | Drive structure, missing files, naming quirks |
| [docs/report.html](docs/report.html) | Costing comparison report (published privately: https://claude.ai/artifact/TH6Mn3DPE3Q5EHhhoXKr6M) |

## Open decisions

1. **Clean masters.** Are the office files finished text-free edits or raw footage, and what is the total size? Raw footage would mean re-cutting, which changes the plan.
2. **Consent.** Client signs the voice-and-face form. Would he rather record the Mandarin himself instead of cloning?
3. **Default tier.** Standard (recommended) or Economy for the backlog?
4. **Missing reels.** Find the 8 reels with a cover only, or skip them.
5. **Accounts.** Go-ahead to open kie.ai, Fish Audio (paid), Modal and the Anthropic API, after a free 1-reel test.
6. **Posting.** Who posts on RedNote?
7. **Outdated content.** Should old prices and promos be updated during localization?
8. **GitHub.** Log in to `gh` so the repo can be pushed.

## Roadmap (playbook, with the directors' sign-off added)

| Week | Phase | Exit |
|---|---|---|
| 0 | Prep: move clean masters to Drive, client consent, accounts | Masters uploaded, decisions answered |
| 1 | Bake-off: 3 reels × 3 tiers, blind rating | Engines + tier presets chosen on evidence |
| 2 | Build: orchestrator, adapters, tracker, Chinese templates, glossary | Pipeline runs end-to-end |
| 3 | Pilot: 10 reels → directors review → post 5 on RedNote | Go / no-go |
| 4+ | Production: nightly batches of 20, weekly director batches; live mode for new reels | Backlog cleared in ~2 weeks; posting 1–2/day |
