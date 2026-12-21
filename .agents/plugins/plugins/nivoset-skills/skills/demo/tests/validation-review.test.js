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

test('demo is invocable for a direct recording journey', () => {
  assert.match(skill, /^disable-model-invocation:\s*false\s*$/m);
  assert.match(skill, /^user-invocable:\s*true\s*$/m);
});

test('valid recipe accepts explicit viewport and allow-listed steps', () => assert.equal(validate(recipe).ok, true));
test('unsafe recipe output is rejected before runtime', () => {
  const changed = structuredClone(recipe);
  changed.outputs = { root: '../captures' };
  assert.equal(validate(changed).ok, false);
});
test('current-behavior rejects shell strings and accepts argv arrays', () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = { command: 'npm start' };
  assert.equal(validate(changed).ok, false);
  changed.target = { command: ['npm', 'start'] };
  assert.equal(validate(changed).ok, false);
  changed.target.url = 'http://127.0.0.1:3000';
  assert.equal(validate(changed).ok, true);
});
test('command targets require one canonical origin and reject baseUrl', () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = { command: ['npm', 'start'] };
  changed.requirements[0].steps = [{ id: 'step-1', action: 'navigate', url: 'http://evil.test/' }];
  assert.equal(validate(changed).ok, false);
  changed.target.healthUrl = 'http://127.0.0.1:3000/health';
  changed.requirements[0].steps[0].url = 'http://127.0.0.1:3000/dashboard';
  assert.equal(validate(changed).ok, true);
  changed.requirements[0].steps[0].url = 'http://evil.test/';
  assert.equal(validate(changed).ok, false);
  changed.requirements[0].steps[0].url = '/dashboard';
  changed.target.baseUrl = 'http://evil.test/';
  assert.equal(validate(changed).ok, false);
});
test('comparison targets reject split URL and health-check origins', () => {
  const changed = structuredClone(recipe);
  changed.comparison.targets.before.healthUrl = 'http://127.0.0.1:3999/health';
  assert.equal(validate(changed).ok, false);
});
test('generated review has provenance on executable elements', () => assert.equal(validateReview(gherkin(recipe), recipe).ok, true));
test('review storyboard exposes both comparison target URLs', () => {
  const output = gherkin(recipe);
  assert.match(output, /targets\.before url=http:\/\/127\.0\.0\.1:3000/);
  assert.match(output, /targets\.after url=http:\/\/127\.0\.0\.1:3001/);
});
test('before-after storyboard uses desired user expectation naming and keeps before failures as comments', () => {
  const output = gherkin(recipe);
  assert.equal((output.match(/^\s*Scenario:/gm) || []).length, recipe.requirements[0].steps.length);
  assert.match(output, /Scenario: REQ-1\/step-1 desired user expectation/);
  assert.match(output, /Scenario: REQ-1\/step-2 desired user expectation/);
  assert.match(output, /beforeFailurePoint: the page at "\/"/);
  assert.match(output, /beforeFailure: does-not-meet-expected/);
  assert.match(output, /Given the product is in the after state/);
  assert.doesNotMatch(output, /Then the result does not satisfy/);
  assert.match(output, /Then the result satisfies "home route loads and is usable"/);
});
test('before-after recipes require one before and one after shot per requirement step', () => {
  const changed = structuredClone(recipe);
  changed.comparison.shots = changed.comparison.shots.filter(shot => !(shot.stepId === 'step-2' && shot.phase === 'after'));
  assert.equal(validate(changed).ok, false);
});
test('review rejects a journey whose requirements are not bound to recorded shots', () => {
  const changed = structuredClone(recipe);
  changed.requirements[0].steps.push({ id: 'unrecorded', action: 'navigate', url: '/missing' });
  assert.equal(validateReview(gherkin(changed), changed).ok, false);
});
test('canonical serialization is deterministic', () => assert.equal(canon({ b: 1, a: 2 }), '{"a":2,"b":1}'));

