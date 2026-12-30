#!/usr/bin/env python3
"""Original cinematic PhysMatics reel: medical signals -> cosmic transit ->
layered dimensional archive -> mathematical reveal. Pillow + FFmpeg only.
No film footage, characters, dialogue, soundtrack, or copied set designs.
The higher-dimensional scenes are conceptual visualisations, not evidence of
an experimentally established fifth physical dimension.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import math, random, subprocess, argparse

W,H=720,1280
FPS=24
DURATION=35
random.seed(41)

def font(n):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
              "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"):
        if Path(p).exists(): return ImageFont.truetype(p,n)
    return ImageFont.load_default()

F={ "small":font(18),"med":font(25),"head":font(43),"tiny":font(13),"bold":font(28)}
STARS=[(random.randrange(W),random.randrange(H),random.choice([1,1,2])) for _ in range(170)]

def mix(a,b,t): return tuple(int(x+(y-x)*t) for x,y in zip(a,b))
def background(t,scene):
    im=Image.new("RGB",(W,H))
    px=im.load()
    top=(3,7,17) if scene!=0 else (5,10,20)
    bottom=(13,24,42) if scene!=0 else (18,13,28)
    for y in range(H):
        c=mix(top,bottom,y/H)
        for x in range(W): px[x,y]=c
    glow=Image.new("RGBA",(W,H),(0,0,0,0)); g=ImageDraw.Draw(glow)
    if scene in (1,2,3,4):
        cx=int(W*(.5+.12*math.sin(t*.22))); cy=int(H*.43)
        for r in range(360,20,-18):
            alpha=int(3+8*(1-r/380))
            g.ellipse((cx-r,cy-r,cx+r,cy+r),fill=(44,87,140,alpha))
    if scene==1:
        g.ellipse((330,360,920,950),fill=(110,65,35,18))
    im=Image.alpha_composite(im.convert("RGBA"),glow.filter(ImageFilter.GaussianBlur(35)))
    d=ImageDraw.Draw(im,"RGBA")
    for x,y,r in STARS:
        d.ellipse((x,y,x+r,y+r),fill=(170,200,230,120))
    return im

def textblock(d,heading,sub):
    d.text((42,64), "PHYSMATICS  /  VISUAL STUDY",font=F["small"],fill=(164,190,218,235))
    d.text((42,108),heading,font=F["head"],fill=(245,244,235,255),stroke_width=1,stroke_fill=(20,25,35,180))
    d.text((44,166),sub,font=F["small"],fill=(190,202,216,245))

def neuron(im,t):
    d=ImageDraw.Draw(im,"RGBA")
    # original branching neural network, pulsing signals
    nodes=[(360,470),(250,350),(155,260),(180,570),(105,760),(480,300),(570,190),(550,590),(630,760),(350,760),(260,930),(450,1010),(600,1000)]
    edges=[(0,1),(1,2),(0,3),(3,4),(0,5),(5,6),(0,7),(7,8),(0,9),(9,10),(9,11),(11,12),(3,9),(7,11)]
    for a,b in edges:
        x1,y1=nodes[a];x2,y2=nodes[b]
        d.line((x1,y1,x2,y2),fill=(80,180,215,115),width=3)
        q=(t*1.7+a*.19+b*.11)%1
        x=x1+(x2-x1)*q;y=y1+(y2-y1)*q
        d.ellipse((x-7,y-7,x+7,y+7),fill=(255,190,105,240))
    for x,y in nodes:
        d.ellipse((x-10,y-10,x+10,y+10),fill=(120,210,235,210),outline=(235,245,250,190),width=2)
    d.text((45,1060),"A signal is a path through a changing system.",font=F["med"],fill=(230,230,225,245))

def spacecraft(im,t):
    d=ImageDraw.Draw(im,"RGBA")
    # distant original craft silhouette, not a film design
    cx=360+int(28*math.sin(t*.7)); cy=650+int(12*math.sin(t))
    d.ellipse((cx-230,cy-230,cx+230,cy+230),outline=(210,150,100,65),width=3)
    d.ellipse((cx-185,cy-185,cx+185,cy+185),outline=(110,160,210,45),width=2)
    d.polygon([(cx-85,cy-12),(cx+50,cy-35),(cx+92,cy),(cx+45,cy+30),(cx-85,cy+18)],fill=(205,214,220,235),outline=(255,255,255,220))
    d.line((cx-45,cy-5,cx-190,cy-90),fill=(170,190,205,170),width=5)
    d.line((cx-45,cy+10,cx-190,cy+95),fill=(170,190,205,170),width=5)
    # gravitational lensing arcs
    for k in range(6):
        r=250+k*24
        d.arc((cx-r,cy-r,cx+r,cy+r),190,345,fill=(225,167,111,70-k*7),width=3)
    for i in range(22):
        x=(i*79+int(t*30))%W
        y=(i*137+int(t*65))%H
        d.line((x,y,x-45,y+25),fill=(170,205,225,55),width=1)

def archive(im,t):
    d=ImageDraw.Draw(im,"RGBA")
    # original suspended memory architecture: deep receding luminous cells
    for layer in range(5):
        z=layer/5
        scale=1-.12*layer
        ox=int(360+(layer-2)*25+22*math.sin(t*.4+layer))
        oy=int(470+layer*92)
        for row in range(3):
            for col in range(4):
                w=int(100*scale);h=int(72*scale)
                x=ox+int((col-1.5)*125*scale);y=oy+int((row-1)*100*scale)
                a=max(35,150-layer*22)
                d.rounded_rectangle((x-w,y-h,x+w,y+h),radius=8,outline=(225,174,112,a),width=max(1,3-layer//2),fill=(30,42,60,18))
                phase=(t*.8+row*.21+col*.13+layer*.17)%1
                d.ellipse((x-4,y-4,x+4,y+4),fill=(255,207,145,int(90+140*phase)))
    d.text((45,1080),"Many states. One connected structure.",font=F["med"],fill=(230,230,225,245))

def gravity(im,t):
    d=ImageDraw.Draw(im,"RGBA")
    cx,cy=360,650
    for k in range(12):
        rx=95+k*24; ry=55+k*15
        d.ellipse((cx-rx,cy-ry,cx+rx,cy+ry),outline=(185,155,225,90-k*5),width=2)
    # signal pulse crosses nested layers
    q=(t*.42)%1
    x=95+q*530;y=cy-120*math.sin(q*math.pi)
    d.line((90,cy+95,x,y),fill=(245,192,115,180),width=3)
    d.ellipse((x-10,y-10,x+10,y+10),fill=(255,222,165,255))
    d.text((45,1060),"A visual metaphor for information across layers.",font=F["med"],fill=(230,230,225,245))

def math_reveal(im,t):
    d=ImageDraw.Draw(im,"RGBA")
    d.text((50,390),"x = (x₁, x₂, x₃, x₄, x₅)",font=F["bold"],fill=(244,222,185,255))
    d.text((50,465),"P(x) = A · x",font=F["head"],fill=(240,245,250,255))
    d.text((50,540),"five coordinates  →  projected view",font=F["med"],fill=(180,205,225,255))
    # projected 5-cube wireframe
    verts=[]
    for n in range(32):
        p=[1 if n&(1<<j) else -1 for j in range(5)]
        a=t*.35
        x=p[0]*math.cos(a)-p[3]*math.sin(a); w=p[0]*math.sin(a)+p[3]*math.cos(a)
        y=p[1]*math.cos(a*.7)-p[4]*math.sin(a*.7)
        z=p[2]+.28*w+.18*p[4]
        k=2.8/(4.2-z*.25)
        verts.append((360+x*k*75,820+y*k*75))
    for n in range(32):
        for bit in range(5):
            m=n^(1<<bit)
            if n<m: d.line((*verts[n],*verts[m]),fill=(100,190,225,145),width=2)
    d.text((50,1100),"Conceptual projection, not a measured fifth dimension.",font=F["tiny"],fill=(165,180,200,240))

def render_frame(t):
    scene=min(4,int(t/7))
    im=background(t,scene)
    d=ImageDraw.Draw(im,"RGBA")
    if scene==0:
        textblock(d,"WHEN DATA BECOMES DIMENSIONAL","Could richer representations help us read complex biology?")
        neuron(im,t)
    elif scene==1:
        textblock(d,"BEYOND THE FAMILIAR","A small observer. A vast field of curvature.")
        spacecraft(im,t)
    elif scene==2:
        textblock(d,"SPACE FOLDS INTO STRUCTURE","A new way to picture relationships between coordinates.")
        archive(im,t)
    elif scene==3:
        textblock(d,"TIME AS AN ARCHIVE","Different states appear as connected layers.")
        archive(im,t+3)
    else:
        textblock(d,"FROM IMAGE TO EQUATION","A five-coordinate model, viewed through a projection.")
        math_reveal(im,t)
    # scene-specific transitions are eased by a subtle dark footer
    d=ImageDraw.Draw(im,"RGBA")
    d.rectangle((0,1190,W,H),fill=(2,5,12,170))
    d.text((42,1210),"PHYS MATICS  •  CONCEPTUAL VISUALISATION",font=F["tiny"],fill=(160,180,200,230))
    return im.convert("RGB")

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--output",default="dist/physmatics-dimensional-story-reel.mp4")
    ap.add_argument("--duration",type=int,default=DURATION)
    ap.add_argument("--fps",type=int,default=FPS)
    args=ap.parse_args()
    out=Path(args.output);out.parent.mkdir(parents=True,exist_ok=True)
    frames=out.parent/"story_frames";frames.mkdir(parents=True,exist_ok=True)
    for i in range(args.duration*args.fps):
        render_frame(i/args.fps).save(frames/f"frame_{i:05d}.png")
    subprocess.run(["ffmpeg","-y","-framerate",str(args.fps),"-i",str(frames/"frame_%05d.png"),
        "-c:v","libx264","-preset","veryfast","-crf","19","-pix_fmt","yuv420p","-movflags","+faststart",str(out)],check=True)
    print(f"Rendered {out} | {args.duration}s | {args.fps}fps | {W}x{H}")

if __name__=="__main__": main()
