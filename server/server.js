const express = require('express');
const path = require('path');

const PORT = process.env.PORT || 3080;
const HOST = '0.0.0.0';
const SITE_ROOT = path.join(__dirname, '..', 'dev-site');

const app = express();

app.use(express.static(SITE_ROOT, {
  extensions: ['html'],
  index: 'index.html'
}));

app.get('/', (_req, res) => {
  res.sendFile(path.join(SITE_ROOT, 'index.html'));
});

app.listen(PORT, HOST, () => {
  console.log('');
  console.log('  ╔══════════════════════════════════════════════════╗');
  console.log('  ║   IMW Industries — Dev Sandbox Server           ║');
  console.log('  ╠══════════════════════════════════════════════════╣');
  console.log(`  ║   Local:    http://localhost:${PORT}               ║`);
  console.log(`  ║   Network:  http://IMW666.enrginc.com:${PORT}      ║`);
  console.log(`  ║   Serving:  ${SITE_ROOT}`);
  console.log('  ╚══════════════════════════════════════════════════╝');
  console.log('');
});
