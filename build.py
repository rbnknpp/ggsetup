"""GG Setup – Zubehör-Liste (statische Seite, Amazon-Partnerlinks mit Tag ggclipsyt-21).

python build.py  -> schreibt index.html daneben
Links sind Amazon-Suchlinks auf das genaue Modell (bleiben gültig, auch wenn Angebote wechseln).
"""
import html
import pathlib
import urllib.parse

TAG = "ggclipsyt-21"

# (Kategorie, Emoji, [(Produkt, Kurz-Notiz, Budget)])  Budget: € / €€ / €€€
LISTE = [
    ("Gaming-Mäuse", "🖱️", [
        ("Logitech G Pro X Superlight 2", "ultraleicht, kabellos, Esport-Liebling", "€€€"),
        ("Razer DeathAdder V3 Pro", "ergonomisch, sehr leicht", "€€€"),
        ("Razer Viper V3 Pro", "symmetrisch, 54 g", "€€€"),
        ("Logitech G502 X Plus", "viele Tasten, RGB, kabellos", "€€€"),
        ("Logitech G305 Lightspeed", "kabellos für wenig Geld", "€"),
        ("Logitech G203 Lightsync", "Einsteiger mit Kabel", "€"),
        ("Razer Basilisk V3", "Daumenablage, Scrollrad mit Freilauf", "€€"),
        ("SteelSeries Rival 3", "günstig und solide", "€"),
        ("Glorious Model O 2 Wireless", "leicht, beliebt bei Shootern", "€€"),
        ("Pulsar X2 V2", "Enthusiasten-Maus, sehr leicht", "€€"),
        ("Corsair Harpoon RGB Wireless", "Budget kabellos", "€"),
        ("Endgame Gear OP1 8k", "8.000 Hz Polling", "€€"),
    ]),
    ("Tastaturen", "⌨️", [
        ("Logitech G Pro X TKL Lightspeed", "kompakt, kabellos", "€€€"),
        ("Razer Huntsman V3 Pro TKL", "analoge Schalter, Rapid Trigger", "€€€"),
        ("SteelSeries Apex Pro TKL", "einstellbare Auslösung", "€€€"),
        ("Wooting 60HE", "Rapid Trigger, Esport", "€€"),
        ("Keychron K2", "mechanisch, kabellos, Mac und PC", "€€"),
        ("Keychron V1 Max", "Custom-Feeling für wenig Geld", "€€"),
        ("Corsair K70 RGB Pro", "Vollformat, robust", "€€"),
        ("HyperX Alloy Origins Core", "TKL, Aluminium", "€€"),
        ("Razer BlackWidow V4", "Makro-Tasten, Handballenauflage", "€€"),
        ("Logitech G213 Prodigy", "Einsteiger, leise", "€"),
        ("Redragon K552 Kumara", "mechanisch unter 40 €", "€"),
        ("Cherry MX Board 3.0 S", "Klassiker aus Deutschland", "€€"),
    ]),
    ("Headsets", "🎧", [
        ("SteelSeries Arctis Nova Pro Wireless", "zwei Akkus, ANC", "€€€"),
        ("Logitech G Pro X 2 Lightspeed", "großer Klang, kabellos", "€€€"),
        ("Razer BlackShark V2 Pro", "leicht, gutes Mikro", "€€€"),
        ("HyperX Cloud III Wireless", "bequem, lange Akkulaufzeit", "€€"),
        ("HyperX Cloud II", "der Dauerbrenner", "€€"),
        ("SteelSeries Arctis Nova 7", "PC, PS5, Switch", "€€"),
        ("Corsair HS80 RGB Wireless", "Dolby Atmos", "€€"),
        ("Sony INZONE H9", "ANC, ideal für PS5", "€€€"),
        ("Logitech G435", "leicht, günstig, kabellos", "€"),
        ("HyperX Cloud Stinger 2", "Einsteiger", "€"),
        ("Beyerdynamic MMX 300", "Studio-Qualität aus Deutschland", "€€€"),
        ("Turtle Beach Stealth 600 Gen 3", "Konsole und PC", "€€"),
    ]),
    ("Monitore", "🖥️", [
        ("LG UltraGear 27GR95QE", "OLED, 240 Hz, WQHD", "€€€"),
        ("Samsung Odyssey OLED G6", "OLED, 360 Hz", "€€€"),
        ("ASUS ROG Swift PG27AQDM", "OLED WQHD 240 Hz", "€€€"),
        ("LG UltraGear 27GP850-B", "WQHD 180 Hz, Nano-IPS", "€€"),
        ("Gigabyte M27Q", "WQHD 170 Hz, Preis-Leistung", "€€"),
        ("Dell G2724D", "WQHD 165 Hz", "€€"),
        ("AOC 24G2SPU", "Full HD 165 Hz, Budget-Tipp", "€"),
        ("BenQ ZOWIE XL2546K", "Esport, 240 Hz, DyAc", "€€€"),
        ("MSI G274QPF", "WQHD 170 Hz IPS", "€€"),
        ("Samsung Odyssey G5 34 Zoll", "Ultrawide, gebogen", "€€"),
        ("LG 27GS75Q-B", "WQHD 180 Hz", "€€"),
        ("iiyama G-Master GB2470HSU", "Full HD 165 Hz, günstig", "€"),
    ]),
    ("Grafikkarten", "🎮", [
        ("NVIDIA GeForce RTX 5090", "das Maximum", "€€€"),
        ("NVIDIA GeForce RTX 5080", "4K-Gaming", "€€€"),
        ("NVIDIA GeForce RTX 5070 Ti", "WQHD bis 4K", "€€€"),
        ("NVIDIA GeForce RTX 5070", "WQHD-Allrounder", "€€"),
        ("NVIDIA GeForce RTX 5060 Ti 16GB", "Full HD bis WQHD", "€€"),
        ("NVIDIA GeForce RTX 5060", "Full HD", "€€"),
        ("AMD Radeon RX 9070 XT", "starke WQHD-Leistung", "€€€"),
        ("AMD Radeon RX 9070", "Preis-Leistung WQHD", "€€"),
        ("AMD Radeon RX 9060 XT 16GB", "Full HD mit viel Speicher", "€€"),
        ("Intel Arc B580", "Budget-Tipp", "€"),
    ]),
    ("Prozessoren & Mainboards", "🧠", [
        ("AMD Ryzen 7 9800X3D", "schnellste Gaming-CPU", "€€€"),
        ("AMD Ryzen 7 7800X3D", "Gaming-Preis-Leistung", "€€€"),
        ("AMD Ryzen 5 9600X", "Mittelklasse AM5", "€€"),
        ("AMD Ryzen 5 7600", "günstiger Einstieg AM5", "€€"),
        ("AMD Ryzen 5 5600", "Budget AM4", "€"),
        ("Intel Core Ultra 7 265K", "Gaming und Arbeit", "€€€"),
        ("Intel Core i5-14400F", "Budget Intel", "€€"),
        ("MSI MAG B650 Tomahawk WiFi", "AM5-Mainboard", "€€"),
        ("ASUS TUF Gaming B650-Plus WiFi", "robustes AM5-Board", "€€"),
        ("Gigabyte B650 Aorus Elite AX", "AM5 mit WLAN", "€€"),
        ("MSI B550 Tomahawk", "AM4-Klassiker", "€"),
    ]),
    ("RAM, SSD & Netzteile", "💾", [
        ("Kingston FURY Beast DDR5 32GB 6000", "Sweet Spot für AM5", "€€"),
        ("Corsair Vengeance DDR5 32GB 6000 CL30", "schneller DDR5", "€€"),
        ("G.Skill Trident Z5 Neo 32GB", "für Ryzen optimiert", "€€"),
        ("Corsair Vengeance LPX 16GB DDR4 3200", "Budget DDR4", "€"),
        ("Samsung 990 Pro 2TB", "schnelle NVMe", "€€"),
        ("WD Black SN850X 2TB", "Gaming-SSD, PS5-tauglich", "€€"),
        ("Crucial P3 Plus 2TB", "viel Platz für wenig Geld", "€€"),
        ("Kingston NV3 1TB", "Budget-NVMe", "€"),
        ("be quiet! Pure Power 12 M 850W", "leise, ATX 3.0", "€€"),
        ("Corsair RM850x", "Netzteil-Klassiker", "€€"),
        ("be quiet! System Power 10 650W", "Budget-Netzteil", "€"),
    ]),
    ("Gehäuse & Kühlung", "🧊", [
        ("Lian Li O11 Dynamic EVO", "Showcase mit viel Glas", "€€€"),
        ("Fractal Design North", "Holzfront, edel", "€€"),
        ("NZXT H5 Flow", "kompakt, guter Airflow", "€€"),
        ("be quiet! Pure Base 500DX", "leise, Airflow", "€€"),
        ("Montech AIR 903 Max", "viel Airflow für wenig Geld", "€"),
        ("Corsair 4000D Airflow", "Bestseller", "€€"),
        ("Thermalright Peerless Assassin 120 SE", "Top-Luftkühler unter 40 €", "€"),
        ("be quiet! Dark Rock Pro 5", "sehr leise", "€€"),
        ("Noctua NH-D15 G2", "Luftkühler-Referenz", "€€€"),
        ("Arctic Liquid Freezer III 360", "AiO mit Top-Preis-Leistung", "€€"),
        ("Arctic P12 PWM PST 5er-Pack", "günstige leise Lüfter", "€"),
        ("Arctic MX-6 Wärmeleitpaste", "für jeden Umbau", "€"),
    ]),
    ("Streaming & Mikrofone", "🎙️", [
        ("Elgato Wave:3", "Streamer-Standard", "€€"),
        ("HyperX QuadCast S", "RGB-Mikro, Plug and Play", "€€"),
        ("Rode NT-USB Mini", "kompakt, klarer Klang", "€€"),
        ("Shure MV7+", "USB und XLR", "€€€"),
        ("Fifine AmpliGame A8", "Budget-Mikro mit RGB", "€"),
        ("Elgato Stream Deck MK.2", "15 Tasten für Szenen und Sounds", "€€"),
        ("Elgato Stream Deck Mini", "Einstieg", "€"),
        ("Elgato Facecam MK.2", "Full HD 60 fps", "€€"),
        ("Logitech C920 HD Pro", "Webcam-Klassiker", "€"),
        ("Elgato Key Light Air", "weiches Licht", "€€"),
        ("Elgato HD60 X", "Capture Card für Konsole", "€€"),
        ("Elgato Wave Mic Arm LP", "flacher Mikrofonarm", "€€"),
        ("Rode PSA1+", "Profi-Mikrofonarm", "€€"),
        ("Neewer Ringlicht 18 Zoll", "günstiges Licht", "€"),
    ]),
    ("Controller & Konsolen-Zubehör", "🕹️", [
        ("Sony DualSense Edge", "Pro-Controller PS5", "€€€"),
        ("Sony DualSense Wireless-Controller", "Standard PS5", "€€"),
        ("Xbox Wireless Controller", "PC und Xbox", "€€"),
        ("Xbox Elite Wireless Controller Series 2", "Pro-Controller Xbox und PC", "€€€"),
        ("8BitDo Ultimate 2 Wireless Controller", "Hall-Effekt-Sticks", "€€"),
        ("GameSir Cyclone 2", "Budget mit Hall-Sticks", "€"),
        ("Nintendo Switch 2 Pro Controller", "für Switch 2", "€€"),
        ("PlayStation Portal Remote Player", "PS5 überall im Haus", "€€€"),
        ("Sony PS5 DualSense Ladestation", "lädt zwei Controller", "€"),
        ("PlayStation VR2", "VR für PS5 und PC", "€€€"),
        ("Meta Quest 3S", "Einstieg in VR", "€€€"),
        ("Thrustmaster T300 RS GT", "Lenkrad für Rennspiele", "€€€"),
        ("Logitech G29 Driving Force", "Einsteiger-Lenkrad", "€€"),
    ]),
    ("Gaming-Stühle & Tische", "🪑", [
        ("Secretlab Titan Evo", "Premium-Gaming-Stuhl", "€€€"),
        ("noblechairs Hero", "Kunstleder, robust", "€€€"),
        ("DXRacer Formula", "Klassiker", "€€"),
        ("Corsair TC100 Relaxed", "Budget-Stuhl", "€€"),
        ("Hbada Ergonomischer Bürostuhl", "Mesh, günstig", "€"),
        ("Flexispot E7", "elektrischer Steh-Schreibtisch", "€€€"),
        ("Flexispot E5", "Steh-Schreibtisch, günstiger", "€€"),
        ("Gaming Tisch 140 cm Carbon", "einfacher Gaming-Tisch", "€"),
        ("Fußstütze ergonomisch Schreibtisch", "für lange Sessions", "€"),
    ]),
    ("Mauspads & Schreibtisch-Setup", "🧩", [
        ("Logitech G640", "großes Stoffpad", "€"),
        ("SteelSeries QcK Heavy XXL", "dick, ganzer Tisch", "€"),
        ("Artisan Hayate Otsu", "Kult-Pad für Shooter", "€€"),
        ("Razer Gigantus V2 XXL", "Schreibtischunterlage", "€"),
        ("Monitorarm Dual Gasfeder", "zwei Monitore, mehr Platz", "€€"),
        ("Ergotron LX Monitorarm", "Premium-Arm", "€€€"),
        ("Headset Halterung Schreibtisch", "Headset immer griffbereit", "€"),
        ("Kabelkanal Schreibtisch unter Tisch", "Kabelchaos weg", "€"),
        ("Govee LED Strip Gaming", "Ambientelicht", "€"),
        ("Philips Hue Play Lightbar", "Licht hinter dem Monitor", "€€"),
        ("Nanoleaf Shapes Hexagons", "Wandlicht für Streams", "€€€"),
        ("BenQ ScreenBar Halo", "Monitorlampe, entlastet die Augen", "€€"),
        ("Handgelenkauflage Tastatur Memory Foam", "gegen Handschmerzen", "€"),
    ]),
    ("Netzwerk & Speicher", "📶", [
        ("TP-Link Archer AX55", "Wi-Fi 6 Router", "€€"),
        ("AVM FRITZ!Repeater 1200 AX", "WLAN verstärken", "€€"),
        ("TP-Link TL-PA7017 Powerline", "Netzwerk über die Steckdose", "€€"),
        ("Cat 7 Netzwerkkabel 10m", "LAN schlägt WLAN", "€"),
        ("TP-Link USB WLAN Adapter AX1800", "Wi-Fi 6 für den PC", "€"),
        ("Samsung T7 Shield 2TB", "externe SSD, robust", "€€"),
        ("Seagate Game Drive PS5 2TB", "Speicher für PS4-Spiele", "€€"),
        ("WD Black SN850P PS5 2TB", "offizielle PS5-SSD", "€€€"),
        ("SanDisk microSDXC 512GB Switch", "Speicher für Switch", "€"),
        ("Anker USB-C Hub 7 in 1", "mehr Anschlüsse", "€"),
    ]),
    ("Gutschein- & Geschenk-Tipps", "🎁", [
        ("PlayStation Store Guthaben", "Geschenk für PS-Gamer", "€"),
        ("Xbox Game Pass Ultimate", "Hunderte Spiele im Abo", "€"),
        ("Nintendo eShop Guthaben", "für Switch-Spieler", "€"),
        ("Steam Guthabenkarte", "für PC-Gamer", "€"),
        ("Gaming Tasse", "kleines Mitbringsel", "€"),
        ("Controller Halter Wand", "Deko und Ordnung", "€"),
        ("Gaming Adventskalender", "jedes Jahr gefragt", "€€"),
        ("LEGO Super Mario", "für Nintendo-Fans", "€€"),
    ]),
]


