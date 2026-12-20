// Builds the France map at build time: 13 mainland régions (with Corse) in Lambert-93, 5 overseas régions as insets.
// Boundaries: "Contours administratifs" (data.gouv.fr), from IGN ADMIN EXPRESS, ODbL 1.0. The credit must stay on the page.
// No map code ships to the browser: the page gets plain SVG paths.
import { geoArea, geoConicConformal, geoMercator, geoPath } from 'd3-geo';
import regions from './data/france-regions.json' with { type: 'json' };

const W = 720, H = 560, INSET = 104, GAP = 6, SIDE = 120;
// d3-geo reads a ring wound the GeoJSON way as "everything but this shape", so turn those around.
const rewind = (f: any) => {
  const polys = f.geometry.type === 'Polygon' ? [f.geometry.coordinates] : f.geometry.coordinates;
  const fixed = polys.map((p: any) => (geoArea({ type: 'Polygon', coordinates: p } as any) > 2 * Math.PI ? p.map((r: any) => [...r].reverse()) : p));
  return { ...f, geometry: { type: 'MultiPolygon', coordinates: fixed } };
};
const all = (regions as any).features.map(rewind);
const OVERSEAS = ['01', '02', '03', '04', '06'];
const mainland = { type: 'FeatureCollection', features: all.filter((f: any) => !OVERSEAS.includes(f.properties.code)) } as any;

const main = geoPath(geoConicConformal().parallels([44, 49]).rotate([-3, 0]).fitExtent([[SIDE, 4], [W - 4, H - 4]], mainland));
export const mainlandPaths = mainland.features.map((f: any) => ({ name: f.properties.nom as string, d: main(f) ?? '' }));

export const insets = OVERSEAS.map((code, i) => {
  const f = all.find((x: any) => x.properties.code === code);
  const y = 4 + i * (INSET + GAP), pad = 14;
  const p = geoPath(geoMercator().fitExtent([[4 + pad, y + pad], [4 + INSET - pad, y + INSET - pad]], f));
  return { name: f.properties.nom as string, d: p(f) ?? '', x: 4, y, size: INSET };
});
export const VIEWBOX = `0 0 ${W} ${H}`;
