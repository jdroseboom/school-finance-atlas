// Builds three Taste-skill design drafts (landing + Illinois) from the live dev pages.
// Run: node design-mockups/build.mjs  (after curl-ing src/*.raw.html from the dev server)
import fs from 'node:fs';
import path from 'node:path';
import { body } from './src/clean.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const root = path.join(here, '..');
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
const howSec = cut(home, '<section id="how"', '</main>');
const ilRest = cut(il, '<div class="toc-bar"', '</main>');
const footer = cut(home, '<footer');
const facts = cut(il, '<dl class="facts">', '</dl>') + '</dl>';
const glance = (cut(il, '<h2 id="at-a-glance">', '<h2 id="how-the-formula-works">').match(/<p>([\s\S]*?)<\/p>/) || [])[1];
const states = [...statesSec.matchAll(/<a href="([^"]+)"><span class="state-list__name">([^<]+)<\/span>(?:<span class="state-list__type">([^<]+)<\/span>)?<span class="tag">([^<]+)<\/span>/g)]
  .map(([, href, name, type, status]) => ({ href, name, type, status }));

const menu = `<a href="index.html" rel="home">School Finance Atlas</a>`;
const nav = `<a href="index.html#states">States</a><a href="index.html#how">How to read this site</a>`;

const V = {
  'a-dispatch': {
    label: 'A · Dispatch',
    font: 'dispatch',
    header: `<header class="v-head"><div class="v-head__in"><nav aria-label="Site" class="v-head__l"><a href="index.html#states">States</a></nav><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a><nav aria-label="About" class="v-head__r"><a href="index.html#how">How to read this site</a></nav></div></header>`,
    hero: () => `<section class="ts-dispatch v-hero" aria-labelledby="hero-h">
  <div class="work">${bigMap}</div>
  <h1 class="title" id="hero-h">The law behind school funding, state by state.</h1>
  <p class="context">Plain-language guides to how each state pays for its public schools: the funding formula, the statute that enacts it, the reform history, and the court cases that shaped it.</p>
  <div class="other"><h2 class="other__h">The first five states</h2><ol>${states.map((s) => `<li><a href="${s.href}"><span class="other__name">${s.name}</span>${s.type ? `<span class="other__type">${s.type}</span>` : ''}<span class="other__status">${s.status}</span></a></li>`).join('')}</ol></div>
</section>`,
    stateHero: () => `<header class="v-shero"><div class="wrap v-shero__grid"><div><p class="crumb"><a href="index.html#states">States</a></p><h1 class="title">Illinois</h1><p class="v-dek">${glance.split('. ').slice(0, 1).join('. ')}.</p><p class="state-hero__meta">Content as of <time datetime="2026-12-17">December 17, 2026</time></p></div><div class="v-shero__side">${facts}<nav aria-label="States">${smallMap}</nav></div></div></header>`,
  },
  'b-terrain': {
    label: 'B · Terrain',
    font: 'terrain',
    header: `<header class="v-head"><div class="v-head__in"><a class="v-brand" href="index.html" rel="home"><span class="v-mark" aria-hidden="true"></span>School Finance Atlas</a><nav aria-label="Site">${nav}</nav></div></header>`,
    hero: () => `<section class="ts-terrain v-hero" aria-labelledby="hero-h">
  <h1 class="title" id="hero-h">The law behind school funding, state by state.</h1>
  <p class="context">Plain-language guides to how each state pays for its public schools. Each guide follows the same route.</p>
  <div class="action"><a class="ts-button" href="illinois.html"><span>Read Illinois</span></a></div>
  <div class="work">
    <ol class="route" aria-label="What each state guide covers">
      <li><span class="route__dot"></span><strong>The formula</strong><span>How it works, in plain language</span></li>
      <li><span class="route__dot"></span><strong>The statute</strong><span>The law that enacts it</span></li>
      <li><span class="route__dot"></span><strong>Reform history</strong><span>A short history of reform in the state</span></li>
      <li><span class="route__dot"></span><strong>Court cases</strong><span>The cases that shaped it</span></li>
    </ol>
  </div>
</section>
<section class="wrap v-mapsec" aria-labelledby="map-h"><h2 id="map-h">Pick a state</h2>${bigMap}</section>`,
    stateHero: () => `<header class="v-shero"><div class="wrap v-shero__grid"><div><p class="crumb"><a href="index.html#states">States</a> / Illinois</p><h1 class="title">Illinois</h1><p class="v-dek">Evidence-based adequacy, enacted 2017.</p><p class="state-hero__meta">Content as of <time datetime="2026-12-17">December 17, 2026</time></p></div><nav aria-label="States">${smallMap}</nav></div></header><div class="wrap v-facts">${facts}</div>`,
  },
  'c-sentence': {
    label: 'C · Sentence',
    font: 'sentence',
    header: `<header class="v-head"><div class="v-head__in"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a><nav aria-label="Site">${nav}</nav></div></header>`,
    hero: () => `<section class="ts-sentence v-hero" aria-labelledby="hero-h">
  <h1 class="title" id="hero-h">The law behind school funding, <span class="v-inline">${bigMap.replace('<figure class="usmap"', '<figure class="usmap usmap--inline" aria-hidden="true"').replace(/ role="group" aria-labelledby="usmap-title"/, '').replace(/<title[^>]*>.*?<\/title>/, '').replace(/<a [^>]*?(?:aria-label="[^"]*")[^>]*>/g, '<g class="st on">').replace(/<\/a>/g, '</g>')}</span> state by state.</h1>
  <p class="context">Plain-language guides to how each state pays for its public schools: the funding formula, the statute that enacts it, the reform history, and the court cases that shaped it.</p>
  <div class="work"><ul class="chips" aria-label="State guides">${states.map((s) => `<li><a href="${s.href}">${s.name}<span>${s.status}</span></a></li>`).join('')}</ul></div>
  <div class="action"><a class="ts-button" href="illinois.html"><span>Start with Illinois</span></a></div>
</section>`,
    stateHero: () => `<header class="v-shero"><div class="wrap"><p class="crumb"><a href="index.html#states">States</a></p><h1 class="title">Illinois</h1><p class="v-dek">${glance.split('. ')[0]}.</p><p class="state-hero__meta">Content as of <time datetime="2026-12-17">December 17, 2026</time></p></div></header><div class="wrap v-facts">${facts}<nav aria-label="States" class="v-facts__map">${smallMap}</nav></div>`,
  },
};

