#!/usr/bin/env python3
"""Report video metadata and optionally export sampled frames/contact sheet."""
from pathlib import Path
import argparse, json, subprocess, math
import cv2
from PIL import Image, ImageDraw

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("video")
    ap.add_argument("--out",default="video-inspection")
    ap.add_argument("--samples",type=int,default=12)
    a=ap.parse_args(); src=Path(a.video); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    raw=subprocess.check_output(["ffprobe","-v","error","-show_streams","-show_format","-of","json",str(src)],text=True)
    meta=json.loads(raw); (out/"metadata.json").write_text(json.dumps(meta,indent=2))
    cap=cv2.VideoCapture(str(src))
    if not cap.isOpened(): raise SystemExit("OpenCV could not open video")
    n=int(cap.get(cv2.CAP_PROP_FRAME_COUNT)); fps=cap.get(cv2.CAP_PROP_FPS); duration=n/fps if fps else 0
    thumbs=[]
    for i in range(a.samples):
        idx=round(i*(n-1)/max(1,a.samples-1)); cap.set(cv2.CAP_PROP_POS_FRAMES,idx)
        ok,frame=cap.read()
        if not ok: continue
        rgb=cv2.cvtColor(frame,cv2.COLOR_BGR2RGB); im=Image.fromarray(rgb); im.thumbnail((320,560))
        tile=Image.new("RGB",(340,600),"white"); tile.paste(im,((340-im.width)//2,8))
        ImageDraw.Draw(tile).text((8,575),f"{idx/fps:.2f}s" if fps else str(idx),fill="black")
        thumbs.append(tile)
    cap.release()
    cols=4; rows=math.ceil(len(thumbs)/cols); sheet=Image.new("RGB",(cols*340,rows*600),(220,220,220))
    for i,t in enumerate(thumbs): sheet.paste(t,((i%cols)*340,(i//cols)*600))
    sheet.save(out/"sampled-frames.jpg",quality=90)
    print(json.dumps({"video":str(src),"frames":n,"fps":fps,"duration_seconds":duration,"output":str(out)},indent=2))
if __name__=="__main__": main()
