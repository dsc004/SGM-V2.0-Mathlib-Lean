#!/usr/bin/env python3
"""Assemble a timed MP4 from a JSON manifest using FFmpeg."""
from pathlib import Path
import argparse, json, subprocess, tempfile, shlex

def run(cmd): subprocess.run(cmd,check=True)
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("manifest"); ap.add_argument("output")
    ap.add_argument("--duration",type=float,default=39.0)
    ap.add_argument("--width",type=int,default=1080); ap.add_argument("--height",type=int,default=1920)
    ap.add_argument("--fps",type=int,default=24)
    a=ap.parse_args(); mf=Path(a.manifest).resolve(); data=json.loads(mf.read_text())
    segs=data["segments"]
    total=sum(float(s["duration"]) for s in segs)
    if total<=0 or not segs: raise SystemExit("Manifest needs positive-duration segments")
    out=Path(a.output).resolve(); out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory() as td:
        td=Path(td); rendered=[]; durations=[]
        for i,s in enumerate(segs):
            src=(mf.parent/s["source"]).resolve(); dur=float(s["duration"])*a.duration/total
            kind=s.get("kind","video" if src.suffix.lower() in {".mp4",".mov",".mkv",".webm"} else "image")
            dst=td/f"seg{i:03d}.mp4"
            vf=f"scale={a.width}:{a.height}:force_original_aspect_ratio=increase,crop={a.width}:{a.height},setsar=1,fps={a.fps},format=yuv420p"
            if kind=="image":
                frames=max(1,round(dur*a.fps))
                # Gentle deterministic push-in, with a small pan.
                vf+=f",zoompan=z='min(zoom+0.0005,1.08)':d={frames}:s={a.width}x{a.height}:fps={a.fps}"
                cmd=["ffmpeg","-y","-loop","1","-i",str(src),"-t",f"{dur:.6f}","-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","18",str(dst)]
            else:
                cmd=["ffmpeg","-y","-i",str(src),"-t",f"{dur:.6f}","-vf",vf,"-an","-c:v","libx264","-preset","medium","-crf","18","-r",str(a.fps),str(dst)]
            run(cmd); rendered.append(dst); durations.append(dur)
        listing=td/"concat.txt"
        listing.write_text("".join(f"file '{p.as_posix()}'\n" for p in rendered))
        run(["ffmpeg","-y","-f","concat","-safe","0","-i",str(listing),"-t",str(a.duration),"-c","copy",str(out)])
    print(f"Rendered {out} ({a.duration:.3f}s target)")
if __name__=="__main__": main()
