"""Higgsfield job lists for the momo-truck comic. Usage: jobs_make.py refs1|refs2|stills|clips"""
import json, sys, pathlib
W = pathlib.Path(r"E:\video studio and claude work\work\momo-comic")
RAW = W / "art" / "raw"
SUF = (", comic book panel art, bold clean black ink outlines, flat cel-shaded colors, Ben-Day halftone dot shading in shadows, "
       "vibrant palette of orange #ff6200, sunny yellow, sky blue and warm cream, dynamic composition, crisp lineart, 16:9 widescreen, "
       "no text, no letters, no speech bubbles, no logos, no watermark")
CLIP = (", comic book animation, keep the bold ink outlines and halftone shading exactly, flat colors stay flat, characters keep their "
        "exact faces and outfits, smooth natural motion, no morphing, no extra people appearing, no text")
RAJU = ("Raju, a cheerful Indian momo-truck owner in his 40s, round friendly face, thick black moustache, short hair under a red bandana, "
        "orange apron over a white t-shirt, rolled sleeves")
BUNTY = ("Bunty, a lanky Indian college student around 20, big curly hair, oversized sky-blue hoodie, backpack, sneakers, "
         "always-hungry expressive face")
TRUCK = ("the compact bright yellow-orange momo food truck with a serving window, striped awning, steam vent, a big round momo pictogram "
         "on the side and a blank white square sticker on the window")
img = lambda *ids: [str(RAW / f"{i}.jpg") for i in ids]
N = lambda i, prompt, refs=None: {"id": i, "model": "nano_banana_pro",
                                  "params": {"prompt": prompt + SUF, "aspect_ratio": "16:9", "resolution": "2k",
                                             **({"image-references": refs} if refs else {})}}

def refs1():
    return [
        N("R1", f"Character turnaround sheet of {RAJU}; front, 3/4 and side views on a plain cream background, exactly five fingers on each hand"),
        N("R3", f"Character turnaround sheet of {BUNTY}; front, 3/4 and side views on a plain cream background, exactly five fingers on each hand"),
        N("R5", "The momo truck: a compact bright yellow-orange food truck with a serving window, striped orange-and-cream awning, a steam vent, "
                "a big round momo dumpling pictogram painted on the side, a blank white square sticker on the window glass; 3/4 view, plain cream background"),
    ]

def refs2():
    return [
        N("R2", f"Expression sheet of {RAJU}: four heads showing happy, annoyed, proud, surprised; exactly the same character design as the reference image, plain cream background", img("R1")),
        N("R4", f"Expression sheet of {BUNTY}: four heads showing confused, sad, triumphant, excited; exactly the same character design as the reference image, plain cream background", img("R3")),
        N("R6", f"Style frame: {RAJU} at the truck's serving window handing a plate of steaming momos to {BUNTY} at golden hour, an Indian street with string lights; "
                f"the truck is {TRUCK}; same characters and truck as the reference images", img("R1", "R3", "R5")),
    ]

