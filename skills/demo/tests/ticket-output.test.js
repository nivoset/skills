const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const os = require('node:os');
const cp = require('node:child_process');
const { validate } = require('../src/recipe/validate');
const { resolveRun, outputRoot } = require('../src');
const { createMain } = require('../src/cli/main');
const baseRecipe = require('../references/recipe-example.json');
const id = `${process.pid}-${Date.now()}`;
const ticket = `demo-test-output-${id}`;
const recipe = () => { const value = structuredClone(baseRecipe); value.source.changeId = ticket; return value; };
const clean = run => fs.rmSync(run, { recursive: true, force: true });

test('output roots default to canonical ticket directory and allow only its exact explicit path', () => {
  const value = recipe();
  assert.equal(validate(value).ok, true);
  value.outputs = { root: outputRoot(value) };
  assert.equal(validate(value).ok, true);
  for (const wrong of ['/tmp/not-demo/nested/exfil', '/tmp/demo/another-ticket', '/tmp/demoish/ticket', '/tmp/demo/../demo-escape']) {
    value.outputs.root = wrong;
    const result = validate(value);
    assert.equal(result.ok, false);
    assert.ok(result.errors.includes('outputs.root: must equal /tmp/demo/<sanitized source.changeId>'));
  }
  value.outputs.root = path.join(process.cwd(), 'local-demo-output');
  assert.equal(validate(value).ok, false);
});

test('ticket output containment rejects a symlink at the expected ticket root', () => {
  const value = recipe();
  const root = outputRoot(value);
  const outside = fs.mkdtempSync(path.join(os.tmpdir(), `demo-outside-${id}-`));
  fs.mkdirSync('/tmp/demo', { recursive: true });
  try {
    fs.symlinkSync(outside, root);
    assert.equal(validate(value).ok, false);
    assert.throws(() => resolveRun(`20261112000000-${id.slice(-6)}`, value), /run path escapes demo output root/);
  } finally { fs.rmSync(root, { force: true }); fs.rmSync(outside, { recursive: true, force: true }); }
});

test('review, run, and verify-manifest use the ticket-scoped output root', async () => {
  const value = recipe();
  const source = path.join(os.tmpdir(), `demo-recipe-${id}.json`);
  const runId = `20261112000000-${id.slice(-6)}`;
  const run = path.join(outputRoot(value), runId);
  fs.writeFileSync(source, JSON.stringify(value));
  const logs = [];
  const main = createMain({
    DEMO_ROOT: '/tmp/demo', VERSION: '1', CODES: {BLOCKED:11,ARTIFACT_FAILED:30,NEEDS_CLARIFICATION:10,ASSERTION_FAILED:22},
    validate, canon: JSON.stringify, option: (args,name,{required=false}={}) => { const i=args.indexOf(name), v=i<0?undefined:args[i+1]; if(v&&!v.startsWith('-'))return v; if(required)throw Error(`${name} requires a non-flag value`); },
    resolveRun, runId: () => runId, read: file => JSON.parse(fs.readFileSync(file,'utf8')),
    review: (dir) => { fs.mkdirSync(path.join(dir,'review'),{recursive:true}); return 'hash'; },
    capture: async () => ({events:value.requirements.map(q=>({requirementId:q.id,outcome:'pass'})),artifacts:{}}),
    manifest: (dir,recipeValue) => { fs.writeFileSync(path.join(dir,'manifest.json'),JSON.stringify({schemaVersion:'1',runId,files:[]})); },
    recipeHash: () => 'hash',
  });
  const oldLog = console.log;
  console.log = (...args) => logs.push(args.join(' '));
  try {
    await main(['review','--recipe',source,'--run-id',runId]);
    assert.equal(fs.existsSync(path.join(run,'review')), true);
    await main(['run','--recipe',source,'--run-id',runId]);
    await main(['verify-manifest','--recipe',source,'--run-id',runId]);
    assert.ok(logs.some(line => line.includes('"valid":true')));
    await main(['verify-manifest','--recipe',source,'--latest']);
    assert.ok(logs.some(line => line.includes('"valid":true')));
    fs.rmSync(path.join(run,'manifest.json'));
    await main(['verify-manifest','--recipe',source,'--run-id',runId]);
    assert.equal(process.exitCode, 30);
  } finally {
    console.log = oldLog;
    process.exitCode = undefined;
    fs.rmSync(source,{force:true});
    clean(run);
  }
});


test('verify-manifest requires a valid recipe and stays independent of cwd', () => {
  const value = recipe();
  const source = path.join(os.tmpdir(), `demo-recipe-${id}.json`);
  fs.writeFileSync(source, JSON.stringify(value));
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), `demo-cwd-${id}-`));
  const bin = path.resolve(__dirname,'../bin/demo');
  try {
    const missing = cp.spawnSync(process.execPath,[bin,'verify-manifest','--run-id','nope'],{cwd,encoding:'utf8'});
    assert.equal(missing.status,10);
    const noManifest = cp.spawnSync(process.execPath,[bin,'verify-manifest','--recipe',source,'--run-id','nope'],{cwd,encoding:'utf8'});
    assert.equal(noManifest.status,30);
    assert.match(noManifest.stderr,/manifest not found/);
  } finally { fs.rmSync(source,{force:true}); fs.rmSync(cwd,{recursive:true,force:true}); }
});
test('verify-manifest refuses to inspect unticketed output', () => {
  const value = recipe();
  delete value.source.changeId;
  const source = path.join(os.tmpdir(), `demo-unticketed-recipe-${id}.json`);
  const cwd = fs.mkdtempSync(path.join(os.tmpdir(), `demo-unticketed-cwd-${id}-`));
  fs.writeFileSync(source, JSON.stringify(value));
  try {
    const result = cp.spawnSync(process.execPath,[path.resolve(__dirname,'../bin/demo'),'verify-manifest','--recipe',source,'--run-id','known-run'],{cwd,encoding:'utf8'});
    assert.equal(result.status,10);
    assert.match(result.stderr,/requires source.changeId/);
  } finally { fs.rmSync(source,{force:true}); fs.rmSync(cwd,{recursive:true,force:true}); }
});
