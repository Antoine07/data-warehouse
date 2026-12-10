import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';

const references = new Map([
  ['/zones', await readFile('/sources/zones.json', 'utf8')],
  ['/routes', await readFile('/sources/routes.json', 'utf8')],
]);

const server = createServer((request, response) => {
  response.setHeader('Content-Type', 'application/json; charset=utf-8');

  if (request.method !== 'GET') {
    response.writeHead(405, { Allow: 'GET' });
    response.end(JSON.stringify({ error: 'Use GET.' }));
    return;
  }

  const body = references.get(request.url);
  if (body === undefined) {
    response.writeHead(404);
    response.end(JSON.stringify({ error: 'Available routes: /zones and /routes.' }));
    return;
  }

  response.end(body);
});

server.listen(3000, '0.0.0.0', () => {
  console.log('API Genève disponible sur le port 3000.');
});
