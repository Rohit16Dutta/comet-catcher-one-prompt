// Comet Catcher's make.fun entry. The entry is the post on X (named in POST.json); this program hands that file to the
// grader by copying it to the output folder, after checking it names an X post, so a typo fails here rather than at
// the gate. Standard library only, no network, no clock: both runs write the same bytes.
//
// Locally: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const repoDir = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const POST_URL = /^https:\/\/(www\.|mobile\.)?(x|twitter)\.com\/(\w{1,15}\/status|i\/web\/status)\/\d+([?#].*)?$/;

function fail(msg: string): never {
  console.error(`main.ts: ${msg}`);
  process.exit(1);
}

let raw: string;
try {
  raw = readFileSync(join(repoDir, 'POST.json'), 'utf8');
} catch (err) {
  fail(`cannot read POST.json in ${repoDir}: ${(err as Error).message}`);
}

let post: { url?: unknown };
try {
  post = JSON.parse(raw);
} catch {
  fail('POST.json is not valid JSON');
}
if (typeof post.url !== 'string' || !POST_URL.test(post.url)) {
  fail(`POST.json's url is not an X post address: ${String(post.url)}`);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, 'POST.json'), raw);