def link(q):
    return "https://www.amazon.de/s?" + urllib.parse.urlencode({"k": q, "tag": TAG})


def build():
    teile = []
    nav = []
    anzahl = 0
    nr = -1
    for i, (kat, emo, items) in enumerate(LISTE):
        kid = f"k{i}"
        nav.append(f'<a href="#{kid}">{emo} {html.escape(kat)}</a>')
        karten = []
        for name, notiz, budget in items:
            anzahl += 1
            nr += 1
            karten.append(
                f'<a class="item" href="{html.escape(link(name))}" target="_blank" rel="sponsored nofollow noopener" '
                f'data-b="{len(budget)}"><span class="pic"><img src="img/{nr}.webp" alt="{html.escape(name)} (Symbolbild)" loading="lazy" width="400" height="400"><em>Symbolbild</em></span>'
                f'<span class="b">{budget}</span><strong>{html.escape(name)}</strong>'
                f'<small>{html.escape(notiz)}</small><span class="go">Auf Amazon ansehen →</span></a>')
        teile.append(f'<section id="{kid}"><h2>{emo} {html.escape(kat)} <span>{len(items)}</span></h2>'
                     f'<div class="grid">{"".join(karten)}</div></section>')

    seite = f"""<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>GG Setup – Gaming-Zubehör-Liste</title>
<meta name="description" content="Über {anzahl} Empfehlungen für dein Gaming-Setup: Mäuse, Tastaturen, Headsets, Monitore, PC-Teile, Streaming und mehr – nach Budget sortiert.">
<style>
:root{{--bg:#0d0b14;--card:#17131f;--line:#2a2337;--txt:#f1edf7;--mut:#9a92a8;--acc:#a855f7;--acc2:#22d3ee}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--txt);font:16px/1.45 system-ui,-apple-system,Segoe UI,Roboto,sans-serif}}
header{{padding:48px 20px 24px;text-align:center;background:radial-gradient(800px 300px at 50% 0,#a855f733,transparent)}}
.logo{{display:inline-grid;place-items:center;width:64px;height:64px;border-radius:50%;background:#000;border:2px solid var(--acc);font-weight:900;font-size:24px;box-shadow:0 0 24px #a855f766}}
h1{{margin:14px 0 6px;font-size:clamp(28px,5vw,44px)}}h1 em{{font-style:normal;color:var(--acc)}}
header p{{margin:0 auto;max-width:640px;color:var(--mut)}}
.hinweis{{max-width:760px;margin:16px auto 0;font-size:13px;color:var(--mut);border:1px solid var(--line);border-radius:10px;padding:10px 14px}}
nav{{position:sticky;top:0;z-index:5;display:flex;gap:8px;overflow-x:auto;padding:12px 16px;background:#0d0b14ee;backdrop-filter:blur(8px);border-bottom:1px solid var(--line)}}
nav a{{flex:none;color:var(--txt);text-decoration:none;font-size:14px;padding:7px 12px;border:1px solid var(--line);border-radius:999px}}nav a:hover{{border-color:var(--acc)}}
.filter{{display:flex;gap:8px;justify-content:center;margin:18px 0 0}}.filter button{{background:var(--card);color:var(--txt);border:1px solid var(--line);border-radius:8px;padding:7px 14px;cursor:pointer}}
.filter button.on{{border-color:var(--acc);background:#a855f722}}
main{{max-width:1180px;margin:0 auto;padding:8px 16px 60px}}section{{scroll-margin-top:70px}}
h2{{margin:36px 0 14px;font-size:22px}}h2 span{{font-size:13px;color:var(--mut);font-weight:500;margin-left:6px}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:12px}}
.item{{display:flex;flex-direction:column;gap:4px;padding:14px;background:var(--card);border:1px solid var(--line);border-radius:12px;color:var(--txt);text-decoration:none;transition:.15s}}
.item:hover{{border-color:var(--acc);transform:translateY(-2px)}}.item small{{color:var(--mut)}}
.pic{{position:relative;display:block;margin:-14px -14px 8px;border-radius:12px 12px 0 0;overflow:hidden;aspect-ratio:1/1;background:#1d1728}}
.pic img{{width:100%;height:100%;object-fit:cover;display:block;transition:transform .3s}}.item:hover .pic img{{transform:scale(1.05)}}
.pic em{{position:absolute;right:8px;bottom:8px;font-style:normal;font-size:11px;color:#fff;background:#000a;padding:2px 7px;border-radius:5px}}
.item .b{{align-self:flex-start;font-size:12px;color:var(--acc2);border:1px solid #22d3ee55;border-radius:6px;padding:1px 7px}}
.item .go{{margin-top:auto;padding-top:8px;font-size:13px;color:var(--acc)}}
footer{{text-align:center;color:var(--mut);font-size:13px;padding:30px 16px;border-top:1px solid var(--line)}}footer a{{color:var(--acc)}}
</style></head><body>
<header><div class="logo">GG</div><h1>Die große <em>Gaming-Zubehör</em>-Liste</h1>
<p>{anzahl} Empfehlungen aus den GG-Setup-Videos und darüber hinaus – von der Maus bis zum Stream-Setup. € = günstig, €€ = Mittelklasse, €€€ = High-End.</p>
<div class="filter"><button class="on" data-f="0">Alle</button><button data-f="1">€</button><button data-f="2">€€</button><button data-f="3">€€€</button></div>
<p class="hinweis"><strong>Anzeige:</strong> Alle Links führen zu Amazon und sind Affiliate-Links. Kaufst du darüber, bekommt GG Setup eine kleine Provision – für dich ändert sich der Preis nicht. Preise ändern sich ständig, deshalb steht hier kein Preis: Der aktuelle Preis steht immer bei Amazon. Die Bilder sind KI-Symbolbilder der Produktart – das echte Produkt siehst du bei Amazon.</p></header>
<nav>{"".join(nav)}</nav>
<main>{"".join(teile)}</main>
<footer>GG Setup · <a href="https://www.youtube.com/@GGSetupDE">YouTube @GGSetupDE</a><br>Als Amazon-Partner verdienen wir an qualifizierten Verkäufen.</footer>
<script>
document.querySelectorAll('.filter button').forEach(b=>b.onclick=()=>{{
 document.querySelectorAll('.filter button').forEach(x=>x.classList.toggle('on',x===b));
 const f=b.dataset.f;document.querySelectorAll('.item').forEach(i=>i.style.display=(f==='0'||i.dataset.b===f)?'':'none');
 document.querySelectorAll('section').forEach(s=>s.style.display=[...s.querySelectorAll('.item')].some(i=>i.style.display!=='none')?'':'none');
}});
</script></body></html>"""
    out = pathlib.Path(__file__).with_name("index.html")
    out.write_text(seite, encoding="utf-8")
    print(out, anzahl, "Produkte")


if __name__ == "__main__":
    build()
