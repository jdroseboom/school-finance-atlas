// Builds US state shapes at build time from us-atlas (pre-projected Albers USA, 975x610).
// No map code ships to the browser: the page gets plain SVG paths.
import { feature, mesh } from 'topojson-client';
import { geoPath } from 'd3-geo';
import us from 'us-atlas/states-albers-10m.json' with { type: 'json' };

const path = geoPath();
const topo = us as any;
const fc = feature(topo, topo.objects.states) as any;

export const slugOf = (name: string) => name.toLowerCase().replace(/[^a-z]+/g, '-');

export const mapStates = fc.features
  .map((f: any) => ({
    name: f.properties.name as string,
    slug: slugOf(f.properties.name),
    d: path(f) ?? '',
    centroid: path.centroid(f) as [number, number],
    area: path.area(f),
  }))
  .sort((a: any, b: any) => a.name.localeCompare(b.name));

export const borders = path(mesh(topo, topo.objects.states, (a: any, b: any) => a !== b)) ?? '';
export const VIEWBOX = '0 0 975 610';
