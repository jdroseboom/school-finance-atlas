// Round 4: three UI/UX Pro Max drafts (J Scholarly Swiss, K Exhibition, L Reference Desk).
// History: draft J became the real site on 2026-12-30 (src/). This script still runs from the saved snapshots in src/*.raw.html.
// Run: node design-mockups/build4.mjs
import path from 'node:path';
import * as X from './src/extract.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const S = X.states;
const citeFor = (name, slug, date, kind = 'states') => `School Finance Atlas, “${name},” content as of ${date}, jdroseboom.github.io&#47;school-finance-atlas&#47;${kind}&#47;${slug}&#47;.`;
const citeBox = (text) => `<details class="v-cite"><summary>Cite this page</summary><p class="v-cite__text">${text}</p></details>`;
const cite = citeFor('Illinois', 'illinois', X.asOf.replace(/<[^>]+>/g, '').replace('Content as of ', ''));
const WA = X.statePage('wa.raw.html');
const NJ = X.statePage('nj.raw.html');
const FL = X.statePage('fl.raw.html');
const TX = X.statePage('tx.raw.html');
const CA = X.statePage('ca.raw.html');
const KS = X.statePage('ks.raw.html');
const NY = X.statePage('ny.raw.html');
const NC = X.statePage('nc.raw.html');
const HI = X.statePage('hi.raw.html');
const MI = X.statePage('mi.raw.html');
const OH = X.statePage('oh.raw.html');
const MT = X.statePage('mt.raw.html');
const PA = X.statePage('pa.raw.html');
const AL = X.statePage('al.raw.html');
const CO = X.statePage('co.raw.html');
const WI = X.statePage('wi.raw.html');
const MA = X.statePage('ma.raw.html');
const IN = X.statePage('in.raw.html');
const FR = X.statePage('fr.raw.html', { method: 'how-the-money-is-allocated', map: '<figure class="frmap"' });
const ukPage = (file) => X.statePage(file, { method: 'how-the-money-is-allocated', map: '<figure class="frmap frmap--uk"' });
const UK = ukPage('uk.raw.html');
const NATIONS = [['england', 'England', ukPage('en.raw.html')], ['scotland', 'Scotland', ukPage('sc.raw.html')], ['wales', 'Wales', ukPage('wl.raw.html')], ['northern-ireland', 'Northern Ireland', ukPage('ni.raw.html')]];
const jArticle = (name, P, rest, kind = 'states', parent = '') => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<header class="v-grid v-art">
  <p class="v-kicker"><a href="index.html#${kind}">${kind === 'states' ? 'State' : 'International'} guides</a> / ${parent}${name}</p>
  <h1>${name}</h1>
  <p class="v-art__sub">${P.first}</p>
  <aside class="v-meta" aria-label="About this page">
    ${P.asOf}
    <dl>${P.factList.map((f) => `<div><dt>${f.dt}</dt><dd>${f.dd}</dd></div>`).join('')}</dl>
  </aside>
  <div class="v-art__map">${P.smallMap}</div>
  ${citeBox(citeFor(name, name.toLowerCase().replaceAll(' ', '-'), P.date, kind))}
