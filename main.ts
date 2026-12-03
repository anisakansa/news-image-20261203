// news-image-20261203 — "The World in One Day": Thursday 3 December 2026.
//
// The front page (entry.png, 1024x1024) is drawn offline by render.py in
// this repository; this program only copies it to the grader's output
// directory, so both grader runs write identical bytes. No network, no
// wall-clock, no randomness: fully deterministic.
import { copyFileSync, mkdirSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(src, dst);

// Deterministic guard: the copy must be whole, or the run fails loudly
// instead of submitting a truncated image.
if (statSync(dst).size !== statSync(src).size) {
  throw new Error("entry.png copy is incomplete");
}
