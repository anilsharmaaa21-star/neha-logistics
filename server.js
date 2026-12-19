// Small static web server for the Neha Logistics site on Hostinger's
// Node.js hosting. No dependencies.
//
// It serves dist/ (made by `npm run build`, and made here if it is missing)
// and does what .htaccess does on Apache: folder pages get a trailing
// slash, unknown URLs get 404.html with status 404, www goes to the bare
// domain, plus the same charset, compression, cache and security headers.
//
// Start with `npm start`. Port: the PORT variable Hostinger sets, else the
// first argument (node server.js 5521), else 3000.
'use strict';

const http = require('http');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const { pipeline } = require('stream');
const { build, OUT: ROOT } = require('./_src/deploy/build-dist.js');

const PORT = Number(process.env.PORT) || Number(process.argv[2]) || 3000;

if (!fs.existsSync(path.join(ROOT, 'index.html'))) build();

const TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.mjs': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8',
  '.txt': 'text/plain; charset=utf-8',
  '.md': 'text/markdown; charset=utf-8',
  '.webmanifest': 'application/manifest+json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.webp': 'image/webp',
  '.avif': 'image/avif',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.jpeg': 'image/jpeg',
  '.gif': 'image/gif',
  '.ico': 'image/x-icon',
  '.woff2': 'font/woff2',
  '.woff': 'font/woff',
  '.ttf': 'font/ttf',
  '.pdf': 'application/pdf',
  '.mp4': 'video/mp4',
  '.webm': 'video/webm',
};

const COMPRESSIBLE = /^(text\/|application\/(json|xml|manifest\+json)|image\/svg\+xml)/;

const LONG_CACHE = new Set(['.webp', '.avif', '.png', '.jpg', '.jpeg', '.gif', '.svg', '.ico', '.woff2', '.woff', '.ttf']);

// Same rules as the mod_expires block in .htaccess. CSS and JS links carry
// a ?v=hash, so a month is safe for them.
function cacheControl(ext) {
  if (LONG_CACHE.has(ext)) return 'public, max-age=31536000';
  if (ext === '.css' || ext === '.js' || ext === '.mjs') return 'public, max-age=2592000';
  if (ext === '.xml' || ext === '.txt') return 'public, max-age=3600';
  return 'no-cache';
}

const SECURITY_HEADERS = {
  'X-Content-Type-Options': 'nosniff',
  'Referrer-Policy': 'strict-origin-when-cross-origin',
  'X-Frame-Options': 'SAMEORIGIN',
  'Strict-Transport-Security': 'max-age=31536000',
};

function redirect(res, location) {
  res.writeHead(301, { ...SECURITY_HEADERS, Location: location, 'Cache-Control': 'public, max-age=3600' });
  res.end();
}

function sendFile(req, res, file, stat, status) {
  const ext = path.extname(file).toLowerCase();
  const type = TYPES[ext] || 'application/octet-stream';
  const headers = {
    ...SECURITY_HEADERS,
    'Content-Type': type,
    'Cache-Control': status === 200 ? cacheControl(ext) : 'no-cache',
  };

  if (status === 200) {
    const etag = `W/"${stat.size.toString(16)}-${Math.floor(stat.mtimeMs).toString(16)}"`;
    headers.ETag = etag;
    headers['Last-Modified'] = stat.mtime.toUTCString();
    if (req.headers['if-none-match'] === etag) {
      res.writeHead(304, headers);
      res.end();
      return;
    }
  }

  const compressible = COMPRESSIBLE.test(type);
  const gzip = compressible && /\bgzip\b/.test(req.headers['accept-encoding'] || '');
  if (compressible) headers.Vary = 'Accept-Encoding';
  if (gzip) headers['Content-Encoding'] = 'gzip';
  else headers['Content-Length'] = stat.size;

  res.writeHead(status, headers);
  if (req.method === 'HEAD') {
    res.end();
    return;
  }
  const streams = [fs.createReadStream(file)];
  if (gzip) streams.push(zlib.createGzip());
  pipeline(...streams, res, () => {});
}

function notFound(req, res) {
  const page = path.join(ROOT, '404.html');
  fs.stat(page, (err, stat) => {
    if (err) {
      res.writeHead(404, { ...SECURITY_HEADERS, 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Not found');
      return;
    }
    sendFile(req, res, page, stat, 404);
  });
}

function handle(req, res) {
  const host = (req.headers.host || '').toLowerCase();
  if (host.startsWith('www.')) {
    redirect(res, `https://${host.slice(4)}${req.url}`);
    return;
  }

  if (req.method !== 'GET' && req.method !== 'HEAD') {
    res.writeHead(405, { ...SECURITY_HEADERS, Allow: 'GET, HEAD' });
    res.end();
    return;
  }

  let url;
  let pathname;
  try {
    url = new URL(req.url, 'http://localhost');
    pathname = decodeURIComponent(url.pathname);
  } catch {
    res.writeHead(400, SECURITY_HEADERS);
    res.end();
    return;
  }

  // No hidden files (.htaccess) and nothing outside dist/.
  const segments = pathname.split('/');
  if (pathname.includes('\0') || segments.some((s) => s.startsWith('.') && s !== '.well-known')) {
    notFound(req, res);
    return;
  }
  const target = path.join(ROOT, pathname);
  if (target !== ROOT && !target.startsWith(ROOT + path.sep)) {
    notFound(req, res);
    return;
  }

  fs.stat(target, (err, stat) => {
    if (err) {
      notFound(req, res);
      return;
    }
    if (stat.isDirectory()) {
      if (!url.pathname.endsWith('/')) {
        redirect(res, `${url.pathname}/${url.search}`);
        return;
      }
      const index = path.join(target, 'index.html');
      fs.stat(index, (err2, indexStat) => {
        if (err2 || !indexStat.isFile()) notFound(req, res);
        else sendFile(req, res, index, indexStat, 200);
      });
      return;
    }
    if (!stat.isFile()) {
      notFound(req, res);
      return;
    }
    sendFile(req, res, target, stat, 200);
  });
}

http.createServer(handle).listen(PORT, () => {
  console.log(`Neha Logistics site on port ${PORT}, serving ${ROOT}`);
});
