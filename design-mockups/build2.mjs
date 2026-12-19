// Round 2: three bolder drafts from the UI/UX Pro Max skill (landing + Illinois), built from the live dev pages.
// Run: node design-mockups/build2.mjs   (variant CSS lives in d-*/e-*/f-*/variant.css)
import fs from 'node:fs';
import path from 'node:path';
import { body } from './src/clean.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const home = body(path.join(here, 'src/home.raw.html'));
const il = body(path.join(here, 'src/il.raw.html'));

const cut = (h, a, b) => { const i = h.indexOf(a); const j = b ? h.indexOf(b, i) : h.length; return h.slice(i, j); };
const links = (h) => h
  .replaceAll('/school-finance-atlas/states/illinois/', 'illinois.html')
  .replace(/\/school-finance-atlas\/states\/[a-z-]+\//g, '#draft')
  .replaceAll('/school-finance-atlas/#', 'index.html#')
  .replaceAll('/school-finance-atlas/', 'index.html');

const bigMap = cut(home, '<figure class="usmap"', '</figure>') + '</figure>';
const smallMap = cut(il, '<figure class="usmap usmap--compact"', '</figure>') + '</figure>';
const statesSec = cut(home, '<section id="states"', '<section id="how"');
const howItems = [...cut(home, '<ul class="cards">', '</ul>').matchAll(/<li><h3>(.*?)<\/h3><p>(.*?)<\/p><\/li>/g)].map(([, h, p]) => ({ h, p }));
const ilRest = cut(il, '<div class="toc-bar"', '</main>');
const footer = cut(home, '<footer');
const facts = cut(il, '<dl class="facts">', '</dl>') + '</dl>';
const factList = [...facts.matchAll(/<div><dt>(.*?)<\/dt><dd>(.*?)<\/dd><\/div>/g)].map(([, dt, dd]) => ({ dt, dd }));
const glance = (cut(il, '<h2 id="at-a-glance">', '<h2 id="how-the-formula-works">').match(/<p>([\s\S]*?)<\/p>/) || [])[1];
const first = glance.split('. ')[0] + '.';
const states = [...statesSec.matchAll(/<a href="([^"]+)"><span class="state-list__name">([^<]+)<\/span>(?:<span class="state-list__type">([^<]+)<\/span>)?<span class="tag">([^<]+)<\/span>/g)]
  .map(([, href, name, type, status]) => ({ href, name, type, status }));
const abbr = { California: 'CA', Illinois: 'IL', 'New Jersey': 'NJ', Texas: 'TX', Washington: 'WA' };
const lede = 'Plain-language guides to how each state pays for its public schools: the funding formula, the statute that enacts it, the reform history, and the court cases that shaped it.';
const asOf = '<p class="v-asof">Content as of <time datetime="2026-12-17">December 17, 2026</time></p>';
const nav = `<nav aria-label="Site"><a href="index.html#states">States</a><a href="index.html#how">How to read this site</a></nav>`;
const howSec = (cls = '') => `<section id="how" class="v-how ${cls}" aria-labelledby="how-h"><h2 id="how-h">How to read this site</h2><ul>${howItems.map((i) => `<li><h3>${i.h}</h3><p>${i.p}</p></li>`).join('')}</ul></section>`;

const V = {
  'd-brutalist': {
    label: 'D · Civic Brutalist',
    fonts: 'family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400',
    home: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance<br>Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<section class="v-hero" aria-labelledby="hero-h">
  <h1 id="hero-h">The law behind school funding, state by state.</h1>
  <p class="v-lede">${lede}</p>
  <div class="v-hero__map">${bigMap}</div>
</section>
<section id="states" class="v-index" aria-labelledby="states-h">
  <h2 id="states-h">States</h2>
  <ol>${states.map((s) => `<li><a href="${s.href}"><span class="v-index__ab" aria-hidden="true">${abbr[s.name]}</span><span class="v-index__name">${s.name}</span><span class="v-index__type">${s.type || 'Formula type not yet recorded'}</span><span class="v-index__status">${s.status}</span></a></li>`).join('')}</ol>
</section>
${howSec()}
</main>`,
    il: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance<br>Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<header class="v-shero">
  <div class="v-shero__name"><p class="crumb"><a href="index.html#states">States</a> / IL</p><h1>Illinois</h1>${asOf}</div>
  <p class="v-shero__dek">${first}</p>
  <nav class="v-shero__map" aria-label="States">${smallMap}</nav>
  <dl class="v-factgrid">${factList.map((f) => `<div><dt>${f.dt}</dt><dd>${f.dd}</dd></div>`).join('')}</dl>
</header>
${ilRest}
</main>`,
  },
  'e-dark-explorer': {
    label: 'E · Dark Explorer',
    fonts: 'family=Exo:wght@500;600;700&family=Work+Sans:wght@400;500;600&family=Roboto+Mono:wght@500',
    home: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home"><span class="v-dot" aria-hidden="true"></span>School Finance Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<section class="v-bento" aria-labelledby="hero-h">
  <div class="tile tile--hero"><h1 id="hero-h">The law behind school funding, state by state.</h1><p>${lede}</p></div>
  <div class="tile tile--map"><p class="tile__label">Map</p>${bigMap}</div>
  ${states.map((s) => `<a class="tile tile--state${s.name === 'Illinois' ? ' tile--lead' : ''}" href="${s.href}"><span class="tile__label">${abbr[s.name]} · ${s.status}</span><span class="tile__name">${s.name}</span>${s.type ? `<span class="tile__type">${s.type}</span>` : ''}</a>`).join('')}
</section>
<span id="states"></span>
${howSec('v-how--tiles')}
</main>`,
    il: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home"><span class="v-dot" aria-hidden="true"></span>School Finance Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<header class="v-bento v-bento--state">
  <div class="tile tile--name"><p class="crumb"><a href="index.html#states">States</a></p><h1>Illinois</h1>${asOf}</div>
  <div class="tile tile--glance"><p class="tile__label">At a glance</p><p>${first}</p></div>
  <nav class="tile tile--smap" aria-label="States">${smallMap}</nav>
  ${factList.map((f) => `<div class="tile tile--fact"><p class="tile__label">${f.dt}</p><div class="tile__val">${f.dd}</div></div>`).join('')}
</header>
${ilRest}
</main>`,
  },
  'f-law-journal': {
    label: 'F · Law Journal',
    fonts: 'family=Playfair+Display:ital,wght@0,700;0,900;1,400;1,700&family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&family=JetBrains+Mono:wght@400;500',
    home: () => `
<header class="v-head"><p class="v-head__vol">A reference on the law of school funding</p><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<section class="v-hero" aria-labelledby="hero-h">
  <h1 id="hero-h">The law behind school funding, <em>state by state.</em></h1>
  <p class="v-lede">${lede}</p>
</section>
<section class="v-plate" aria-label="Map of states with a page">${bigMap}</section>
<section id="states" class="v-contents" aria-labelledby="states-h">
  <h2 id="states-h">Contents</h2>
  <ol>${states.map((s) => `<li><a href="${s.href}"><span class="v-contents__name">${s.name}</span><span class="v-contents__lead" aria-hidden="true"></span><span class="v-contents__type">${s.type || s.status}</span></a></li>`).join('')}</ol>
</section>
${howSec('v-how--notes')}
</main>`,
    il: () => `
<header class="v-head"><p class="v-head__vol">A reference on the law of school funding</p><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${nav}</header>
<main id="main" tabindex="-1">
<header class="v-shero">
  <p class="crumb"><a href="index.html#states">States</a></p>
  <h1>Illinois</h1>
  <p class="v-shero__dek"><em>${first}</em></p>
  ${asOf}
  <div class="v-caption">${facts}<nav aria-label="States">${smallMap}</nav></div>
</header>
${ilRest}
</main>`,
  },
};

const doc = (v, id, title, inner) => links(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · School Finance Atlas · draft ${v.label}</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?${v.fonts}&display=swap">
<link rel="stylesheet" href="../site.css"><link rel="stylesheet" href="variant.css"></head>
<body class="v-${id}"><a class="skip" href="#main">Skip to content</a><p class="v-proposal">Design draft ${v.label} (UI/UX Pro Max). Proposal, not the live site.</p>${inner}${footer}</body></html>`);

for (const [id, v] of Object.entries(V)) {
  const out = path.join(here, id);
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'index.html'), doc(v, id, 'Home', v.home()));
  fs.writeFileSync(path.join(out, 'illinois.html'), doc(v, id, 'Illinois', v.il()));
  if (!fs.existsSync(path.join(out, 'variant.css'))) fs.writeFileSync(path.join(out, 'variant.css'), '');
}
console.log('built', Object.keys(V).join(', '), '| facts', factList.length, '| how', howItems.length, '| states', states.length);
