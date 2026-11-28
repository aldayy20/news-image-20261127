// news-image-20261127 — entrypoint (Node 22, standard library only).
//
// The entry's image is entry.png beside this file: a 1024x1024 poster
// drawn by render.py from the real news of Friday 27 November 2026
// (EU summit ends with no deal on the €45bn Ukraine loan, Russia fires
// 155 drones at Ukraine overnight, a Houthi strike hits the Aramco
// refinery in Jazan, Thanksgiving storms knock out US power, New
// Zealand's parliament hangs, Israeli strikes kill 10 in Gaza, plus
// Karachi, Cairo, Ebola and oil in the "Also" strip).
//
// This program copies that image to $MAKEFUN_OUTPUT_DIR/entry.png.
// It reads nothing else, reaches no network, and writes the same bytes
// on every run: a plain copy of a fixed file. Before copying it checks
// the file is really a PNG of at most 1 MiB and 1024 by 1024 pixels,
// so a bad render fails loudly instead of shipping a broken entry.
//
// Run it locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const MAX_BYTES = 1048576; // 1 MiB, the bounty gate
const MAX_PIXELS = 1024; // 1024 by 1024 at most

function fail(message: string): never {
  console.error(`news-image-20261127: ${message}`);
  process.exit(1);
}

const here = dirname(fileURLToPath(import.meta.url));
const source = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

if (!existsSync(source)) fail(`missing ${source}`);
const bytes = readFileSync(source);
if (bytes.length > MAX_BYTES) fail(`entry.png is ${bytes.length} bytes, over ${MAX_BYTES}`);
if (bytes.length < 33 || bytes[0] !== 0x89 || bytes[1] !== 0x50 || bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  fail("entry.png is not a PNG (bad magic bytes)");
}
if (bytes.toString("ascii", 12, 16) !== "IHDR") fail("entry.png has no IHDR chunk");
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width > MAX_PIXELS || height > MAX_PIXELS) {
  fail(`entry.png is ${width}x${height}, over ${MAX_PIXELS}x${MAX_PIXELS}`);
}

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
if (statSync(target).size !== bytes.length) fail("copy mismatch: target size differs");
console.log(`news-image-20261127: wrote ${target} (${width}x${height}, ${bytes.length} bytes)`);
