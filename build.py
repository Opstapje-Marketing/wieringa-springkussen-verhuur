"""Bouwt de statische site van Wierenga Event & Springkussenverhuur naar /home/claude/site."""
import json, os, html

OUT = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://wierengaverhuur.nl"
NAME = "Wierenga Event & Springkussenverhuur"

P = [
 dict(id="beauty", slug="beauty-castle", name="Beauty Castle", type="Springkussen met glijbaan", img="springkussen-beauty-castle", tint="#ffd6ea",
      short="Roze springkussen met lippenstift-torens, een glijbaan aan de zijkant en een springgedeelte met net.",
      intro="Een knalroze springkussen in beauty-thema, met torens in de vorm van lippenstift en make-upkwasten en een grote rode hak op het dak. Een feest voor iedereen die van glitter en roze houdt.",
      body=["Aan de voorkant klimmen kinderen via de opstap naar binnen. Het springgedeelte is aan de zijkanten afgeschermd met net, zodat ouders goed kunnen meekijken. Aan de zijkant glijden ze via de glijbaan weer naar beneden.",
            "Ideaal voor een verjaardag of een meidenfeestje in de tuin, maar ook een vrolijke blikvanger op een buurtfeest."],
      feats=["Springgedeelte met glijbaan", "Zijkanten met veiligheidsnet", "3D-figuren: lippenstift, kwasten en een rode hak", "Felle kleuren in roze, rood en paars"],
      fit=["Kinderfeestjes", "Meidenfeestjes", "Buurtfeesten"]),
 dict(id="haai", slug="haaienparadijs", name="Haaienparadijs", type="Combi met glijbaan", img="springkussen-haaienparadijs", tint="#cfe6fb",
      short="Onderwaterthema met stoere 3D-haaien, een overdekt springgedeelte en een glijbaan naar buiten.",
      intro="Duik de oceaan in met het Haaienparadijs: een combi-springkussen met stoere 3D-haaien, een overdekt springgedeelte en een glijbaan.",
      body=["Op het dak ligt een grote haai, en bij de ingang staat een piratenhaai met hoed die de kinderen verwelkomt. Binnen springen ze onder een dak, tussen prints van koraal en vissen.",
            "Via de glijbaan aan de voorkant glijden ze naar het opvangkussen. Springen en glijden in één, dus de kinderen vervelen zich geen moment."],
      feats=["Combi: springen en glijden", "Overdekt springgedeelte", "3D-haaien op het dak en bij de ingang", "Onderwaterprints aan de binnenkant"],
      fit=["Kinderfeestjes", "Piraten- en zeefeestjes", "Schoolfeesten"]),
 dict(id="clown", slug="clown-mega-glijbaan", name="Clown Mega Glijbaan", type="Opblaasbare glijbaan XL", img="opblaasbare-glijbaan-clown", tint="#ffe1b8",
      short="Hoge dubbele glijbaan met klimwand en een vrolijke clown op de top. Een blikvanger op elk evenement.",
      intro="De grootste van het aanbod: een hoge opblaasbare glijbaan met twee banen, een klimwand en een vrolijke clown die bovenop staat te zwaaien.",
      body=["Kinderen klimmen via de klimwand naar boven en glijden over de dubbele baan naar beneden, naast elkaar. Zo kun je tegen elkaar racen.",
            "Door zijn formaat zie je de Clown Mega Glijbaan van ver staan. Daarom is hij perfect voor buurtfeesten, open dagen, braderieën en evenementen waar veel kinderen tegelijk willen spelen."],
      feats=["Dubbele glijbaan om tegen elkaar te racen", "Klimwand aan de achterkant", "Grote 3D-clown op de top", "Echte blikvanger op evenementen"],
      fit=["Buurtfeesten", "Evenementen en braderieën", "Bedrijfsfeesten en open dagen"]),
 dict(id="jungle", slug="jungle-paradise", name="Jungle Paradise", type="Overdekt springkussen", img="springkussen-jungle-paradise", tint="#d9f0c8",
      short="Klassiek springkussen met dak en palmbomen. Ruim springvlak, en het dak geeft schaduw op zonnige dagen.",
      intro="Een klassiek springkussen in junglethema, met palmbomen op de hoeken en een dak boven het springvlak.",
      body=["Het ruime springvlak is aan drie kanten afgeschermd en heeft een dak. Dat geeft schaduw op een zonnige dag, en bij een klein buitje kan er vaak gewoon doorgespeeld worden.",
            "Een fijne allrounder voor jongere kinderen en een vaste waarde op elk kinderfeestje."],
      feats=["Ruim springvlak", "Dak boven het springgedeelte", "Palmbomen en junglefiguren", "Lage opstap aan de voorkant"],
      fit=["Kinderfeestjes", "Jongere kinderen", "Familiedagen"]),
 dict(id="kasteel", slug="blauw-kasteel", name="Blauw Kasteel", type="Springkasteel met glijbaan", img="springkussen-blauw-kasteel", tint="#d9e6fb", soon="Vanaf 1 maart", avail="het Blauw Kasteel",
      short="Groot blauw-wit kasteel met torens, een overdekt springgedeelte en een glijbaan aan de zijkant.",
      intro="Een echt sprookjeskasteel: blauw-witte muren, puntige torens op de hoeken en een dak boven het springvlak. Aan de zijkant glijden de kinderen via de glijbaan weer naar buiten.",
      body=["Kinderen gaan via de brede opstap aan de voorkant naar binnen. Binnen springen ze onder een dak, met vensters van net, zodat je van buitenaf goed kunt meekijken.",
            "Via de glijbaan aan de zijkant komen ze weer naar beneden, met een lange uitloop. Springen en glijden in één: perfect voor een kinderfeestje of een buurtfeest."],
      feats=["Springgedeelte met dak", "Glijbaan aan de zijkant met lange uitloop", "Torens op de hoeken", "Vensters van net om mee te kijken"],
      fit=["Kinderfeestjes", "Buurtfeesten", "Schoolfeesten"]),
 dict(id="sarah", slug="sarah-en-abraham", name="Sarah en Abraham", type="Opblaasfiguur van 4 meter", img="opblaasbare-sarah", tint="#ffe6cc", soon="Vanaf 1 maart", noun="deze opblaasfiguur", avail="Sarah of Abraham",
      short="Een 4 meter hoge opblaasbare Sarah of Abraham voor in de voortuin. Het getal op de rozet stel je zelf in.",
      intro="Wordt er iemand 50, of een ander mooi getal? Zet een 4 meter hoge opblaasbare Sarah of Abraham in de voortuin. Een vrolijke verrassing die de hele straat ziet.",
      body=["Sarah staat er met een fles in de hand en een feestelijke rozet op haar blouse. Abraham draagt een blauw colbert, heeft een toeter in de hand en ook zo'n rozet. Het getal op de rozet stel je zelf in. Of iemand nu 50, 65 of 75 wordt: het klopt altijd.",
            "De pop staat in ongeveer 10 minuten. Een blower houdt hem opgeblazen; daarvoor is een gewoon stopcontact nodig."],
      feats=["4 meter hoog, je ziet hem van ver", "Leeftijd op de rozet stel je zelf in", "Kies Sarah of Abraham", "In ongeveer 10 minuten opgezet"],
      fit=["50e verjaardag", "Jubileum", "Pensioen"],
      specs=[("Hoogte", "4 meter"), ("Leeftijd op de rozet", "Zelf in te stellen"), ("Opzetten", "Ca. 10 minuten"), ("Stroom", "Blower 380 W, 1 stopcontact"), ("Gewicht", "30 kg"), ("Keuze", "Sarah of Abraham")],
      good=["Zet de pop op een vlakke plek met een stopcontact in de buurt", "Het is een decoratie: er wordt niet op geklommen", "Bij harde wind of onweer kan de pop niet buiten blijven staan"]),
]
SPECS = [("Afmeting (l × b × h)", None), ("Benodigde ruimte", None), ("Leeftijd", None), ("Kinderen tegelijk", None), ("Stroom", "1 stopcontact (230V)"), ("Ondergrond", "Vlak, gras is ideaal")]