const testRecipeFile = (id, ticket) => {
  const value = structuredClone(recipe);
  value.source.changeId = ticket;
  const file = path.join(root, '.tmp', `${id}.json`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(value));
  return { value, file };
};
test('optional review exposes the exact readable recipe without requiring approval', { tags: ['validation'] }, () => {
  const id = `test-review-${Date.now()}`;
  const ticket = testTicket(id);
  const changed = structuredClone(recipe);
  changed.source.changeId = ticket;
  const file = path.join(root, '.tmp', `${id}.json`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(changed));
  const dir = path.join(fs.realpathSync.native('/tmp'), 'demo', ticket, id);
  const script = path.join(dir, 'review', 'script.json');
  try {
    const result = cli(['review', '--recipe', file, '--run-id', id]);
    assert.equal(result.status, 0, result.stderr);
    assert.ok(result.stdout.includes(`SCRIPT=${script}`), result.stdout);
    assert.deepEqual(JSON.parse(fs.readFileSync(script, 'utf8')), changed);
    assert.match(fs.readFileSync(script, 'utf8'), /\n  "source":/);
    assert.equal(fs.existsSync(path.join(dir, 'recipe.frozen.json')), false);
    assert.doesNotMatch(result.stdout + result.stderr, /approve|permission|required/i);
  } finally { fs.rmSync(file, { force: true }); removeRun(ticket, id); }
});
test('a validated recipe records directly from its exact frozen script', { tags: ['important', 'validation'] }, async () => {
  const id = `test-direct-run-${Date.now()}`;
  const ticket = testTicket(id);
  const dir = path.join('/tmp','demo',ticket,id);
  const output = [];
  const originalLog = console.log;
  const oldExitCode = process.exitCode;
  const main = createMain({
    CODES: { BLOCKED: 11, ARTIFACT_FAILED: 30, ASSERTION_FAILED: 22, NEEDS_CLARIFICATION: 10 },
    validate, canon, read: file => JSON.parse(fs.readFileSync(file, 'utf8')),
    option: (args, name, { required = false } = {}) => {
      const index = args.indexOf(name);
      const value = index < 0 ? undefined : args[index + 1];
      if (value && !value.startsWith('-')) return value;
      if (required) throw new Error(`${name} requires a non-flag value`);
    },
    resolveRun: (value, recipeValue) => { assert.equal(value, id); assert.equal(recipeValue.source.changeId, ticket); return dir; },
    runId: () => id,
    recipeHash: (value, serialize) => require('node:crypto').createHash('sha256').update(serialize(value)).digest('hex'),
    capture: async (value, run) => {
      const script = path.join(run, 'review', 'script.json');
      assert.ok(fs.existsSync(script));
      assert.deepEqual(JSON.parse(fs.readFileSync(script, 'utf8')), value);
      assert.equal(fs.existsSync(path.join(run, 'review', 'approval.json')), false);
      return { events: value.requirements.map(requirement => ({ requirementId: requirement.id, outcome: 'pass' })), artifacts: {} };
    },
    manifest: () => {},
  });
  console.log = value => output.push(value);
  try {
    const fixture = testRecipeFile(id, ticket);
    await main(['run', '--recipe', fixture.file, '--run-id', id]);
    assert.equal(process.exitCode, 0);
    assert.ok(output.some(value => value.includes(`SCRIPT=${path.join(dir, 'review', 'script.json')}`)));
    assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir, 'recipe.frozen.json'), 'utf8')), fixture.value);
    fs.writeFileSync(path.join(dir, 'review', 'review.json'), JSON.stringify({ recipeHash: 'older-preview' }));
    const changed = structuredClone(fixture.value);
    changed.comparison.targets.after.url = 'http://127.0.0.1:3999';
    assert.equal(validate(changed).ok, true);
    const changedFile = path.join('/tmp','demo',ticket,`${id}-changed.json`);
    fs.writeFileSync(changedFile, JSON.stringify(changed));
    await main(['run', '--recipe', changedFile, '--run-id', id]);
    assert.equal(process.exitCode, 0);
    assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir, 'review', 'script.json'), 'utf8')), changed);
    assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir, 'recipe.frozen.json'), 'utf8')), changed);
  } finally { console.log = originalLog; process.exitCode = oldExitCode; fs.rmSync(path.join(dir,`${id}-changed.json`),{force:true}); removeRun(ticket, id); }
});

