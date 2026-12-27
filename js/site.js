/* ==========================================================
   INSTELLINGEN – hier vul je de gegevens van René in.
   Alles op de site (knoppen, footer, contactpagina) leest dit.
   ========================================================== */
const SITE = {
  whatsapp: '31625495780',  // alleen cijfers met landcode
  phone: '06 25 49 57 80',
  email: 'info@wierengaverhuur.nl',
  area: 'Groningen en omgeving',
  kvk: '',           // KvK-nummer
  web3formsKey: 'c74bd1fd-5d43-448e-a1ea-57710550e6e5'   // Web3Forms (account op info@wierengaverhuur.nl)
};

/* Aanbod: één lijst voor de hele site (hero, formulier). */
const PRODUCTS = [
  {id:'beauty',slug:'beauty-castle',name:'Beauty Castle',type:'Springkussen met glijbaan',img:'springkussen-beauty-castle',tint:'#ffd6ea',desc:'Roze springkussen met lippenstift-torens, een glijbaan aan de zijkant en een springgedeelte met net.',tags:['Glijbaan','Veiligheidsnet','3D-figuren']},
  {id:'haai',slug:'haaienparadijs',name:'Haaienparadijs',type:'Combi met glijbaan',img:'springkussen-haaienparadijs',tint:'#cfe6fb',desc:'Onderwaterthema met stoere 3D-haaien, een overdekt springgedeelte en een glijbaan naar buiten.',tags:['Glijbaan','Met dak','3D-figuren']},
  {id:'clown',slug:'clown-mega-glijbaan',name:'Clown Mega Glijbaan',type:'Opblaasbare glijbaan XL',img:'opblaasbare-glijbaan-clown',tint:'#ffe1b8',desc:'Hoge dubbele glijbaan met klimwand en een vrolijke clown op de top. Een blikvanger op elk evenement.',tags:['Dubbele baan','Klimwand','Voor evenementen']},
  {id:'jungle',slug:'jungle-paradise',name:'Jungle Paradise',type:'Overdekt springkussen',img:'springkussen-jungle-paradise',tint:'#d9f0c8',desc:'Klassiek springkussen met dak en palmbomen. Ruim springvlak, en het dak geeft schaduw op zonnige dagen.',tags:['Met dak','Ruim springvlak']},
  {id:'kasteel',slug:'blauw-kasteel',name:'Blauw Kasteel',type:'Springkasteel met glijbaan',img:'springkussen-blauw-kasteel',tint:'#d9e6fb',soon:true,desc:'Groot blauw-wit kasteel met torens, een overdekt springgedeelte en een glijbaan.',tags:['Glijbaan','Met dak']},
  {id:'sarah',slug:'sarah-en-abraham',name:'Sarah of Abraham',type:'Opblaasfiguur van 4 meter',img:'opblaasbare-sarah',tint:'#ffe6cc',soon:true,desc:'Opblaasbare Sarah of Abraham van 4 meter, met een rozet waarop je zelf de leeftijd instelt.',tags:['4 meter','Leeftijd instelbaar']}
];

