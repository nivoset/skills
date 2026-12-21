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

test('recording closes each shot context before saving video', async () => {
  const actions = [], contexts = [];
  const page = {
    clock: {
      install: async options => actions.push(['clock', options]),
      fastForward: async durationMs => actions.push(['fastForward', durationMs]),
    },
    goto: async () => {}, evaluate: async (_callback, value) => { if (value?.x !== undefined) actions.push(['scroll', value]); },
    locator: () => ({ click: async () => actions.push('click'), first: () => ({
      waitFor: async () => actions.push('waitFor'),
      boundingBox: async () => { actions.push('boundingBox'); return { x: 10, y: 10, width: 320, height: 180 }; },
    }) }),
    video: () => ({ saveAs: async () => { assert.equal(actions.at(-1), 'close'); actions.push('save'); } }),
    mouse: { move: async (...args) => actions.push(['mouse', ...args]) },
  };
  const browser = {
    newContext: async options => {
      const context = { options, newPage: async () => page, close: async () => actions.push('close') };
      contexts.push(context);
      return context;
    },
    close: async () => {},
  };
  const changed = structuredClone(recipe);
  changed.comparison.composition.enabled = false;
  changed.comparison.shots[1].action = 'click';
  const dir = path.join(root, '.tmp', 'demo', 'lifecycle-basic');
  fs.mkdirSync(dir, { recursive: true });
  try {
  await captureComparison(changed, dir, { playwright: { chromium: { launch: async () => browser } } });
  assert.equal(contexts.filter(item => item.options.recordVideo).length, recipe.comparison.shots.length);
  assert.equal(actions.filter(item => item === 'save').length, recipe.comparison.shots.length);
  assert.equal(actions.filter(item => Array.isArray(item) && item[0] === 'clock').length, recipe.comparison.shots.length);
  assert.deepEqual(
    actions.filter(item => Array.isArray(item) && item[0] === 'fastForward').map(item => item[1]),
    recipe.comparison.shots.map(shot => shot.durationMs),
  );
  assert.ok(actions.some(item => Array.isArray(item) && item[0] === 'scroll'));
  assert.ok(actions.some(item => Array.isArray(item) && item[0] === 'mouse' && item[1] === 170 && item[2] === 100));
  assert.ok(actions.includes('click'));
  for (const [index, action] of actions.entries()) {
    if (action === 'boundingBox') assert.equal(actions[index - 1], 'waitFor');
  }
  } finally { fs.rmSync(dir, { recursive: true, force: true }); }
});
test('manifest refuses SUCCESS when a requirement lacks pass evidence', () => {
  const dir = path.join(root, '.tmp', 'demo', 'manifest-basic');
  fs.mkdirSync(dir, { recursive: true });
  try { assert.throws(() => manifest(dir, recipe, { events: [], overlays: [] }, 'SUCCESS'), /without pass evidence/); }
  finally { fs.rmSync(dir, { recursive: true, force: true }); }
});
test('manifest refuses SUCCESS when requirement evidence is only skipped or missing an outcome', () => {
  for (const event of [
    { requirementId: 'REQ-1', stepId: 'step-1', outcome: 'skipped' },
    { requirementId: 'REQ-1', stepId: 'step-1' },
  ]) {
    const dir = path.join(root, '.tmp', 'demo', `manifest-outcome-${event.outcome || 'missing'}-basic`);
    fs.mkdirSync(dir, { recursive: true });
    try { assert.throws(() => manifest(dir, recipe, { events: [event], overlays: [] }, 'SUCCESS'), /without pass evidence/); }
    finally { fs.rmSync(dir, { recursive: true, force: true }); }
  }
});
test('CLI reports SUCCESS only when every requirement has pass evidence', () => {
  const requirements = [{ id: 'REQ-1' }, { id: 'REQ-2' }];
  assert.equal(captureStatus([], requirements), 'ASSERTION_FAILED');
  assert.equal(captureStatus([{ requirementId: 'REQ-1', outcome: 'pass' }], requirements), 'ASSERTION_FAILED');
  assert.equal(captureStatus([
    { requirementId: 'REQ-1', outcome: 'pass' },
    { requirementId: 'REQ-2', outcome: 'skipped' },
  ], requirements), 'ASSERTION_FAILED');
  assert.equal(captureStatus([
    { requirementId: 'REQ-1', outcome: 'pass' },
    { requirementId: 'REQ-2', outcome: 'pass' },
  ], requirements), 'SUCCESS');
  assert.equal(captureStatus([
    { requirementId: 'REQ-1', outcome: 'pass' },
    { requirementId: 'REQ-2', outcome: 'pass' },
    { requirementId: 'REQ-2', outcome: 'fail' },
  ], requirements), 'ASSERTION_FAILED');
});
test('legacy capture rejects unsafe navigation before goto', async () => {
  for (const action of ['navigate', 'assert-url']) {
    for (const url of ['javascript:alert(1)', '//evil.test/path', String.raw`/\evil.test/path`]) {
      const changed = structuredClone(recipe);
      changed.comparison.status = 'current-behavior';
      changed.requirements[0].steps = [{ id: 'step-1', action, url }];
      const navigated = [];
      const page = {
        evaluate: async () => [],
        goto: async value => navigated.push(value),
        url: () => changed.target.url,
      };
      const browser = {
        newContext: async () => ({ newPage: async () => page, close: async () => {} }),
        close: async () => {},
      };
      const run = path.join(root, '.tmp', 'demo', `legacy-origin-${action}-${url.length}`);
      try {
        const result = await captureLegacy(changed, run, [{ name: 'standard', width: 1440, height: 900 }], {
          playwright: { chromium: { launch: async () => browser } },
        });
        assert.equal(result.events[0].outcome, 'fail');
        assert.deepEqual(navigated, []);
      } finally { fs.rmSync(run, { recursive: true, force: true }); }
    }
  }
});
test('legacy command targets use argv execution without a shell', async () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = { command: ['/usr/bin/true'], healthUrl: 'http://127.0.0.1:3000' };
  changed.timeouts.startupMs = 5;
  changed.requirements[0].steps = [{ id: 'step-1', action: 'navigate', url: '/' }];
  const calls = [];
  const childProcess = {
    execFile: (...args) => {
      calls.push(args);
      return { kill: () => {} };
    },
  };
  const page = { evaluate: async () => [], goto: async () => {}, url: () => changed.target.healthUrl };
  const browser = {
    newContext: async () => ({ newPage: async () => page, close: async () => {} }),
    close: async () => {},
  };
  const run = path.join(root, '.tmp', 'demo', 'legacy-argv-basic');
  try {
    await captureLegacy(changed, run, [{ name: 'standard', width: 1440, height: 900 }], {
      childProcess,
      fetch: async () => ({ ok: true }),
      playwright: { chromium: { launch: async () => browser } },
    });
    assert.equal(calls.length, 1);
    assert.equal(calls[0][0], '/usr/bin/true');
    assert.deepEqual(calls[0][1], []);
    assert.notEqual(calls[0][2].shell, true);
  } finally { fs.rmSync(run, { recursive: true, force: true }); }
});
test('legacy command capture validates, probes, and navigates with one canonical origin', async () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = {
    command: ['/usr/bin/true'],
    url: 'http://127.0.0.1:3100/app',
    healthUrl: 'http://127.0.0.1:3200/health',
  };
  changed.requirements[0].steps = [{ id: 'step-1', action: 'navigate', url: '/dashboard' }];
  assert.equal(validate(changed).ok, false);
  changed.target.healthUrl = 'http://127.0.0.1:3100/health';
  assert.equal(validate(changed).ok, true);
  const probes = [];
  const navigated = [];
  const page = {
    evaluate: async () => [],
    goto: async value => navigated.push(value),
    url: () => navigated.at(-1),
  };
  const browser = {
    newContext: async () => ({ newPage: async () => page, close: async () => {} }),
    close: async () => {},
  };
  const run = path.join(root, '.tmp', 'demo', 'legacy-canonical-origin-basic');
  try {
    await captureLegacy(changed, run, [{ name: 'standard', width: 1440, height: 900 }], {
      childProcess: { execFile: () => ({ kill: () => {} }) },
      fetch: async value => { probes.push(value); return { ok: true }; },
      playwright: { chromium: { launch: async () => browser } },
    });
    assert.deepEqual(probes, [changed.target.healthUrl]);
    assert.deepEqual(navigated, ['http://127.0.0.1:3100/dashboard']);
    assert.equal(new URL(navigated[0]).origin, new URL(changed.target.url).origin);
  } finally { fs.rmSync(run, { recursive: true, force: true }); }
});
test('legacy screenshot paths remain inside the run directory', async () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.viewports = [{ name: '../escape', width: 1440, height: 900 }];
  changed.requirements[0].steps = [{ id: 'step-1', action: 'screenshot' }];
  assert.equal(validate(changed).ok, false);
  const run = path.join(root, '.tmp', 'demo', 'legacy-shot-basic');
  const outside = path.join(path.dirname(run), 'escape-REQ-1-step-1.png');
  fs.mkdirSync(run, { recursive: true });
  const page = {
    evaluate: async () => [],
    screenshot: async options => fs.writeFileSync(options.path, 'shot'),
    url: () => changed.target.url,
  };
  const browser = {
    newContext: async () => ({ newPage: async () => page, close: async () => {} }),
    close: async () => {},
  };
  try {
    await captureLegacy(changed, run, changed.viewports, {
      playwright: { chromium: { launch: async () => browser } },
    });
    assert.equal(fs.existsSync(outside), false);
    assert.equal(fs.existsSync(path.join(run, 'escape-REQ-1-step-1.png')), true);
  } finally {
    fs.rmSync(run, { recursive: true, force: true });
    fs.rmSync(outside, { force: true });
  }
});
test('legacy wait-for uses a locator condition instead of a timeout', async () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.requirements[0].steps = [{ id: 'step-1', action: 'wait-for', selector: '#ready' }];
  const waits = [];
  const page = {
    evaluate: async () => [],
    locator: selector => ({ waitFor: async options => waits.push([selector, options]) }),
    url: () => changed.target.url,
  };
  const browser = {
    newContext: async () => ({ newPage: async () => page, close: async () => {} }),
    close: async () => {},
  };
  const run = path.join(root, '.tmp', 'demo', 'legacy-wait-basic');
  try {
    const result = await captureLegacy(changed, run, changed.viewports, {
      playwright: { chromium: { launch: async () => browser } },
    });
    assert.equal(result.events[0].outcome, 'pass');
    assert.deepEqual(waits, [['#ready', { state: 'visible' }]]);
  } finally { fs.rmSync(run, { recursive: true, force: true }); }
});