</header>
${rest}
</main>`;


// Percent of Adequacy graphic for J (UI/UX Pro Max chart guidance: performance vs target -> bullet chart;
// direct labels and patterns, not colour alone; text alternative). Districts are illustrative, as in the page text.
const MAX = 120; const w = (v) => `${(v / MAX) * 100}%`;
const bar = (name, parts, total) => `
  <div class="v-bul">
    <p class="v-bul__name">${name}</p><p class="v-bul__value"><strong>${total}%</strong> of adequacy</p>
    <div class="v-bul__track" aria-hidden="true">
      <span class="v-bul__band v-bul__band--low" style="width:${w(90)}"></span><span class="v-bul__band v-bul__band--mid" style="width:${w(10)}"></span><span class="v-bul__band v-bul__band--high" style="width:${w(20)}"></span>
      <span class="v-bul__fill">${parts.map(([k, v]) => `<span class="seg seg--${k}" style="width:${w(v)}"></span>`).join('')}</span>
      <span class="v-bul__target" style="left:${w(100)}"></span>
      ${total < 100 ? `<span class="v-bul__gap" style="left:${w(total)};width:${w(100 - total)}"><span>gap to target</span></span>` : ''}
    </div>
  </div>`;
const paGraphic = `<figure class="diagram v-pa" aria-labelledby="ebf-eq-cap">
  <p class="visually-hidden">Percent of Adequacy equals Local Capacity plus Base Funding Minimum plus CPPRT revenue, divided by the Adequacy Target.</p>
  <div class="v-frac" aria-hidden="true">
    <span class="v-frac__body">
      <span class="v-frac__num"><span class="row"><span class="op"></span><span class="k k--lc">Local Capacity</span></span><span class="row"><span class="op">+</span><span class="k k--bfm">Base Funding Minimum</span></span><span class="row"><span class="op">+</span><span class="k k--cp">CPPRT revenue</span></span></span>
      <span class="v-frac__den"><span class="k k--at">Adequacy Target</span></span>
    </span>
    <span class="v-frac__eq">=</span><span class="v-frac__lhs">Percent of<br>Adequacy</span>
    <span class="v-frac__notes"><span class="n1">What the district already has</span><span class="n2">What the formula says it needs</span></span>
  </div>
  
  <div class="v-bullets">
    <p class="visually-hidden">Two illustrative districts. One is at 70 percent of adequacy: what it has fills 70 percent of the bar, short of the Adequacy Target. One is at 100 percent: what it has reaches the target. The background shows the tiers: below 90 percent, Tiers 1 and 2; 90 to 100 percent, Tier 3; at or above 100 percent, Tier 4.</p>
    
    ${bar('A district at 70%', [['lc', 46], ['bfm', 20], ['cp', 4]], 70)}
    ${bar('A district at 100%', [['lc', 62], ['bfm', 32], ['cp', 6]], 100)}
    <div class="v-bul__axis" aria-hidden="true"><span style="left:0">0</span><span style="left:${w(90)}">90%</span><span style="left:${w(100)}">100% = Adequacy Target</span></div>
    <ul class="v-legend" aria-hidden="true"><li><span class="sw seg--lc"></span>Local Capacity</li><li><span class="sw seg--bfm"></span>Base Funding Minimum</li><li><span class="sw seg--cp"></span>CPPRT revenue</li><li><span class="sw sw--target"></span>Adequacy Target</li></ul>
    <ul class="v-legend v-legend--bands" aria-hidden="true"><li><span class="sw sw--b1"></span>Below 90%: Tiers 1–2</li><li><span class="sw sw--b2"></span>90–100%: Tier 3</li><li><span class="sw sw--b3"></span>100% and up: Tier 4</li></ul>
  </div>
  <figcaption id="ebf-eq-cap">What a district already has, divided by what the formula says it needs (18-8.15(f)). The two districts are illustrations, not real districts, and the split among the three parts is not to scale. Tier lines follow 18-8.15(g)(3); the Tier 1 cutoff moves each year and is not shown.</figcaption>
