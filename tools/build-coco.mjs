// Turns Mixamo FBX exports into files the deck loads.
//
//   Model + clips (one file):
//     node build-coco.mjs --mesh coco_tpose.fbx --out ../public/coco.glb Idle.fbx Walking.fbx Sitting.fbx Waving.fbx
//   Clips only (add later without rebuilding the model):
//     node build-coco.mjs --anims-only --out ../public/anims/extra.glb Running.fbx Typing.fbx
//
// Each clip is named after its file: "Sitting Typing.fbx" -> sitting_typing. Name files after the deck's
// pose slots (see ANIM in index.html: run, typing, pick_up, thinking, texting, waiting, cheer...) and they
// are used automatically. Options: --ratio 0.18 (mesh detail kept), --tex 1536 (texture size, px).
import {execFileSync} from 'node:child_process';
import {mkdtempSync, existsSync, chmodSync} from 'node:fs';
import {tmpdir} from 'node:os';
import path from 'node:path';
import {createRequire} from 'node:module';
import {NodeIO} from '@gltf-transform/core';
import {weld, simplify, textureCompress, resample, prune, dedup} from '@gltf-transform/functions';
import {MeshoptSimplifier} from 'meshoptimizer';
import sharp from 'sharp';

const args=process.argv.slice(2), opt={ratio:0.18, tex:1536}, files=[];
for(let i=0;i<args.length;i++){const a=args[i];
  if(a==='--mesh')opt.mesh=args[++i]; else if(a==='--out')opt.out=args[++i]; else if(a==='--anims-only')opt.animsOnly=true;
  else if(a==='--ratio')opt.ratio=+args[++i]; else if(a==='--tex')opt.tex=+args[++i]; else files.push(a);}
if(!opt.out||(!opt.mesh&&!opt.animsOnly)||(opt.animsOnly&&!files.length)){console.error('Usage: see the top of build-coco.mjs');process.exit(1)}

const require=createRequire(import.meta.url);
const bin=path.join(path.dirname(require.resolve('fbx2gltf/package.json')),'bin',process.platform==='win32'?'Windows_NT':process.platform==='darwin'?'Darwin':'Linux',process.platform==='win32'?'FBX2glTF.exe':'FBX2glTF');
if(process.platform!=='win32')chmodSync(bin,0o755);
const tmp=mkdtempSync(path.join(tmpdir(),'coco-'));
const io=new NodeIO();
const clipName=f=>path.basename(f,path.extname(f)).toLowerCase().replace(/^[0-9a-f]{8}-/,'').replace(/[^a-z0-9]+/g,'_').replace(/^_|_$/g,'');
async function convert(f,i){if(!existsSync(f))throw new Error('Not found: '+f);const o=path.join(tmp,'f'+i);execFileSync(bin,['-b','-i',f,'-o',o],{stdio:'pipe'});return io.read(o+'.glb')}

const base=await convert(opt.animsOnly?files[0]:opt.mesh,0), R=base.getRoot();
R.listAnimations().forEach(a=>a.dispose());
const byName=new Map(R.listNodes().map(n=>[n.getName(),n])), buf=R.listBuffers()[0];
let k=1;
for(const f of files){const d=await convert(f,k++), src=d.getRoot().listAnimations();
  src.forEach((a,j)=>{const na=base.createAnimation(clipName(f)+(src.length>1?'_'+j:''));let n=0;
    for(const ch of a.listChannels()){const t=byName.get(ch.getTargetNode().getName());if(!t)continue;const s=ch.getSampler();
      const cp=acc=>base.createAccessor().setType(acc.getType()).setArray(acc.getArray().slice()).setBuffer(buf);
      const ns=base.createAnimationSampler().setInput(cp(s.getInput())).setOutput(cp(s.getOutput())).setInterpolation(s.getInterpolation());
      na.addSampler(ns);na.addChannel(base.createAnimationChannel().setTargetNode(t).setTargetPath(ch.getTargetPath()).setSampler(ns));n++}
    console.log(`clip ${na.getName()}: ${n} bone tracks`)})}
if(opt.animsOnly){ // keep the skeleton and clips, drop the mesh and texture
  for(const n of R.listNodes()){n.setMesh(null);n.setSkin(null)}
  R.listMeshes().forEach(m=>m.dispose());R.listSkins().forEach(s=>s.dispose());R.listTextures().forEach(t=>t.dispose());R.listMaterials().forEach(m=>m.dispose());
  await base.transform(resample(),dedup(),prune({keepLeaves:true}));
}else{
  await MeshoptSimplifier.ready;
  await base.transform(weld(),simplify({simplifier:MeshoptSimplifier,ratio:opt.ratio,error:0.002}),resample(),dedup(),prune({keepLeaves:true}),
    textureCompress({encoder:sharp,targetFormat:'jpeg',resize:[opt.tex,opt.tex],quality:85}));
}
await io.write(opt.out,base);
console.log('wrote',opt.out);
