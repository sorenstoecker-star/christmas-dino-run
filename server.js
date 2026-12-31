// Serves the game: index.html plus art.js, art2.js, art3.js, art4.js, art5.js and art6.js (the Blender pictures, one file per level). Railway provides PORT.
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');
const zlib = require('node:zlib');
const crypto = require('node:crypto');

const load = (name, type) => {
  const body = fs.readFileSync(path.join(__dirname, name));
  const etag = '"' + crypto.createHash('sha1').update(body).digest('hex') + '"';
  return { type, body, gzip: zlib.gzipSync(body, { level: 9 }), etag };
};
const files = { '/index.html': load('index.html', 'text/html; charset=utf-8') };
for (const name of ['art.js', 'art2.js', 'art3.js', 'art4.js', 'art5.js', 'art6.js']) files['/' + name] = load(name, 'text/javascript; charset=utf-8');
files['/'] = files['/index.html'];
const port = process.env.PORT || 3000;

http.createServer((req, res) => {
  const file = files[req.url.split('?')[0]];
  if (!file) {
    res.writeHead(404, { 'Content-Type': 'text/plain' });
    return res.end('Not found');
  }
  const headers = { 'Content-Type': file.type, 'Cache-Control': 'no-cache', ETag: file.etag, Vary: 'Accept-Encoding' };
  if (req.headers['if-none-match'] === file.etag) {
    res.writeHead(304, headers);
    return res.end();
  }
  const zip = /\bgzip\b/.test(req.headers['accept-encoding'] || '');
  const body = zip ? file.gzip : file.body;
  if (zip) headers['Content-Encoding'] = 'gzip';
  headers['Content-Length'] = body.length;
  res.writeHead(200, headers);
  res.end(req.method === 'HEAD' ? undefined : body);
}).listen(port, () => console.log(`Listening on ${port}`));