{
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const root = document.body.dataset.root || '';
const reduce = matchMedia('(prefers-reduced-motion:reduce)').matches;

/* --- contactgegevens invullen --- */
const waText = encodeURIComponent('Hoi René, ik wil graag een springkussen huren. Is mijn datum nog vrij?');
$$('[data-wa]').forEach(a => {
  if (SITE.whatsapp) { a.href = 'https://wa.me/' + SITE.whatsapp + '?text=' + waText; a.target = '_blank'; a.rel = 'noopener'; }
  else a.href = root + 'contact.html';
});
$$('[data-fill]').forEach(el => {
  const k = el.dataset.fill, v = SITE[k];
  if (!v) return;
  el.classList.remove('tbd');
  if (k === 'phone') { el.innerHTML = ''; const a = document.createElement('a'); a.href = 'tel:' + v.replace(/[^\d+]/g, ''); a.textContent = v; el.append(a); }
  else if (k === 'email') { el.innerHTML = ''; const a = document.createElement('a'); a.href = 'mailto:' + v; a.textContent = v; el.append(a); }
  else el.textContent = v;
});
$$('[data-hide-empty]').forEach(el => { if (!SITE[el.dataset.hideEmpty]) el.hidden = true; });

/* --- header: dropdown (desktop) --- */
const ddBtn = $('#ddBtn'), dd = $('#dd');
const setDD = open => { if (!ddBtn) return; ddBtn.setAttribute('aria-expanded', open); dd.classList.toggle('open', open); };
if (ddBtn) {
  ddBtn.addEventListener('click', e => { e.stopPropagation(); setDD(ddBtn.getAttribute('aria-expanded') !== 'true'); });
  const li = ddBtn.parentElement; let t;
  if (matchMedia('(hover:hover) and (pointer:fine)').matches) {
    li.addEventListener('mouseenter', () => { clearTimeout(t); setDD(true); });
    li.addEventListener('mouseleave', () => { t = setTimeout(() => setDD(false), 180); });
  }
  document.addEventListener('click', e => { if (!li.contains(e.target)) setDD(false); });
  li.addEventListener('focusout', e => { if (!li.contains(e.relatedTarget)) setDD(false); });
}

/* --- header: mobiel menu --- */
const burger = $('#burger'), mob = $('#mob');
const setMob = open => {
  burger.setAttribute('aria-expanded', open);
  burger.setAttribute('aria-label', open ? 'Menu sluiten' : 'Menu openen');
  mob.classList.toggle('open', open);
  document.body.classList.toggle('menu-open', open);
  if (open) document.documentElement.style.setProperty('--hh', $('header.site').getBoundingClientRect().bottom + 'px');
};
if (burger) {
  burger.addEventListener('click', () => setMob(burger.getAttribute('aria-expanded') !== 'true'));
  mob.addEventListener('click', e => { if (e.target.closest('a')) setMob(false); });
  $$('.mob [data-acc]').forEach(b => b.addEventListener('click', () => {
    const open = b.getAttribute('aria-expanded') !== 'true';
    b.setAttribute('aria-expanded', open);
    $('#' + b.getAttribute('aria-controls')).classList.toggle('open', open);
  }));
  matchMedia('(min-width:1181px)').addEventListener('change', e => { if (e.matches) setMob(false); });
}
document.addEventListener('keydown', e => {
  if (e.key !== 'Escape') return;
  if (dd && dd.classList.contains('open')) { setDD(false); ddBtn.focus(); }
  if (mob && mob.classList.contains('open')) { setMob(false); burger.focus(); }
});

/* --- hero op de homepage --- */
const heroImg = $('#heroImg');
const HERO = PRODUCTS.filter(p => !p.soon);
if (heroImg) {
  let cur = 0, timer = null;
  const btns = $$('#rail button,#dots button');
  const show = i => {
    cur = i; const p = HERO[i];
    heroImg.classList.add('out');
    setTimeout(() => { heroImg.src = root + 'img/' + p.img + '-l.webp'; heroImg.alt = p.name + ', ' + p.type.toLowerCase(); heroImg.classList.remove('out'); }, reduce ? 0 : 220);
    $('#arch').setAttribute('fill', p.tint);
    $('#hType').textContent = p.type; $('#hName').textContent = p.name; $('#hDesc').textContent = p.desc;
    $('#hTags').innerHTML = p.tags.map(t => `<li>${t}</li>`).join('');
    $('#hMore').href = root + 'aanbod/' + p.slug + '.html';
    btns.forEach(b => b.classList.toggle('on', +b.dataset.i === i));
  };
  btns.forEach(b => b.addEventListener('click', () => { clearInterval(timer); show(+b.dataset.i); }));
  document.addEventListener('keydown', e => {
    if (e.target.closest('input,select,textarea') || (mob && mob.classList.contains('open'))) return;
    if (e.key === 'ArrowRight' || e.key === 'ArrowLeft') { clearInterval(timer); show((cur + (e.key === 'ArrowRight' ? 1 : HERO.length - 1)) % HERO.length); }
  });
  if (!reduce) timer = setInterval(() => show((cur + 1) % HERO.length), 5500);
}

/* --- aanvraagformulier --- */
const form = $('#form');
if (form) {
  const pick = $('#pick');
  pick.innerHTML = '<option value="">Weet ik nog niet / advies graag</option>' + PRODUCTS.map(p => `<option value="${p.name}">${p.name} (${p.type.toLowerCase()})${p.soon ? ', vanaf 1 maart' : ''}</option>`).join('');
  const choose = id => { const p = PRODUCTS.find(x => x.id === id); if (p) pick.value = p.name; };
  const fromHash = () => { const m = location.hash.match(/^#aanvraag-(\w+)/); if (m) choose(m[1]); };
  fromHash(); addEventListener('hashchange', fromHash);
  document.addEventListener('click', e => { const a = e.target.closest('[data-pick]'); if (a) choose(a.dataset.pick); });
  const d = form.querySelector('[name=datum]');
  if (d) d.min = new Date().toISOString().slice(0, 10);

  const msgs = {
    naam: 'Vul je naam in.',
    telefoon: 'Vul een telefoonnummer in, dan kan René je bereiken.',
    email: 'Vul een geldig e-mailadres in, bijvoorbeeld naam@voorbeeld.nl.'
  };
  const check = f => {
    let m = '';
    if (f.required && !f.value.trim()) m = msgs[f.name] || 'Dit veld is verplicht.';
    else if (f.type === 'email' && f.value && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(f.value)) m = msgs.email;
    else if (f.type === 'tel' && f.value && f.value.replace(/\D/g, '').length < 10) m = 'Dit telefoonnummer lijkt niet compleet.';
    const err = document.getElementById(f.id + '-err');
    f.setAttribute('aria-invalid', m ? 'true' : 'false');
    if (err) err.textContent = m;
    return !m;
  };
  const fields = [...form.querySelectorAll('input[required],input[type=email],input[type=tel]')];
  fields.forEach(f => {
    f.addEventListener('blur', () => { if (f.value || f.dataset.touched) check(f); f.dataset.touched = 1; });
    f.addEventListener('input', () => { if (f.getAttribute('aria-invalid') === 'true') check(f); });
  });
  const status = $('#status'), btn = form.querySelector('button[type=submit]');
  const say = (cls, html) => { status.className = 'status ' + cls; status.innerHTML = html; status.focus(); };
  form.addEventListener('submit', async e => {
    e.preventDefault();
    const bad = fields.filter(f => !check(f));
    if (bad.length) { bad[0].focus(); return; }
    if (!SITE.web3formsKey) {
      say('warn', 'Het formulier wordt binnenkort gekoppeld. Stuur je aanvraag tot die tijd via <a data-wa href="' + root + 'contact.html">WhatsApp</a>' + (SITE.email ? ' of mail naar <a href="mailto:' + SITE.email + '">' + SITE.email + '</a>' : '') + '.');
      if (SITE.whatsapp) status.querySelector('[data-wa]').href = 'https://wa.me/' + SITE.whatsapp + '?text=' + waText;
      return;
    }
    const label = btn.textContent; btn.disabled = true; btn.textContent = 'Versturen…';
    try {
      const data = Object.fromEntries(new FormData(form));
      data.access_key = SITE.web3formsKey;
      data.subject = 'Nieuwe aanvraag via de website: ' + (data.kussen || 'springkussen');
      data.from_name = 'Website Wierenga';
      const r = await fetch('https://api.web3forms.com/submit', { method: 'POST', headers: { 'Content-Type': 'application/json', Accept: 'application/json' }, body: JSON.stringify(data) });
      const j = await r.json();
      if (!j.success) throw new Error(j.message);
      form.reset();
      say('ok', 'Bedankt! Je aanvraag is verstuurd. René laat je zo snel mogelijk weten of je datum vrij is.');
    } catch (err) {
      say('warn', 'Versturen lukte niet. Probeer het nog eens, of stuur je aanvraag via WhatsApp.');
    } finally { btn.disabled = false; btn.textContent = label; }
  });
}

/* --- knop volledig scherm --- */
const fs = $('#fs');
if (fs) {
  const fsEl = () => document.fullscreenElement || document.webkitFullscreenElement;
  if (document.fullscreenEnabled || document.webkitFullscreenEnabled) fs.style.display = 'inline-flex';
  const lab = fs.querySelector('span');
  fs.addEventListener('click', async () => {
    try {
      if (fsEl()) await (document.exitFullscreen || document.webkitExitFullscreen).call(document);
      else { const r = document.documentElement; await (r.requestFullscreen || r.webkitRequestFullscreen).call(r); }
    } catch (err) { fs.style.display = 'none'; }
  });
  const sync = () => { lab.textContent = fsEl() ? 'Sluit volledig scherm' : 'Volledig scherm'; fs.setAttribute('aria-label', lab.textContent); };
  document.addEventListener('fullscreenchange', sync); document.addEventListener('webkitfullscreenchange', sync);
}
}
