// One image of Friday 27 November 2026: a newspaper front page drawn by
// tools/make_image.py. The program just copies the finished entry.png into
// the grader's output directory; the drawing is the entry, this file only
// delivers it. Node 22, standard library only.
//
// Run it outside the grader with MAKEFUN_OUTPUT_DIR set:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync } from 'node:fs';
import { join } from 'node:path';

const out = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
copyFileSync(new URL('./entry.png', import.meta.url), join(out, 'entry.png'));
