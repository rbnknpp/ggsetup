"""Symbolbilder für die Zubehör-Liste (Cloudflare Flux Schnell über Supabase-Funktion site-bilder).

SITE_TOKEN=... python bilder.py      -> img/<nr>.webp (überspringt vorhandene)
Bilder zeigen die Produktart, nicht das exakte Modell (keine Logos) – auf der Seite als „Symbolbild“ markiert.
"""
import base64, io, os, pathlib, re, sys, json, urllib.request
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
from build import LISTE

URL = "https://kfiiaqjzzwwacthzrcut.supabase.co/functions/v1/site-bilder"
TOK = os.environ["SITE_TOKEN"]
OUT = pathlib.Path(__file__).with_name("img"); OUT.mkdir(exist_ok=True)

NOMEN = {
    "Gaming-Mäuse": "gaming mouse", "Tastaturen": "mechanical gaming keyboard", "Headsets": "gaming headset with microphone",
    "Monitore": "gaming monitor showing a colorful game landscape", "Grafikkarten": "graphics card GPU with fans",
    "Prozessoren & Mainboards": "computer component", "RAM, SSD & Netzteile": "PC hardware component",
    "Gehäuse & Kühlung": "PC hardware", "Streaming & Mikrofone": "streaming equipment",
    "Controller & Konsolen-Zubehör": "gaming accessory", "Gaming-Stühle & Tische": "gaming furniture",
    "Mauspads & Schreibtisch-Setup": "desk setup accessory", "Netzwerk & Speicher": "tech accessory",
    "Gutschein- & Geschenk-Tipps": "gamer gift",
}
# genauere Produktart aus Stichworten im Namen
STICH = [
    (r"ryzen|core (ultra|i\d)", "desktop CPU processor chip"), (r"tomahawk|b650|b550|board|aorus", "ATX motherboard"),
    (r"ddr|vengeance|fury|trident", "pair of RGB DDR5 RAM memory sticks"), (r"990 pro|sn850|crucial p3|nv3|ssd|sn850p", "M.2 NVMe SSD"),
    (r"netzteil|power|rm850|pure power", "modular PC power supply unit"), (r"o11|north|h5|500dx|air 903|4000d", "glass PC case with RGB fans"),
    (r"peerless|dark rock|nh-d15", "tower CPU air cooler"), (r"liquid freezer|aio", "360mm AIO liquid cooler"),
    (r"p12|lüfter", "set of PC case fans"), (r"mx-6|paste", "tube of thermal paste"),
    (r"wave:3|quadcast|nt-usb|mv7|ampligame", "USB streaming microphone"), (r"stream deck", "stream deck macro keypad with LCD keys"),
    (r"facecam|c920|webcam", "webcam on top of a monitor"), (r"key light|ringlicht", "LED streaming light"),
    (r"hd60|capture", "capture card"), (r"arm|psa1", "microphone boom arm with mic"),
    (r"dualsense edge|dualsense wireless|controller|cyclone|8bitdo", "wireless game controller"), (r"ladestation", "controller charging station"),
    (r"portal", "handheld remote play device"), (r"vr2|quest", "VR headset"), (r"t300|g29|lenkrad", "racing wheel with pedals"),
    (r"titan|hero|formula|tc100|stuhl|bürostuhl", "ergonomic gaming chair"), (r"flexispot|tisch", "standing desk gaming setup"),
    (r"fußstütze", "ergonomic foot rest"), (r"g640|qck|hayate|gigantus", "large desk mouse pad"),
    (r"monitorarm|ergotron", "monitor arm on a desk"), (r"halterung", "headset stand"), (r"kabelkanal", "under-desk cable tray"),
    (r"led strip|govee", "RGB LED strip behind a desk"), (r"hue play", "light bar behind monitor"), (r"nanoleaf", "hexagon wall light panels"),
    (r"screenbar", "monitor light bar"), (r"handgelenk", "keyboard wrist rest"),
    (r"router|archer", "wifi router"), (r"repeater", "wifi repeater plug"), (r"powerline", "powerline adapters"), (r"netzwerkkabel", "ethernet cable"),
    (r"wlan adapter", "USB wifi adapter"), (r"t7|game drive", "portable external SSD"), (r"microsd", "microSD card"), (r"hub", "USB-C hub"),
    (r"guthaben|game pass", "gift card for games"), (r"tasse", "gamer coffee mug"), (r"wand", "controller wall mount"),
    (r"adventskalender", "gaming advent calendar box"), (r"lego", "toy brick set box"),
]


def prompt(kat, name, notiz):
    art = NOMEN[kat]
    for rx, t in STICH:
        if re.search(rx, name.lower()):
            art = t; break
    if kat == "Grafikkarten":
        art = "modern graphics card with triple fans"
    return (f"professional studio product photo of a {art}, {notiz}, centered on a dark purple gradient background, "
            "soft rim light, sharp focus, generic unbranded design, no logo, no text, no words")


# feste Motive für Bilder, die sonst Logos/Schrift zeigten
OVR = {
    64: "desktop CPU processor chip with a plain blank silver metal lid",
    101: "small black HDMI capture card box with cables",
    149: "tiny blank black microSD memory card next to an SD adapter",
    151: "plain glossy blue plastic gift card with a simple white game controller icon",
    152: "plain glossy purple plastic gift card with a simple white game controller icon",
    153: "plain glossy red plastic gift card with a simple white game controller icon",
    154: "plain glossy black plastic gift card with a simple white star icon",
    157: "advent calendar box with small numbered doors and a game controller illustration",
    158: "small colorful assembled toy brick model of a retro arcade machine",
}


def eins(job):
    nr, kat, name, notiz = job
    p = OUT / f"{nr}.webp"
    if p.exists():
        return nr, "da"
    pr = prompt(kat, name, notiz)
    if nr in OVR:
        pr = (f"professional studio product photo of a {OVR[nr]}, centered on a dark purple gradient background, "
              "soft rim light, sharp focus, completely blank surfaces, no logo, no text, no letters, no numbers")
    body = json.dumps({"prompt": pr, "steps": 6}).encode()
    req = urllib.request.Request(URL, data=body, headers={"Content-Type": "application/json", "x-site-token": TOK})
    for _ in range(2):
        try:
            d = json.load(urllib.request.urlopen(req, timeout=90))
            im = Image.open(io.BytesIO(base64.b64decode(d["b64"]))).convert("RGB")
            im.thumbnail((400, 400)); im.save(p, "WEBP", quality=80)
            return nr, "ok"
        except Exception as e:
            err = str(e)
    return nr, "FEHLER " + err


if __name__ == "__main__":
    jobs, nr = [], 0
    for kat, _, items in LISTE:
        for name, notiz, _ in items:
            jobs.append((nr, kat, name, notiz)); nr += 1
    if len(sys.argv) > 1:
        jobs = jobs[: int(sys.argv[1])]
    with ThreadPoolExecutor(4) as ex:
        for r in ex.map(eins, jobs):
            print(*r)
