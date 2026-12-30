// Shared extraction of real page content from the dev-server snapshots (src/*.raw.html).
import fs from 'node:fs';
import path from 'node:path';
import { body } from './clean.mjs';

const here = path.dirname(new URL(import.meta.url).pathname);
const home = body(path.join(here, 'home.raw.html'));
const il = body(path.join(here, 'il.raw.html'));
const cut = (h, a, b) => { const i = h.indexOf(a); const j = b ? h.indexOf(b, i) : h.length; return h.slice(i, j); };

// A sentence ends before a capital letter, so citations such as "K.S.A. 72-5131" are not cut off.
const sentenceEnd = /\. (?=[A-Z])/;

export const links = (h, pages = []) => pages.reduce((a, st) => a.replaceAll(`/school-finance-atlas/states/${st}/`, `${st}.html`), h)
  .replace(/\/school-finance-atlas\/countries\/([a-z-]+)\//g, '$1.html')
  .replace(/href="\.\.\/([a-z-]+)\//g, 'href="$1.html')
  .replaceAll('/school-finance-atlas/states/illinois/', 'illinois.html')
  .replace(/\/school-finance-atlas\/states\/[a-z-]+\//g, '#draft')
  .replaceAll('/school-finance-atlas/#', 'index.html#')
  .replaceAll('/school-finance-atlas/', 'index.html');

export const bigMap = cut(home, '<figure class="usmap"', '</figure>') + '</figure>';
export const smallMap = cut(il, '<figure class="usmap usmap--compact"', '</figure>') + '</figure>';
const statesSec = cut(home, '<section id="states"', '<section id="how"');
export const howItems = [...cut(home, '<ul class="cards">', '</ul>').matchAll(/<li><h3>(.*?)<\/h3><p>(.*?)<\/p><\/li>/g)].map(([, h, p]) => ({ h, p }));
export const ilRest = cut(il, '<div class="toc-bar"', '</main>');
export const footer = cut(home, '<footer');
export const facts = cut(il, '<dl class="facts">', '</dl>') + '</dl>';
export const factList = [...facts.matchAll(/<div><dt>(.*?)<\/dt><dd>(.*?)<\/dd><\/div>/g)].map(([, dt, dd]) => ({ dt, dd }));
export const glance = (cut(il, '<h2 id="at-a-glance">', '<h2 id="how-the-formula-works">').match(/<p>([\s\S]*?)<\/p>/) || [])[1];
export const first = glance.split(sentenceEnd)[0] + '.';
export const states = [...statesSec.matchAll(/<a href="([^"]+)"><span class="state-list__name">([^<]+)<\/span>(?:<span class="state-list__type">([^<]+)<\/span>)?<span class="tag">([^<]+)<\/span>/g)]
  .map(([, href, name, type, status]) => ({ href, name, type, status }));
export const abbr = { Alabama: 'AL', California: 'CA', Colorado: 'CO', Florida: 'FL', Hawaii: 'HI', Illinois: 'IL', Indiana: 'IN', Kansas: 'KS', Massachusetts: 'MA', Michigan: 'MI', Montana: 'MT', 'New Jersey': 'NJ', 'New York': 'NY', 'North Carolina': 'NC', Ohio: 'OH', Pennsylvania: 'PA', Texas: 'TX', Washington: 'WA', Wisconsin: 'WI' };
export const lede = 'Plain-language guides to how each state pays for its public schools: the funding formula, the statute that enacts it, the reform history, and the court cases that shaped it.';
export const headline = 'The law behind school funding, state by state.';
const asOfOf = (h) => { const m = h.match(/<time datetime="([\d-]+)">([^<]+)<\/time>/); return `<p class="v-asof">Content as of <time datetime="${m[1]}">${m[2]}</time></p>`; };
export const asOf = asOfOf(il);
export const basicsSec = (cls = '') => cut(home, '<section id="basics"', '</section>').replace('class="wrap section basics"', `class="v-basics ${cls}"`) + '</section>';
export const nav = `<nav aria-label="Site"><a href="index.html#states">States</a><a href="index.html#how">How to read this site</a></nav>`;
export const howSec = (cls = '') => `<section id="how" class="v-how ${cls}" aria-labelledby="how-h"><h2 id="how-h">How to read this site</h2><ul>${howItems.map((i) => `<li><h3>${i.h}</h3><p>${i.p}</p></li>`).join('')}</ul></section>`;

// Section headings of the Illinois body, for variants that show a contents rail.
export const sections = [...ilRest.matchAll(/<h2 id="([^"]+)">(.*?)<\/h2>/g)].map(([, id, t]) => ({ id, t: t.replace(/<[^>]+>/g, '') })).filter((s) => s.id !== 'oq-h');
// Timeline years and events, as rendered (for variants that show a year strip).
export const years = [...ilRest.matchAll(/<span class="tl__year">(\d{4})<\/span>/g)].map(([, y]) => y);
export const caseCount = (ilRest.match(/class="case-list__btn"/g) || []).length;

export function page({ id, label, round, fonts, links: extraHead = '', title, inner, pages = [] }) {
  const fontLink = fonts ? `<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link rel="stylesheet" href="https://fonts.googleapis.com/css2?${fonts}&display=swap">` : '';
  return links(`<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${title} · School Finance Atlas · draft ${label}</title>
${fontLink}${extraHead}<link rel="stylesheet" href="../site.css"><link rel="stylesheet" href="variant.css"></head>
<body class="v-${id}"><a class="skip" href="#main">Skip to content</a><p class="v-proposal">Design draft ${label} (${round}). Proposal, not the live site.</p>${inner}${footer}</body></html>`, pages);
}

export function write(dir, id, v) {
  const out = path.join(dir, id);
  fs.mkdirSync(out, { recursive: true });
  fs.writeFileSync(path.join(out, 'index.html'), page({ id, ...v, title: 'Home', inner: v.home() }));
  fs.writeFileSync(path.join(out, 'illinois.html'), page({ id, ...v, title: 'Illinois', inner: v.il() }));
  for (const [st, fn] of Object.entries(v.more || {})) fs.writeFileSync(path.join(out, `${st}.html`), page({ id, ...v, title: fn.title, inner: fn.inner() }));
  if (!fs.existsSync(path.join(out, 'variant.css'))) fs.writeFileSync(path.join(out, 'variant.css'), '');
  return out;
}

// Illinois outline as a standalone SVG path, with its bounding box (map projection units).
export const ilPath = (smallMap.match(/class="st on current"[^>]*><path d="([^"]+)"/) || [])[1];
export function outline(d, pad = 4) {
  const n = d.match(/-?\d+(\.\d+)?/g).map(Number);
  const xs = n.filter((_, i) => i % 2 === 0), ys = n.filter((_, i) => i % 2 === 1);
  const x0 = Math.min(...xs) - pad, y0 = Math.min(...ys) - pad;
  return { viewBox: `${x0.toFixed(1)} ${y0.toFixed(1)} ${(Math.max(...xs) - x0 + pad).toFixed(1)} ${(Math.max(...ys) - y0 + pad).toFixed(1)}`, d };
}
// Timeline entries as rendered: year label, plain event text, and the pop-up id if the entry has one.
const strip = (s) => s.replace(/<span class="visually-hidden">.*?<\/span>/g, '').replace(/<a [^>]*class="src-link"[^>]*>.*?<\/a>/g, '').replace(/<span class="tl__more"[^>]*>.*?<\/span>/g, '').replace(/<[^>]+>/g, '').replace(/\s+/g, ' ').trim();
export const timeline = [...ilRest.matchAll(/<li class="tl__item[^"]*"><span class="tl__year">(.*?)<\/span>(?:<p class="tl__event">([\s\S]*?)<\/p>|<button type="button" class="tl__btn" popovertarget="([^"]+)">([\s\S]*?)<\/button>)/g)]
  .map(([, year, p, pop, btn]) => ({ year, text: strip(p || btn), pop: pop || null }));

// Any page snapshot (src/<abbr>.raw.html), for drafts that render more than Illinois.
// Country pages have their own second heading and their own map.
export function statePage(file, { method = 'how-the-formula-works', map = '<figure class="usmap usmap--compact"' } = {}) {
  const h = body(path.join(here, file));
  const rest = cut(h, '<div class="toc-bar"', '</main>');
  const facts = cut(h, '<dl class="facts">', '</dl>') + '</dl>';
  const g = (cut(h, '<h2 id="at-a-glance">', `<h2 id="${method}">`).match(/<p>([\s\S]*?)<\/p>/) || [])[1];
  const t = h.match(/<time datetime="([\d-]+)">([^<]+)<\/time>/);
  return {
    rest, facts,
    factList: [...facts.matchAll(/<div><dt>(.*?)<\/dt><dd>(.*?)<\/dd><\/div>/g)].map(([, dt, dd]) => ({ dt, dd })),
    first: g.split(sentenceEnd)[0] + '.',
    smallMap: cut(h, map, '</figure>') + '</figure>',
    asOf: asOfOf(h), date: t[2], status: (h.match(/Status: ([a-z-]+)\./) || [])[1],
  };
}
