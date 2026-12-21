const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const cp = require('node:child_process');
const { buildFfmpegArgs, validateComposition } = require('../src/compose/ffmpeg');
const { unionCrop16x9 } = require('../src/capture/geometry');
const { validate, canon, gherkin, validateReview, manifest, outputRoot, resolveRun } = require('../src');
const { captureComparison } = require('../src/capture/comparison');
const { captureLegacy } = require('../src/capture/legacy');
const { createMain, captureStatus } = require('../src/cli/main');
const recipe = require('../references/recipe-example.json');

const root = path.join(__dirname, '..');
const skill = fs.readFileSync(path.join(root, 'SKILL.md'), 'utf8');
const primeReference = path.join(root, 'references', 'prime-playwright.py');
const comparisonSource = path.join(root, 'src', 'capture', 'comparison.js');
const cli = args => cp.spawnSync('node', ['bin/demo', ...args], { cwd: root, encoding: 'utf8' });
const testTicket = id => `demo-test-${id}`;
const removeRun = (ticket, id) => fs.rmSync(path.join('/tmp', 'demo', ticket, id), { recursive: true, force: true });
const unsafeRelativePaths = ['../out.mp4', String.raw`..\out.mp4`, String.raw`folder\out.mp4`, '//server/share/out.mp4', '/tmp/out.mp4', 'http://evil.test/out.mp4', 'bad\0name.mp4'];


test('outputs root rejects lookalikes, wrong-ticket paths, traversal, and expected-root symlink escapes', () => {
  const changed = structuredClone(recipe);
  changed.source.changeId = testTicket(`output-symlink-${Date.now()}`);
  const expected = outputRoot(changed);
  for (const wrong of ['/tmp/not-demo/nested/exfil', '/tmp/demo/another-ticket', '/tmp/demo/../demo-escape']) {
    changed.outputs = { root: wrong };
    assert.ok(validate(changed).errors.includes('outputs.root: must equal /tmp/demo/<sanitized source.changeId>'));
  }
  const outside = fs.mkdtempSync(path.join(require('node:os').tmpdir(), `demo-outside-${Date.now()}-`));
  fs.mkdirSync('/tmp/demo', { recursive: true });
  try {
    fs.symlinkSync(outside, expected);
    assert.ok(validate(changed).errors.includes('outputs.root: must equal /tmp/demo/<sanitized source.changeId>'));
    assert.throws(() => resolveRun(`20261112000000-${Date.now().toString().slice(-6)}`, changed), /run path escapes demo output root/);
  } finally { fs.rmSync(expected, { force: true }); fs.rmSync(outside, { recursive: true, force: true }); }
});
test('dot-segment ticket identities are safely routed to unticketed output', () => {
  const changed = structuredClone(recipe);
  changed.source.changeId = '..';
  assert.equal(outputRoot(changed), '/tmp/demo/unticketed');
  changed.source.changeId = '.';
  assert.equal(outputRoot(changed), '/tmp/demo/unticketed');
});
test('viewport and requirement identifiers reject path traversal characters', () => {
  for (const mutate of [
    changed => { changed.viewports[0].name = '../escape'; },
    changed => { changed.requirements[0].id = '../REQ-1'; },
    changed => { changed.requirements[0].steps[0].id = '../step-1'; },
  ]) {
    const changed = structuredClone(recipe);
    mutate(changed);
    assert.equal(validate(changed).ok, false);
  }
});
test('CLI rejects missing, flag-shaped, and traversal values', { tags: ['validation'] }, () => {
  assert.equal(cli(['approve', '--run-id', 'missing', '--reviewer', 'someone']).status, 10);
  assert.equal(cli(['review', '--recipe', '--run-id', 'safe']).status, 10);
  assert.equal(cli(['review', '--recipe', 'references/recipe-example.json', '--run-id', '../escape']).status, 10);
  const malformedRun = cli(['run', '--recipe', 'references/recipe-example.json', '--run-id', '--reviewer']);
  assert.equal(malformedRun.status, 10);
  assert.match(malformedRun.stderr, /--run-id requires a non-flag value/);
});
test('requiring runtime does not print CLI help', () => {
  const result = cp.spawnSync('node', ['-e', "require('./src/index.js')"], { cwd: root, encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  assert.equal(result.stdout, '');
});
