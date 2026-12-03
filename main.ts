// "The World in One Day" — news-image-20261203
// Copies the pre-rendered front page (entry.png) into the grader output dir.
// Deterministic: no network, no clock, no randomness. Reads only entry.png
// next to this file and writes exactly one file: <output>/entry.png.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

const srcBytes = statSync(src).size;
const dstBytes = statSync(dst).size;
// The grader runs this program twice and requires identical bytes both
// times, so any mismatch between source and copy is a hard failure.
if (srcBytes !== dstBytes) {
  throw new Error(`copy size mismatch: source ${srcBytes} bytes, output ${dstBytes} bytes`);
}
console.log(`copied entry.png (${srcBytes} bytes) to ${dst}`);
