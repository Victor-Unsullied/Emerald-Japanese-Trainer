'use strict';
// Validate the browser's BPS decoder against a separately generated real patch.
// Base and expected output stay outside this distribution checkout.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const assert = require('node:assert/strict');
const {apply} = require('../docs/patcher.js');
const root = path.resolve(__dirname, '..');
const manifest = JSON.parse(fs.readFileSync(path.join(root, 'release.json'), 'utf8'));
const [basePath, expectedPath] = process.argv.slice(2);
if (!basePath || !expectedPath) throw new Error('Usage: node tools/test_patcher.js <own-clean-base.gba> <expected-local-build.gba>');
const base = new Uint8Array(fs.readFileSync(basePath));
const expected = new Uint8Array(fs.readFileSync(expectedPath));
const patch = new Uint8Array(fs.readFileSync(path.join(root, manifest.patch.path)));
const output = apply(base, patch);
assert.deepEqual(output, expected);
assert.equal(crypto.createHash('sha256').update(output).digest('hex'), manifest.output.sha256);
const wrongBase = base.slice(); wrongBase[1000] ^= 1;
assert.throws(() => apply(wrongBase, patch), /base ROM/);
const corruptPatch = patch.slice(); corruptPatch[500] ^= 1;
assert.throws(() => apply(base, corruptPatch), /checksum/);
assert.throws(() => apply(base, patch.subarray(0, 100)), /checksum/);
assert.throws(() => apply(new Uint8Array(1), patch), /base ROM/);
console.log('PASS: browser decoder reproduces the exact 32 MiB build; wrong source, wrong size, corrupted patch, and truncation are rejected.');
