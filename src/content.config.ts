import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const url = z.union([z.string().url(), z.literal('')]);

// Fields every page has. States and countries add their own identity fields.
const pageFields = {
  status: z.enum(['draft', 'in-review', 'published']),
  as_of: z.coerce.date(),
  reviewed_by: z.string().default(''),
  formula_type: z.string().default(''),
  enacting_statute: z.object({
    name: z.string().default(''),
    citation: z.string().default(''),
    url: url.default(''),
  }),
  current_code_citation: z.string().default(''),
  key_cases: z
    .array(
      z.object({
        name: z.string(),
        court: z.string(),
        short_name: z.string().default(''), // how the page refers to the case, e.g. "Edgar"
        year: z.number().int(),
        holding_summary: z.string(),
        detail: z.string().default(''), // pop-up text; inline Markdown (links, bold, italics)
        funding_effect: z.string(),
        url: url,
      }),
    )
    .default([]),
  timeline: z
    .array(
      z.object({
        year: z.union([z.number().int(), z.string()]), // a year, or a label such as "Before 2017"
        event: z.string(),
        detail: z.string().default(''), // pop-up text; inline Markdown
        case: z.string().default(''), // a key case's short_name: opens that case, whatever the year
        source_url: url,
      }),
    )
    .default([]),
  sources: z
    .array(z.object({ title: z.string(), url: z.string().url(), accessed: z.coerce.date() }))
    .default([]),
  open_questions: z.array(z.string()).default([]),
};

// Only a human reviewer can clear a page for publication.
const reviewedIfPublished = (d: { status: string; reviewed_by: string }) =>
  d.status !== 'published' || d.reviewed_by.trim() !== '';
const reviewRule = { message: 'A published page needs a human reviewer in reviewed_by.', path: ['reviewed_by'] };

const states = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/states' }),
  schema: z
    .object({
      state: z.string().min(1),
      abbreviation: z.string().length(2),
      second_statute: z.object({ name: z.string(), citation: z.string().default(''), url }).optional(), // for a state with two main formulas
      shanker_profile_url: url.default(''),
      ...pageFields,
    })
    .refine(reviewedIfPublished, reviewRule),
});

const countries = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/countries' }),
  schema: z.object({ country: z.string().min(1), description: z.string().default(''), ...pageFields }).refine(reviewedIfPublished, reviewRule),
});

// Short homepage sections, one file each: one or two paragraphs, with sources linked in the text.
const concepts = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/concepts' }),
  schema: z
    .object({ title: z.string().min(1), order: z.number(), status: pageFields.status, as_of: pageFields.as_of, reviewed_by: pageFields.reviewed_by })
    .refine(reviewedIfPublished, reviewRule),
});

export const collections = { states, countries, concepts };
