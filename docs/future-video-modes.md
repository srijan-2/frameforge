# Future Video Modes — Research & Architecture Notes

> Continue building the educational video MVP. This document records findings for future expansion only.

## Repository Audit

### Closest Architectural Matches

**JR-Morton/music-video-studio** — MIT. Three.js + GLSL, beat-synced, 1080p60 example.
Frame = pure function of song time. Sub-frame motion blur. Segmented resumable render. Lyric alignment. Needs NVIDIA GPU on Linux.
**Takeaway**: Best reference for extending our Three.js pipeline to music. The frame-as-pure-function model matches our existing `update(lt, p)` pattern.

**megomaged/claude-motion-studio** — MIT. Routes prompts to Remotion, GSAP, Three.js, canvas, Lottie.
Has a Three.js recipe (`recipes/06-3d-threejs.md`) with frame-driven camera. Headless seek capture in `capture.mjs`. Whisper word-timestamp captions. 71 commits, single author.
**Takeaway**: Multi-engine routing is a good architecture reference. The Three.js recipe could inform our scene system.

**damdavid/music-video-maker** — MIT. FastAPI + React + Remotion. Most active (53 commits, Nov 2026).
Demucs stem separation, Whisper lyric alignment with LRC export. Per-frame pure-function render. SVG sanitizer.
**Takeaway**: Best reference for the audio analysis pipeline (Demucs + Whisper + stable-ts).

### Useful Components

**BuzyOwl/song-video-director** — MIT. `film_gate.py` (quality gate: freeze/flicker detection, cut rate, palette drift). `song_facts.py` (beat grid + tempo). Engine router pattern.

**DeanSPN/motion-reel** — MIT. `analyze.py` (beats, downbeats, sections → `cues.json`). `cut.py` (joins on downbeats). `deliver.py` (web MP4 with decode checks).

**Jilucodes/motion-graphics** — MIT. Canvas explainer videos. `export.mjs` (frames → WAV/MP4). Review checks for loudness and beat-grid cuts.

**JulianVolodia/claudestory_claude-motion-design** — MIT. HTML + Playwright + ffmpeg. Deterministic `seek(t)` capture. Motion blur, BT.709 encode, -14 LUFS audio. SwiftShader WebGL flags relevant to our pipeline.

**starrythm/music2visual** — Apache-2.0. Integer-frame timeline IR with `assert_valid()` checks. LRC-as-authoritative-cue. Pitch/onset → camera motion mapping.

**AEON-7/aeon-music-video** — MIT. Librosa beat/onset/RMS/centroid → ffmpeg filter chains. Feature-to-control-curve pattern exportable as JSON for Three.js uniforms.

### Frameworks

**Remotion** — React-based video renderer. Has Claude Code plugin and agent skills. Could host Three.js scenes in React canvas. License needs checking for commercial distribution (the renderer itself, not the output).

**Motion Canvas** — TypeScript, generator-based animation. 2D vector focus. Weak fit for 3D. Could handle 2D overlays composited over Three.js output.

**Librosa** — Python audio analysis (BSD). Beat tracking, onset detection, chroma, spectral features. Standard for music analysis. No rendering — purely analytical.

## Architectural Constraints

### What Must Not Change
- The narration-driven educational pipeline (`shotlist.json` → scenes → render → VO → export`)
- The `SCENES.name = (params) => { sc, cam, update(lt, p) }` registration pattern
- Filesystem-based project state under `projects/<slug>/`
- Headless Chrome + Playwright + ffmpeg rendering

### Universal Timeline (Future)

A shared timeline IR should support:
- **Tracks**: video, audio, narration, SFX, captions, effects
- **Beat grid**: tempo, downbeats, sections (from librosa/Demucs analysis)
- **Keyframes**: camera position/rotation, scene parameters, transitions
- **Lyrics**: word-level timestamps (from WhisperX/stable-ts)
- **Validation**: gap/overlap/drift checks (see music2visual's `assert_valid()`)

The existing `shotlist.json` format is already a minimal timeline. Expanding it with optional beat/lyric tracks is the path of least resistance.

### Multi-Engine Rendering (Future)

Current: Three.js only, via `window.FERN.frame(shotIndex, localTime)`.

Future engines could plug in by implementing the same interface:
```
engine.frame(shotIndex, localTime) → imageDataURL
```

Each engine runs in its own headless browser context or subprocess. The compositor layer (ffmpeg) stays engine-agnostic.

### Music Analysis Pipeline (Future)

```
audio.mp3
  → librosa: tempo, beats, downbeats, onsets, RMS, centroid
  → Demucs: stems (vocals, drums, bass, other)
  → WhisperX/stable-ts: word-level timestamps
  → cues.json: unified timeline with all analysis results
```

All tools are MIT/BSD/Apache-2.0. No commercial licensing issues with analysis libraries.

### Rights Tracking (Future)

Music videos require tracking: music rights, lyric rights, asset licenses, voice rights (TTS), and commercial-use permissions — independently per asset.

## Next Milestone (After Educational MVP)

After three successful educational videos:
1. One 15–30s beat-synchronized animated song edit using commercially permitted music
2. Isolated in `projects/<slug>/` with `mode: "music"` in shotlist
3. No changes to the educational pipeline code — new scenes only
4. Audio analysis via librosa (already MIT, pip-installable)

## Repos Not Blindly Combined

All repos above are single-author prototypes or early alpha. None should be vendored or forked wholesale. The reusable pieces are patterns and small utilities, not entire codebases.
