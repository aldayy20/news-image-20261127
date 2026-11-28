// news-image-20261127 — entrypoint (Node 22, standard library only).
//
// The poster for this entry lives next to this file as entry.png: a
// 1024x1024 front page drawn by render.py from the real news of Friday
// 27 November 2026 — the EU summit ending with no deal on the €45bn
// Ukraine loan, 155 Russian drones over Ukraine overnight, the Houthi
// strike on the Aramco refinery in Jazan, Thanksgiving storms cutting
// power across the US, a hung parliament in New Zealand, Israeli strikes
// killing 10 in Gaza, and the Karachi / Cairo / Ebola / oil items in the
// "Also" strip.
//
// All this program does is place that finished image at
// $MAKEFUN_OUTPUT_DIR/entry.png. It touches no network, reads no other
// file, and writes the same bytes on every run. Before copying, it
// inspects the PNG header itself (magic bytes, IHDR chunk, pixel size)
// and refuses to ship anything that fails the bounty gates, so a broken
// render fails loudly here instead of reaching the judges.
//
// Try it with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import {
  copyFileSync,
  existsSync,
  mkdirSync,
  readFileSync,
  statSync,
} from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

// Bounty gates for the poster image.
const BYTE_LIMIT = 1_048_576; // 1 MiB
const SIDE_LIMIT = 1024; // at most 1024 px on a side
const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47]; // "\x89PNG"

function die(reason: string): never {
  console.error(`news-image-20261127: ${reason}`);
  process.exit(1);
}

interface Poster {
  width: number;
  height: number;
  bytes: Buffer;
}

function readPoster(path: string): Poster {
  if (!existsSync(path)) die(`missing ${path}`);
  const bytes = readFileSync(path);
  if (bytes.length > BYTE_LIMIT) {
    die(`entry.png is ${bytes.length} bytes, over the ${BYTE_LIMIT} limit`);
  }
  if (bytes.length < 33) die("entry.png is too short to be a PNG");
  for (let i = 0; i < PNG_MAGIC.length; i++) {
    if (bytes[i] !== PNG_MAGIC[i]) die("entry.png is not a PNG (bad magic bytes)");
  }
  if (bytes.toString("ascii", 12, 16) !== "IHDR") {
    die("entry.png has no IHDR chunk");
  }
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width > SIDE_LIMIT || height > SIDE_LIMIT) {
    die(`entry.png is ${width}x${height}, over ${SIDE_LIMIT}x${SIDE_LIMIT}`);
  }
  return { width, height, bytes };
}


const here = dirname(fileURLToPath(import.meta.url));
const poster = readPoster(join(here, "entry.png"));

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), target);
if (statSync(target).size !== poster.bytes.length) {
  die("copy mismatch: target size differs from entry.png");
}
console.log(
  `news-image-20261127: wrote ${target} (${poster.width}x${poster.height}, ${poster.bytes.length} bytes)`,
);
