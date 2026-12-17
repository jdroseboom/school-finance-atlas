import { getCollection } from 'astro:content';

/** Production shows only published pages; local dev shows drafts for review. */
export async function visibleStates() {
  const all = await getCollection('states');
  const list = import.meta.env.DEV ? all : all.filter((s) => s.data.status === 'published');
  return list.sort((a, b) => a.data.state.localeCompare(b.data.state));
}

export const fmtDate = (d: Date) =>
  d.toLocaleDateString('en-US', { year: 'numeric', month: 'long', day: 'numeric', timeZone: 'UTC' });

export const href = (path: string) => `${import.meta.env.BASE_URL.replace(/\/$/, '')}/${path.replace(/^\//, '')}`;