</figure>`;

const V = {
  'j-scholarly-swiss': {
    label: 'J · Scholarly Swiss', round: 'UI/UX Pro Max, round 4', pages: ['washington', 'new-jersey', 'florida', 'texas', 'california', 'kansas', 'new-york', 'north-carolina', 'hawaii', 'michigan', 'ohio', 'montana', 'pennsylvania', 'alabama', 'colorado', 'wisconsin', 'massachusetts', 'indiana'],
    more: {
      washington: { title: 'Washington', inner: () => jArticle('Washington', WA, WA.rest) },
      'new-jersey': { title: 'New Jersey', inner: () => jArticle('New Jersey', NJ, NJ.rest) },
      florida: { title: 'Florida', inner: () => jArticle('Florida', FL, FL.rest) },
      texas: { title: 'Texas', inner: () => jArticle('Texas', TX, TX.rest) },
      california: { title: 'California', inner: () => jArticle('California', CA, CA.rest) },
      kansas: { title: 'Kansas', inner: () => jArticle('Kansas', KS, KS.rest) },
      'new-york': { title: 'New York', inner: () => jArticle('New York', NY, NY.rest) },
      'north-carolina': { title: 'North Carolina', inner: () => jArticle('North Carolina', NC, NC.rest) },
      hawaii: { title: 'Hawaii', inner: () => jArticle('Hawaii', HI, HI.rest) },
      michigan: { title: 'Michigan', inner: () => jArticle('Michigan', MI, MI.rest) },
      ohio: { title: 'Ohio', inner: () => jArticle('Ohio', OH, OH.rest) },
      montana: { title: 'Montana', inner: () => jArticle('Montana', MT, MT.rest) },
      pennsylvania: { title: 'Pennsylvania', inner: () => jArticle('Pennsylvania', PA, PA.rest) },
      alabama: { title: 'Alabama', inner: () => jArticle('Alabama', AL, AL.rest) },
      colorado: { title: 'Colorado', inner: () => jArticle('Colorado', CO, CO.rest) },
      wisconsin: { title: 'Wisconsin', inner: () => jArticle('Wisconsin', WI, WI.rest) },
      massachusetts: { title: 'Massachusetts', inner: () => jArticle('Massachusetts', MA, MA.rest) },
      indiana: { title: 'Indiana', inner: () => jArticle('Indiana', IN, IN.rest) },
      france: { title: 'France', inner: () => jArticle('France', FR, FR.rest, 'countries') },
      'united-kingdom': { title: 'United Kingdom', inner: () => jArticle('United Kingdom', UK, UK.rest, 'countries') },
      ...Object.fromEntries(NATIONS.map(([slug, name, P]) => [slug, { title: name, inner: () => jArticle(name, P, P.rest, 'countries', '<a href="united-kingdom.html">United Kingdom</a> / ') }])),
    },
    fonts: 'family=Crimson+Pro:ital,wght@0,400;0,600;1,400&family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400',
    home: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<section class="v-grid v-hero" aria-labelledby="hero-h">
  <p class="v-kicker">A reference on the law of school funding</p>
  <h1 id="hero-h">${X.headline}</h1>
  <p class="v-lede">${X.lede}</p>
  <div class="v-hero__map">${X.bigMap}
    <div class="v-drops">
      <details class="v-drop" id="states" name="guides"><summary>State Guides</summary><ul>${S.map((s) => `<li><a href="${s.href}">${s.name}</a></li>`).join('')}</ul></details>
      <details class="v-drop" id="countries" name="guides"><summary>International Guides</summary><ul><li><a href="france.html">France</a></li><li><a href="united-kingdom.html">United Kingdom</a><ul>${NATIONS.map(([slug, name]) => `<li><a href="${slug}.html">${name}</a></li>`).join('')}</ul></li></ul></details>
    </div>
    ${citeBox('School Finance Atlas, jdroseboom.github.io&#47;school-finance-atlas&#47;, accessed [date].')}
  </div>
</section>
${X.basicsSec('v-grid')}
${X.howSec('v-grid v-how--swiss')}
</main>
<script>
// Links to #states or #countries open that menu. Escape, or a click elsewhere, closes it.
const drops = [...document.querySelectorAll('.v-drop')];
const openFor = (hash) => { const d = drops.find((x) => '#' + x.id === hash); if (d) d.open = true; };
openFor(location.hash);
addEventListener('hashchange', () => openFor(location.hash));
document.addEventListener('click', (e) => {
  const a = e.target.closest('a[href*="#"]');
  drops.forEach((d) => { if (!d.contains(e.target)) d.open = false; });
  if (a) openFor(a.hash);
});
document.addEventListener('keydown', (e) => {
  const d = e.key === 'Escape' && drops.find((x) => x.open);
  if (d) { d.open = false; d.querySelector('summary').focus(); }
});
</script>`,
    il: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<header class="v-grid v-art">
  <p class="v-kicker"><a href="index.html#states">State guides</a> / Illinois</p>
  <h1>Illinois</h1>
  <p class="v-art__sub">${X.first}</p>
  <aside class="v-meta" aria-label="About this page">
    ${X.asOf}
    <dl>${X.factList.map((f) => `<div><dt>${f.dt}</dt><dd>${f.dd}</dd></div>`).join('')}</dl>
  </aside>
  <div class="v-art__map">${X.smallMap}</div>
  ${citeBox(cite)}
