// Generate static IonSense resource pages from the canonical catalogue. No dependencies.
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'..');
/* Publish each source-reviewed research direction as its own page.

   The reviewed ledger lives in the dashboard, which is the one place it is edited, so it is
   read from there rather than copied. Every page states the evidence tier and what that tier
   does and does not claim: these are directions supported by a reading of the original paper,
   not verified gaps in the literature, and nothing here has been experimentally validated. */

/* An Atom feed of what the catalogue has added, so a researcher can follow it from a reader
   instead of remembering to come back. One entry per resource, dated by the day it was added,
   newest first. Built from whats_new.json, which the weekly job maintains. */
function buildFeed(records,whatsNew,helpers){
 const {BASE,esc,page}=helpers;
 const byId=new Map(records.map(d=>[d.id,d]));
 const entries=[];
 for(const ev of (whatsNew.events||[])){
  if(ev.type!=='datasets') continue;
  for(const it of (ev.items||[])){
   const d=byId.get(it.id); if(!d) continue;          // a record that has since been removed
   entries.push({date:ev.date,d});
  }
 }
 entries.sort((a,b)=>b.date.localeCompare(a.date)||a.d.name.localeCompare(b.d.name));
 const latest=entries.slice(0,60);
 const stamp=t=>/^\d{4}-\d{2}-\d{2}$/.test(t)?t+'T00:00:00Z':t;
 const updated=stamp(latest[0]?.date||whatsNew.updated||'1970-01-01');
 const body=latest.map(({date,d})=>`  <entry>
    <title>${esc(d.name)}</title>
    <link href="${esc(page(d))}"/>
    <id>${esc(page(d))}</id>
    <updated>${esc(stamp(date))}</updated>
    <category term="${esc(d.category)}"/>
    <summary type="text">${esc(d.description)}</summary>
  </entry>`).join('\n');
 return `<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
  <title>IonSense — new battery research resources</title>
  <subtitle>Resources added to the IonSense catalogue, newest first. IonSense indexes and links to original sources; it does not host data.</subtitle>
  <link href="${BASE}feed.xml" rel="self"/>
  <link href="${BASE}"/>
  <id>${BASE}</id>
  <updated>${updated}</updated>
  <author><name>IonSense</name></author>
${body}
</feed>
`;
}

/* The studies behind each resource, on the page rather than only in the app.

   The catalogue records, for 156 dataset-study pairs, what the study did with the data, the
   tasks and methods, the evaluation split and where in the paper that was checked, and for 61
   of them the numbers the paper reports against a named benchmark. None of that appeared on a
   static page. Every list says in its own note that it is a starting point rather than a
   complete citation record, and that note is carried onto the page with it. */
function studiesFor(d,uses,helpers){
 const {esc}=helpers;
 const entry=uses.datasets?.[d.id]; if(!entry) return "";
 const papers=(entry.papers||[]).slice().sort((a,b)=>(b.year||0)-(a.year||0)||String(a.title).localeCompare(String(b.title)));
 if(!papers.length) return "";
 const benchmarks=new Map((entry.benchmarks||[]).map(b=>[b.id,b]));
 const cite=p=>[p.authors,p.year?`(${p.year})`:"",p.venue].filter(Boolean).join(" ");
 const doiLink=p=>{const doi=String(p.doi||"").trim();
  return doi?`<a href="https://doi.org/${esc(doi)}">doi:${esc(doi)}</a>`:(p.url?`<a href="${esc(p.url)}">Source</a>`:"");};
 const facts=p=>[
   (p.tasks||[]).length?`Tasks: ${esc(p.tasks.join(", "))}`:"",
   (p.methods||[]).length?`Methods: ${esc(p.methods.join(", "))}`:"",
   p.split?`Split: ${esc(p.split)}`:"",
   p.evidence?`Checked against: ${esc(p.evidence)}`:""
  ].filter(Boolean).join(" · ");
 const results=p=>{
  const rows=(p.results||[]).filter(r=>r&&r.model);
  if(!rows.length) return "";
  return `<table class="res-table"><caption>Reported by this paper, not re-run by IonSense</caption>
<thead><tr><th>Benchmark</th><th>Model</th><th>Result</th><th>Stated in</th></tr></thead><tbody>${
  rows.map(r=>{const b=benchmarks.get(r.benchmark);
   return `<tr><td>${esc(b?.label||r.benchmark||"—")}</td><td>${esc(r.model)}</td><td>${esc(
     [r.value,b?.unit].filter(v=>v!==undefined&&v!==null&&v!=="").join(" ")+(b?.metric?` ${b.metric}`:""))}</td><td>${esc(r.evidence||"—")}</td></tr>`;}).join("")}</tbody></table>`;
 };
 return `<h2>Studies that used this resource</h2>
${entry.coverage?`<p class="note">${esc(entry.coverage)}</p>`:""}
<ol class="studies">${papers.map(p=>`<li>
<strong>${esc(p.title||"Untitled study")}</strong>${p.relation?` <span class="tag">${esc(p.relation)}</span>`:""}
<br><span class="note">${esc(cite(p))}${cite(p)&&doiLink(p)?" · ":""}${doiLink(p)}</span>
${p.use?`<p>${esc(p.use)}</p>`:""}
${facts(p)?`<p class="note">${facts(p)}</p>`:""}
${results(p)}
</li>`).join("")}</ol>
${entry.results_note?`<p class="note">${esc(entry.results_note)}</p>`:""}`;
}

/* One page listing every study the catalogue records, so the literature is browsable in its
   own right. One page rather than one per study: the research directions already give each
   paper a page of its own, and two pages about the same paper would compete with each other. */