const siteCss = fs.readFileSync(path.join(root, 'src/styles/site.css'), 'utf8');
const doc = (v, id, title, main) => links(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · School Finance Atlas · draft ${v.label}</title>
<link rel="stylesheet" href="font.css"><link rel="stylesheet" href="../site.css"><link rel="stylesheet" href="opening.css"><link rel="stylesheet" href="variant.css"></head>
<body class="v-${id}"><a class="skip" href="#main">Skip to content</a><p class="v-proposal">Design draft ${v.label}. Proposal, not the live site.</p>${v.header}<main id="main" tabindex="-1">${main}</main>${footer}</body></html>`);

fs.writeFileSync(path.join(here, 'site.css'), siteCss);
for (const [id, v] of Object.entries(V)) {
  const out = path.join(here, id);
  fs.mkdirSync(out, { recursive: true });
  for (const f of ['font.css', 'OFL.txt', 'opening.css']) fs.copyFileSync(path.join(root, '.taste-skill/start', v.font, f), path.join(out, f));
  fs.writeFileSync(path.join(out, 'index.html'), doc(v, id, 'Home', v.hero() + statesSec + howSec));
  fs.writeFileSync(path.join(out, 'illinois.html'), doc(v, id, 'Illinois', v.stateHero() + ilRest));
  if (!fs.existsSync(path.join(out, 'variant.css'))) fs.writeFileSync(path.join(out, 'variant.css'), '');
}
console.log('built', Object.keys(V).join(', '), '| states:', states.length, '| glance:', !!glance);
