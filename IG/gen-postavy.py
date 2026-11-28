#!/usr/bin/env python3
"""Vygeneruje celopostavové figúrky pre karusel @pescezles.
Hlava = --ref (95 % kópia), telo dokreslí model v rovnakom sochárskom štýle.
Beží paralelne; každý charakter je samostatné volanie kie.
"""
import json, subprocess, os, sys
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.expanduser("~/AI/PESCEZLES/IG")
URLS = json.load(open(f"{BASE}/head-urls.json"))
OUT = f"{BASE}/postavy-final"
os.makedirs(OUT, exist_ok=True)

PRE = ("Full-body character built from the head in the reference image. Keep the head 95% IDENTICAL "
 "— same sculpt, same skin tone and texture, same expression, same caricature style. Add a complete "
 "body sculpted in the SAME 3D caricature style: oversized head on a comparatively small body, "
 "bobblehead proportions, whole figure visible from head to shoes. Exactly one head, two arms and two "
 "legs — no extra limbs. One single character alone. Clean even studio lighting, pure plain WHITE "
 "background, no ground shadow, no scenery, no props other than those described. "
 "No text, no captions, no watermarks, no logos. The character: ")

# (poradie, kód hlavy, názov súboru, popis postavy)
JOBS = [
 (1,"A11","01-FAKE_NAVIGATOR",
  "wears a dark softshell jacket, hiking trousers and a backpack. He holds an open paper map UPSIDE DOWN "
  "in one hand — the map is clearly inverted and the word MAPA is printed on it mirrored and upside down "
  "— while the other hand points confidently off to one side."),
 (2,"A5","02-CHODIACI_BAR",
  "wears a stretched t-shirt and shorts, with a GIGANTIC absurdly oversized overloaded backpack towering "
  "far above his head and wider than his body, and he carries a full wooden crate of beer bottles in one hand."),
 (3,"A2","03-INFLUENCER",
  "is a woman in stylish pastel activewear leggings and a cropped jacket, posing with one hand on her hip, "
  "holding a selfie stick with a phone in the other hand, and a folded camera tripod strapped to her small backpack."),
 (4,"A4","04-GEAR_SNOB",
  "wears top-of-the-range premium mountaineering kit — technical shell jacket, harness, helmet, trekking "
  "poles, sleek expensive backpack, gadget watch — everything brand new and immaculate, standing proudly."),
 (5,"A9","05-GURMAN",
  "wears a hiking jacket and is lifting an enormous thick bread roll stuffed with a huge schnitzel towards "
  "his wide open mouth with both hands, with packets of biscuits sticking out of his jacket pockets."),
 (6,"A3","06-FOTOGRAF",
  "wears an outdoor vest and holds a big DSLR camera with a long lens up in both hands, elbows out, "
  "in the middle of taking a photo, with a camera bag on his shoulder."),
 (7,"B4","07-FAKE_VOJAK",
  "wears full military camouflage uniform and cap with camo face paint, heavy boots and a tactical vest "
  "covered in pouches, and holds a small wooden slingshot in one hand as if it were a weapon."),
 (8,"A12","08-KADIC",
  "is crouching low in a deep squat hiding behind a narrow tree trunk, hiking trousers pulled down slightly, "
  "holding a roll of toilet paper in one raised hand, looking strained and caught out. "
  "There is nothing underneath him — no log, no stump, no seat, nothing at all under his body."),
 (9,"A6","09-SMRADOCH",
  "wears a sweat-soaked t-shirt and shorts, with a pair of grubby socks hanging off his backpack to dry, "
  "green stink squiggles rising off him and two cartoon flies circling his head."),
 (10,"A14","10-HULIC",
  "wears a loose hoodie and baggy trousers, slouching relaxed, holding an absurdly enormous oversized "
  "joint in one hand with a wisp of smoke curling from it."),
 (11,"B18","11-SOFER",
  "wears a plain fleece and jeans, standing with car keys dangling from one raised finger and a can of "
  "non-alcoholic drink in the other hand, looking flatly at everyone else."),
 (12,"B2","12-CECH",
  "wears shorts, a t-shirt and open sandals worn over white socks, carrying an old-fashioned canvas "
  "backpack, holding a bottle of beer, relaxed and cheerful."),
 (13,"MESTO","13-MESTSKY_TYP",
  "wears tight skinny jeans, a designer bomber jacket and once-white sneakers now caked in mud, "
  "holding a phone up high searching for signal, visibly annoyed and out of place in the outdoors."),
 (14,"B23","14-FRAJERKA_1",
  "is a woman in bright hiking clothes and a small backpack, striding forward and gesturing sharply, "
  "clearly bossing the group along."),
 (15,"B15","15-FRAJERKA_2",
  "is a woman in hiking clothes holding out an open lunch box full of sandwiches with both hands, "
  "offering it generously, a large backpack on her back."),
 (16,"B16","16-FRAJERKA_3",
  "is a woman in hiking clothes standing quietly with her arms folded and her weight on one leg, "
  "waiting patiently and saying nothing."),
 (17,"B24","17-PSICKAR",
  "wears a worn fleece and hiking trousers, leaning back and laughing hard while a taut dog lead in his "
  "hand pulls him sharply to one side, feet skidding."),
]

def run(job):
    order, code, name, desc = job
    dst = f"{OUT}/{name}.png"
    if os.path.exists(dst):
        return f"⏭  {name} (už je)"
    # vlastný adresár na job — paralelné behy inak kolidujú na timestampe v názve
    tmp = f"{OUT}/.tmp-{name}"
    os.makedirs(tmp, exist_ok=True)
    for attempt in (1, 2):
        subprocess.run(["/Users/stachoman/AI/bin/kie","image", PRE+desc,
                        "--model","nano-pro","--ref",URLS[code],"--ratio","3:4","--out",tmp],
                       capture_output=True, text=True)
        got = [f for f in os.listdir(tmp) if f.lower().endswith((".png",".jpeg",".jpg"))]
        if got:
            os.replace(os.path.join(tmp, got[0]), dst)
            for f in os.listdir(tmp): os.remove(os.path.join(tmp, f))
            os.rmdir(tmp)
            return f"✅ {name}"
    return f"❌ {name} (2 pokusy zlyhali)"

with ThreadPoolExecutor(max_workers=6) as ex:
    for res in ex.map(run, JOBS):
        print(res, flush=True)
