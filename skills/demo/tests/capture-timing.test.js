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


test('Python union crop matches the JavaScript runtime on shared fixtures', () => {
  const fixtures = [
    [{ x: 100, y: 100, width: 200, height: 100 }, { x: 140, y: 90, width: 260, height: 160 }, { width: 1440, height: 900 }, 32],
    [{ x: 0, y: 0, width: 21, height: 17 }, { x: 1231, y: 697, width: 209, height: 203 }, { width: 1440, height: 900 }, 7],
    [{ x: 19.5, y: 20.5, width: 301, height: 99 }, { x: 44, y: 88, width: 111, height: 222 }, { width: 1280, height: 720 }, 16],
  ];
  const script = [
    'import importlib.util,json,sys',
    "spec=importlib.util.spec_from_file_location('prime',sys.argv[1])",
    'mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)',
    'fixtures=json.loads(sys.stdin.read())',
    "print(json.dumps([mod.union_crop(*x) for x in fixtures],separators=(',',':')))",
  ].join(';');
  const result = cp.spawnSync('python3', ['-c', script, primeReference], { input: JSON.stringify(fixtures), encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(JSON.parse(result.stdout), fixtures.map(args => unionCrop16x9(...args)));
});
test('Prime recording waits for visible focus before reading its bounding box', () => {
  const source = fs.readFileSync(primeReference, 'utf8');
  const visible = source.indexOf('focus.wait_for(state="visible")');
  const bounds = source.indexOf('bounds = focus.bounding_box()');
  assert.ok(visible >= 0 && visible < bounds);
});
test('recorded comparisons hold for the configured wall-clock duration', () => {
  const nodeSource = fs.readFileSync(comparisonSource, 'utf8');
  assert.match(nodeSource, /setTimeout\(resolve,shot\.durationMs\)/);
});

test('recipe edits remain subject to viewport and target URL validation', { tags: ['validation'] }, () => {
  const invalidViewport = structuredClone(recipe);
  invalidViewport.viewports[0].width = -1;
  assert.equal(validate(invalidViewport).ok, false);
  const invalidUrl = structuredClone(recipe);
  invalidUrl.comparison.targets.after.url = 'javascript:alert(1)';
  assert.equal(validate(invalidUrl).ok, false);
});