FAQ = [
 ("Reserveren", [
  ("Hoe reserveer ik een springkussen?", "Vul het aanvraagformulier in of stuur René een WhatsApp met je datum, plaats en het springkussen dat je wilt. Je hoort dan of het vrij is en wat het kost. Pas als jullie samen alles hebben afgesproken, staat je reservering vast."),
  ("Hoe ver van tevoren moet ik reserveren?", "Hoe eerder, hoe meer keus. Vooral weekenden in het voorjaar en de zomer zijn snel vergeven. Is je feest al snel? App gerust, soms kan het nog."),
  ("In welke plaatsen verhuren jullie springkussens?", "Wierenga verhuurt springkussens in de stad Groningen en de dorpen in de omgeving, zoals Haren, Zuidlaren en Zuidhorn. Woon je wat verder weg? Vraag het gerust, dan hoor je of bezorgen bij jou mogelijk is."),
  ("Kan ik ook een Sarah of Abraham huren?", "Ja. Vanaf 1 maart 2027 verhuurt Wierenga een opblaasbare Sarah en Abraham van 4 meter hoog. Het getal op de rozet stel je zelf in, dus ze passen bij elke verjaardag. Je kunt nu al aanvragen voor een datum vanaf 1 maart."),
  ("Kan ik meerdere springkussens tegelijk huren?", "Ja, dat kan. Zet in je aanvraag welke springkussens je wilt, dan kijkt René wat er op jouw datum mogelijk is."),
 ]),
 ("Bezorgen en opbouwen", [
  ("Wordt het springkussen bezorgd en opgebouwd?", "Bezorgen, opbouwen en weer ophalen gaat in overleg. Zet je plaats in je aanvraag, dan hoor je wat de mogelijkheden zijn."),
  ("Hoeveel ruimte heb ik nodig?", "Je hebt de afmeting van het springkussen nodig plus wat vrije ruimte rondom. Twijfel je of het past? Stuur René een foto van de plek, dan denkt hij met je mee."),
  ("Wat voor ondergrond is nodig?", "Een vlakke plek zonder scherpe voorwerpen, zoals stenen of takken. Gras is ideaal. Een verharde ondergrond kan vaak ook, overleg dat even van tevoren."),
  ("Heb ik stroom nodig?", "Ja. Een springkussen blijft opgeblazen door een blower, en die heeft een gewoon stopcontact nodig. De blower blijft aan zolang er gespeeld wordt."),
 ]),
 ("Veiligheid", [
  ("Moet er toezicht zijn?", "Ja, er moet altijd een volwassene bij het springkussen zijn zolang er gespeeld wordt."),
  ("Welke huisregels gelden er op het springkussen?", ["Schoenen, brillen en scherpe voorwerpen uit of af.", "Geen eten, drinken of kauwgom op het springkussen.", "Niet te veel kinderen tegelijk, en grote en kleine kinderen liefst apart.", "Niet op de wanden klimmen of van de randen springen."]),
 ]),
 ("Weer en betalen", [
  ("Wat als het regent of hard waait?", "Bij harde wind of onweer is spelen op een springkussen niet veilig. Twijfel je over het weer? Neem contact op met René, dan kijken jullie samen wat het beste is."),
  ("Wat kost het huren van een springkussen?", "De prijs hangt af van het springkussen, de datum en de afstand. Vraag vrijblijvend een prijs aan via het formulier of WhatsApp."),
  ("Hoe betaal ik?", "Hoe en wanneer je betaalt, hoor je van René bij de bevestiging van je reservering."),
 ]),
]

I = {
 "phone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>',
 "wa": '<svg viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.1-.8 1-1 1.2-.4.2-.7.1a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.6 3.6 0 0 0-1.1 2.7 6.3 6.3 0 0 0 1.3 3.3 14.4 14.4 0 0 0 5.5 4.9c2 .9 2.8 1 3.9.8a3.3 3.3 0 0 0 2.1-1.5 2.7 2.7 0 0 0 .2-1.5c-.1-.2-.3-.3-.6-.4z"/></svg>',
 "mail": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 7 9 6 9-6"/></svg>',
 "chev": '<svg class="chev" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="m6 9 6 6 6-6"/></svg>',
 "arrow": '<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>',
 "burger": '<svg class="l" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg><svg class="x" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 "fs": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>',
}
CTA = "Check beschikbaarheid"
e = html.escape


def head(title, desc, root, path, extra=""):
    canon = SITE_URL + path
    return f"""<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light only">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:locale" content="nl_NL">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{SITE_URL}/img/springkussen-beauty-castle-l.webp">
<meta name="theme-color" content="#1d2b5a">
<link rel="icon" href="{root}img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@800;900&family=Nunito+Sans:opsz,wght@6..12,400;6..12,600;6..12,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}css/site.css">
{extra}</head>
"""


