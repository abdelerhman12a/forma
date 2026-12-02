// node export_parts.mjs script.forma parts.json outdir  -> one GLB per named part + manifest.json
// Avoids slow union booleans for scenes with many disjoint parts (70 parts: 0.2 s vs >2 min unioned).
import {readFile,writeFile,mkdir} from 'node:fs/promises';
import {loadForma} from '../../lib/index.mjs';
const [,, src, partsFile, out] = process.argv;
const parts = JSON.parse(await readFile(partsFile,'utf8'));
await mkdir(out,{recursive:true});
const s=(await loadForma()).createSession();
const obs=s.eval(await readFile(src,'utf8'),{dialect:'pipe',strict:true});
if(/NM=[1-9]/.test(obs.text)) console.error('WARN: non-manifold part');
for(const p of parts) await writeFile(`${out}/${p}.glb`, s.exportBytes('glb',{part:p}));
await writeFile(`${out}/manifest.json`, JSON.stringify(parts));
console.log('exported',parts.length,'parts');
