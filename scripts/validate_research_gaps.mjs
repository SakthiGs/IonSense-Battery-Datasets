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
  assert.ok(['E0','E1','E2','E3'].includes(g.evidence_level));
  if(g.review){
   // E3 is the ledger's E2 lifted by a sound novelty screen; every other level is the ledger's own.
   if(g.evidence_level==='E3'){assert.equal(g.review.evidence_level,'E2');assert.ok(g.novelty_screen);assert.match(g.status,/Novelty screened/);assert.notEqual(g.novelty_screen.conclusion,'answered');}
   else {assert.equal(g.evidence_level,g.review.evidence_level);assert.match(g.status,/novelty not established/);}
   assert.ok(g.review.already_done&&g.review.rationale&&g.review.prerequisites&&g.review.success_criterion&&g.review.review_scope);assert.ok(g.review.sources.length);for(const s of g.review.sources)assert.ok(/^https:\/\//.test(s.url)&&s.locator&&s.finding);}
  else {assert.equal(g.evidence_level,'E0');assert.match(g.status,/not a verified/);}
  assert.ok(g.suggestions.length>=1&&g.suggestions.length<=2);
  for(const s of g.suggestions)assert.ok(s.category&&s.question&&s.experiment);
  assert.equal(g.basis.source_evidence,String(p.evidence||''));
  assert.ok(g.verification.includes('not evidence'));
 }
}
assert.ok(associations>0);assert.ok(home.includes('researchGapPanel(p,d)'));assert.ok(home.includes('research_gap_candidates:'));
console.log('Research gap hypotheses: '+associations+' associations; '+keys.size+' unique DOI/title keys. Evidence tiers validated.');

// Explorer grouping, filtering and coverage: exercise the exact browser helpers.
const explorer=home.split('/* GAP_EXPLORER_START */')[1]?.split('/* GAP_EXPLORER_END */')[0];
assert.ok(explorer);
const {gapRows,filterGapRows,groupGapRows}=Function(explorer+'\nreturn {gapRows,filterGapRows,groupGapRows};')();
const rows=gapRows(records,uses,generate);
const groups=groupGapRows(rows);
assert.equal(groups.length,keys.size);
assert.equal(rows.length,records.reduce((n,d)=>n+(uses[d.id]?.papers||[]).reduce((a,p)=>a+generate(p,d).suggestions.length,0),0));
const e3=filterGapRows(rows,'','','E3');
assert.ok(e3.length>0,'No E3 rows: the novelty-screen tier is defined but unused');
for(const r of e3){assert.ok(r.novelty_screen&&r.novelty_screen.queries.length>=2&&r.novelty_screen.closest_prior_work.length>=1);}
assert.equal(filterGapRows(rows,'','','E4').length,0);
assert.equal(filterGapRows(rows,'no-match-zzzzzz','','').length,0);
for(const r of rows){assert.ok(filterGapRows([r],'',r.category,r.evidence_level).length===1);assert.ok(filterGapRows([r],'','not-an-existing-category','').length===0);}
assert.ok(groupGapRows([]).length===0);
assert.ok(home.includes('data-view="gaps"')&&home.includes('researchGapsView()')&&home.includes("'gapq'")&&home.includes('Export filtered opportunities'));
console.log('Explorer: '+groups.length+' papers; '+rows.length+' dataset-linked suggestions; '+groups.reduce((n,p)=>n+p.opportunities.length,0)+' grouped questions.');

const reviewedRows=filterGapRows(rows,'','','reviewed');
assert.ok(groupGapRows(reviewedRows).length>=4);assert.ok(reviewedRows.every(r=>r.review&&r.evidence_level!=='E0'));assert.ok(filterGapRows(rows,'','','E0').every(r=>!r.review));assert.equal(reviewedRows.length+filterGapRows(rows,'','','E0').length,rows.length);
console.log('Source-reviewed papers: '+groupGapRows(reviewedRows).length+'; association suggestions: '+reviewedRows.length);