def stills():
    R, B, T = img("R1", "R2"), img("R3", "R4"), img("R5")
    return [
        N("C1s", f"Dusk Indian street, {TRUCK} glowing with string lights, steam rising, a crowd of young people walking toward it holding their phones up, wide shot, low angle", img("R5", "R6")),
        N("C2as", f"Morning, {TRUCK} parked at a busy college gate, students passing, {RAJU} opening the serving hatch, same truck and character as the references", R + T),
        N("C2bs", f"Midday, {TRUCK} parked at a glassy modern office park, office workers wearing lanyards, {RAJU} waving from the window, same truck and character as the references", R + T),
        N("C2cs", f"Night, {TRUCK} at a crowded Indian night market with paper lanterns and stalls, {RAJU} serving steaming momos, same truck and character as the references", R + T),
        N("C2s", f"{BUNTY} running into an EMPTY college gate area, no truck anywhere, a tumbleweed, long shadows, comedic wide shot, same character as the references", B),
        N("C6s", f"Close-up: a smartphone lying on a steel counter vibrating with comic motion lines next to a plate of steaming momos; a small inset panel in the corner shows {RAJU}'s annoyed face; the phone screen is a plain glow with no text, same character as the references", img("R1", "R2")),
        N("C3s", f"Close-up: {RAJU}'s hand pressing a blank white square sticker onto the truck's glass window, his proud face reflected in the glass, exactly five fingers, same character as the references", R + T),
        N("C7s", "Over-the-shoulder view: a customer's hand holding a smartphone pointed at a blank white square sticker on the yellow-orange momo truck's window, the phone screen faces away from the camera, exactly five fingers", T),
        N("C8s", f"Next morning at a glassy office park: {RAJU} leaning against {TRUCK}, tapping his phone with his thumb and grinning, the same blank white sticker on the window behind him, same truck and character as the references", R + T),
        N("C4s", f"Evening queue at {TRUCK}: {BUNTY} FIRST in line holding his phone high, triumphant grin, {RAJU} laughing at the serving window, happy people queued behind, same characters and truck as the references", img("R1", "R3", "R4", "R5")),
        N("C9s", f"Night: a big happy crowd around {TRUCK} glowing with string lights, steam rising, people lifting plates of momos, wide celebratory shot, same truck as the reference", T),
        N("C5s", f"Sunset Indian street: {TRUCK} driving away from the camera down the street, a single grey pigeon perched on the window ledge pecking at the blank white sticker, same truck as the reference", T),
    ]

MOT = {
    "C1": ("C1s", "the crowd walks toward the glowing truck, steam drifts up, string lights twinkle, slow camera push in"),
    "C2": ("C2s", "Bunty runs in, stops, looks around confused, a tumbleweed rolls past behind him"),
    "C3": ("C3s", "Raju's hand presses the sticker flat and smooths it with one swipe, then a proud nod"),
    "C4": ("C4s", "Bunty bounces on his toes and raises his phone higher, Raju laughs, the queue cheers"),
    "C5": ("C5s", "the truck drives slowly away down the sunset street, the pigeon pecks the sticker twice"),
    "C2a": ("C2as", "Raju swings the serving hatch open and smiles, students stroll past"),
    "C2b": ("C2bs", "Raju waves at office workers, a lanyard-wearing worker waves back"),
    "C2c": ("C2cs", "Raju hands a plate of steaming momos across the counter, lanterns sway"),
    "C6": ("C6s", "the phone vibrates and slides on the counter, steam curls from the momos, Raju's inset face rolls his eyes"),
    "C7": ("C7s", "the customer's hand lifts the phone toward the sticker, slow push in toward the phone"),
    "C8": ("C8s", "Raju taps his phone with his thumb and grins, morning traffic passes behind, the sticker stays on the window"),
    "C9": ("C9s", "the night crowd cheers and lifts momo plates, string lights twinkle, steam rises"),
}
CREF = {"C2": ["R3"], "C3": ["R1"], "C4": ["R1", "R3"], "C2a": ["R1"], "C2b": ["R1"], "C2c": ["R1"], "C6": ["R1"], "C8": ["R1"]}

def clips(only=None):
    out = []
    for cid, (start, motion) in MOT.items():
        if only and cid not in only: continue
        p = {"mode": "image-to-video", "start-image": str(RAW / f"{start}.jpg"), "duration": 5, "resolution": "1080p",
             "aspect_ratio": "16:9", "prompt": motion + CLIP}
        if cid in CREF: p["image-references"] = img(*CREF[cid])
        out.append({"id": cid, "model": "kling4_0", "params": p})
    return out

which = sys.argv[1]
J = {"refs1": refs1, "refs2": refs2, "stills": stills, "clips": lambda: clips(sys.argv[2:] or None)}[which]()
json.dump(J, open(W / "src" / f"jobs_{which}.json", "w", encoding="utf-8"), indent=1)
print(len(J), "jobs")
