// Renders the TV deck to docs/scratch/favourite-moment/slides.pdf (and a PNG of each slide for checking):
//   node "Scratch Projects/05 My Favourite Moment/render.js" [folder for PNGs]
// Playwright must be installed. The PDF is 1280 x 720, one slide per page.
const path = require('path');
const { chromium } = require('playwright');
(async () => {
  const here = __dirname;
  const site = path.join(here, '..', '..', 'docs', 'scratch', 'favourite-moment');
  const pngs = process.argv[2];
  const browser = await chromium.launch(process.env.CHROMIUM ? { executablePath: process.env.CHROMIUM } : {});
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
  await page.goto('file://' + path.join(here, 'slides.html'));
  await page.waitForSelector('body[data-ready="1"]');
  await page.evaluate(() => document.fonts.ready);
  if (pngs) {
    const n = await page.locator('section.slide').count();
    for (let i = 0; i < n; i++) await page.locator('section.slide').nth(i).screenshot({ path: path.join(pngs, `slide-${i + 1}.png`) });
  }
  const out = path.join(site, 'slides.pdf');
  await page.pdf({ path: out, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log('wrote', out);
})();
