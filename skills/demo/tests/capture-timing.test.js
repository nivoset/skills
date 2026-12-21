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
test('record_comparison waits for visible focus before reading its bounding box', () => {
  const calls = [];
  const script = [
    'import importlib.util,json,sys,types',
    "spec=importlib.util.spec_from_file_location('prime',sys.argv[1]);mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)",
    'calls=[]',
    'class Focus:',
    ' def wait_for(self,**kw): calls.append(("wait",kw))',
    ' def bounding_box(self): calls.append(("bounds",None)); return {"x":10,"y":20,"width":40,"height":20}',
    'class Video:',
    ' def save_as(self,p): calls.append(("save",p))',
    'class Page:',
    ' clock=types.SimpleNamespace(install=lambda **kw:None,fast_forward=lambda ms:None)',
    ' video=Video()',
    ' mouse=types.SimpleNamespace(move=lambda *a,**kw:None)',
    ' def goto(self,*a,**kw): pass',
    ' def evaluate(self,*a): pass',
    ' def locator(self,s): return types.SimpleNamespace(first=Focus())',
    'class Context:',
    ' def new_page(self): return Page()',
    ' def close(self): pass',
    'class Browser:',
    ' def new_context(self,**kw): return Context()',
    ' def close(self): pass',
    'class Manager:',
    ' def __enter__(self): return types.SimpleNamespace(chromium=types.SimpleNamespace(launch=lambda **kw:Browser()))',
    ' def __exit__(self,*a): pass',
    'sys.modules["playwright"]=types.ModuleType("playwright"); api=types.ModuleType("playwright.sync_api"); api.sync_playwright=lambda:Manager(); sys.modules["playwright.sync_api"]=api',
    'mod.record_shot("http://example.test","#ready","BEFORE",{"x":0,"y":0,"width":640,"height":360},1000,__import__("pathlib").Path("shot.webm"))',
    'print(json.dumps(calls))',
  ].join('\n');
  const result = cp.spawnSync('python3', ['-c', script, primeReference], { encoding: 'utf8', env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' } });
  assert.equal(result.status, 0, result.stderr);
  const callsOut = JSON.parse(result.stdout);
  assert.ok(callsOut.findIndex(call => call[0] === 'wait') < callsOut.findIndex(call => call[0] === 'bounds'));
  assert.deepEqual(callsOut.find(call => call[0] === 'wait')[1], { state: 'visible' });
});
test('recorded comparisons hold for the configured wall-clock duration', async () => {
  const durations = [];
  const originalSetTimeout = global.setTimeout;
  global.setTimeout = (callback, duration) => { durations.push(duration); callback(); return 0; };
  const page = {
    clock: { install: async () => {}, fastForward: async () => {} },
    goto: async () => {}, evaluate: async () => {},
    locator: () => ({ first: () => ({ waitFor: async () => {}, boundingBox: async () => ({ x: 1, y: 2, width: 30, height: 40 }) }) }),
    mouse: { move: async () => {} }, video: () => ({ saveAs: async () => {} }),
  };
  const browser = { newContext: async () => ({ newPage: async () => page, close: async () => {} }), close: async () => {} };
  const changed = structuredClone(recipe);
  changed.comparison.composition.enabled = false;
  const dir = path.join(root, '.tmp', 'demo', 'duration-basic');
  fs.mkdirSync(dir, { recursive: true });
  try {
    const result = await captureComparison(changed, dir, { playwright: { chromium: { launch: async () => browser } } });
    assert.deepEqual(durations, changed.comparison.shots.map(shot => shot.durationMs));
    assert.deepEqual(result.events.map(event => event.durationMs), changed.comparison.shots.map(shot => shot.durationMs));
  } finally { global.setTimeout = originalSetTimeout; fs.rmSync(dir, { recursive: true, force: true }); }
});

test('recipe edits remain subject to viewport and target URL validation', { tags: ['validation'] }, () => {
  const invalidViewport = structuredClone(recipe);
  invalidViewport.viewports[0].width = -1;
  assert.equal(validate(invalidViewport).ok, false);
  const invalidUrl = structuredClone(recipe);
  invalidUrl.comparison.targets.after.url = 'javascript:alert(1)';
  assert.equal(validate(invalidUrl).ok, false);
});
