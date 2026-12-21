const cp=require('node:child_process');
const fs=require('node:fs');
const path=require('node:path');
const {outputRoot}=require('../recipe/validate');

const captureStatus=(events,requirements)=>{
  const everyRequirementPassed=(requirements||[]).length>0&&(requirements||[]).every(requirement=>
    events.some(event=>event.requirementId===requirement.id&&event.outcome==='pass'));
  return everyRequirementPassed&&!events.some(event=>event.outcome==='fail')?'SUCCESS':'ASSERTION_FAILED';
};

function createMain(deps){
  const {VERSION,CODES,validate,canon,option,resolveRun,runId,read,review,capture,manifest,recipeHash}=deps;
  const writeScript=(run,recipe)=>{
    const file=path.join(run,'review','script.json');
    fs.mkdirSync(path.dirname(file),{recursive:true});
    fs.writeFileSync(file,JSON.stringify(JSON.parse(canon(recipe)),null,2)+'\n');
    return file;
  };
  const fail=(message,code=1)=>{console.error(`ERROR: ${message}`);process.exitCode=code};

  return async function main(argv=process.argv.slice(2)){
    const [command,...args]=argv;
    if(command==='--help'||!command){
      console.log('demo validate --recipe FILE | review --recipe FILE --run-id ID | run --recipe FILE [--run-id ID] | verify-manifest --recipe FILE (--run-id ID|--latest) | doctor');
      return;
    }
    if(command==='doctor'){
      console.log(`demo ${VERSION}`);
      let blocked=false;
      try{require('@playwright/test');console.log('playwright: ok')}catch{console.error('playwright: missing (install package dependencies and Chromium locally)');blocked=true}
      const ffmpeg=cp.spawnSync('ffmpeg',['-hide_banner','-filters'],{encoding:'utf8'});
      if(ffmpeg.status===0){
        const filters=ffmpeg.stdout+ffmpeg.stderr;
        const required=['crop','scale','overlay','tpad','concat','zoompan'];
        const missing=required.filter(filter=>!new RegExp(`\\b${filter}\\b`).test(filters));
        console.log(`ffmpeg: ok (${required.filter(filter=>!missing.includes(filter)).join(', ')})`);
        if(missing.length){console.error(`ffmpeg filters missing: ${missing.join(', ')}`);blocked=true}
        const encoders=cp.spawnSync('ffmpeg',['-hide_banner','-encoders'],{encoding:'utf8'});
        if(!/\blibx264\b/.test(encoders.stdout+encoders.stderr)){console.error('ffmpeg H.264 encoder libx264: missing');blocked=true}
        else console.log('ffmpeg H.264 encoder libx264: ok');
      }else{
        console.error('ffmpeg: missing');
        blocked=true;
      }
      const ffprobe=cp.spawnSync('ffprobe',['-version'],{encoding:'utf8'});
      if(ffprobe.status===0)console.log('ffprobe: ok');
      else{console.error('ffprobe: missing (required to compose captured video)');blocked=true}
      if(blocked)process.exitCode=CODES.BLOCKED;
      return;
    }

    let recipeFile;
    try{recipeFile=option(args,'--recipe',{required:['validate','review','run','verify-manifest'].includes(command)})}
    catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}

    if(command==='validate'){
      try{
        const result=validate(read(recipeFile));
        if(!result.ok){console.error(result.errors.join('\n'));process.exitCode=CODES.BLOCKED}
        else console.log(JSON.stringify({valid:true,viewports:result.viewports}));
      }catch(error){fail(error.message,CODES.BLOCKED)}
      return;
    }

    if(command==='review'){
      let id;
      try{id=option(args,'--run-id',{required:true})}catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      const recipe=read(recipeFile);
      const result=validate(recipe);
      if(!result.ok)return fail(result.errors.join('\n'),CODES.BLOCKED);
      let run;
      try{run=resolveRun(id,recipe)}catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      if(!recipe.source?.changeId&&!recipe.source?.citation)return fail('source.changeId or source.citation is required for review provenance',CODES.NEEDS_CLARIFICATION);
      fs.mkdirSync(run,{recursive:true});
      const featureHash=review(run,recipe);
      const hash=recipeHash(recipe,canon);
      const script=writeScript(run,recipe);
      fs.writeFileSync(path.join(run,'review','review.json'),JSON.stringify({runId:id,featureHash,recipeHash:hash,status:'informational'},null,2));
      console.log(`RUN_ID=${id}\nFEATURE_HASH=${featureHash}\nRECIPE_HASH=${hash}\nSCRIPT=${script}`);
      return;
    }

    if(command==='verify-manifest'){
      let id;
      try{id=option(args,'--run-id')}catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      if(args.includes('--run-id')&&!id)return fail('--run-id requires a non-flag value',CODES.NEEDS_CLARIFICATION);
      const latest=args.includes('--latest');
      if((!latest&&!id)||(latest&&id))return fail('verify-manifest requires exactly one of --run-id ID or --latest',CODES.NEEDS_CLARIFICATION);
      let recipe;
      try{recipe=read(recipeFile)}catch(error){return fail(error.message,CODES.BLOCKED)}
      const validation=validate(recipe);
      if(!validation.ok)return fail(validation.errors.join('\n'),CODES.BLOCKED);
      if(!recipe.source?.changeId)return fail('verify-manifest requires source.changeId to identify the ticket output directory',CODES.NEEDS_CLARIFICATION);
      const ticketRoot=outputRoot(recipe);
      if(latest){
        try{id=fs.readdirSync(ticketRoot,{withFileTypes:true}).filter(entry=>entry.isDirectory()&&/^\d{14}-[a-f0-9]{6}$/.test(entry.name)&&fs.existsSync(path.join(ticketRoot,entry.name,'manifest.json'))).map(entry=>entry.name).sort().pop()}catch{}
      }
      if(!id)return fail('manifest not found',CODES.ARTIFACT_FAILED);
      let run;
      try{run=resolveRun(id,recipe)}catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      const manifestFile=path.join(run,'manifest.json');
      if(!fs.existsSync(manifestFile))return fail('manifest not found',CODES.ARTIFACT_FAILED);
      const value=read(manifestFile);
      const valid=value.schemaVersion==='1'&&Array.isArray(value.files)&&value.files.every(file=>fs.existsSync(path.join(path.dirname(manifestFile),file.path)));
      console.log(JSON.stringify({valid,runId:value.runId,status:value.status}));
      if(!valid)process.exitCode=CODES.ARTIFACT_FAILED;
      return;
    }

    if(command==='run'){
      const recipe=read(recipeFile);
      const validation=validate(recipe);
      if(!validation.ok)return fail(validation.errors.join('\n'),CODES.BLOCKED);
      let id;
      try{
        id=option(args,'--run-id');
        if(args.includes('--run-id')&&!id)throw new Error('--run-id requires a non-flag value');
        id=id||runId();
      }catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      let run;
      try{run=resolveRun(id,recipe)}catch(error){return fail(error.message,CODES.NEEDS_CLARIFICATION)}
      fs.mkdirSync(run,{recursive:true});
      const script=writeScript(run,recipe);
      fs.writeFileSync(path.join(run,'recipe.frozen.json'),canon(recipe));
      fs.writeFileSync(path.join(run,'recipe.sha256'),recipeHash(recipe,canon));
      try{
        const result=await capture(recipe,run);
        const status=captureStatus(result.events,recipe.requirements);
        manifest(run,recipe,result,status);
        if(status==='SUCCESS'){
          console.log(`MP4=${result.artifacts?.mp4||'not-composed'}\nCONTACT_SHEET=${result.artifacts?.contactSheet||'not-composed'}\nMANIFEST=${path.join(run,'manifest.json')}\nSCRIPT=${script}`);
          process.exitCode=0;
        }else{
          console.error(`DEMO FAILED: ${status}`);
          console.error(`MANIFEST=${path.join(run,'manifest.json')}\nSCRIPT=${script}`);
          process.exitCode=CODES[status]||CODES.ASSERTION_FAILED;
        }
      }catch(error){
        manifest(run,recipe,error.result||null,error.code||'BLOCKED');
        console.error(error.message);
        console.error(`MANIFEST=${path.join(run,'manifest.json')}\nSCRIPT=${script}`);
        process.exitCode=CODES[error.code]||CODES.BLOCKED;
      }
      return;
    }
    fail(`unknown command: ${command}`,CODES.NEEDS_CLARIFICATION);
  };
}

module.exports={createMain,captureStatus};
