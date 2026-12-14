# Automated 3D Educational Content Studio

## Project
Local-first pipeline that converts an idea into an original, publication-ready 3D animated educational short-form video (YouTube Shorts, Instagram Reels, Snapchat Spotlight). Built on top of an MIT-licensed Three.js rendering engine ("elsewhere-shorts" by Nico).

## Architecture
- **Engine**: Three.js r170 rendered via headless Chrome (Playwright) + ffmpeg. Scenes defined as JS functions registered on a `SCENES` object, driven by a `shotlist.json`.
- **Pipeline**: Topic → Research → Script → Storyboard/Shotlist → Scene code → Voiceover → Render → Quality check → Export.
- **State**: Filesystem-based. One directory per video project under `projects/`. JSON for shotlists, research, scripts.
- **No dashboard yet**. CLI-first.

## Rendering Pipeline
1. `render.mjs` starts an HTTP server serving the engine files.
2. Launches Chrome via playwright-core with `--use-angle=swiftshader` (software rendering).
3. Loads `index.html` → `scenes.js` sets up Three.js and exposes `window.FERN`.
4. Per frame: calls `FERN.frame(shotIndex, localTime)` → returns JPEG data URL.
5. Pipes frames to ffmpeg → per-shot MP4 → concat → adds room tone + optional VO → `final.mp4`.
6. `fit_vo.mjs` aligns shot durations to voiceover pauses via ffmpeg silence detection.

## Key Files
- `engine/scenes.js` — Scene definitions + shared helpers (mannequin, SUN, mat, bigTitle, captions).
- `engine/render.mjs` — Frame capture + ffmpeg orchestration.
- `engine/fit_vo.mjs` — VO timing alignment.
- `projects/<slug>/shotlist.json` — Shot sequence definition.

## Conventions
- New scenes go in `engine/scenes/` as separate .js files (not yet implemented — currently all in scenes.js).
- Story-specific scene code lives in `projects/<slug>/scenes/`.
- Output goes in `projects/<slug>/out/`.
- Fonts: Archivo Black (titles), Special Elite (labels). Both SIL OFL.

## Development Environment
- Ubuntu 24.04, Node.js 20, Chrome 146, ffmpeg 6.1.1
- Intel Iris Plus G7 GPU (not used — SwiftShader software rendering)
- Render speed: ~18.5s per second of video at 1080x1920@30fps with 2 workers

## Verified Benchmarks (Phase 0)
- Sample 2-shot/12s video: 3m41s render, 817KB output
- Still previews: ~3s per frame (12s for 4 stills including browser startup)
- Output: 1080x1920, H.264, 30fps, AAC audio, ~557 kbps

## Commercial Licensing
All components verified MIT or SIL OFL — clear for commercial use.
TTS licensing must be verified per provider before monetization.

## Content Rules
- Original scripts only. No copying other creators.
- Every factual claim must have a source.
- No fabricated statistics.
- Human approval before publishing.
- AI disclosure required on all platforms.
- Own visual identity — not a clone of Mildly Elsewhere or Zack D Films.
