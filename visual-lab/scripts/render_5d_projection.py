#!/usr/bin/env python3
"""Render a 35-second vertical 5D hypercube projection experiment.

This is a mathematical visualization of a 5D hypercube, not evidence that a
fifth physical spatial dimension has been observed. Uses only Python + Pillow;
FFmpeg encodes the frames to MP4.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import math, subprocess, argparse

W, H, FPS, DURATION = 720, 1280, 24, 35
BG = (3, 8, 20)
def font(size):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf"):
        if Path(p).exists(): return ImageFont.truetype(p, size)
    return ImageFont.load_default()

def rotate(p, a, i, j):
    q=list(p); c,s=math.cos(a),math.sin(a)
    q[i],q[j]=c*p[i]-s*p[j],s*p[i]+c*p[j]
    return q

def project(p):
    # 5D -> 3D linear projection, then perspective projection to the image.
    x,y,z,w,v=p
    X=x+0.34*w+0.22*v
    Y=y-0.28*w+0.30*v
    Z=z+0.25*w-0.32*v
    k=3.4/(4.8-Z)
    return (W/2+X*k*178, H/2+Y*k*178)

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default="dist/physmatics-5d-projection.mp4")
    ap.add_argument("--duration",type=int,default=DURATION)
    ap.add_argument("--fps",type=int,default=FPS)
    args=ap.parse_args()
    out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True)
    frames=out.parent/"frames"; frames.mkdir(parents=True,exist_ok=True)
    vertices=[]
    for n in range(32):
        vertices.append([1.0 if n&(1<<d) else -1.0 for d in range(5)])
    edges=[]
    for n in range(32):
        for bit in range(5):
            m=n^(1<<bit)
            if n<m: edges.append((n,m))
    total=args.duration*args.fps
    stars=[((i*197+41)%W,(i*313+97)%H,1+(i%2)) for i in range(125)]
    fsmall,fmid,flarge=font(19),font(27),font(39)
    for frame in range(total):
        t=frame/args.fps
        im=Image.new("RGB",(W,H),BG); d=ImageDraw.Draw(im,"RGBA")
        # restrained nebula-like radial haze and stable star field
        for r in range(410,30,-22):
            alpha=max(2, int(10*(1-r/440)))
            d.ellipse((W/2-r,H*0.47-r,W/2+r,H*0.47+r),fill=(35,62,105,alpha))
        for x,y,rr in stars:
            d.ellipse((x,y,x+rr,y+rr),fill=(150,190,230,150))
        angle=t*0.43
        pts=[]
        for p in vertices:
            q=rotate(p,angle,0,3)
            q=rotate(q,angle*0.73,1,4)
            q=rotate(q,-angle*0.51,2,3)
            pts.append(project(q))
        # faint axis guides
        cx,cy=W/2,H/2
        d.line((cx-230,cy,cx+230,cy),fill=(80,125,180,30),width=1)
        d.line((cx,cy-300,cx,cy+300),fill=(80,125,180,30),width=1)
        for a,b in edges:
            d.line((*pts[a],*pts[b]),fill=(78,174,232,150),width=2)
        for x,y in pts:
            d.ellipse((x-4,y-4,x+4,y+4),fill=(190,230,255,235))
        # labels are deliberately kept clear of the geometry
        d.text((42,70),"PHYSMATICS  /  DIMENSIONAL STUDY",font=fsmall,fill=(155,190,220,235))
        d.text((42,116),"A 5D HYPERCUBE",font=flarge,fill=(235,244,255,255))
        d.text((42,174),"32 vertices  ·  80 edges  ·  rotating projection",font=fsmall,fill=(145,180,210,230))
        d.text((42,H-116),"A projection of five coordinates into a 2D frame.",font=fsmall,fill=(190,205,225,235))
        d.text((42,H-82),"Mathematical visualization, not experimental proof of a fifth spatial dimension.",font=font(13),fill=(130,155,185,230))
        im.save(frames/f"frame_{frame:05d}.png",optimize=False)
    cmd=["ffmpeg","-y","-framerate",str(args.fps),"-i",str(frames/"frame_%05d.png"),
         "-c:v","libx264","-preset","veryfast","-crf","20","-pix_fmt","yuv420p",
         "-movflags","+faststart",str(out)]
    subprocess.run(cmd,check=True)
    print(f"Rendered {out} | {args.duration}s | {args.fps}fps | {W}x{H}")

if __name__=="__main__": main()
