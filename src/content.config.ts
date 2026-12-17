import { defineCollection } from 'astro:content';
import { glob } from 'astro/loaders';
import { z } from 'astro/zod';

const url = z.union([z.string().url(), z.literal('')]);

const states = defineCollection({
  loader: glob({ pattern: '*.md', base: './src/content/states' }),
  schema: z
    .object({
      state: z.string().min(1),
      abbreviation: z.string().length(2),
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
      shanker_profile_url: url.default(''),
      key_cases: z
        .array(
          z.object({
            name: z.string(),
            court: z.string(),
            year: z.number().int(),
            holding_summary: z.string(),
            funding_effect: z.string(),
            url: url,
          }),
        )
        .default([]),
      timeline: z
        .array(z.object({ year: z.number().int(), event: z.string(), source_url: url }))
        .default([]),
      sources: z
        .array(z.object({ title: z.string(), url: z.string().url(), accessed: z.coerce.date() }))
        .default([]),
      open_questions: z.array(z.string()).default([]),
    })
    .refine((d) => d.status !== 'published' || d.reviewed_by.trim() !== '', {
      message: 'A published page needs a human reviewer in reviewed_by.',
      path: ['reviewed_by'],
    }),
});

export const collections = { states };
