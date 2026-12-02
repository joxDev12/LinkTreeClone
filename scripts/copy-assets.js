const fs = require('node:fs');
const path = require('node:path');

const sourceAssets = path.resolve(__dirname, '../src/assets');
const outputAssets = path.resolve(__dirname, '../src/dist/assets');
const bootstrapBundle = require.resolve('bootstrap/dist/js/bootstrap.bundle.min.js');
const vendorDir = path.join(outputAssets, 'vendor');

fs.cpSync(sourceAssets, outputAssets, { recursive: true });
fs.mkdirSync(vendorDir, { recursive: true });
fs.copyFileSync(bootstrapBundle, path.join(vendorDir, 'bootstrap.bundle.min.js'));
fs.copyFileSync(bootstrapBundle + '.map', path.join(vendorDir, 'bootstrap.bundle.min.js.map'));
