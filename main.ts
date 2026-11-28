// Entry for make.fun's "Sum up 27 November's world news in one image" bounty.
// The picture is entry.png beside this file, rendered from render/page.html by render/build.mjs.
// This program copies it to /output/entry.png (or to $MAKEFUN_OUTPUT_DIR when run locally).
import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outDir, { recursive: true });
copyFileSync(source, join(outDir, 'entry.png'));

// Warn (never fail) when the picture is past the gate's limits: a PNG of at most 1 MiB and 1024 x 1024 pixels.
const png = readFileSync(source);
const isPng = png.length >= 24 && png.readUInt32BE(0) === 0x89504e47 && png.toString('latin1', 12, 16) === 'IHDR';
if (!isPng) console.error('entry.png is not a PNG');
else {
  const width = png.readUInt32BE(16);
  const height = png.readUInt32BE(20);
  if (width > 1024 || height > 1024) console.error(`entry.png is ${width}x${height}, over 1024x1024`);
  if (png.length > 1048576) console.error(`entry.png is ${png.length} bytes, over 1 MiB`);
}
