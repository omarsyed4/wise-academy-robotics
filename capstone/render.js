// Render the self-contained presentation to PDF and slide PNGs for review.
// NODE_PATH=/path/to/node_modules node capstone/render.js [png-output-folder]
const { chromium } = require('playwright');
const path = require('path');
const fs = require('fs');

(async () => {
  const here = __dirname;
  const source = path.join(here, 'ai-web-capstone-proposal.html');
  const destination = path.join(here, 'ai-web-capstone-proposal.pdf');
  const pngFolder = process.argv[2];
  const browser = await chromium.launch({ executablePath: '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' });
  const page = await browser.newPage({ viewport: { width: 1280, height: 720 }, deviceScaleFactor: 1 });
  await page.goto('file://' + source);
  await page.evaluate(() => document.fonts.ready);
  const count = await page.locator('section.slide').count();
  if (pngFolder) {
    fs.mkdirSync(pngFolder, { recursive: true });
    for (let index = 0; index < count; index++) {
      await page.evaluate(index => show(index), index);
      await page.locator('section.slide.active').screenshot({ path: path.join(pngFolder, `slide-${String(index + 1).padStart(2, '0')}.png`) });
    }
  }
  await page.emulateMedia({ media: 'print' });
  await page.pdf({ path: destination, width: '1280px', height: '720px', printBackground: true, preferCSSPageSize: true });
  await browser.close();
  console.log(`Rendered ${count} slides to ${destination}`);
})().catch(error => { console.error(error); process.exit(1); });
