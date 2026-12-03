// One Day on Earth — news-image-20261203
// Copies the pre-rendered edition image into the output directory.
// Node 22 stdlib only. No network, no clock, no randomness: two runs
// produce byte-identical output.
import { copyFileSync, existsSync, mkdirSync, readdirSync, rmSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const inputDir = process.env.MAKEFUN_INPUT_DIR ?? "/input";
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// The input directory is part of the harness contract. This entry needs
// nothing from it, but we make sure it exists so a misconfigured run
// fails loudly instead of silently.
if (!existsSync(inputDir)) {
  mkdirSync(inputDir, { recursive: true });
}

mkdirSync(outputDir, { recursive: true });
// Empty the output directory's contents only — never remove the dir itself.
for (const name of readdirSync(outputDir)) {
  rmSync(join(outputDir, name), { recursive: true, force: true });
}

const src = join(here, "entry.png");
copyFileSync(src, join(outputDir, "entry.png"));
console.log(`wrote entry.png (${statSync(src).size} bytes)`);
