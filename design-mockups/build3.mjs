// Round 3: three Taste-skill drafts (G Catalogue, H Stencil, I Track), serif-led after the owner picked F.
// Fonts come embedded from .taste-skill/start/<fit>/font.css (offline). Run: node design-mockups/build3.mjs
import fs from 'node:fs';
import path from 'node:path';
import * as X from './src/extract.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const start = path.join(here, '../.taste-skill/start');
const fontHead = '<link rel="stylesheet" href="font.css">';
const il = X.outline(X.ilPath);
const states = X.states;
const back = `<a class="v-back" href="index.html#states">All states</a>`;

const V = {
  'g-catalogue': {
    label: 'G · Catalogue', round: 'Taste, round 3', fit: 'catalogue-2', links: fontHead,
    home: () => `
<main id="main" tabindex="-1" class="v-cat">
  <aside class="v-spine" aria-label="About this atlas">
    <a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>
    <h1 id="hero-h">${X.headline}</h1>
    <p class="v-lede">${X.lede}</p>
    ${X.nav}
  </aside>
  <section id="states" class="v-shelf" aria-labelledby="states-h">
    <h2 id="states-h" class="v-margin">States · pilot set of five</h2>
    <ol>${states.map((s) => `<li class="${s.name === 'Illinois' ? 'is-lead' : ''}"><a href="${s.href}"><span class="v-shelf__ab" aria-hidden="true">${X.abbr[s.name]}</span><span class="v-shelf__name">${s.name}</span><span class="v-shelf__meta">${s.type ? `${s.type} · ` : ''}${s.status}</span></a></li>`).join('')}</ol>
    <div class="v-shelf__map">${X.bigMap}</div>
  </section>
</main>
${X.howSec('v-how--cat')}`,
    il: () => `
<div class="v-cat v-cat--state">
  <aside class="v-spine" aria-label="Illinois guide">
    <a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>
    <p class="v-margin">State guide</p>
    <h1>Illinois</h1>
    ${X.asOf}
    <nav class="v-index" aria-label="On this page"><ol>${X.sections.map((s) => `<li><a href="#${s.id}">${s.t}</a></li>`).join('')}</ol></nav>
    ${back}
  </aside>
  <main id="main" tabindex="-1" class="v-cat__body">
    <p class="v-dek">${X.first}</p>
    ${X.facts}
    ${X.ilRest}
  </main>
</div>
<script>
// Mark the section in view in the side index.
const idx = [...document.querySelectorAll('.v-index a')];
const io = new IntersectionObserver((es) => es.forEach((e) => { if (e.isIntersecting) idx.forEach((a) => a.toggleAttribute('aria-current', a.hash === '#' + e.target.id)); }), { rootMargin: '0px 0px -70% 0px' });
idx.forEach((a) => { const t = document.querySelector(a.hash); if (t) io.observe(t); });
</script>`,
  },
  'h-stencil': {
    label: 'H · Stencil', round: 'Taste, round 3', fit: 'stencil', links: fontHead,
    home: () => `
<header class="v-head"><a href="index.html#states">States</a><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a><a href="index.html#how">How to read this site</a></header>
<main id="main" tabindex="-1">
<section class="v-hero" aria-labelledby="hero-h">
  <h1 id="hero-h">${X.headline}</h1>
  <div class="v-hero__work">${X.bigMap}</div>
  <p class="v-lede">${X.lede}</p>
  <div class="v-action"><a class="v-button" href="illinois.html"><span>Read the Illinois guide</span></a></div>
</section>
<section id="states" class="v-list" aria-labelledby="states-h"><h2 id="states-h">States</h2>
<ul>${states.map((s) => `<li><a href="${s.href}"><span class="v-list__name">${s.name}</span><span class="v-list__meta">${s.type || ''}</span><span class="v-list__status">${s.status}</span></a></li>`).join('')}</ul></section>
${X.howSec('v-how--stencil')}
</main>`,
    il: () => `
<header class="v-head"><a href="index.html#states">States</a><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a><a href="index.html#how">How to read this site</a></header>
<main id="main" tabindex="-1">
<header class="v-shero">
  <div class="v-shero__words"><p class="crumb"><a href="index.html#states">States</a></p><h1>Illinois</h1><p class="v-dek">${X.first}</p>${X.asOf}</div>
  <svg class="v-shape" viewBox="${il.viewBox}" role="img" aria-label="Outline of Illinois"><path d="${il.d}"/></svg>
</header>
<div class="v-factsrow">${X.facts}</div>
${X.ilRest}
</main>`,
  },
  'i-track': {
    label: 'I · Track', round: 'Taste, round 3', fit: 'track', links: fontHead,
    home: () => `
<main id="main" tabindex="-1">
<section class="v-track" aria-labelledby="hero-h">
  <header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
  <h1 id="hero-h">${X.headline}</h1>
  <p class="v-lede">${X.lede}</p>
  <div class="v-frame" id="frame" aria-live="polite">
    <div class="v-frame__map">${X.bigMap}</div>
    <div class="v-frame__card">${states.map((s, i) => `<article class="v-card" data-ab="${X.abbr[s.name]}" ${s.name === 'Illinois' ? '' : 'hidden'}><p class="v-card__ab">${X.abbr[s.name]}</p><h2>${s.name}</h2><p>${s.type ? s.type : 'Formula type not yet recorded.'}</p><p class="v-card__status">Status: ${s.status}</p><a class="v-button" href="${s.href}"><span>Open the ${s.name} guide</span></a></article>`).join('')}</div>
  </div>
  <div id="states" class="v-strip" role="group" aria-label="Choose a state">${states.map((s) => `<button type="button" data-ab="${X.abbr[s.name]}" aria-pressed="${s.name === 'Illinois'}">${s.name}</button>`).join('')}</div>
</section>
${X.howSec('v-how--track')}
</main>
<script>
const btns = [...document.querySelectorAll('.v-strip button')], cards = [...document.querySelectorAll('.v-card')];
const pick = (ab) => {
  btns.forEach((b) => b.setAttribute('aria-pressed', b.dataset.ab === ab));
  cards.forEach((c) => (c.hidden = c.dataset.ab !== ab));
  document.querySelectorAll('.v-frame .usmap a.st').forEach((a) => a.classList.toggle('picked', a.getAttribute('aria-label').startsWith(ab + ':')));
};
btns.forEach((b) => b.addEventListener('click', () => pick(b.dataset.ab)));
pick('IL');
</script>`,
    il: () => {
      const start2017 = Math.max(0, X.timeline.findIndex((t) => t.year === '2017'));
      return `
<header class="v-head v-head--bar"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<section class="v-track v-track--state" aria-labelledby="il-h">
  <div class="v-track__name"><p class="crumb"><a href="index.html#states">States</a></p><h1 id="il-h">Illinois</h1>${X.asOf}</div>
  <p class="v-lede">${X.first}</p>
  <div class="v-frame v-frame--tl" aria-live="polite">
    ${X.timeline.map((t, i) => `<article class="v-ev" data-i="${i}" ${i === start2017 ? '' : 'hidden'}><p class="v-ev__year">${t.year}</p><p class="v-ev__text">${t.text}</p>${t.pop ? `<button type="button" class="v-ev__more" popovertarget="${t.pop}">Read more</button>` : ''}</article>`).join('')}
  </div>
  <div class="v-action"><button type="button" class="v-step" data-d="-1">Earlier</button><button type="button" class="v-step" data-d="1">Later</button></div>
  <div class="v-strip v-strip--years" role="group" aria-label="Reform history, ${X.timeline.length} entries">${X.timeline.map((t, i) => `<button type="button" data-i="${i}" aria-pressed="${i === start2017}">${t.year}</button>`).join('')}</div>
</section>
${X.ilRest.replace('<dl class="facts">', '<dl class="facts v-facts">')}
</main>
<script>
const evs = [...document.querySelectorAll('.v-ev')], ys = [...document.querySelectorAll('.v-strip--years button')];
let cur = evs.findIndex((e) => !e.hidden);
const go = (i) => { cur = Math.max(0, Math.min(evs.length - 1, i)); evs.forEach((e, k) => (e.hidden = k !== cur)); ys.forEach((b, k) => b.setAttribute('aria-pressed', k === cur)); };
ys.forEach((b) => b.addEventListener('click', () => go(+b.dataset.i)));
document.querySelectorAll('.v-step').forEach((b) => b.addEventListener('click', () => go(cur + +b.dataset.d)));
document.querySelector('.v-strip--years').addEventListener('keydown', (e) => { if (e.key === 'ArrowRight') { go(cur + 1); ys[cur].focus(); } if (e.key === 'ArrowLeft') { go(cur - 1); ys[cur].focus(); } });
</script>`;
    },
  },
};

for (const [id, v] of Object.entries(V)) {
  const out = X.write(here, id, v);
  for (const f of ['font.css', 'OFL.txt']) fs.copyFileSync(path.join(start, v.fit, f), path.join(out, f));
}
console.log('built', Object.keys(V).join(', '));
