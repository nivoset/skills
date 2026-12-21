const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const cp = require('node:child_process');
const { validate, canon, gherkin, validateReview, manifest } = require('../src');
const { unionCrop16x9 } = require('../src/capture/geometry');
const { buildFfmpegArgs, validateComposition } = require('../src/compose/ffmpeg');
const { captureComparison } = require('../src/capture/comparison');
const { captureLegacy } = require('../src/capture/legacy');
const { createMain, captureStatus } = require('../src/cli/main');
const recipe = require('../references/recipe-example.json');

const root = path.join(__dirname, '..');
const skill = fs.readFileSync(path.join(root, 'SKILL.md'), 'utf8');
const primeReference = path.join(root, 'references', 'prime-playwright.py');
const cli = args => cp.spawnSync('node', ['bin/demo', ...args], { cwd: root, encoding: 'utf8' });
const removeRun = id => fs.rmSync(path.join(root, '.tmp', 'demo', id), { recursive: true, force: true });
const unsafeRelativePaths = ['../out.mp4', String.raw`..\out.mp4`, String.raw`folder\out.mp4`, '//server/share/out.mp4', '/tmp/out.mp4', 'http://evil.test/out.mp4', 'bad\0name.mp4'];

for (const route of ['//evil.test/path', String.raw`/\evil.test/path`, String.raw`\\evil.test/path`]) {
  test(`off-origin route ${JSON.stringify(route)} is rejected before navigation`, async () => {
    const unsafeStep = structuredClone(recipe);
    unsafeStep.requirements[0].steps[0].url = route;
    assert.equal(validate(unsafeStep).ok, false);

    const unsafeShot = structuredClone(recipe);
    unsafeShot.comparison.shots[0].route = route;
    assert.equal(validate(unsafeShot).ok, false);

    const changed = structuredClone(recipe);
    changed.requirements[0].steps[0].url = route;
    changed.comparison.shots[0].route = route;
    assert.equal(validateReview(gherkin(changed), changed).ok, false);

    const navigated = [];
    const page = {
      clock: { install: async () => {} },
      goto: async url => navigated.push(url),
    };
    const browser = {
      newContext: async () => ({ newPage: async () => page, close: async () => {} }),
      close: async () => {},
    };
    await assert.rejects(
      captureComparison(changed, path.join(root, '.tmp', 'demo', `origin-lock-${route.includes('evil') ? 'evil' : 'backslash'}-${route.length}`), { playwright: { chromium: { launch: async () => browser } } }),
      /same-origin relative path/,
    );
    assert.deepEqual(navigated, []);
  });
}
test('outputs root rejects lookalike prefixes outside the demo root', () => {
  const changed = structuredClone(recipe);
  changed.outputs.root = '/tmp/not-demo/.tmp/demo-exfil';
  assert.equal(validate(changed).ok, false);
});
test('outputs root rejects symlinks that escape the demo root', () => {
  const demoRoot = path.join(root, '.tmp', 'demo');
  const outside = path.join(root, '.tmp', 'demo-outside-basic');
  const link = path.join(demoRoot, 'escape-basic');
  fs.mkdirSync(outside, { recursive: true });
  fs.mkdirSync(demoRoot, { recursive: true });
  try {
    fs.symlinkSync(outside, link);
    const changed = structuredClone(recipe);
    changed.outputs.root = path.relative(root, path.join(link, 'captures'));
    assert.equal(validate(changed).ok, false);
  } finally {
    fs.rmSync(link, { force: true });
    fs.rmSync(outside, { recursive: true, force: true });
  }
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

