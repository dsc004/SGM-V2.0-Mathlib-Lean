#!/usr/bin/env python3
"""Noncircular harmonic synthesis experiment for PhysMatics.

For real q and theta:
    Z(theta) = exp(q * exp(i theta))
             = sum_{k=0}^infinity (q**k/k!) exp(i k theta)
A_N is the truncated Fourier reconstruction. The plotted residual metric is
the Parseval tail sum_{k>N} q^(2k)/(k!)^2. This is an exploratory identity,
not evidence for a physical model.
"""
from pathlib import Path
import argparse, math, subprocess
from PIL import Image, ImageDraw, ImageFont

W,H=720,1280
ROUTES=[
 ("R1  ·  HALF LOG",lambda n:0.5*math.log(n)),
 ("R2  ·  DOUBLE LOG",lambda n:2*math.log(n)),
 ("R3  ·  LOG RATIO",lambda n:3*math.log(n)-math.log(n+2)),
 ("R4  ·  DECAYING LOG",lambda n:3*math.log(n)/(n+2)),
 ("R5  ·  THREE-HALF LOG",lambda n:1.5*math.log(n)),
 ("R6  ·  SIXTH LOG",lambda n:math.log(n)/6),
]
def font(sz):
    p="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p,sz) if Path(p).exists() else ImageFont.load_default()
F0,F1,F2=font(17),font(24),font(35)
def z_exact(q,t):
    a=q*math.cos(t); b=q*math.sin(t)
    r=math.exp(a)
    return r*math.cos(b),r*math.sin(b)
def z_trunc(q,t,N):
    x=y=0.0
    term=1.0
    for k in range(N+1):
        if k: term*=q/k
        x+=term*math.cos(k*t); y+=term*math.sin(k*t)
    return x,y
def tail(q,N):
    term=1.0; s=0.0
    for k in range(1,100):
        term*=q/k
        if k>N: s+=term*term
        if k>max(N+8,30) and term*term<1e-18: break
    return s
def path(draw,pts,color,width=2):
    if len(pts)>1: draw.line(pts,fill=color,width=width,joint="curve")
def scale_points(vals,cx,cy,scale):
    return [(cx+x*scale,cy-y*scale) for x,y in vals]
def make_frame(t):
    im=Image.new("RGB",(W,H),(4,8,19));d=ImageDraw.Draw(im)
    d.text((38,48),"PHYSMATICS  /  HARMONIC SYNTHESIS",font=F0,fill=(150,190,220))
    d.text((38,91),"A noncircular Fourier construction",font=F2,fill=(242,240,229))
    d.text((40,150),"Z(θ) = exp(q eⁱᶿ) = Σ (qᵏ/k!) eⁱᵏᶿ",font=F1,fill=(220,202,164))
    # Route changes every 5.5 seconds; n evolves continuously within route.
    idx=min(5,int(t/5.5)); local=(t-idx*5.5)/5.5
    n=1.0+11.0*local
    name,fn=ROUTES[idx]; q=fn(n)
    # cap extreme values for readable plotting, while reporting actual q.
    qplot=max(-1.5,min(2.2,q))
    cx,cy=360,590; sc=95
    for k in range(-3,4):
        d.line((cx-300,cy+k*95,cx+300,cy+k*95),fill=(30,48,70),width=1)
        d.line((cx+k*95,cy-300,cx+k*95,cy+300),fill=(30,48,70),width=1)
    d.ellipse((cx-sc,cy-sc,cx+sc,cy+sc),outline=(75,95,120),width=1)
    ts=[2*math.pi*j/480 for j in range(481)]
    exact=[z_exact(qplot,a) for a in ts]
    pts=scale_points(exact,cx,cy,sc)
    path(d,pts,(244,180,103),4)
    colors={1:(80,170,235),2:(105,210,190),4:(195,145,240),8:(235,110,130),12:(235,230,205)}
    for N in (1,2,4,8,12):
        vals=[z_trunc(qplot,a,N) for a in ts]
        path(d,scale_points(vals,cx,cy,sc),colors[N],2)
    d.text((40,900),name,font=F1,fill=(230,235,242))
    d.text((40,948),f"n = {n:5.2f}     q = {q: .5f}",font=F0,fill=(190,205,220))
    d.text((40,990),"Exact curve: amber   |   truncations: N = 1, 2, 4, 8, 12",font=F0,fill=(175,190,210))
    # Harmonic amplitude bars
    d.text((40,1050),"HARMONIC AMPLITUDES  |Aₖ| = |qᵏ/k!|",font=F0,fill=(210,220,230))
    maxa=max([abs(qplot)**k/math.factorial(k) for k in range(13)]+[1e-9])
    for k in range(13):
        a=abs(qplot)**k/math.factorial(k)
        x=40+k*49; h=100*a/maxa
        d.rectangle((x,1180-h,x+25,1180),fill=(85,170,220))
        d.text((x+5,1185),str(k),font=font(11),fill=(160,175,195))
    err=tail(qplot,8)
    d.text((40,1220),f"Parseval tail after N=8: {err:.3e}",font=font(14),fill=(190,200,215))
    return im
def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default="dist/physmatics-fourier-synthesis.mp4")
    ap.add_argument("--duration",type=int,default=33)
    ap.add_argument("--fps",type=int,default=24)
    args=ap.parse_args()
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    folder=out.parent/"fourier_frames";folder.mkdir(parents=True,exist_ok=True)
    for i in range(args.duration*args.fps):
        make_frame(i/args.fps).save(folder/f"frame_{i:05d}.png")
    subprocess.run(["ffmpeg","-y","-framerate",str(args.fps),"-i",str(folder/"frame_%05d.png"),
      "-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart",str(out)],check=True)
    print(f"Rendered {out} | {args.duration}s | {args.fps}fps | {W}x{H}")
if __name__=="__main__": main()
