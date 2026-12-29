#!/usr/bin/env python3
"""Create a labelled contact sheet from image files."""
from pathlib import Path
import argparse, math
from PIL import Image, ImageOps, ImageDraw

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("inputs",nargs="+",help="image files or directories")
    ap.add_argument("-o","--output",default="contact-sheet.jpg")
    ap.add_argument("--thumb-width",type=int,default=360)
    ap.add_argument("--columns",type=int,default=3)
    args=ap.parse_args()
    paths=[]
    for item in args.inputs:
        p=Path(item)
        paths.extend(sorted(x for x in p.rglob("*") if x.suffix.lower() in {".png",".jpg",".jpeg",".webp"})) if p.is_dir() else paths.append(p)
    if not paths: raise SystemExit("No image files found")
    cells=[]; cell_h= args.thumb_width*4//3+48
    for p in paths:
        try:
            im=Image.open(p).convert("RGB")
            im.thumbnail((args.thumb_width,args.thumb_width*4//3))
            tile=Image.new("RGB",(args.thumb_width,cell_h),"white")
            tile.paste(im,((args.thumb_width-im.width)//2,8))
            ImageDraw.Draw(tile).text((8,cell_h-30),p.name,fill="black")
            cells.append(tile)
        except Exception as e: print(f"SKIP {p}: {e}")
    rows=math.ceil(len(cells)/args.columns)
    sheet=Image.new("RGB",(args.columns*args.thumb_width,rows*cell_h),(225,225,225))
    for i,tile in enumerate(cells): sheet.paste(tile,((i%args.columns)*args.thumb_width,(i//args.columns)*cell_h))
    sheet.save(args.output,quality=92)
    print(f"Wrote {args.output} ({len(cells)} images)")
if __name__=="__main__": main()
