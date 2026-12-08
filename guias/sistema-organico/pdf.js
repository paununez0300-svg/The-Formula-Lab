// Imprime guia.html a PDF (1080×1350 por página). Uso: node pdf.js salida.pdf
const {chromium} = require('playwright');
const path = require('path');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({viewport: {width: 1080, height: 1350}});
  await p.goto('file://' + path.join(__dirname, 'guia.html'));
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(400);
  await p.pdf({path: process.argv[2], width: '1080px', height: '1350px', printBackground: true, preferCSSPageSize: true});
  await b.close();
})();