def header(root, active):
    def cur(k):
        return ' aria-current="page"' if active == k else ""
    dd_items = "".join(
        f'<li><a href="{root}aanbod/{p["slug"]}.html"><span class="th" style="background:{p["tint"]}"><img src="{root}img/{p["img"]}.webp" alt="" loading="lazy"></span><span><b>{p["name"]}</b><span>{p["type"]}{" · " + p["soon"] if p.get("soon") else ""}</span></span></a></li>' for p in P)
    mob_items = "".join(
        f'<li><a href="{root}aanbod/{p["slug"]}.html"><span class="th" style="background:{p["tint"]}"><img src="{root}img/{p["img"]}.webp" alt="" loading="lazy"></span><span><b>{p["name"]}</b><span>{p["type"]}{" · " + p["soon"] if p.get("soon") else ""}</span></span></a></li>' for p in P)
    aanbod_cur = ' class="cur"' if active == "aanbod" else ""
    return f"""<a class="sr" href="#main">Naar de inhoud</a>
<div class="topbar"><div class="wrap">
 <span class="note">Springkussenverhuur in Groningen en omgeving</span>
 <a href="{root}contact.html" data-wa>{I['wa']}WhatsApp René</a>
 <a href="{root}contact.html">{I['mail']}Mail of bel</a>
</div></div>
<header class="site">
 <div class="nav">
  <a class="brand" href="{root}index.html" aria-label="{NAME}, naar de homepage">
   <img src="{root}img/mark.webp" alt="" width="56" height="38">
   <span><b><span>W</span>IERENGA</b><small>Event &amp; Springkussenverhuur</small></span>
  </a>
  <nav aria-label="Hoofdmenu">
   <ul class="menu">
    <li><button type="button" id="ddBtn" aria-expanded="false" aria-controls="dd"{aanbod_cur}>Aanbod {I['chev']}</button>
     <div class="drop" id="dd"><ul>{dd_items}</ul><a class="all" href="{root}aanbod.html">Bekijk het hele aanbod {I['arrow']}</a></div></li>
    <li><a href="{root}zo-werkt-het.html"{cur('werk')}>Zo werkt het</a></li>
    <li><a href="{root}werkgebied.html"{cur('gebied')}>Werkgebied</a></li>
    <li><a href="{root}vragen.html"{cur('vragen')}>Vragen</a></li>
    <li><a href="{root}contact.html"{cur('contact')}>Contact</a></li>
   </ul>
  </nav>
  <a class="btn pri" href="{root}contact.html"><span class="lg">{CTA}</span><span class="sm">Aanvragen</span></a>
  <button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="mob" aria-label="Menu openen">{I['burger']}</button>
 </div>
</header>
<div class="mob" id="mob">
  <ul>
   <li><a href="{root}index.html"{cur('home')}>Home</a></li>
   <li><button type="button" data-acc aria-expanded="false" aria-controls="mobSub">Aanbod {I['chev']}</button>
    <ul class="sub" id="mobSub">{mob_items}<li><a href="{root}aanbod.html" style="grid-template-columns:1fr"><b>Bekijk alle springkussens →</b></a></li></ul></li>
   <li><a href="{root}zo-werkt-het.html"{cur('werk')}>Zo werkt het</a></li>
   <li><a href="{root}werkgebied.html"{cur('gebied')}>Werkgebied</a></li>
   <li><a href="{root}vragen.html"{cur('vragen')}>Vragen</a></li>
   <li><a href="{root}contact.html"{cur('contact')}>Contact</a></li>
  </ul>
  <div class="cta"><a class="btn pri" href="{root}contact.html">{CTA}</a><a class="btn sec" href="{root}contact.html" data-wa>{I['wa'].replace('<svg', '<svg width="22" height="22"')} WhatsApp René</a></div>
 </div>
"""


def footer(root):
    links = "".join(f'<li><a href="{root}aanbod/{p["slug"]}.html">{p["name"]}</a></li>' for p in P)
    return f"""<footer class="site band" style="padding-block:56px 32px">
 <div class="wrap">
  <div class="fgrid">
   <div><img class="logo" src="{root}img/logo-full.webp" alt="{NAME}" width="180" height="145">
    <p>Springkussens en opblaasbare glijbanen huren in Groningen en omgeving, voor kinderfeestjes, buurtfeesten en evenementen.</p></div>
   <div><h3>Aanbod</h3><ul>{links}<li><a href="{root}aanbod.html">Alle springkussens</a></li></ul></div>
   <div><h3>Informatie</h3><ul><li><a href="{root}zo-werkt-het.html">Zo werkt het</a></li><li><a href="{root}werkgebied.html">Werkgebied</a></li><li><a href="{root}vragen.html">Veelgestelde vragen</a></li><li><a href="{root}contact.html">Contact</a></li><li><a href="{root}privacy.html">Privacyverklaring</a></li></ul></div>
   <div><h3>Contact</h3><ul>
    <li><a href="{root}contact.html" data-wa>WhatsApp René</a></li>
    <li data-fill="phone" class="tbd">Telefoonnummer volgt</li>
    <li data-fill="email" class="tbd">E-mailadres volgt</li>
    <li data-fill="area" class="tbd">Werkgebied volgt</li></ul></div>
  </div>
  <div class="fbottom"><span>© 2026 {NAME}<span data-hide-empty="kvk"> · KvK <span data-fill="kvk"></span></span></span><a class="credit" href="https://opstapje-marketing.nl" aria-label="Website door Opstapje Marketing"><span>Website door</span><img src="{root}img/opstapje-marketing-logo.webp" alt="Opstapje Marketing" width="110" height="22" loading="lazy"></a></div>
 </div>
</footer>
<a class="wa" href="{root}contact.html" data-wa aria-label="Stuur René een WhatsApp">{I['wa']}<span>App René</span></a>
<button class="fs" id="fs" type="button" aria-label="Volledig scherm">{I['fs']}<span>Volledig scherm</span></button>
<script src="{root}js/site.js"></script>
</body>
</html>
"""


def crumbs(root, items):
    li = []
    for i, (label, href) in enumerate(items):
        if i == len(items) - 1:
            li.append(f'<li><span aria-current="page">{e(label)}</span></li>')
        else:
            li.append(f'<li><a href="{href}">{e(label)}</a></li>')
    ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": l, "item": SITE_URL + "/" + (h.replace(root, "") if h else "")} for i, (l, h) in enumerate(items)]}
    return f'<nav class="crumbs" aria-label="Kruimelpad"><ol>{"".join(li)}</ol></nav>\n<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n'


def soon_html(p):
    return f'<span class="soon">{p["soon"]}</span>' if p.get("soon") else ""


