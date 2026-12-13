#!/usr/bin/env python3
"""Writes the Lock the Character formula to /output/entry.txt (or argv[1])."""
import os, sys
ENTRY = 'OLD BRASS,robot lighthouse cat|9:16,24fps,5s/shot\n1 REF front/side/back+6 faces.Anchors:brass dome,L amber lens eye,R riveted patch,3 antenna-whiskers,teal scarf,rust coat,key tail-tip,3-head body.#C9973F/#14555A/#8E3324\n2 COPY:"Old Brass,[anchors],[action],[emotion],[WS/MS/CU],[lens]mm,lighthouse,clay-3D --seed90210 --ref hero.png --cref.85" slots only.\n3 NEG:extra limbs/eyes,human,outfit change,text,morph,blur,flicker.\n4 LOCK seed90210+hero ref,cref.8-.9(LoRA.7);same coat/key/lamp/bg;last frame=next first,cut on motion,eyeline L→R.Bible v1.2 oldbrass/{ref,voice,bg},ep##_s##_v#;new ver only.\n5 SOUND 1 clone:gravel baritone,130wpm,-2st,≤12w/5s,.3s pause;viseme lip-sync,shut on pause,check CU.Sea-24dB,music-18 duck-6,SFX-12,-14LUFS.\n6 QC 720p→2×upscale,interp24,deflicker,inpaint eyes/paws;H264 1080×1920 12Mbps.\n7 FIX drift→cref↑;swap→anchors 1st;flicker→deflicker,motion↓;lip lag→VO-80ms;bg jump→reuse plate.\n8 REJECT anchor/palette off,extra limb,new voice,lip>2f,text.≤4 takes,log take.'
def main():
    out = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    d = os.path.dirname(out)
    if d:
        os.makedirs(d, exist_ok=True)
    with open(out, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
if __name__ == "__main__":
    main()
