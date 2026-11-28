// Renders render/page.html to entry.png at 1024 x 1024 with headless Chrome, then checks the gate's limits.
// Run from the repository root: node render/build.mjs [path-to-chrome]
import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, statSync } from 'node:fs';
import { dirname, join, resolve } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const root = resolve(here, '..');
const page = pathToFileURL(join(here, 'page.html')).href;
const out = join(root, 'entry.png');

const candidates = [
  process.argv[2],
  process.env.CHROME,
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  '/usr/bin/google-chrome',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
].filter(Boolean);
const chrome = candidates.find((p) => existsSync(p));
if (!chrome) throw new Error('no Chrome or Edge found: pass its path as the first argument');

execFileSync(chrome, [
  '--headless=new',
  '--disable-gpu',
  '--hide-scrollbars',
  '--force-device-scale-factor=1',
  '--window-size=1024,1024',
  `--screenshot=${out}`,
  page,
], { stdio: 'inherit' });

const png = readFileSync(out);
const width = png.readUInt32BE(16);
const height = png.readUInt32BE(20);
const bytes = statSync(out).size;
console.log(`entry.png: ${width}x${height}, ${bytes} bytes`);
if (width > 1024 || height > 1024) throw new Error('entry.png is larger than 1024 x 1024');
if (bytes > 1048576) throw new Error('entry.png is larger than 1 MiB');
