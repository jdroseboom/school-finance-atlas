// Builds the United Kingdom map at build time: the four nations, drawn to one scale, with labels set in the sea.
// Boundaries: ONS "Countries (December 2025) Boundaries UK BUC", Open Government Licence v3.0. The credit must stay on the page.
// No map code ships to the browser: the page gets plain SVG paths.
import { geoArea, geoConicConformal, geoPath } from 'd3-geo';
import nations from './data/uk-nations.json' with { type: 'json' };

const W = 560, H = 760;
// d3-geo reads a ring wound the GeoJSON way as "everything but this shape", so turn those around.
const rewind = (f: any) => ({ ...f, geometry: { ...f.geometry, coordinates: f.geometry.coordinates.map((p: any) =>
  (geoArea({ type: 'Polygon', coordinates: p } as any) > 2 * Math.PI ? p.map((r: any) => [...r].reverse()) : p)) } });
const features = (nations as any).features.map(rewind);
const projection = geoConicConformal().parallels([51, 58]).rotate([3, 0]).fitExtent([[4, 4], [W - 4, H - 4]], { type: 'FeatureCollection', features } as any);
const path = geoPath(projection).digits(1);

export const nationPaths = features.map((f: any) => ({ name: f.properties.name as string, d: path(f) ?? '' }));

const at = (lon: number, lat: number) => { const [x, y] = projection([lon, lat])!; return { x: Math.round(x), y: Math.round(y) }; };
export const labels = [
  { lines: ['Scotland'], anchor: 'start', ...at(-1.6, 56.7) },
  { lines: ['England'], anchor: 'start', ...at(0.3, 54.1) },
  { lines: ['Wales'], anchor: 'end', ...at(-5.1, 52.3) },
  { lines: ['Northern', 'Ireland'], anchor: 'middle', ...at(-6.9, 53.6) },
];
export const VIEWBOX = `0 0 ${W} ${H}`;
