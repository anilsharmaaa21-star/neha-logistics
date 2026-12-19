// Copies the public website into dist/ for hosting on Hostinger.
//
// The pages are already generated and committed (python _src/build.py writes
// them at the repo root), so this script does not build anything: it only
// copies the files a visitor may load (page folders, assets, 404 page,
// sitemap, robots, llms files, .htaccess) and leaves out the build sources,
// archives and private files.
//
// Run with `npm run build`. server.js also runs it when dist/ is missing.
'use strict';

const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..', '..');
const OUT = path.join(ROOT, 'dist');

// Top-level files and folders that are not part of the public site.
// Anything whose name starts with "_" (_src, _archive) is skipped as well.
const SKIP_TOP = new Set([
  'node_modules',
  'dist',
  'package.json',
  'package-lock.json',
  'server.js',
  'memory.md',
  'reference-website-design.webp',
  'Cyan NE Logo with Red Swoosh.png',
  'Freelance Website Sheet - Monu - Neha logistics.pdf',
]);

// Hidden files are skipped (.git, .claude, .env ...) except these.
const KEEP_HIDDEN = new Set(['.htaccess', '.well-known']);

// Junk that may sit in any folder.
const SKIP_ANYWHERE = new Set(['__pycache__', 'Thumbs.db', 'desktop.ini', '.DS_Store']);

function keepTop(name) {
  if (name.startsWith('_')) return false;
  if (name.startsWith('.')) return KEEP_HIDDEN.has(name);
  return !SKIP_TOP.has(name);
}

function countFiles(dir) {
  let n = 0;
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    n += entry.isDirectory() ? countFiles(path.join(dir, entry.name)) : 1;
  }
  return n;
}

function build() {
  fs.rmSync(OUT, { recursive: true, force: true });
  fs.mkdirSync(OUT, { recursive: true });

  for (const name of fs.readdirSync(ROOT)) {
    if (!keepTop(name)) continue;
    fs.cpSync(path.join(ROOT, name), path.join(OUT, name), {
      recursive: true,
      filter: (src) => !SKIP_ANYWHERE.has(path.basename(src)),
    });
  }

  if (!fs.existsSync(path.join(OUT, 'index.html'))) {
    throw new Error('dist/index.html is missing: run this from the repository root checkout');
  }
  console.log(`Copied the site into dist/ (${countFiles(OUT)} files).`);
}

module.exports = { build, OUT };

if (require.main === module) {
  try {
    build();
  } catch (err) {
    console.error(err.message);
    process.exit(1);
  }
}
