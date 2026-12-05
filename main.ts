// "Biscuit" — Draw the Cutest Puppy (make.fun, program/v1)
//
// The picture itself is rendered at build time by draw.py, a procedural
// Pillow illustration of an original golden-retriever puppy (1024x1024
// PNG, committed next to this file as entry.png). This entrypoint is the
// only thing that runs in the grading sandbox, and that sandbox has no
// Python or Pillow, so everything here is plain Node with no subprocesses,
// no network, no randomness. It copies the committed image into
// MAKEFUN_OUTPUT_DIR (default "/output") and proves the copy is a whole,
// in-limits PNG before it reports success — the same limits the gate
// checks (PNG magic, 1024x1024 dimensions, at most 1 MiB, IEND trailer
// present), so a run that prints "ok" here passes the gate there.

import { copyFileSync, existsSync, mkdirSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const PNG_SIGNATURE = Buffer.from([
  0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a,
]);
const PNG_IEND_TAIL = Buffer.from([
  0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44, 0xae, 0x42, 0x60, 0x82,
]);
const MAX_BYTES = 1_048_576; // 1 MiB, the competition gate's size cap
const SIDE = 1024; // the gate requires exactly 1024 by 1024 pixels

function fail(message: string): never {
  console.error(`entry check failed: ${message}`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(here, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const outputPath = join(outputDir, "entry.png");

if (!existsSync(sourcePath)) {
  fail(
    `committed image not found at ${sourcePath} ` +
      `(render it first with: python3 draw.py)`,
  );
}

mkdirSync(outputDir, { recursive: true });
copyFileSync(sourcePath, outputPath);

const png = readFileSync(outputPath);

if (png.length < PNG_SIGNATURE.length + 25 + PNG_IEND_TAIL.length) {
  fail(`output is ${png.length} bytes, too short to be a whole PNG`);
}
if (!png.subarray(0, 8).equals(PNG_SIGNATURE)) {
  fail("output does not start with the PNG signature");
}
if (png.subarray(12, 16).toString("ascii") !== "IHDR") {
  fail("output's first chunk is not IHDR");
}
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
if (width !== SIDE || height !== SIDE) {
  fail(`output is ${width}x${height}, expected ${SIDE}x${SIDE}`);
}
if (png.length > MAX_BYTES) {
  fail(`output is ${png.length} bytes, over the ${MAX_BYTES} byte cap`);
}
if (!png.subarray(png.length - PNG_IEND_TAIL.length).equals(PNG_IEND_TAIL)) {
  fail("output is truncated: no IEND trailer at the end of the PNG");
}

console.log(`wrote ${outputPath}`);
console.log(`size: ${png.length} bytes, ${width}x${height} PNG`);
console.log("entry: Biscuit — golden-retriever puppy, drawn with code");
console.log("ok");
