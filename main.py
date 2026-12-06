import os
from pathlib import Path

TEXT = """LOCK-3 FORMULA
Template:[STYLE]+[CHARACTER verbatim]+[action]+[place/light]+[camera]+[audio]. Negative:morph,extra limbs,changed scarf/eyes,flicker,text.
Workflow:1 Midjourney v6.1 sheet(front/side/expressions),approve stills 2 Kling image-to-video 3 ElevenLabs+Suno 4 CapCut edit.
Character:Milo="small orange tabby,big green eyes,blue knitted scarf";same sheet --cref --cw 100 --seed 4217,reference every scene,never reword.
Sound:one ElevenLabs voice ID,warm meow(stability .70,similarity .85);rain bed -18dB throughout;one Suno piano motif 72BPM C-major reused;chime S2 only.
Quality:1080x1920 9:16 24fps 5s/scene,Pixar-style 3D,soft warm light,smooth motion;Kling creativity .30/relevance .70,slow dolly,same LUT,upscale last.
S1 Milo alone,gentle rain,unlit lantern,blue-grey. S2 lantern glows gold,rain=sparkles,push-in. S3 shares light with friends under big umbrella.
Carry:last frame->next first-frame ref;keep seed/palette/rain/piano;reject drifting scarf/stripes/eyes/voice."""

def main():
    target = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
