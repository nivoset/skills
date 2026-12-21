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


test('union crop is stable, padded, 16:9, and clamped to viewport', () => {
  const crop = unionCrop16x9({ x: 100, y: 100, width: 200, height: 100 }, { x: 140, y: 90, width: 260, height: 160 }, { width: 1440, height: 900 }, 32);
  assert.deepEqual(crop, { x: 58, y: 62, width: 384, height: 216 });
  assert.equal(crop.width / crop.height, 16 / 9);
});
test('composition rejects unsafe paths and numeric values', () => {
  for (const output of unsafeRelativePaths) {
    assert.throws(() => validateComposition({
      output,
      shots: [{ input: 'a.webm', crop: { x: 0, y: 0, width: 1, height: 1 }, durationMs: 1 }],
    }));
  }
  assert.throws(() => validateComposition({ output: 'out.mp4', shots: [{ input: 'a.webm', durationMs: 'oops' }] }));
  assert.throws(() => validateComposition({ output: 'out.mp4', shots: [{ input: 'http://evil.test/a.webm', crop: { x: 0, y: 0, width: 1, height: 1 }, durationMs: 1 }] }));
});
test('Prime composition rejects the JavaScript unsafe-path fixtures before subprocess', () => {
  const script = [
    'import importlib.util,json,sys',
    "spec=importlib.util.spec_from_file_location('prime',sys.argv[1])",
    'mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)',
    'paths=json.loads(sys.stdin.read())',
    'results=[]',
    'class SubprocessCalled(Exception): pass',
    'def called(*args,**kwargs): raise SubprocessCalled()',
    'mod.shutil.which=lambda name:"/usr/bin/ffmpeg"',
    'mod.subprocess.run=called',
    'for value in paths:',
    '  try: mod.compose(["-i",value,"out.mp4"])',
    '  except ValueError: results.append("rejected")',
    '  except SubprocessCalled: results.append("called")',
    'print(json.dumps(results))',
  ].join('\n');
  const result = cp.spawnSync('python3', ['-c', script, primeReference], {
    input: JSON.stringify(unsafeRelativePaths),
    encoding: 'utf8',
    env: { ...process.env, PYTHONDONTWRITEBYTECODE: '1' },
  });
  assert.equal(result.status, 0, result.stderr);
  assert.deepEqual(JSON.parse(result.stdout), unsafeRelativePaths.map(() => 'rejected'));
});
test('ffmpeg args use hard concat and only approved filters', () => {
  const args = buildFfmpegArgs({ output: 'demo.mp4', contactSheet: 'contact.jpg', shots: [
    { input: 'before.webm', labelPng: 'before.png', crop: { x: 0, y: 0, width: 1280, height: 720 }, durationMs: 1000 },
    { input: 'after.webm', labelPng: 'after.png', crop: { x: 0, y: 0, width: 1280, height: 720 }, durationMs: 1000 },
  ] });
  const joined = [...args.video, ...args.contactSheet].join(' ');
  for (const filter of ['crop=', 'scale=', 'overlay=', 'tpad=', 'concat=']) assert.match(joined, new RegExp(filter));
  assert.doesNotMatch(joined, /drawtext|subtitles|xfade|(?:^|[,;])pad=|tile=|]null/);
  assert.deepEqual(args.video.slice(-2), ['-y', 'demo.mp4']);
});
test('contact sheet crops both inputs and joins equal 16:9 stills', () => {
  const args = buildFfmpegArgs({ output: 'demo.mp4', contactSheet: 'contact.jpg', shots: [
    { input: 'before.webm', crop: { x: 10, y: 20, width: 960, height: 540 }, durationMs: 1000 },
    { input: 'after.webm', crop: { x: 30, y: 40, width: 1280, height: 720 }, durationMs: 1000 },
  ] }).contactSheet.join(' ');
  assert.match(args, /\[0:v\]crop=960:540:10:20,scale=640:360/);
  assert.match(args, /\[1:v\]crop=1280:720:30:40,scale=640:360/);
  assert.match(args, /hstack=inputs=2/);
});
test('generated contact-sheet ffmpeg args execute', () => {
  const dir = path.join('/tmp','demo',testTicket(`ffmpeg-sheet-${Date.now()}`),`run-${Date.now()}`);
  fs.mkdirSync(dir, { recursive: true });
  for (const [name, color] of [['before.mp4', 'red'], ['after.mp4', 'blue']]) {
    const made = cp.spawnSync('ffmpeg', ['-loglevel', 'error', '-f', 'lavfi', '-i', `color=c=${color}:s=640x360:r=30`, '-t', '1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-y', name], { cwd: dir, encoding: 'utf8' });
    assert.equal(made.status, 0, made.stderr);
  }
  const args = buildFfmpegArgs({ output: 'demo.mp4', contactSheet: 'contact.jpg', shots: [
    { input: 'before.mp4', crop: { x: 0, y: 0, width: 640, height: 360 }, durationMs: 500 },
    { input: 'after.mp4', crop: { x: 0, y: 0, width: 640, height: 360 }, durationMs: 500 },
  ] });
  const result = cp.spawnSync('ffmpeg', ['-loglevel', 'error', ...args.contactSheet], { cwd: dir, encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  fs.rmSync(dir, { recursive: true, force: true });
});
test('generated ffmpeg args execute push-in and concat', () => {
  const dir = path.join('/tmp','demo',testTicket(`ffmpeg-probe-${Date.now()}`),`run-${Date.now()}`);
  fs.mkdirSync(dir, { recursive: true });
  for (const [name, color] of [['before.mp4', 'red'], ['after.mp4', 'blue']]) {
    const made = cp.spawnSync('ffmpeg', ['-loglevel', 'error', '-f', 'lavfi', '-i', `color=c=${color}:s=640x360:r=30`, '-t', '1', '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-y', name], { cwd: dir, encoding: 'utf8' });
    assert.equal(made.status, 0, made.stderr);
  }
  const args = buildFfmpegArgs({ output: 'demo.mp4', shots: [
    { input: 'before.mp4', crop: { x: 0, y: 0, width: 640, height: 360 }, durationMs: 500, zoom: 'push-in' },
    { input: 'after.mp4', crop: { x: 0, y: 0, width: 640, height: 360 }, durationMs: 500, zoom: 'static' },
  ] });
  const result = cp.spawnSync('ffmpeg', ['-loglevel', 'error', ...args.video], { cwd: dir, encoding: 'utf8' });
  assert.equal(result.status, 0, result.stderr);
  fs.rmSync(dir, { recursive: true, force: true });
});
