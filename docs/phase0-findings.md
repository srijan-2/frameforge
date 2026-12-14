# Phase 0 Findings — 2026-12-14

## Prerequisites
| Component | Version | Status |
|-----------|---------|--------|
| Node.js | 20.20.1 | Working |
| Chrome | 146.0.7680.164 | Working |
| ffmpeg | 6.1.1 (apt) | Working |
| Playwright-core | 1.49+ (npm) | Working |
| GPU | Intel Iris Plus G7 | Available but unused (SwiftShader) |

Note: ffmpeg snap (7.1.5) is also installed but has broken shared libs. The apt version at `/usr/bin/ffmpeg` works.

## Rendering Test Results

### Still Previews
- Command: `node render.mjs ../projects/pool/shotlist.json --stills 0:1,0:3,1:1,1:3`
- Time: 12.6s for 4 stills (includes browser startup ~8s)
- Output: 60-90 KB per JPEG, 1080x1920

### Full Video Render
- Command: `node render.mjs ../projects/pool/shotlist.json --workers 2`
- Input: 2 shots, 6s each = 12s total, 360 frames
- Time: 3m41s (221s)
- Rate: ~1.6 frames/second, ~18.4s render per second of video
- Output: 817 KB, H.264 1080x1920 30fps, AAC 48kHz

### Extrapolated Performance
| Video Length | Est. Render Time | Est. File Size |
|-------------|-----------------|----------------|
| 30s | ~9 min | ~2 MB |
| 45s | ~14 min | ~3 MB |
| 60s | ~18 min | ~4 MB |
| 90s | ~28 min | ~6 MB |

Render time will vary with scene complexity. The cutaway scene is relatively simple.

## Engine Capabilities (Verified)
- 3D rendering: PBR materials, shadows, fog, environment maps
- Mannequin: articulated humanoid with walk/stand/sit animations
- Overlays: big titles (white+yellow), captions (3-word highlight), paper tags, typewriter text, counters
- Camera: smooth movement via lerp/ease functions
- Cross-sections: ground layers with diggable holes and water fill
- Output: H.264 + AAC, brown noise room tone, optional VO mix

## Engine Limitations
1. **Single scene type**: Only `cutaway` exists. Every new topic needs new scene code.
2. **Monolithic scenes.js**: All scenes, helpers, and overlay code in one 202-line file.
3. **No scene isolation**: Generated scene code runs with full page access.
4. **No asset pipeline**: No textures, models, or reusable object library.
5. **Fixed caption timing**: Words evenly spaced in shot duration, not word-aligned.
6. **No progress reporting**: Only "shot N done" to stdout.
7. **No error recovery**: Failed render = restart from scratch.
8. **Software rendering only**: SwiftShader forced, GPU unused.
9. **No draft/preview mode**: Always renders at full 1080x1920.

## Architecture Assessment
The engine is well-designed for its scope. The scene registration pattern (`SCENES.name = fn`) is clean and extensible. The helpers (mannequin, materials, lighting, overlays) are production-quality. The pipeline (Playwright → JPEG pipe → ffmpeg) is reliable.

Main bottleneck for scaling to multiple videos: scene authoring. Each topic requires bespoke Three.js geometry and animation code.

## Next Steps (Phase 1)
1. Research "Why railway tracks have crushed stones" topic
2. Write original script
3. Design scene architecture for railway ballast cross-sections
4. Evaluate local TTS (Kokoro, Piper)
5. Render first original video