def card(root, p, h="h3"):
    return f"""<article class="card" style="--tint:{p['tint']}">
 <figure><img src="{root}img/{p['img']}.webp" alt="{p['name']}, {p['type'].lower()}" loading="lazy" width="520" height="400"></figure>
 <div class="body"><div class="labels"><span class="type">{p['type']}</span>{soon_html(p)}</div><{h}><a href="{root}aanbod/{p['slug']}.html">{p['name']}</a></{h}><p>{p['short']}</p>
  <div class="row"><span class="price" style="font-size:1.0625rem">Prijs op aanvraag</span><a class="more" href="{root}aanbod/{p['slug']}.html">Bekijk {I['arrow']}</a></div></div>
</article>"""


def form_block(root, title="Check of jouw datum nog vrij is", intro="Laat je gegevens achter en René laat je weten of het springkussen vrij is en wat het kost. Liever direct appen? Dat kan ook."):
    return f"""<div class="wrap contact">
 <aside>
  <h2>{title}</h2>
  <p class="soft">{intro}</p>
  <div class="line"><b>WhatsApp</b><a href="{root}contact.html" data-wa>Stuur René een bericht</a></div>
  <div class="line"><b>Telefoon</b><span data-fill="phone" class="tbd">Nummer volgt</span></div>
  <div class="line wide"><b>E-mail</b><span data-fill="email" class="tbd">E-mailadres volgt</span></div>
  <div class="line"><b>Werkgebied</b><span data-fill="area" class="tbd">Werkgebied volgt</span></div>
 </aside>
 <form class="req" id="form" novalidate>
  <label for="f-naam">Naam<input id="f-naam" name="naam" autocomplete="name" required aria-describedby="f-naam-err"><span class="err" id="f-naam-err" aria-live="polite"></span></label>
  <label for="f-tel">Telefoonnummer<input id="f-tel" name="telefoon" type="tel" autocomplete="tel" inputmode="tel" required aria-describedby="f-tel-err"><span class="err" id="f-tel-err" aria-live="polite"></span></label>
  <label class="full" for="f-mail">E-mailadres<input id="f-mail" name="email" type="email" autocomplete="email" required aria-describedby="f-mail-err"><span class="err" id="f-mail-err" aria-live="polite"></span></label>
  <label for="f-datum"><span>Datum van het feest <span class="opt">(optioneel)</span></span><input id="f-datum" name="datum" type="date"></label>
  <label for="f-plaats"><span>Plaats <span class="opt">(optioneel)</span></span><input id="f-plaats" name="plaats" autocomplete="address-level2"></label>
  <label class="full" for="pick">Welk springkussen?<select id="pick" name="kussen"></select></label>
  <label class="full" for="f-msg"><span>Bericht <span class="opt">(optioneel)</span></span><textarea id="f-msg" name="bericht" placeholder="Bijvoorbeeld: verjaardag van 8 jaar, ongeveer 12 kinderen, grote tuin"></textarea></label>
  <input class="hp" type="checkbox" name="botcheck" tabindex="-1" autocomplete="off" aria-hidden="true">
  <button class="btn pri full" type="submit">Verstuur aanvraag</button>
  <p class="fine full">Vrijblijvend: je zit nergens aan vast tot je zelf bevestigt. We gebruiken je gegevens alleen om je aanvraag te beantwoorden.</p>
  <p class="status" id="status" role="status" tabindex="-1"></p>
 </form>
</div>"""


def ctaband(root, title="Zin in een springfeest?", text="Kies je springkussen en geef je datum door. René laat je snel weten of hij vrij is."):
    return f"""<section class="band" style="padding-top:0"><div class="wrap"><div class="ctaband">
 <div style="display:grid;gap:8px"><h2 style="font-size:clamp(1.6rem,3vw,2.25rem)">{title}</h2><p>{text}</p></div>
 <div class="ctas"><a class="btn dark" href="{root}contact.html">{CTA}</a><a class="btn sec" href="{root}contact.html" data-wa style="border-color:#1b1305;color:#1b1305">WhatsApp René</a></div>
</div></div></section>"""


def arch_svg(fill):
    return f"""<svg viewBox="0 0 400 440" preserveAspectRatio="xMidYMax meet" aria-hidden="true">
    <ellipse cx="200" cy="420" rx="170" ry="14" fill="rgb(20 25 60/.12)"/>
    <path class="arch" id="arch" d="M24 420V214a176 176 0 0 1 352 0v206z" fill="{fill}"/>
    <path d="M70 420V218a130 130 0 0 1 260 0v202" fill="none" stroke="#f39231" stroke-width="26"/>
    <path d="M112 420V222a88 88 0 0 1 176 0v198" fill="none" stroke="#ffb86b" stroke-width="12" stroke-dasharray="30 16"/>
   </svg>"""


def faq_html(groups, limit=None):
    out = []
    for g, qs in groups:
        if not limit:
            out.append(f"<h3>{g}</h3>")
        for q, a in qs:
            body = f"<ul>{''.join(f'<li>{x}</li>' for x in a)}</ul>" if isinstance(a, list) else f"<p>{a}</p>"
            out.append(f"<details><summary>{q}</summary>{body}</details>")
    return '<div class="faq">' + "".join(out) + "</div>"


def faq_ld(groups):
    items = []
    for _, qs in groups:
        for q, a in qs:
            items.append({"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": " ".join(a) if isinstance(a, list) else a}})
    return f'<script type="application/ld+json">{json.dumps({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": items}, ensure_ascii=False)}</script>\n'


