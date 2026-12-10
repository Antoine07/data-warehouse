import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';

const referentiels = new Map([
  ['/zones', await readFile('/sources/zones.json', 'utf8')],
  ['/tournees', await readFile('/sources/tournees.json', 'utf8')],
]);

const server = createServer((request, response) => {
  response.setHeader('Content-Type', 'application/json; charset=utf-8');

  if (request.method !== 'GET') {
    response.writeHead(405, { Allow: 'GET' });
    response.end(JSON.stringify({ erreur: 'Utilisez GET.' }));
    return;
  }

  const resultat = referentiels.get(request.url);
  if (resultat === undefined) {
    response.writeHead(404);
    response.end(JSON.stringify({ erreur: 'Routes disponibles /zones et /tournees.' }));
    return;
  }

  response.end(resultat);
});

server.listen(3000, '0.0.0.0', () => {
  console.log('API Genève disponible sur le port 3000.');
});
