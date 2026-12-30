import { defineConfig } from 'astro/config';

// REVIEW=1 builds the review copy: the same site with drafts shown, under /review/.
const review = process.env.REVIEW === '1';
const base = '/school-finance-atlas';

export default defineConfig({
  site: 'https://jdroseboom.github.io',
  base: review ? `${base}/review` : base,
  outDir: review ? './dist/review' : './dist',
});
