# Source Inventory

Checked 2026-11-30 via Google Drive web (Chrome).

## Location

Shared drive **Video Repurposing** → **Edited Videos** (`1HK_RYSRu0XU3eA6DCmwXdXC9vlefolQF`)

```
Edited Videos/
├── 01 _ December 2024/  Reels 1 … Reels 8
├── 02 _ January 2025/   Reels 1 … Reels 8
├── 03 _ February 2025/  Reel 1 … Reel 8
├── …                    (one folder per month)
├── 16 _ March 2026/     Reels1 … Reels9
├── 23 _ October 2026/   Reels1 … Reels9
├── 24 _ November 2026/  Reels1 … Reels8
├── December 2024 - August 2025/          (landscape TV-size compilation, 2 mp4)
└── September 2025 - April 2026 _TV Size/ (landscape TV-size compilation, 1 mp4)
```

Each reel folder = cover image (`.jpg`, one `.png`) + finished vertical video (`.mp4`).

## Counts

| | Count |
|---|---|
| Monthly folders | 24 |
| Reel folders | 194 |
| Reels with video | **186** |
| Reels with cover only (no video) | 8 |

## Missing video (cover only)

| Month | Reel |
|---|---|
| 01 _ December 2024 | Reels 1, 3, 6, 7, 8 |
| 02 _ January 2025 | Reels 1, 8 |
| 03 _ February 2025 | Reel 3 |

Action: ask the editor whether these exist elsewhere. Otherwise exclude them.

## Naming quirks (the pipeline must key on folder path, not file name)

| Period | Pattern |
|---|---|
| Dec 2024 | `PhoneLab-Content_NN.mp4`, `PhoneLab-Content_NN-Cover.jpg`, `Reels 4.mp4` |
| Jan 2025 | `PL_CN.mp4` |
| Feb–Mar 2025 | `PL-CN.mp4` |
| May 2025 | `ReelsN.mp4` |
| Apr 2025 onward | `CN.mp4` |

Multiple versions in one folder: pick the latest unless told otherwise.
- `05 _ April / Reels 1`: `C1.mp4` + `C1_V2.mp4`
- `16 _ March 2026 / Reels1`: `C1_V2.mp4` only
- `08 _ July 2025 / Reels4`: `C4 without BGM.mp4` only (no music version)
- `18 _ May 2026`: cover is `.png`

## Access notes

- The Google Drive MCP connector currently fails (OAuth: "does not support dynamic client registration").
- Production needs local files. Use **Google Drive for desktop** (stream/mirror the shared drive) or `rclone` with a service account.