test('review artifact exposes command argv and canonical URL for optional review', () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = {
    command: ['node', 'server.js', '--port', '3000'],
    healthUrl: 'http://127.0.0.1:3000/health',
  };
  assert.match(gherkin(changed), /argv=\["node","server\.js","--port","3000"\]/);
  assert.match(gherkin(changed), /url=http:\/\/127\.0\.0\.1:3000\/health/);
});
test('command review exposes the real execution directory and rejects invalid cwd values', () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = {
    command: ['node', 'server.js'],
    healthUrl: 'http://127.0.0.1:3000/health',
  };
  assert.match(gherkin(changed), new RegExp(`cwd=${root.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`));
  changed.target.cwd = 'tests';
  const previousCwd = process.cwd();
  try {
    process.chdir(path.dirname(root));
    assert.match(gherkin(changed), new RegExp(`cwd=${path.join(root, 'tests').replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`));
  } finally {
    process.chdir(previousCwd);
  }
  changed.target.cwd = path.join(root, 'tests');
  assert.match(gherkin(changed), new RegExp(`cwd=${changed.target.cwd.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}`));
  changed.target.cwd = path.join(root, 'missing-directory');
  assert.equal(validate(changed).ok, false);
  changed.target.cwd = path.join(root, 'package.json');
  assert.equal(validate(changed).ok, false);
});
test('optional review reports the command execution directory without changing validation', { tags: ['validation'] }, () => {
  const id = `test-review-cwd-${Date.now()}`;
  const ticket = testTicket(id);
  const dir = path.join('/tmp','demo',ticket,id);
  const changed = structuredClone(recipe);
  changed.source.changeId = ticket;
  changed.comparison.status = 'current-behavior';
  changed.target = { command: ['/usr/bin/true'], cwd: root, healthUrl: 'http://127.0.0.1:3000/health' };
  const file = path.join(root, '.tmp', `${id}.json`);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, JSON.stringify(changed));
  try {
    assert.equal(cli(['review', '--recipe', file, '--run-id', id]).status, 0);
    const reviewText = fs.readFileSync(path.join(dir, 'review', 'demo.feature.review'), 'utf8');
    assert.ok(reviewText.includes(`cwd=${root}`));
    assert.deepEqual(JSON.parse(fs.readFileSync(path.join(dir, 'review', 'script.json'), 'utf8')), changed);
  } finally { fs.rmSync(file, { force: true }); removeRun(ticket, id); }
});
test('review artifact exposes both command target URLs for optional review', () => {
  const changed = structuredClone(recipe);
  changed.comparison.status = 'current-behavior';
  changed.target = {
    command: ['node', 'server.js'],
    url: 'http://127.0.0.1:3000/app',
    healthUrl: 'http://127.0.0.1:3000/health',
  };
  const output = gherkin(changed);
  assert.match(output, /url=http:\/\/127\.0\.0\.1:3000\/app/);
  assert.match(output, /healthUrl=http:\/\/127\.0\.0\.1:3000\/health/);
});
test('review exposes shot storyboard details required for optional review', () => {
  const output = gherkin(recipe);
  for (const value of ['requirementId=REQ-1', 'stepId=step-1', 'phase=before', 'phase=after', 'route=/', 'focus=body', `framing=${recipe.comparison.shots[0].framing}`, 'durationMs=1500', `annotation=${recipe.comparison.shots[0].annotation}`]) {
    assert.match(output, new RegExp(value.replace('/', '\\/')));
  }
});
test('review provenance accepts outcomes containing spaces', () => assert.equal(validateReview(gherkin(recipe), recipe).ok, true));
test('comparison rejects malformed before-after configuration', () => {
  const changed = structuredClone(recipe);
  changed.comparison.targets.after.url = 'javascript:alert(1)';
  assert.equal(validate(changed).ok, false);
});
test('navigate and assert-url accept web or relative URLs and reject script URLs', () => {
  for (const action of ['navigate', 'assert-url']) {
    for (const url of ['http://127.0.0.1:3000/path', '/relative', 'relative/path']) {
      const changed = structuredClone(recipe);
      changed.requirements[0].steps = [{ id: 'step-1', action, url }];
      changed.comparison.status = 'current-behavior';
      assert.equal(validate(changed).ok, true, `${action} should accept ${url}`);
    }
    for (const url of ['https://example.test/path', 'javascript:alert(1)']) {
      const changed = structuredClone(recipe);
      changed.requirements[0].steps = [{ id: 'step-1', action, url }];
      changed.comparison.status = 'current-behavior';
      assert.equal(validate(changed).ok, false, `${action} should reject ${url}`);
    }
  }
});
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
      captureComparison(changed, path.join('/tmp','demo',testTicket(`origin-lock-${Date.now()}`),`run-${Date.now()}`), { playwright: { chromium: { launch: async () => browser } } }),
      /same-origin relative path/,
    );
    assert.deepEqual(navigated, []);
  });
}