</header>
${X.ilRest.replace(/<figure class="diagram" aria-labelledby="ebf-eq-cap">[\s\S]*?<\/figure>/, paGraphic)}
</main>`,
  },
  'k-exhibition': {
    label: 'K · Exhibition', round: 'UI/UX Pro Max, round 4',
    fonts: 'family=Libre+Bodoni:ital,wght@0,400;0,600;0,700;1,400&family=Public+Sans:wght@400;500;600;700',
    home: () => `
<div class="v-progress" aria-hidden="true"></div>
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<section class="v-hook" aria-labelledby="hero-h">
  <h1 id="hero-h">${X.headline}</h1>
  <p class="v-lede">${X.lede}</p>
</section>
<section class="v-chapter v-chapter--1" aria-labelledby="c1"><p class="v-chapter__n">Each guide, part one</p><h2 id="c1">The formula</h2><p>How the state's funding formula works, in plain language, step by step, before any figure.</p></section>
<section class="v-chapter v-chapter--2" aria-labelledby="c2"><p class="v-chapter__n">Part two</p><h2 id="c2">The statute</h2><p>The law that enacts the formula, with a link to the bill or code section.</p></section>
<section class="v-chapter v-chapter--3" aria-labelledby="c3"><p class="v-chapter__n">Part three</p><h2 id="c3">The history and the cases</h2><p>A short history of reform in the state, and the court cases that shaped it.</p></section>
<section id="states" class="v-wall" aria-labelledby="states-h">
  <h2 id="states-h">On view: five states</h2>
  <div class="v-wall__map">${X.bigMap}</div>
  <ul>${S.map((s) => `<li><a href="${s.href}"><span class="v-wall__name">${s.name}</span><span class="v-wall__label">${s.type ? `${s.type}. ` : ''}Status: ${s.status}.</span></a></li>`).join('')}</ul>
</section>
${X.howSec('v-how--k')}
</main>`,
    il: () => `
<div class="v-progress" aria-hidden="true"></div>
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<header class="v-hook v-hook--state">
  <p class="crumb"><a href="index.html#states">States</a></p>
  <h1>Illinois</h1>
  <p class="v-lede">${X.first}</p>
  ${X.asOf}
