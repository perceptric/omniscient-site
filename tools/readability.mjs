// Reading level of blog posts: Flesch-Kincaid grade of the prose only
// (frontmatter, fenced blocks, tables, images, headings and link URLs are left out).
// Usage: node tools/readability.mjs [slug ...]   (no slug = every post in blog/_src)
import { readFileSync, readdirSync } from 'node:fs';

const dir = new URL('../blog/_src/', import.meta.url);
const slugs = process.argv.slice(2).length
  ? process.argv.slice(2)
  : readdirSync(dir).filter(f => f.endsWith('.md') && !f.startsWith('_')).map(f => f.slice(0, -3));

function prose(md) {
  return md
    .replace(/^---\n[\s\S]*?\n---\n/, '')
    .replace(/```[\s\S]*?```/g, '')
    .split('\n')
    .filter(l => !/^\s*(#|\||!\[|<)/.test(l))
    .join('\n')
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[*_`>]/g, '')
    .replace(/^\s*(-|\d+\.)\s+/gm, '');
}

function syllables(word) {
  const w = word.toLowerCase().replace(/[^a-z]/g, '');
  if (!w) return 0;
  if (w.length <= 3) return 1;
  const s = w.replace(/(?:[^laeiouy]es|ed|[^laeiouy]e)$/, '').replace(/^y/, '');
  const m = s.match(/[aeiouy]{1,2}/g);
  return Math.max(1, m ? m.length : 1);
}

function grade(text) {
  // A list item or line with no end mark still ends a sentence.
  const sentences = text.split(/[.!?]+(?=\s|$)|\n+/).map(s => s.trim()).filter(s => /[a-z]/i.test(s));
  const words = text.match(/[A-Za-z][A-Za-z'’-]*/g) || [];
  const syl = words.reduce((n, w) => n + syllables(w), 0);
  const wps = words.length / Math.max(1, sentences.length);
  const fk = 0.39 * wps + 11.8 * (syl / Math.max(1, words.length)) - 15.59;
  return { words: words.length, wps, fk };
}

let total = { words: 0, sum: 0 };
const rows = slugs.map(slug => {
  const g = grade(prose(readFileSync(new URL(`${slug}.md`, dir), 'utf8')));
  total.words += g.words; total.sum += g.fk * g.words;
  return { slug, ...g };
}).sort((a, b) => b.fk - a.fk);

for (const r of rows) {
  console.log(`${r.fk.toFixed(1).padStart(5)}  ${r.wps.toFixed(1).padStart(5)} w/s  ${String(r.words).padStart(5)} words  ${r.slug}`);
}
if (rows.length > 1) console.log(`${(total.sum / total.words).toFixed(1).padStart(5)}  average grade (weighted by words)`);