function literatureIndex(records,uses,helpers){
 const {BASE,esc,shell,page}=helpers;
 const keyOf=p=>String(p.doi||'').trim().toLowerCase().replace(/^https?:\/\/(?:dx\.)?doi\.org\//,'')||String(p.title||'').trim().toLowerCase();
 const studies=new Map();
 for(const d of records){
  for(const p of (uses.datasets?.[d.id]?.papers||[])){
   const k=keyOf(p); if(!k) continue;
   if(!studies.has(k)) studies.set(k,{p,datasets:[]});
   if(!studies.get(k).datasets.some(x=>x.id===d.id)) studies.get(k).datasets.push(d);
  }
 }
 const all=[...studies.values()].sort((a,b)=>(b.p.year||0)-(a.p.year||0)||String(a.p.title).localeCompare(String(b.p.title)));
 const years=[...new Set(all.map(s=>s.p.year).filter(Boolean))].sort((a,b)=>b-a);
 const withDoi=all.filter(s=>String(s.p.doi||"").trim()).length;
 const independent=all.filter(s=>s.p.relation==="Independent group").length;
 const body=`<nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / Studies</nav>
<article>
<p class="eyebrow">Literature behind the catalogue</p>
<h1>Studies that used IonSense-indexed battery data</h1>
<p class="lead">${all.length} studies, each recorded against the resource it used and checked against the paper's own text. ${withDoi} carry a DOI and ${independent} are by a group other than the one that produced the data.</p>
<section class="box"><h2>What this list is</h2>
<p>A curated record of studies the catalogue has checked, not a citation index. Each resource's list was assembled from a starting point — usually the most-cited work citing the original paper — so a study missing here may still exist. Figures are floors.</p></section>
${years.map(y=>`<h2 id="y${y}">${y} <span class="tag">${all.filter(s=>s.p.year===y).length}</span></h2><ul>${
 all.filter(s=>s.p.year===y).map(s=>`<li><strong>${esc(s.p.title||"Untitled study")}</strong>${s.p.relation?` <span class="tag">${esc(s.p.relation)}</span>`:""}<br>
<span class="note">${esc([s.p.authors,s.p.venue].filter(Boolean).join(" · "))}${s.p.doi?` · <a href="https://doi.org/${esc(s.p.doi)}">doi:${esc(s.p.doi)}</a>`:""}</span><br>
<span class="note">Used: ${s.datasets.map(d=>`<a href="../datasets/${esc(d.id)}/">${esc(d.name)}</a>`).join(", ")}</span></li>`).join("")}</ul>`).join("")}
<p class="note"><a href="../research-directions/">Open research directions</a> derived from these studies, or <a href="../datasets/">browse the resources</a>.</p>
</article>`;
 const structured={"@context":"https://schema.org","@type":"CollectionPage",
  name:"Studies that used IonSense-indexed battery data",
  description:`${all.length} studies recorded against the battery research resources they used.`,
  url:BASE+"studies/",isPartOf:{"@type":"WebSite",name:"IonSense",url:BASE},
  mainEntity:{"@type":"ItemList",numberOfItems:all.length,
   itemListElement:all.slice(0,100).map((s,n)=>({"@type":"ListItem",position:n+1,
    item:{"@type":"ScholarlyArticle",name:String(s.p.title||"Untitled study").slice(0,180),
     ...(s.p.doi?{identifier:"https://doi.org/"+s.p.doi}:{}),...(s.p.year?{datePublished:String(s.p.year)}:{})}}))}};
 return {file:shell("Studies that used IonSense-indexed battery data | IonSense",
   `${all.length} studies recorded against the battery research resources they used, each checked against the paper's own text.`,
   BASE+"studies/",body,structured,"../"), url:BASE+"studies/", count:all.length};
}

function researchDirections(records,uses,helpers){
 const {BASE,esc,shell,page}=helpers;
 const src=fs.readFileSync(path.join(root,'docs/index.html'),'utf8');
 const marker='const REVIEWED_RESEARCH_GAPS = ';
 const start=src.indexOf(marker); if(start<0) throw Error('Reviewed research ledger not found in docs/index.html');
 let i=src.indexOf('{',start), depth=0, end=i;
 for(;end<src.length;end++){ if(src[end]==='{')depth++; else if(src[end]==='}'){depth--; if(!depth)break;} }
 const ledger=JSON.parse(src.slice(i,end+1));

 /* The dashboard keys a paper by its DOI, lowercased and stripped of any doi.org prefix, and
    falls back to the lowercased title. The same key is used here so the two never disagree. */
 const keyOf=p=>String(p.doi||'').trim().toLowerCase().replace(/^https?:\/\/(?:dx\.)?doi\.org\//,'')||String(p.title||'').trim().toLowerCase();
 const byKey=new Map();
 for(const d of records){
  for(const p of (uses.datasets?.[d.id]?.papers||[])){
   const k=keyOf(p); if(!k) continue;
   if(!byKey.has(k)) byKey.set(k,{paper:p,datasets:[]});
   if(!byKey.get(k).datasets.some(x=>x.id===d.id)) byKey.get(k).datasets.push(d);
  }
 }
 const slugify=s=>String(s).toLowerCase().normalize('NFKD').replace(/[^a-z0-9]+/g,'-').replace(/^-+|-+$/g,'');
 const shorten=(s,n)=>{const t=String(s).trim(); if(t.length<=n) return t;
  const cut=t.slice(0,n); return cut.slice(0,cut.lastIndexOf(' ')).replace(/[,;:–-]+$/,'')+'…';};

 const TIER={
  E1:'an author-documented premise or limitation in the original paper. It is not the authors\u2019 endorsement of this proposal.',
  E2:'supported by analysis of the original paper\u2019s own methods and results.'
 };
 const CAVEAT='Neither tier means the direction is novel. E3 would require a documented systematic search of later literature, and E4 would require experiments; neither has been carried out. Check the original study and later work before pursuing anything here.';

 const entries=Object.entries(ledger).map(([key,r])=>{
  const join=byKey.get(key)||{paper:null,datasets:[]};
  const base=slugify(r.category)+'-'+slugify(shorten(r.question,58).replace(/…$/,''));
  return {key,r,paper:join.paper,datasets:join.datasets,slug:base.slice(0,88).replace(/-+$/,'')};
 });
 /* Two directions can share a category and an opening; keep every URL distinct. */
 const used=new Map();
 for(const e of entries){ const n=(used.get(e.slug)||0)+1; used.set(e.slug,n); if(n>1) e.slug+='-'+n; }
 entries.sort((a,b)=>a.r.category.localeCompare(b.r.category)||a.r.question.localeCompare(b.r.question));

 const files={}, urls=[];
 const dirUrl=e=>`${BASE}research-directions/${e.slug}/`;
 for(const e of entries){
  const {r}=e, url=dirUrl(e);
  const title=shorten(r.question,68)+' | IonSense research direction';
  const desc=shorten(r.rationale,180);
  const paperLink=e.paper?.url||(e.key.startsWith('10.')?'https://doi.org/'+e.key:'');
  const paperName=e.paper?.title||r.category;
  const sources=(r.sources||[]).filter(s=>s&&s.url);
  const body=`<nav class="crumb" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../">Research directions</a> / ${esc(r.category)}</nav>
<article>
<p class="eyebrow">Research direction · ${esc(r.category)} · Evidence ${esc(r.evidence_level)}</p>
<h1>${esc(r.question)}</h1>
<p class="lead">Source-supported research direction — novelty not established.</p>
<section class="box"><h2>What the evidence tier means</h2>
<p><strong>${esc(r.evidence_level)}</strong>: ${esc(TIER[r.evidence_level]||'reviewed against the original source.')} ${esc(CAVEAT)}</p>
<dl><dt>Reviewed on</dt><dd>${esc(r.reviewed_on)}</dd><dt>Review scope</dt><dd>${esc(r.review_scope)}</dd></dl></section>
<h2>What has already been done</h2><p>${esc(r.already_done)}</p>
<h2>Why this is worth testing</h2><p>${esc(r.rationale)}</p>
<h2>A falsifiable experiment</h2><p>${esc(r.experiment)}</p>
<h2>What it needs first</h2><p>${esc(r.prerequisites)}</p>
<h2>What would count as success, and as failure</h2><p>${esc(r.success_criterion)}</p>
${e.datasets.length?`<h2>Catalogue resources linked to this study</h2><ul>${e.datasets.map(d=>`<li><a href="../../datasets/${esc(d.id)}/">${esc(d.name)}</a> — ${esc(d.category)}</li>`).join('')}</ul>
<p class="note">Listed because the catalogue records this study as using them. Whether a resource carries the measurements and labels this experiment needs has not been verified; check its readiness passport first.</p>`:''}
${paperLink?`<h2>Original study</h2><p><a href="${esc(paperLink)}">${esc(paperName)}</a></p>`:''}
${sources.length?`<h2>Sources read for this review</h2><ul>${sources.map(s=>`<li><a href="${esc(s.url)}">${esc(s.locator||s.url)}</a>${s.finding?` — ${esc(s.finding)}`:''}</li>`).join('')}</ul>`:''}
<p class="note"><a href="../../?view=gaps">Open the Research Gaps explorer</a> to filter all ${entries.length} directions by category, evidence tier and dataset.</p>
</article>`;
  const structured={"@context":"https://schema.org","@type":"WebPage",name:shorten(r.question,110),description:desc,url,
   isPartOf:{"@type":"WebSite",name:"IonSense",url:BASE},
   inLanguage:"en",datePublished:r.reviewed_on,
   about:paperLink?{"@type":"ScholarlyArticle",name:paperName,url:paperLink,...(e.key.startsWith('10.')?{identifier:'https://doi.org/'+e.key}:{})}:{"@type":"Thing",name:r.category},
   ...(e.datasets.length?{mentions:e.datasets.map(d=>({"@type":"Dataset",name:d.name,url:page(d)}))}:{}),
   breadcrumb:{"@type":"BreadcrumbList",itemListElement:[
    {"@type":"ListItem",position:1,name:"IonSense",item:BASE},
    {"@type":"ListItem",position:2,name:"Research directions",item:BASE+"research-directions/"},
    {"@type":"ListItem",position:3,name:shorten(r.question,70),item:url}]}};
  files[`docs/research-directions/${e.slug}/index.html`]=shell(title,desc,url,body,structured,"../../");
  urls.push(url);
 }

 /* Every direction has a category of its own, so grouping by it would make 127 sections of
    one. The research area of the resources a direction is built on is the useful grouping. */
 const areaOf=e=>[...new Set(e.datasets.map(d=>d.category))].sort()[0]||'Other research areas';
 const cats=[...new Set(entries.map(areaOf))].sort();
 const counts=cats.map(c=>[c,entries.filter(e=>areaOf(e)===c)]);
 const tiers=['E1','E2'].map(t=>[t,entries.filter(e=>e.r.evidence_level===t).length]);
 const indexBody=`<nav class="crumb" aria-label="Breadcrumb"><a href="../">Home</a> / Research directions</nav>
<article>
<p class="eyebrow">Source-reviewed research directions</p>
<h1>Open research directions in battery data science</h1>
<p class="lead">${entries.length} directions, one for each study the catalogue records as using an indexed resource. Each was written after reading the original paper, and states what has already been done, a falsifiable experiment, what it needs first, and what would count as failure.</p>
<section class="box"><h2>What these are, and are not</h2>
<p>Each direction is <strong>source-supported, not a verified gap</strong>. ${esc(tiers.map(([t,n])=>`${n} are ${t}`).join(', '))}. ${esc(CAVEAT)}</p></section>
<nav class="note" aria-label="Research areas">Jump to: ${counts.map(([c,list])=>`<a href="#${esc(slugify(c))}">${esc(c)}</a> (${list.length})`).join(' · ')}</nav>
${counts.map(([c,list])=>`<h2 id="${esc(slugify(c))}">${esc(c)} <span class="tag">${list.length}</span></h2><ul>${list.map(e=>`<li><a href="${esc(e.slug)}/">${esc(e.r.question)}</a><br><span class="note">${esc(e.r.category)} · evidence ${esc(e.r.evidence_level)}</span></li>`).join('')}</ul>`).join('')}
<p class="note"><a href="../?view=gaps">Open the Research Gaps explorer</a> to filter these by dataset, or read the <a href="../RESEARCH_GAP_METHOD.md">evidence policy</a>.</p>
</article>`;
 const indexStructured={"@context":"https://schema.org","@type":"CollectionPage",
  name:"Open research directions in battery data science",
  description:`${entries.length} source-reviewed research directions derived from the studies behind the IonSense catalogue.`,
  url:BASE+"research-directions/",isPartOf:{"@type":"WebSite",name:"IonSense",url:BASE},
  mainEntity:{"@type":"ItemList",numberOfItems:entries.length,
   itemListElement:entries.slice(0,100).map((e,n)=>({"@type":"ListItem",position:n+1,name:shorten(e.r.question,110),url:dirUrl(e)}))}};
 files["docs/research-directions/index.html"]=shell(
  "Open research directions in battery data science | IonSense",
  `${entries.length} source-reviewed research directions, each with a falsifiable experiment, drawn from the studies behind the IonSense catalogue.`,
  BASE+"research-directions/",indexBody,indexStructured,"../");
 urls.unshift(BASE+"research-directions/");
 return {files,urls,entries,byDataset:(id)=>entries.filter(e=>e.datasets.some(d=>d.id===id))};
}

function researchCollections(records,knee,uses,helpers){
 const {BASE,esc,shell,label,page}=helpers;
 const tags=(d,t)=>d.tasks.includes(t);
 const qpapers=d=>(uses.datasets[d.id]?.papers||[]).filter(p=>(p.methods||[]).some(m=>/\bquantum\b|\bqml\b/i.test(m)));
 const configs=[
 {id:"soh-estimation",title:"Battery SOH estimation datasets",intro:"Find research resources for estimating battery state of health (SOH), including capacity, impedance and other diagnostic measurements.",rule:"Catalogue entries explicitly tagged SOH estimation. This is a discovery filter, not a guarantee of reference-capacity labels or data access.",match:d=>tags(d,"SOH estimation"),tips:["Define the SOH target: capacity-based SOH, resistance-based health and other proxies are not interchangeable.","Check nominal versus measured initial capacity, diagnostic test conditions and sampling intervals.","Split by cell or pack before windowing; fit normalization only on training data. Report MAE or RMSE in explicit SOH units and test across chemistries or protocols."]},
 {id:"rul-prediction",title:"Battery remaining useful life (RUL) prediction datasets",intro:"Explore battery ageing resources tagged for remaining useful life prediction, with cycling histories, capacity trajectories or diagnostic measurements.",rule:"Catalogue entries explicitly tagged RUL prediction. Verify that a suitable end-of-life endpoint and observation history actually exist.",match:d=>tags(d,"RUL prediction"),tips:["Specify the end-of-life threshold, units (cycles, time or throughput) and prediction horizon before training.","Treat cells that never reach end of life as censored observations rather than assigning a false lifetime.","Hold out entire cells, preferably unseen protocols or batches; ensure features use only data available at the prediction time. Compare against simple lifetime and degradation extrapolation baselines."]},
 {id:"degradation-analysis",title:"Lithium-ion battery degradation and ageing datasets",intro:"Explore battery ageing, cycling, calendar ageing and degradation-analysis resources across laboratory and field settings.",rule:"Catalogue entries tagged Degradation analysis; not all resources include full capacity histories or measured degradation mechanisms.",match:d=>tags(d,"Degradation analysis"),tips:["Separate calendar ageing from cycle ageing; record temperature, SOC window, charge rate and test protocol.","Distinguish observed capacity fade or resistance growth from mechanistic labels; a capacity curve alone does not establish a degradation mechanism.","Preserve provenance and cell identifiers when combining portals, benchmark aggregations and original sources to avoid duplicate observations."]},
 {id:"knee-onset",title:"Battery knee onset and knee-point prediction datasets",intro:"Discover resources with catalogue-curated evidence for accelerated battery degradation and knee-onset research.",rule:"Entries explicitly tagged Knee onset that also have a knee-quality record. The evidence, origin and label status below come from the existing IonSense knee audit, not a new inspection of raw files.",match:d=>tags(d,"Knee onset")&&Boolean(knee.records[d.id]),tips:["Distinguish a knee point from the earlier knee onset; define your labeling method and reference capacity trace.","Retrospective labels may require future cycles. Prevent this information entering prospective prediction features; report onset error and uncertainty.","Separate synthetic simulations from experimental cells and check protocol changes, sparse reference tests and overlapping source cohorts."]},
 {id:"thermal-fault-detection",title:"Battery thermal fault detection and safety datasets",intro:"Find temperature-bearing fault and safety resources, together with related fault diagnostics and safety studies for further screening.",rule:"Fault diagnosis or Safety analysis tags define the broader collection. A temperature signal identifies a thermal-screening candidate, not confirmed thermal-fault labels. Related records are listed separately.",match:d=>tags(d,"Fault diagnosis")||tags(d,"Safety analysis"),tips:["Distinguish normal thermal variation, sensor faults, cooling failures and abuse-induced thermal runaway; these are different prediction targets.","Check sensor positions, sampling rate, event annotations, operating conditions and whether healthy-only training is feasible.","Use system-disjoint evaluation and report false alarms, detection delay and missed events. Do not equate an offline classifier with a validated safety system."]},
 {id:"second-life",title:"Second-life battery classification datasets",intro:"Explore explicitly tagged resources for battery second-life classification and health-based reuse screening.",rule:"Catalogue entries tagged Second-life classification. Synthetic and experimental records remain distinct; classification tags do not establish eligibility for a particular reuse application.",match:d=>tags(d,"Second-life classification"),tips:["Define reuse classes using application-specific capacity, power, resistance and safety requirements; avoid treating a universal SOH threshold as sufficient.","Check whether labels are measured, derived or synthetic, and whether retired-cell histories are available.","Keep all observations from a physical cell in the same split; test on unseen chemistry or retirement conditions before generalizing."]},
 {id:"quantum-machine-learning",title:"Battery datasets used in quantum machine learning research",intro:"Find battery datasets linked to quantum or hybrid quantum-classical methods in the IonSense research-use catalogue.",rule:"Included only where research_uses.json records a paper with a method explicitly containing quantum or QML. These are literature associations, not a claim of quantum advantage, hardware readiness or independent replication.",match:d=>qpapers(d).length>0,tips:["Classical battery measurements require an encoding strategy; quantify feature reduction, qubits, depth and measurement overhead.","Compare against matched classical feature maps, parameter-matched models and strong conventional baselines using identical cell-disjoint splits.","Report simulation versus quantum hardware, noise, shots, runtime and uncertainty separately. A published QML use does not establish quantum advantage."]}
 ];
 const files={},counts={};const dir=BASE+"research/";const urls=[dir];const itemList=arr=>({"@type":"ItemList",numberOfItems:arr.length,itemListElement:arr.map((d,i)=>({"@type":"ListItem",position:i+1,name:d.name,url:page(d)}))});
 const sorted=arr=>arr.slice().sort((a,b)=>a.name.localeCompare(b.name,"en"));
 const safe=u=>typeof u==="string"&&/^https?:\/\/[^\s]+$/i.test(u);
 const paperLink=p=>{const url=p.doi?"https://doi.org/"+p.doi:p.url||p.open_access_url;return safe(url)?`<a href="${esc(url)}">${esc(p.title)}</a>`:esc(p.title);};
 function entry(d,c){
  const k=knee.records[d.id],q=qpapers(d);
  return `<li><a href="../../datasets/${d.id}/">${esc(d.name)}</a><small>${esc(label(d))} · ${esc(d.source)} · ${esc(d.chemistry)}</small><p>${esc(d.description)}</p><small>Signals: ${esc(d.signals.join(", ")||"Not recorded")} · Access: ${esc(d.access||"Check source")}</small>${c.id==="knee-onset"?`<p><strong>Evidence:</strong> ${esc(k.evidence)} · ${esc(k.origin)}<br><strong>Labels:</strong> ${esc(k.label_status)}<br><strong>Caveat:</strong> ${esc(k.warning)}${safe(k.evidence_url)?` <a href="${esc(k.evidence_url)}">Evidence source</a>`:""}</p>`:""}${c.id==="quantum-machine-learning"?`<details><summary>${q.length} catalogue-linked studies</summary><ul>${q.map(p=>`<li>${paperLink(p)} (${esc(p.year||"year not recorded")})<small>${esc((p.methods||[]).join(", "))} · ${p.reviewed?"Marked reviewed in catalogue":"Catalogue entry not marked reviewed"}</small></li>`).join("")}</ul></details>`:""}</li>`;
 }
 const indexItems=[];
 for(const c of configs){
  const arr=sorted(records.filter(c.match));if(!arr.length)throw Error("Empty research collection "+c.id);
  counts[c.id]=arr.length;const url=dir+c.id+"/";urls.push(url);
  const primary=c.id==="thermal-fault-detection"?arr.filter(d=>d.signals.includes("Temperature")):arr;
  const secondary=c.id==="thermal-fault-detection"?arr.filter(d=>!d.signals.includes("Temperature")):[];
  const body=`<nav class="crumb" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../">Research collections</a></nav><p class="eyebrow">IonSense research collection</p><h1>${esc(c.title)}</h1><p class="lead">${esc(c.intro)}</p><p><strong>${arr.length} indexed resources</strong> · <a href="../../">Open interactive dashboard</a></p><section><h2>How to select data for your study</h2><ul>${c.tips.map(t=>`<li>${esc(t)}</li>`).join("")}</ul></section><section><h2>${c.id==="thermal-fault-detection"?"Temperature-bearing candidates":"Matching catalogue resources"} (${primary.length})</h2><p>${esc(c.rule)}</p><ul class="directory">${primary.map(d=>entry(d,c)).join("")}</ul></section>${secondary.length?`<section><h2>Related fault and safety resources (${secondary.length})</h2><p>Temperature is not explicitly listed in the catalogue signals; confirm suitability from the original source.</p><ul class="directory">${secondary.map(d=>entry(d,c)).join("")}</ul></section>`:""}<section><h2>Reproducibility and citation</h2><p>Verify the source data, licence, experimental design and any target labels before use. Some records link to portals, papers or code; collections can overlap and are not counts of independent datasets. Cite original creators as well as <a href="../../#cite">IonSense</a> for catalogue discovery.</p></section><section><h2>Explore other research areas</h2><ul>${configs.filter(x=>x.id!==c.id).map(x=>`<li><a href="../${x.id}/">${esc(x.title)}</a></li>`).join("")}</ul></section>`;
  files["docs/research/"+c.id+"/index.html"]=shell(c.title+" | IonSense",c.intro,url,body,{"@context":"https://schema.org","@type":"CollectionPage",name:c.title,description:c.intro,url,mainEntity:itemList(arr)},"../../");
  indexItems.push(`<li><a href="${c.id}/">${esc(c.title)}</a><small>${arr.length} indexed resources</small><p>${esc(c.intro)}</p></li>`);
 }
 const title="Battery research dataset collections",desc="Explore battery datasets by scientific task: SOH, RUL, degradation, knee onset, thermal fault detection, second life and quantum machine learning.";
 files["docs/research/index.html"]=shell(title+" | IonSense",desc,dir,`<p class="eyebrow">Research-guided discovery</p><h1>${title}</h1><p class="lead">${desc}</p><p>Collections overlap and are derived from the catalogue; they are not independent dataset counts.</p><section><h2>Explore by research task</h2><ul class="directory">${indexItems.join("")}</ul></section><p><a href="../datasets/">Browse all resources</a> · <a href="../">Interactive dashboard</a></p>`,{"@context":"https://schema.org","@type":"CollectionPage",name:title,description:desc,url:dir,mainEntity:{"@type":"ItemList",numberOfItems:configs.length,itemListElement:configs.map((c,i)=>({"@type":"ListItem",position:i+1,name:c.title,url:dir+c.id+"/"}))}},"../");
 return {files,urls,counts};
}
function generate(records,knee,uses,releases,whatsNew){
 const BASE="https://sakthigs.github.io/IonSense-Battery-Datasets/", files={};
 const esc=v=>String(v??"").replace(/&/g,"&amp;").replace(/</g,"&lt;").replace(/>/g,"&gt;").replace(/"/g,"&quot;").replace(/'/g,"&#39;");
 const safe=v=>typeof v==="string"&&/^https?:\/\/[^\s]+$/i.test(v)?v:"";
 const list=v=>Array.isArray(v)?v.join(", "):v;
 const page=d=>BASE+"datasets/"+d.id+"/";
 const json=v=>JSON.stringify(v).replace(/</g,"\\u003c");
 // Canonical licence URLs: schema.org accepts a URL or a name, and search engines match URLs reliably.
 const LICENCE_URLS={"CC0 1.0":"https://creativecommons.org/publicdomain/zero/1.0/","CC BY 4.0":"https://creativecommons.org/licenses/by/4.0/","CC BY-SA 4.0":"https://creativecommons.org/licenses/by-sa/4.0/","CC BY-NC 4.0":"https://creativecommons.org/licenses/by-nc/4.0/","CC BY-NC-SA 4.0":"https://creativecommons.org/licenses/by-nc-sa/4.0/","CC BY-ND 4.0":"https://creativecommons.org/licenses/by-nd/4.0/","MIT":"https://opensource.org/license/mit","Apache-2.0":"https://www.apache.org/licenses/LICENSE-2.0","BSD-3-Clause":"https://opensource.org/license/bsd-3-clause","GPL-2.0":"https://www.gnu.org/licenses/old-licenses/gpl-2.0.html","GPL-3.0":"https://www.gnu.org/licenses/gpl-3.0.html","ODC-ODbL":"https://opendatacommons.org/licenses/odbl/1-0/","ODC-By":"https://opendatacommons.org/licenses/by/1-0/","US Government Works":"https://www.usa.gov/government-works"};
 const licenceOf=d=>d.license?(LICENCE_URLS[d.license]||d.license):"";
 // The catalogue's "source" usually names the group that produced the resource, but for some
 // records it names the repository that hosts it or carries provenance wording. Only a value
 // that names a producer becomes a creator; naming a repository as the creator would be wrong.
 const PLACEHOLDER=/^(see original|original research authors|various|multiple|unknown|not stated|n\/a)/i;
 const HOSTED=/^(zenodo|mendeley|figshare|dataverse|borealis|ieee dataport|osf|kaggle|github|gitlab|dryad|data\.gov|datacite|openml|hugging ?face|papers ?with ?code)\b/i;
 const PROVENANCE=/(hosted by|original dataset record|\brepository\b|\bdata portal\b|\brecord\b|\bportal\b)/i;
 const creatorOf=d=>{const v=(d.source||"").trim();
  return v&&!PLACEHOLDER.test(v)&&!HOSTED.test(v)&&!PROVENANCE.test(v)?{"@type":"Organization",name:v}:null;};
 const NOT_A_KEYWORD=/^(unspecified|not stated|not applicable|not specified)/i;
 const keywordsOf=d=>[...new Set([...(d.tasks||[]),...(d.chemistries||[]),d.category].filter(k=>k&&!NOT_A_KEYWORD.test(k)))];
 // A record's "doi" is usually the resource's own DOI, but for some records it repeats the DOI
 // of the paper. Only a DOI that is not the paper's is the resource's identifier; the paper is
 // recorded separately as the citation, which is what links a dataset to the study that made it.
 // When the catalogue records that a resource was first made public, say so. Only a date the
 // catalogue calls a release is a publication date; a repository or project being created is
 // not the same claim, so that is reported as dateCreated on a code resource and left off a
 // dataset entirely.
 const released=d=>{const r=releases[d.id];return r&&/^(Released|Listed on)/.test(r.kind||"")?r.date:"";};
 const created=d=>{const r=releases[d.id];return r&&/created$/i.test(r.kind||"")?r.date:"";};
 const DOI=/10\.\d{4,9}\/\S+/;
 const doiOf=v=>{const m=DOI.exec(String(v||""));return m?m[0].replace(/[.,;]+$/,""):"";};
 const paperDoiOf=d=>doiOf(d.paper_url||d.paper);
 const ownDoiOf=d=>{const own=doiOf(d.doi),paper=paperDoiOf(d);return own&&own.toLowerCase()!==paper.toLowerCase()?own:"";};
 const citationOf=d=>{const p=paperDoiOf(d);
  if(p)return{"@type":"ScholarlyArticle",identifier:"https://doi.org/"+p,url:"https://doi.org/"+p};
  const u=safe(d.paper_url||d.paper);return u?{"@type":"ScholarlyArticle",url:u}:null;};
 const label=d=>d.resource_type==="model_weights"?"Model weights":({data_repository:"Dataset repository",data_portal:"Data portal",source_data:"Source data",direct_download:"Data download",code_repository:"Code repository",code_only:"Code resource",publication_source:"Publication"}[d.source_type]||"Research resource");
 const link=(url,title)=>safe(url)?`<a href="${esc(url)}">${esc(title)}</a>`:"";
 const row=(k,v)=>v?`<dt>${esc(k)}</dt><dd>${esc(v)}</dd>`:"";
 const shell=(title,desc,url,body,structured,prefix)=>`<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>${esc(title)}</title><meta name="description" content="${esc(desc)}">
<link rel="canonical" href="${esc(url)}"><meta name="robots" content="index,follow">
<link rel="alternate" type="application/atom+xml" title="New IonSense resources" href="${BASE}feed.xml">
<meta property="og:type" content="website"><meta property="og:site_name" content="IonSense"><meta property="og:title" content="${esc(title)}"><meta property="og:description" content="${esc(desc)}"><meta property="og:url" content="${esc(url)}"><meta property="og:image" content="${BASE}social-card.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="600"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="${BASE}social-card.png">
<link rel="stylesheet" href="${prefix}catalogue.css"><script type="application/ld+json">${json(structured)}</script></head>
<body><header><nav aria-label="Main navigation"><a class="brand" href="${prefix}">IonSense</a><a href="${prefix}datasets/">Resource directory</a><a href="${prefix}research-directions/">Research directions</a><a href="${prefix}studies/">Studies</a><a href="${prefix}#cite">Cite IonSense</a></nav></header><main>${body}</main><footer><p>IonSense is an independent battery research resource catalogue, not a data host. Check original access terms and cite original creators.</p><a href="https://github.com/SakthiGs/IonSense-Battery-Datasets/issues/new?template=report-a-correction.yml">Report a correction</a></footer></body></html>\n`;
 const directions=researchDirections(records,uses,{BASE,esc,shell,page});
 const seen=new Set();
 for(const d of records){
  if(!/^[a-z0-9]+(?:-[a-z0-9]+)*$/.test(d.id)||seen.has(d.id)||!d.name||!d.description||!safe(d.url))throw Error("Invalid or duplicate record: "+d.id); seen.add(d.id);
  const title=d.name+" | IonSense", desc=d.description, url=page(d), type=label(d);
  const structured={"@context":"https://schema.org","@type":"WebPage",name:d.name,description:desc,url,isPartOf:{"@type":"WebSite",name:"IonSense",url:BASE},about:{"@type":"Thing",name:type},breadcrumb:{"@type":"BreadcrumbList",itemListElement:[{"@type":"ListItem",position:1,name:"IonSense",item:BASE},{"@type":"ListItem",position:2,name:"Resource directory",item:BASE+"datasets/"},{"@type":"ListItem",position:3,name:d.name,item:url}]}};
  // Describe the resource itself, with only what the catalogue records. Nothing is inferred:
  // no file list, no access claim, and no date, because none of those are verified here.
  const common={name:d.name,description:desc,url:d.url,subjectOf:{"@type":"WebPage",url},
   ...(ownDoiOf(d)?{identifier:"https://doi.org/"+ownDoiOf(d)}:{}),
   ...(keywordsOf(d).length?{keywords:keywordsOf(d)}:{}),
   ...(licenceOf(d)?{license:licenceOf(d)}:{})};
  const creator=creatorOf(d), citation=citationOf(d);
  if(["data_repository","source_data","direct_download"].includes(d.source_type)&&!d.resource_type){
   structured.mainEntity={"@type":"Dataset",...common,
    ...(creator?{creator}:{}),
    ...(released(d)?{datePublished:released(d)}:{}),
    ...(citation?{citation}:{}),
    ...(d.signals?.length?{variableMeasured:d.signals}:{}),
    includedInDataCatalog:{"@type":"DataCatalog",name:"IonSense",url:BASE}};
  } else if(d.source_type==="data_portal"){
   structured.mainEntity={"@type":"DataCatalog",...common,...(creator?{creator}:{}),...(released(d)?{datePublished:released(d)}:{})};
  } else if(["code_repository","code_only"].includes(d.source_type)){
   structured.mainEntity={"@type":"SoftwareSourceCode",...common,codeRepository:d.url,...(creator?{creator}:{}),...(citation?{citation}:{}),
    ...(released(d)?{datePublished:released(d)}:{}),...(created(d)?{dateCreated:created(d)}:{})};
  } else if(d.source_type==="publication_source"){
   // The resource is the article, so its own DOI is the identifier and there is nothing to cite.
   const articleDoi=ownDoiOf(d)||doiOf(d.doi)||paperDoiOf(d);
   structured.mainEntity={"@type":"ScholarlyArticle",...common,headline:d.name,
    ...(articleDoi?{identifier:"https://doi.org/"+articleDoi}:{}),...(creator?{author:creator}:{}),
    ...(released(d)?{datePublished:released(d)}:{})};
  }
  const related=records.filter(x=>x.id!==d.id&&x.category===d.category).slice(0,5);
  const paper=link(d.paper_url||d.paper,"Associated publication"), code=link(d.code_url,"Associated code"), doi=d.doi?link("https://doi.org/"+d.doi,"DOI: "+d.doi):"";
  const body=`<nav class="crumb" aria-label="Breadcrumb"><a href="../../">Home</a> / <a href="../">Resources</a> / ${esc(type)}</nav><article><p class="eyebrow">${esc(type)} · ${esc(d.category)}</p><h1>${esc(d.name)}</h1><p class="lead">${esc(desc)}</p><p><a class="primary" href="${esc(d.url)}">Visit original source</a></p><section><h2>Research metadata</h2><dl>${row("Source",d.source)}${row("Category",d.category)}${row("Chemistry",list(d.chemistries)||d.chemistry)}${row("Chemistry review status",d.chemistry_review_status?.replace(/_/g," "))}${row("Research tasks",list(d.tasks))}${row("Measured signals",list(d.signals))}${row("Application domains",list(d.application_domains))}${row("Scale",d.scale)}${row("Access description",d.access)}${row("Access verification",d.access_status?.replace(/_/g," ")||"Not recorded")}${row("Licence",d.license||"Check original source")}</dl></section>${d.notes?`<section><h2>Catalogue notes</h2><p>${esc(d.notes)}</p></section>`:""}<section><h2>Original sources and citation</h2><ul><li>${link(d.url,d.source||"Original resource")}</li>${[paper,code,doi].filter(Boolean).map(x=>`<li>${x}</li>`).join("")}</ul><p>Metadata is curated by IonSense and may be incomplete. Cite the original research and verify suitability, access and licensing before reuse.</p></section>`;
  /* The studies and the research directions belong inside the article, before the list of
     neighbouring resources; appended after it they fell outside the closing tag entirely. */
  const relatedBlock=`${related.length?`<section><h2>More resources in ${esc(d.category)}</h2><ul>${related.map(x=>`<li><a href="../${x.id}/">${esc(x.name)}</a></li>`).join("")}</ul></section>`:""}</article>`;
  const studies=studiesFor(d,uses,{esc});
  const dirs=directions.byDataset(d.id);
  const dirBlock=dirs.length?`<h2>Open research directions using this resource</h2><ul>${dirs.map(e=>`<li><a href="../../research-directions/${esc(e.slug)}/">${esc(e.r.question)}</a> <span class="tag">${esc(e.r.evidence_level)}</span></li>`).join('')}</ul><p class="note">Source-supported directions, not verified gaps.</p>`:'';
  files[`docs/datasets/${d.id}/index.html`]=shell(title,desc,url,body+studies+dirBlock+relatedBlock,structured,"../../");
 }
 const research=researchCollections(records,knee,uses,{BASE,esc,shell,label,page}); Object.assign(files,research.files,directions.files);
 const groups=[...new Set(records.map(d=>d.category))].sort();
 const dirBody=`<p class="eyebrow">Open battery research directory</p><h1>Battery research datasets and resources</h1><p class="lead">Browse ${records.length} indexed resources across ${groups.length} research categories. Each listing links to its original source and includes research metadata.</p><p><a class="primary" href="../">Open interactive dashboard</a> · <a href="../research/">Explore research collections</a></p>${groups.map(g=>`<section><h2>${esc(g)}</h2><ul class="directory">${records.filter(d=>d.category===g).sort((a,b)=>a.name.localeCompare(b.name,"en")).map(d=>`<li><a href="${d.id}/">${esc(d.name)}</a><small>${esc(label(d))} · ${esc(d.source)} · ${esc(d.chemistry)}</small></li>`).join("")}</ul></section>`).join("")}`;
 files["docs/datasets/index.html"]=shell("Battery research datasets and resources | IonSense","Explore battery research datasets, data portals, publications and code by research category, chemistry and application.",BASE+"datasets/",dirBody,{"@context":"https://schema.org","@type":"CollectionPage",name:"Battery research datasets and resources",url:BASE+"datasets/",mainEntity:{"@type":"ItemList",numberOfItems:records.length,itemListElement:records.map((d,i)=>({"@type":"ListItem",position:i+1,name:d.name,url:page(d)}))}},"../");
 const lit=literatureIndex(records,uses,{BASE,esc,shell,page});
 files["docs/studies/index.html"]=lit.file;
 files["docs/feed.xml"]=buildFeed(records,whatsNew,{BASE,esc,page});
 files["docs/sitemap.xml"]=`<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n${[BASE,BASE+"datasets/",...records.map(page),...research.urls,...directions.urls,lit.url].map(u=>`  <url><loc>${esc(u)}</loc></url>`).join("\n")}\n</urlset>\n`;
 files["docs/catalogue.css"]=`:root{color-scheme:light dark;--bg:#f1f4f3;--panel:#fff;--ink:#0f1d1a;--muted:#43534e;--accent:#0d7a60;--line:#dae1de} @media(prefers-color-scheme:dark){:root{--bg:#091214;--panel:#0f1b1e;--ink:#e5eeec;--muted:#a6b5b2;--accent:#63d6b1;--line:#304346}} *{box-sizing:border-box} body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.6 system-ui,sans-serif} header,footer{padding:1rem max(1.2rem,calc((100% - 900px)/2));background:var(--panel)} nav{display:flex;flex-wrap:wrap;gap:1rem;align-items:center} a{color:var(--accent);overflow-wrap:anywhere} .brand{font-weight:800;font-size:1.35rem;text-decoration:none} main{max-width:900px;margin:auto;padding:2rem 1.2rem} h1{font-size:clamp(1.8rem,5vw,2.7rem);line-height:1.15;overflow-wrap:anywhere} h2{font-size:1.25rem} .lead{font-size:1.1rem;color:var(--muted)} .note{color:var(--muted);font-size:.92rem} .res-table{width:100%;border-collapse:collapse;margin:.6rem 0;font-size:.88rem} .res-table caption{text-align:left;color:var(--muted);font-size:.82rem;padding-bottom:.3rem} .res-table th,.res-table td{border-top:1px solid var(--line);padding:.3rem .5rem;text-align:left;vertical-align:top} .studies>li{margin:1rem 0} .tag{display:inline-block;border:1px solid var(--line);border-radius:999px;padding:0 .5rem;font-size:.78rem;color:var(--muted);vertical-align:1px} li{margin:.3rem 0} .eyebrow,.crumb,small{color:var(--muted);font-size:.9rem} section{background:var(--panel);border:1px solid var(--line);border-radius:12px;padding:1rem 1.3rem;margin:1.2rem 0} dl{display:grid;grid-template-columns:minmax(125px,1fr) 2fr;gap:.45rem 1rem} dt{font-weight:650} dd{margin:0;overflow-wrap:anywhere} .primary{display:inline-block;background:var(--accent);color:var(--bg);font-weight:700;padding:.65rem 1rem;border-radius:6px;text-decoration:none} .directory{list-style:none;padding:0} .directory li{padding:.6rem 0;border-bottom:1px solid var(--line)} .directory small{display:block} footer{font-size:.9rem;color:var(--muted)} @media(max-width:480px){dl{grid-template-columns:1fr}dd{margin-bottom:.5rem}} a:focus-visible{outline:2px solid var(--accent);outline-offset:3px}\n`;
 return files;
}
const records=JSON.parse(fs.readFileSync(path.join(root,'docs/datasets.json'),'utf8'));
const knee=JSON.parse(fs.readFileSync(path.join(root,"docs/knee_quality.json"),"utf8"));
const uses=JSON.parse(fs.readFileSync(path.join(root,"docs/research_uses.json"),"utf8"));
// Release dates are maintained by a weekly bot; that workflow regenerates these pages in the
// same commit, so the pages and the dates cannot drift apart on main.
const releases=JSON.parse(fs.readFileSync(path.join(root,"docs/release_dates.json"),"utf8")).datasets||{};
// The feed is built from the weekly what's-new data; that workflow regenerates these files
// in the same commit so the feed cannot fall behind the catalogue.
const whatsNew=JSON.parse(fs.readFileSync(path.join(root,"docs/whats_new.json"),"utf8"));
const files=generate(records,knee,uses,releases,whatsNew); const check=process.argv.includes('--check');
const dir=path.join(root,'docs/datasets');
const stale=fs.existsSync(dir)?fs.readdirSync(dir,{withFileTypes:true}).filter(x=>x.isDirectory()&&!Object.hasOwn(files,'docs/datasets/'+x.name+'/index.html')):[];
if(stale.length){throw Error('Remove obsolete generated resource directories explicitly: '+stale.map(x=>x.name).join(', '));}
const ddir=path.join(root,'docs/research-directions');
const dstale=fs.existsSync(ddir)?fs.readdirSync(ddir,{withFileTypes:true}).filter(x=>x.isDirectory()&&!Object.hasOwn(files,'docs/research-directions/'+x.name+'/index.html')):[];
if(dstale.length){throw Error('Remove obsolete generated research-direction directories explicitly: '+dstale.map(x=>x.name).join(', '));}
for(const [name,content] of Object.entries(files)){const target=path.join(root,name);if(check){if(!fs.existsSync(target)||fs.readFileSync(target,'utf8')!==content)throw Error('Outdated generated file: '+name);}else{fs.mkdirSync(path.dirname(target),{recursive:true});fs.writeFileSync(target,content);}}
console.log((check?'Verified ':'Generated ')+records.length+' resource pages; '+Object.keys(files).filter(f=>f.startsWith('docs/research-directions/')&&f!=='docs/research-directions/index.html').length+' research directions; '+(files['docs/sitemap.xml'].match(/<loc>/g)||[]).length+' sitemap URLs.');