</header>
<div class="v-plaque">${X.facts}<nav aria-label="States">${X.smallMap}</nav></div>
${X.ilRest}
</main>`,
  },
  'l-reference-desk': {
    label: 'L · Reference Desk', round: 'UI/UX Pro Max, round 4',
    fonts: 'family=Atkinson+Hyperlegible:ital,wght@0,400;0,700;1,400',
    home: () => {
      const entries = [
        ...S.map((s) => ({ t: s.name, k: 'State guide', d: s.type ? `${s.type} · ${s.status}` : s.status, h: s.href })),
        ...X.sections.map((s) => ({ t: s.t, k: 'Illinois', d: 'Section of the Illinois guide', h: `illinois.html#${s.id}` })),
        ...X.timeline.map((e) => ({ t: `${e.year}: ${e.text.split(':')[0].slice(0, 70)}`, k: 'Illinois history', d: e.text.slice(0, 140), h: 'illinois.html#reform-history' })),
      ];
      return `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<main id="main" tabindex="-1">
<section class="v-hero" aria-labelledby="hero-h">
  <h1 id="hero-h">${X.headline}</h1>
  <p class="v-lede">${X.lede}</p>
  <form class="v-search" role="search" onsubmit="return false">
    <label for="q">Search the atlas</label>
    <div class="v-search__row"><input id="q" type="search" autocomplete="off" placeholder="A state, a case name, a year" aria-describedby="q-help q-count"><span id="q-count" class="v-search__count" aria-live="polite"></span></div>
    <p id="q-help" class="v-search__help">Searches state names, the sections of each guide and the Illinois reform history.</p>
  </form>
  <ul id="results" class="v-results" hidden>${entries.map((e) => `<li><a href="${e.h}"><span class="v-results__k">${e.k}</span><span class="v-results__t">${e.t}</span><span class="v-results__d">${e.d}</span></a></li>`).join('')}</ul>
</section>
<section id="states" class="v-cats" aria-labelledby="states-h">
  <h2 id="states-h">Browse by state</h2>
  <ul>${S.map((s) => `<li><a href="${s.href}"><span class="v-cats__ab" aria-hidden="true">${X.abbr[s.name]}</span><span class="v-cats__name">${s.name}</span><span class="v-cats__meta">${s.type || 'Formula type not yet recorded'}</span><span class="v-badge v-badge--${s.status}">${s.status}</span></a></li>`).join('')}</ul>
  <div class="v-cats__map">${X.bigMap}</div>
</section>
<section class="v-cats v-topics" aria-labelledby="topics-h">
  <h2 id="topics-h">Browse by topic (Illinois)</h2>
  <ul>${X.sections.filter((s) => s.id !== 'sources').map((s) => `<li><a href="illinois.html#${s.id}"><span class="v-cats__name">${s.t}</span></a></li>`).join('')}</ul>
</section>
${X.howSec('v-how--l')}
</main>
<script>
const q = document.getElementById('q'), list = document.getElementById('results'), items = [...list.children], count = document.getElementById('q-count');
q.addEventListener('input', () => {
  const v = q.value.trim().toLowerCase();
  let n = 0;
  items.forEach((li) => { const hit = v.length > 1 && li.textContent.toLowerCase().includes(v); li.hidden = !hit; if (hit) n++; });
  list.hidden = v.length < 2;
  count.textContent = v.length < 2 ? '' : n === 1 ? '1 result' : n + ' results';
});
</script>`;
    },
    il: () => `
<header class="v-head"><a class="v-brand" href="index.html" rel="home">School Finance Atlas</a>${X.nav}</header>
<div class="v-docs">
  <nav class="v-tree" aria-label="All guides">
    <p class="v-tree__h">State guides</p>
    <ul>${S.map((s) => `<li><a href="${s.href}" ${s.name === 'Illinois' ? 'aria-current="page"' : ''}>${s.name}</a>${s.name === 'Illinois' ? `<ul>${X.sections.map((x) => `<li><a href="#${x.id}">${x.t}</a></li>`).join('')}</ul>` : ''}</li>`).join('')}</ul>
  </nav>
  <main id="main" tabindex="-1" class="v-docs__main">
    <nav class="v-crumbs" aria-label="Breadcrumb"><ol><li><a href="index.html">Home</a></li><li><a href="index.html#states">States</a></li><li aria-current="page">Illinois</li></ol></nav>
    <header class="v-docs__head"><h1>Illinois</h1><p class="v-verified"><span class="v-badge v-badge--in-review">in-review</span> Content as of <time datetime="2026-12-17">December 17, 2026</time></p><p class="v-lede">${X.first}</p></header>
    ${X.facts}
    ${X.ilRest}
  </main>
</div>`,
  },
};

for (const [id, v] of Object.entries(V)) X.write(here, id, v);
console.log('built', Object.keys(V).join(', '));
