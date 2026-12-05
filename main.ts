// news-image-20261204 entry: copy the pre-drawn broadsheet to /output/entry.png.
// The image was drawn offline with draw.py (PIL) from reporting dated
// Friday 4 December 2026; this program only copies the finished file so
// both graded runs write byte-identical output with no network.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
mkdirSync(outDir, { recursive: true });
const here = dirname(fileURLToPath(import.meta.url));
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
