# Visual Lab: Python comic and trailer pipeline

A reproducible, source-first toolkit for inspecting visual references and assembling a timed vertical comic trailer. It is a production utility layer, not an animation model: still-image motion is generated with FFmpeg filters; source footage is included only when explicitly listed in an edit manifest.

## Scripts
- `scripts/contact_sheet.py`: make a labelled contact sheet from image files.
- `scripts/inspect_video.py`: inspect video metadata and export sampled frames/contact sheet.
- `scripts/build_trailer.py`: render an exact-duration MP4 from a JSON edit manifest using FFmpeg.

## Requirements
Python 3.10+, Pillow, OpenCV (only for video frame sampling), and FFmpeg/ffprobe on PATH.

Install Python dependencies with `python -m pip install -r visual-lab/requirements.txt`.

## Build
Create a manifest using the schema in `examples/edit_manifest.example.json`, then run:
```bash
python visual-lab/scripts/build_trailer.py manifest.json output.mp4 --duration 39
```
Paths in the manifest are resolved relative to the manifest file. Each segment needs `source` and `duration`; optional `caption` and `kind` (`image` or `video`) are supported. The script scales segment durations proportionally to the requested total.

## Evidence and provenance
Keep generated artwork, supplied references, and licensed source footage in separate folders. Record source and generation provenance in the manifest. This repository commit contains code and documentation only; it does not upload or redistribute the user's reference media.
