import { defineConfig } from 'astro/config';

// REVIEW=1 builds the review copy: the same site with drafts shown, under /review/.
const review = process.env.REVIEW === '1';

export default defineConfig({
  site: 'https://schoolfinanceatlas.org',
  base: review ? '/review' : '/',
  outDir: review ? './dist/review' : './dist',
});
