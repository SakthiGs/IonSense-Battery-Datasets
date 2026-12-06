// Validate the exact engine embedded in the dashboard against the live catalogue.
import fs from 'node:fs';
import assert from 'node:assert/strict';
const home=fs.readFileSync('docs/index.html','utf8');
const src=home.split('/* RESEARCH_GAP_ENGINE_START */')[1]?.split('/* RESEARCH_GAP_ENGINE_END */')[0];
assert.ok(src,'Research gap engine missing');
const generate=Function(src+'\nreturn researchGapCandidates;')();
const records=JSON.parse(fs.readFileSync('docs/datasets.json','utf8'));
const uses=JSON.parse(fs.readFileSync('docs/research_uses.json','utf8')).datasets;
const known=new Set(records.map(d=>d.id));const keys=new Set();let associations=0;
for(const [id,entry] of Object.entries(uses)){
 assert.ok(known.has(id),'Unknown resource '+id);
 const d=records.find(r=>r.id===id);
 for(const p of entry.papers||[]){
  const g=generate(p,d);associations++;keys.add(g.paper_key);
  assert.ok(g.paper_key&&g.paper_title&&g.dataset_id===id);
  assert.equal(g.evidence_level,'E0');
  assert.match(g.status,/not a verified/);
  assert.ok(g.suggestions.length>=1&&g.suggestions.length<=2);
  for(const s of g.suggestions)assert.ok(s.category&&s.question&&s.experiment);
  assert.equal(g.basis.source_evidence,String(p.evidence||''));
  assert.ok(g.verification.includes('not evidence'));
 }
}
assert.ok(associations>0);assert.ok(home.includes('researchGapPanel(p,d)'));assert.ok(home.includes('research_gap_candidates:'));
console.log('Research gap hypotheses: '+associations+' associations; '+keys.size+' unique DOI/title keys. All E0.');