def write(path, s):
    full = os.path.join(OUT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(s)


org_ld = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@type": "LocalBusiness", "name": NAME, "url": SITE_URL + "/", "logo": SITE_URL + "/img/logo-full.webp", "image": SITE_URL + "/img/clown-glijbaan-opgebouwd.webp", "description": "Springkussens en opblaasbare glijbanen huren in Groningen en omgeving, voor kinderfeestjes, buurtfeesten en evenementen.", "areaServed": [{"@type": "City", "name": "Groningen"}, {"@type": "AdministrativeArea", "name": "Provincie Groningen"}], "address": {"@type": "PostalAddress", "addressRegion": "Groningen", "addressCountry": "NL"}, "knowsLanguage": "nl", "telephone": "+31625495780", "email": "info@wierengaverhuur.nl"}, ensure_ascii=False) + "</script>\n"


PLACES = ["Groningen (stad)", "Haren", "Eelde", "Paterswolde", "Zuidlaren", "Hoogezand", "Ten Boer", "Bedum", "Winsum", "Zuidhorn", "Leek", "Roden"]
LOCAL = f"""<section class="band" style="padding-top:0">
 <div class="wrap real" style="align-items:start">
  <div class="prose">
   <h2>Springkussenverhuur in Groningen en omgeving</h2>
   <p>Wierenga Event &amp; Springkussenverhuur zit in de regio Groningen. Daardoor ben je snel geholpen als je in de stad of in een van de dorpen eromheen een feest geeft. Of het nu gaat om een verjaardag in de achtertuin, een buurtfeest in de straat of een open dag bij een school of bedrijf.</p>
   <p>Je regelt alles persoonlijk met René: je geeft je datum en plaats door, en hij laat je weten of het springkussen vrij is en hoe bezorgen en opbouwen gaat.</p>
  </div>
  <div style="display:grid;gap:16px">
   <h3>Hier verhuren we onder andere</h3>
   <ul class="occ" style="margin-top:0">{''.join(f'<li>{x}</li>' for x in PLACES)}</ul>
   <p class="soft">Woon je ergens anders in Groningen of Drenthe? Vraag het gerust.</p>
   <a class="btn sec" href="werkgebied.html" style="justify-self:start">Bekijk het werkgebied</a>
  </div>
 </div>
</section>"""

# ---------------- HOME ----------------
r = ""
p0 = P[0]
rail = "".join(f'<button type="button" data-i="{i}" aria-label="{p["name"]}"{" class=on" if i == 0 else ""}></button>' for i, p in enumerate(P[:4]))
home = head("Springkussen huren in Groningen | Wierenga Event & Springkussenverhuur", "Springkussen of opblaasbare glijbaan huren in Groningen en omgeving? Bij Wierenga huur je vrolijke springkussens voor kinderfeestjes, buurtfeesten en evenementen. Check vrijblijvend je datum.", r, "/", org_ld) + f'<body data-root="{r}">\n' + header(r, "home") + f"""<main id="main">
<section class="band" style="padding-top:clamp(12px,2vw,24px);padding-bottom:0">
 <div class="wrap hero">
  <div class="rail" id="rail" aria-label="Kies een springkussen">{rail}</div>
  <div class="copy">
   <div style="display:grid;gap:24px">
    <h1>Springkussen huren in Groningen</h1>
    <p class="lead">Van kinderpartijtje tot buurtfeest, in de stad en de dorpen eromheen: bij Wierenga huur je vrolijke springkussens en mega glijbanen. Kies je favoriet, geef je datum door en René laat je weten of hij vrij is.</p>
    <div class="ctas"><a class="btn pri" href="contact.html">{CTA}</a><a class="btn sec" href="aanbod.html">Bekijk het aanbod</a></div>
    <p class="proof"><i></i>Vrijblijvend aanvragen, persoonlijk contact met René</p>
   </div>
   <a class="media" href="#in-het-echt"><img src="img/clown-glijbaan-opgebouwd.webp" alt="De Clown Mega Glijbaan opgebouwd buiten"><span><b>Zo staat hij er in het echt</b><span>Bekijk de mega glijbaan op locatie</span></span></a>
  </div>
  <div class="stage" aria-live="polite">
   {arch_svg(p0['tint'])}
   <img id="heroImg" src="img/{p0['img']}-l.webp" alt="{p0['name']}, {p0['type'].lower()}" width="820" height="822">
  </div>
  <div class="info">
   <span class="badge" id="hType">{p0['type']}</span>
   <p id="hName" style="font:900 clamp(1.6rem,2.6vw,2.1rem)/1.1 Nunito;color:var(--ink)">{p0['name']}</p>
   <p id="hDesc">{p0['short']}</p>
   <ul class="tags" id="hTags">{''.join(f'<li>{t}</li>' for t in ['Glijbaan','Veiligheidsnet','3D-figuren'])}</ul>
   <p class="price">Prijs op aanvraag</p>
   <a class="btn sec" id="hMore" href="aanbod/{p0['slug']}.html">Bekijk dit springkussen</a>
  </div>
  <div class="dots" id="dots">{rail}</div>
 </div>
</section>
<div class="wrap" style="padding:clamp(32px,4vw,48px) var(--pad) 0"><div class="stripe" aria-hidden="true"></div></div>

<section class="band" id="aanbod">
 <div class="wrap">
  <div class="head"><h2>Ons aanbod</h2><p>Springkussens met glijbaan, een overdekt jungle-kussen en een mega glijbaan voor grotere feesten. Nieuw vanaf 1 maart: het Blauw Kasteel en een opblaasbare Sarah en Abraham van 4 meter.</p></div>
  <div class="grid">{''.join(card(r, p) for p in P)}</div>
  <ul class="occ" aria-label="Geschikt voor"><li>Kinderfeestjes</li><li>Buurtfeesten</li><li>Schoolfeesten</li><li>Bedrijfsevenementen</li><li>Familiedagen</li><li>Bruiloften</li><li>50e verjaardagen</li></ul>
 </div>
</section>
LOCALBLOCK

<section class="band alt" id="werkwijze">
 <div class="wrap">
  <div class="head" style="margin-bottom:0"><h2>Zo huur je een springkussen</h2><a class="btn light" href="zo-werkt-het.html">Alles over huren</a></div>
  <p class="soft" style="margin-top:12px;max-width:38em">Geen ingewikkelde boekingssystemen. Je regelt het gewoon even met René.</p>
  <ol class="steps">
   <li class="step"><h3>Kies je kussen en datum</h3><p>Zoek een springkussen uit en geef je datum en plaats door via het formulier of WhatsApp.</p></li>
   <li class="step"><h3>René checkt het voor je</h3><p>Je hoort of het kussen vrij is, wat het kost en hoe bezorgen en ophalen gaat.</p></li>
   <li class="step"><h3>Feest!</h3><p>Op de dag zelf staat het springkussen klaar. Na afloop wordt alles weer netjes opgeruimd.</p></li>
  </ol>
 </div>
</section>

<section class="band" id="in-het-echt">
 <div class="wrap real">
  <img src="img/clown-glijbaan-opgebouwd.webp" alt="Clown Mega Glijbaan opgebouwd op straat onder een blauwe lucht" loading="lazy" width="420" height="933">
  <div>
   <h2>Groot, kleurrijk en echt een blikvanger</h2>
   <p class="soft" style="margin-top:16px">De Clown Mega Glijbaan zie je van ver staan. Ideaal voor buurtfeesten, open dagen en evenementen waar veel kinderen tegelijk willen spelen.</p>
   <ul class="checks"><li>Dubbele glijbaan met klimwand</li><li>Geschikt voor buiten op een vlakke ondergrond</li><li>Ook te combineren met een springkussen</li></ul>
   <div class="ctas" style="margin-top:24px"><a class="btn pri" href="#aanvraag-clown" data-pick="clown">Vraag deze glijbaan aan</a><a class="btn sec" href="aanbod/clown-mega-glijbaan.html">Meer over deze glijbaan</a></div>
  </div>
 </div>
</section>

<section class="band" id="vragen" style="background:var(--bg2)">
 <div class="wrap">
  <div class="head"><h2>Veelgestelde vragen</h2><a class="btn sec" href="vragen.html">Alle vragen</a></div>
  {faq_html([("", [FAQ[1][1][0], FAQ[1][1][3], FAQ[3][1][0], FAQ[2][1][0]])], limit=True)}
 </div>
</section>

<section class="band" id="aanvraag">
 {form_block(r)}
</section>
</main>
""" + footer(r)
home = home.replace('href="#aanvraag-clown"', 'href="#aanvraag"')
home = home.replace("LOCALBLOCK", LOCAL)
write("index.html", home)

# ---------------- AANBOD ----------------
aan = head("Springkussens en glijbanen huren in Groningen | Aanbod Wierenga", "Alle springkussens en opblaasbare glijbanen die je in Groningen en omgeving huurt bij Wierenga: Beauty Castle, Haaienparadijs, Clown Mega Glijbaan, Jungle Paradise, Blauw Kasteel en Sarah en Abraham.", r, "/aanbod") + f'<body data-root="{r}">\n' + header(r, "aanbod") + crumbs(r, [("Home", "index.html"), ("Aanbod", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Springkussens en glijbanen huren</h1><p class="lead">Van een roze beauty-kasteel tot een mega glijbaan van een paar meter hoog: hier vind je alles wat je in Groningen en omgeving bij Wierenga kunt huren. Nieuw vanaf 1 maart: het Blauw Kasteel en een opblaasbare Sarah en Abraham. Klik op een item voor meer informatie, of vraag direct een prijs aan.</p></div></section>
<section class="band" style="padding-top:clamp(56px,6vw,80px)">
 <div class="wrap">
  <div class="grid">{''.join(card(r, p, 'h2') for p in P)}</div>
 </div>
</section>
<section class="band light" style="padding-top:0">
 <div class="wrap">
  <h2>Welk springkussen past bij jouw feest?</h2>
  <ul class="steps" style="list-style:none">
   <li class="step" style="counter-increment:none"><h3>Jongere kinderen</h3><p>Het Jungle Paradise heeft een lage opstap, een ruim springvlak en een dak voor schaduw.</p></li>
   <li class="step" style="counter-increment:none"><h3>Kinderfeestje met thema</h3><p>Kies de Beauty Castle voor een roze feest of het Haaienparadijs voor stoere zeerovers.</p></li>
   <li class="step" style="counter-increment:none"><h3>Buurtfeest of evenement</h3><p>De Clown Mega Glijbaan is groot en valt op. Veel kinderen kunnen er achter elkaar op.</p></li>
  </ul>
 </div>
</section>
</main>
""" + ctaband(r, "Twijfel je welk springkussen past?", "Stuur René een berichtje met je datum, plaats en het aantal kinderen. Hij denkt graag met je mee.") + footer(r)
aan = aan.replace('.light .step::before', '')
write("aanbod.html", aan.replace('<li class="step" style="counter-increment:none">', '<li class="step nonum">'))

# ---------------- PRODUCTEN ----------------
for p in P:
    r2 = "../"
    others = [o for o in P if o["id"] != p["id"]][:3]
    specs = "".join(f'<li><b>{k}</b><span{" class=tbd" if v is None else ""}>{v or "volgt"}</span></li>' for k, v in p.get("specs", SPECS))
    ld = {"@context": "https://schema.org", "@type": "Product", "name": f'{p["name"]} ({p["type"].lower()})', "description": p["intro"], "image": f'{SITE_URL}/img/{p["img"]}-l.webp', "brand": {"@type": "Brand", "name": "Wierenga"}}
    pg = head(f'{p["name"]} huren in Groningen | Wierenga', f'{p["name"]} huren in Groningen en omgeving: {p["short"]} Vraag vrijblijvend beschikbaarheid en prijs aan bij Wierenga.', r2, f'/aanbod/{p["slug"]}', f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n') + f'<body data-root="{r2}">\n' + header(r2, "aanbod") + crumbs(r2, [("Home", "../index.html"), ("Aanbod", "../aanbod.html"), (p["name"], None)]) + f"""<main id="main">
<section class="band" style="padding-top:clamp(24px,3vw,40px)">
 <div class="wrap prod">
  <div class="stage">{arch_svg(p['tint'])}<img src="../img/{p['img']}-l.webp" alt="{p['name']}, {p['type'].lower()}" width="820" height="820"></div>
  <div class="side">
   <div style="display:grid;gap:16px"><div class="labels"><span class="badge">{p['type']}</span>{soon_html(p)}</div><h1>{p['name']} huren</h1><p class="lead">{p['intro']}</p></div>
   <ul class="tags">{''.join(f'<li>{t}</li>' for t in p['fit'])}</ul>
   <ul class="specs" aria-label="Kenmerken">{specs}</ul>
   <div class="pricebox">
    <p class="price" style="font-size:1.5rem">Prijs op aanvraag</p>
    <p>{("Te huur vanaf 1 maart 2027. Je kunt nu al aanvragen voor een datum vanaf dan. " if p.get("soon") else "")}Geef je datum en plaats door. René laat je weten of {p.get("avail", "de " + p['name'])} vrij is en wat het kost en hoe bezorgen gaat.</p>
    <a class="btn pri" href="../contact.html#aanvraag-{p['id']}">{CTA}</a>
    <a class="btn sec" href="../contact.html" data-wa>Vraag het via WhatsApp</a>
   </div>
  </div>
 </div>
</section>
<section class="band" style="padding-top:0">
 <div class="wrap prod" style="align-items:start">
  <div class="prose"><h2>Over {p.get("noun", "dit springkussen")}</h2>{''.join(f'<p>{x}</p>' for x in p['body'])}</div>
  <div class="prose"><h2>Kenmerken</h2><ul class="checks">{''.join(f'<li>{x}</li>' for x in p['feats'])}</ul>
   <h3 style="margin-top:16px">Goed om te weten</h3><ul class="checks">{''.join(f'<li>{x}</li>' for x in p.get("good", ["Een volwassene houdt altijd toezicht", "Je hebt een stopcontact in de buurt nodig", "Bij harde wind of onweer wordt er niet gesprongen"]))}</ul>
   <p><a href="../zo-werkt-het.html">Lees hoe huren werkt</a></p></div>
 </div>
</section>
<section class="band" style="background:var(--bg2)">
 <div class="wrap"><h2>Bekijk ook</h2><div class="more-row grid" style="padding-top:56px">{''.join(card(r2, o) for o in others)}</div></div>
</section>
</main>
""" + footer(r2)
    write(f'aanbod/{p["slug"]}.html', pg)

# ---------------- ZO WERKT HET ----------------
zw = head("Zo werkt springkussen huren in Groningen | Wierenga", "Zo huur je een springkussen in Groningen en omgeving bij Wierenga: aanvragen, bevestiging, opbouwen, spelen en ophalen. Plus wat je nodig hebt op de dag zelf.", r, "/zo-werkt-het") + f'<body data-root="{r}">\n' + header(r, "werk") + crumbs(r, [("Home", "index.html"), ("Zo werkt het", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Zo werkt springkussen huren</h1><p class="lead">Geen ingewikkeld boekingssysteem: je regelt het persoonlijk met René, via WhatsApp of mail. Zo gaat het in vier stappen.</p></div></section>
<section class="band light" style="padding-top:clamp(56px,6vw,80px)">
 <div class="wrap">
  <ol class="steps" style="grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))">
   <li class="step"><h3>Vraag aan</h3><p>Kies een springkussen en stuur je datum, plaats en een idee van het aantal kinderen via het formulier of WhatsApp.</p></li>
   <li class="step"><h3>René bevestigt</h3><p>Je hoort of het springkussen vrij is, wat het kost en hoe laat het gebracht en opgehaald wordt. Pas als jij akkoord geeft, staat het vast.</p></li>
   <li class="step"><h3>Opbouwen en spelen</h3><p>Op de dag zelf wordt het springkussen klaargezet op de plek die jullie hebben afgesproken. Daarna is het springen geblazen.</p></li>
   <li class="step"><h3>Ophalen</h3><p>Na het feest wordt het springkussen weer afgebroken en meegenomen. Jij hoeft niets op te ruimen.</p></li>
  </ol>
 </div>
</section>
<section class="band alt">
 <div class="wrap real" style="align-items:start">
  <div><h2>Wat heb je nodig op de dag zelf?</h2><p class="soft" style="margin-top:16px">Met deze vier dingen staat het springkussen in no-time klaar.</p></div>
  <ul class="checks" style="margin:0;gap:16px">
   <li><span><b>Een vlakke plek.</b> Gras is ideaal; een verharde ondergrond kan vaak ook, in overleg.</span></li>
   <li><span><b>Genoeg ruimte.</b> De afmeting van het springkussen plus wat vrije ruimte rondom.</span></li>
   <li><span><b>Een stopcontact.</b> Voor de blower die het springkussen opgeblazen houdt.</span></li>
   <li><span><b>Een volwassene die toezicht houdt.</b> Zolang er gespeeld wordt.</span></li>
  </ul>
 </div>
</section>
<section class="band">
 <div class="wrap real" style="align-items:start">
  <div><h2>Huisregels voor een veilig springfeest</h2><p class="soft" style="margin-top:16px">Een springkussen is pas echt leuk als iedereen veilig speelt. Deze regels helpen daarbij.</p></div>
  <ul class="checks" style="margin:0;gap:12px">
   <li>Schoenen, brillen en scherpe voorwerpen uit of af</li>
   <li>Geen eten, drinken of kauwgom op het springkussen</li>
   <li>Niet te veel kinderen tegelijk, grote en kleine kinderen liefst apart</li>
   <li>Niet op de wanden klimmen of van de randen springen</li>
   <li>Bij harde wind of onweer stoppen met spelen</li>
  </ul>
 </div>
</section>
</main>
""" + ctaband(r) + footer(r)
write("zo-werkt-het.html", zw)

# ---------------- VRAGEN ----------------
vr = head("Vragen over springkussen huren in Groningen | Wierenga", "Antwoorden op veelgestelde vragen over springkussen huren in Groningen en omgeving: reserveren, bezorgen, ruimte, stroom, veiligheid, weer en betalen.", r, "/vragen", faq_ld(FAQ)) + f'<body data-root="{r}">\n' + header(r, "vragen") + crumbs(r, [("Home", "index.html"), ("Vragen", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Veelgestelde vragen</h1><p class="lead">Alles over reserveren, bezorgen, veiligheid en het weer. Staat je vraag er niet tussen? Stuur René gerust een berichtje.</p></div></section>
<section class="band" style="padding-top:clamp(56px,6vw,80px)"><div class="wrap">{faq_html(FAQ)}</div></section>
</main>
""" + ctaband(r, "Vraag niet beantwoord?", "Stuur René een berichtje via WhatsApp of het formulier. Je krijgt persoonlijk antwoord.") + footer(r)
write("vragen.html", vr)

# ---------------- CONTACT ----------------
ct = head("Springkussen aanvragen in Groningen | Contact Wierenga", "Springkussen huren in Groningen en omgeving? Vraag vrijblijvend aan bij Wierenga en check via het formulier, WhatsApp of mail of jouw datum nog vrij is.", r, "/contact") + f'<body data-root="{r}">\n' + header(r, "contact") + crumbs(r, [("Home", "index.html"), ("Contact", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Springkussen aanvragen</h1><p class="lead">Vul het formulier in of stuur René een WhatsApp. Je hoort persoonlijk of je datum vrij is en wat het kost.</p></div></section>
<section class="band" id="aanvraag" style="padding-top:clamp(56px,6vw,80px)">
 {form_block(r, "Jouw aanvraag", "Hoe meer je vertelt, hoe sneller René je kan helpen: denk aan de datum, de plaats, het aantal kinderen en hoeveel ruimte je hebt.")}
</section>
<section class="band alt">
 <div class="wrap">
  <h2>Wat gebeurt er na je aanvraag?</h2>
  <ol class="steps">
   <li class="step"><h3>René bekijkt je aanvraag</h3><p>Hij checkt of het springkussen op jouw datum vrij is.</p></li>
   <li class="step"><h3>Je krijgt antwoord</h3><p>Via WhatsApp, telefoon of mail, met de prijs en de afspraken over bezorgen.</p></li>
   <li class="step"><h3>Jij bevestigt</h3><p>Pas als jij akkoord geeft, staat je reservering vast.</p></li>
  </ol>
 </div>
</section>
</main>
""" + footer(r)
write("contact.html", ct)

# ---------------- PRIVACY ----------------
pv = head("Privacyverklaring | Wierenga Event & Springkussenverhuur", "Privacyverklaring van Wierenga Event & Springkussenverhuur: welke gegevens we gebruiken als je een aanvraag doet en wat we ermee doen.", r, "/privacy") + f'<body data-root="{r}">\n' + header(r, "") + crumbs(r, [("Home", "index.html"), ("Privacyverklaring", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Privacyverklaring</h1><p class="lead">Wat we doen met je gegevens als je via deze website een aanvraag doet.</p></div></section>
<section class="band" style="padding-top:clamp(56px,6vw,80px)"><div class="wrap prose" style="max-width:46em">
 <h2>Welke gegevens</h2><p>Als je het aanvraagformulier invult, ontvangen we je naam, telefoonnummer, e-mailadres en wat je verder invult, zoals de datum, de plaats en je bericht. Stuur je een WhatsApp of mail, dan ontvangen we de gegevens die je daarin deelt.</p>
 <h2>Waarvoor</h2><p>We gebruiken je gegevens alleen om je aanvraag te beantwoorden, je reservering te regelen en contact met je op te nemen over je feest. We verkopen je gegevens niet en delen ze niet met anderen, behalve met diensten die nodig zijn om het formulier te versturen.</p>
 <h2>Hoe lang</h2><p>We bewaren je gegevens niet langer dan nodig is voor je aanvraag en reservering, en voor de administratie die we wettelijk moeten bewaren.</p>
 <h2>Jouw rechten</h2><p>Je mag altijd vragen welke gegevens we van je hebben, en vragen om ze aan te passen of te verwijderen. Neem daarvoor contact op via de <a href="contact.html">contactpagina</a>.</p>
 <h2>Cookies</h2><p>Deze website gebruikt geen tracking- of advertentiecookies.</p>
</div></section>
</main>
""" + footer(r)
write("privacy.html", pv)

# ---------------- 404 ----------------
nf = head("Pagina niet gevonden | Wierenga", "Deze pagina bestaat niet (meer).", "/", "/404") + '<body data-root="/">\n' + header("/", "") + f"""<main id="main">
<section class="band"><div class="wrap" style="display:grid;gap:24px;justify-items:start;max-width:720px">
 <h1>Oeps, deze pagina is leeggelopen</h1><p class="lead">De pagina die je zoekt bestaat niet (meer). Kijk in het aanbod of ga terug naar de homepage.</p>
 <div class="ctas"><a class="btn pri" href="/aanbod.html">Bekijk het aanbod</a><a class="btn sec" href="/index.html">Naar de homepage</a></div>
</div></section>
</main>
""" + footer("/")
write("404.html", nf)


# ---------------- WERKGEBIED ----------------
wg = head("Springkussen huren in Groningen en omgeving | Werkgebied Wierenga", "Wierenga verhuurt springkussens en opblaasbare glijbanen in de stad Groningen en de omgeving, zoals Haren, Zuidlaren, Hoogezand, Zuidhorn, Leek en Roden. Check of jouw plaats erbij hoort.", r, "/werkgebied") + f'<body data-root="{r}">\n' + header(r, "gebied") + crumbs(r, [("Home", "index.html"), ("Werkgebied", None)]) + f"""<main id="main">
<section class="phead"><div class="wrap"><h1>Springkussen huren in Groningen en omgeving</h1><p class="lead">Wierenga verhuurt springkussens en opblaasbare glijbanen in de stad Groningen en de dorpen eromheen. Hieronder zie je waar we onder andere komen.</p></div></section>
<section class="band" style="padding-top:clamp(56px,6vw,80px)">
 <div class="wrap real" style="align-items:start">
  <div class="prose">
   <h2>In de stad Groningen</h2>
   <p>Geef je een kinderfeestje in een tuin in de stad, of organiseer je een buurtfeest in je straat of wijk? Dan staat het springkussen zo bij je klaar. Let in de stad even op de ruimte: een springkussen heeft een vlakke plek nodig plus wat vrije ruimte rondom, en een stopcontact in de buurt.</p>
   <p>Heb je weinig ruimte? Stuur René een foto van de plek, dan kijkt hij welk springkussen past.</p>
  </div>
  <div class="prose">
   <h2>In de dorpen eromheen</h2>
   <p>Ook buiten de stad ben je welkom, bijvoorbeeld in:</p>
   <ul class="occ" style="margin-top:0">{''.join(f'<li>{x}</li>' for x in PLACES[1:])}</ul>
   <p>Staat jouw plaats er niet tussen? Vraag het gerust, dan hoor je of bezorgen bij jou mogelijk is.</p>
  </div>
 </div>
</section>
<section class="band alt">
 <div class="wrap">
  <h2>Welk springkussen past bij jouw feest?</h2>
  <ol class="steps" style="list-style:none">
   <li class="step nonum"><h3>Feestje in de tuin</h3><p>Het <a href="aanbod/jungle-paradise.html" style="color:#fff">Jungle Paradise</a> of de <a href="aanbod/beauty-castle.html" style="color:#fff">Beauty Castle</a> past goed bij een verjaardag thuis.</p></li>
   <li class="step nonum"><h3>Thema-feest</h3><p>Stoere zeerovers kiezen het <a href="aanbod/haaienparadijs.html" style="color:#fff">Haaienparadijs</a>, met springen en glijden in één.</p></li>
   <li class="step nonum"><h3>Buurtfeest of evenement</h3><p>De <a href="aanbod/clown-mega-glijbaan.html" style="color:#fff">Clown Mega Glijbaan</a> valt van ver op en is gemaakt voor drukke feesten.</p></li>
  </ol>
 </div>
</section>
</main>
""" + ctaband(r, "Feest in jouw buurt?", "Geef je datum en plaats door. René laat je weten of het springkussen vrij is en hoe bezorgen gaat.") + footer(r)
write("werkgebied.html", wg)

# ---------------- SEO-bestanden ----------------
urls = ["/", "/aanbod", "/zo-werkt-het", "/werkgebied", "/vragen", "/contact", "/privacy"] + [f'/aanbod/{p["slug"]}' for p in P]
write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"  <url><loc>{SITE_URL}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n")
write("vercel.json", json.dumps({"cleanUrls": True, "trailingSlash": False}, indent=2) + "\n")
print("ok")
