/* Case-study content presentation helpers. No routing or DOM initialization. */
const visualBriefKicker=brief=>{
 const note=String(brief||"").trim();
 if(/^ILLUSTRATIVE\s*\//i.test(note))return "ILLUSTRATIVE · NOT A PRODUCT SCREENSHOT";
 if(/^PLANNED\s*\//i.test(note)||/^Planned hero:/i.test(note))return "PLANNED ARTWORK · NOT YET SUPPLIED";
 if(/^Approved\b/i.test(note))return "APPROVED PRODUCT IMAGE NEEDED";
 if(/\bPROTOTYPE\b/i.test(note))return "PROTOTYPE IMAGE NEEDED";
 return "IMAGE TO ADD · NOT YET SUPPLIED";
};

const illustrativeImageStatus=brief=>/^ILLUSTRATIVE\s*\//i.test(String(brief||"").trim())
 ?'<span class="visual-image-status">ILLUSTRATIVE VISUAL · NOT A PRODUCT SCREENSHOT</span>':"";

const caseHighlights={
 "Connected Planning":[["THE CHALLENGE","Keep related project information understandable across teams."],["DESIGN RATIONALE","Preserve the planning overview while making relationships and supporting details easier to follow."]],
 "Mobile Insights":[["DELIVERY","Shipped product experience; my contribution was mobile UX/UI design."],["DESIGN FOCUS","Readable insight hierarchy with a path to supporting detail."]],
 "Campaigns & Events":[["DESIGN TRADEOFF","A booth wall needs a legible message at a distance; presentations can carry more supporting detail."],["MY DESIGN WORK","Adapted product messages for event signage, presentations, and digital campaign graphics."]],
 "Motion & Storytelling":[["THE CONSTRAINT","About 30 seconds to explain connected planning workflows."],["STORYBOARD APPROACH","Organized short visual beats to balance product detail, legibility, and pacing."]],
 "Customizable Patient Portal":[["MY DESIGN WORK","UX/UI for a patient portal and practice-facing customization."],["DESIGN TENSION","Flexible practice setup while keeping surgery information and next steps clear."]],
 "AI-Assisted IOL Planning":[["INFORMATION PROVENANCE","My UX/UI focus was distinguishing patient measurements and scans from model-generated predictions."],["WORKFLOW RATIONALE","Clarify how predicted information relates to the patient file and a connected application."]],
 "Navigator App":[["DOCUMENTED INPUT","Passenger feedback identified confusion around connecting to ship Wi-Fi."],["MY DESIGN WORK","Prototyped booking and account flows; designed Wi-Fi guidance."]],
 "Stateroom TV App":[["SHIPPED CONTRIBUTION","Stateroom TV interface design, including Voyage Tracker."],["DESIGN FOCUS","Readable voyage information and remote-first focus navigation."]],
 "Forktactics":[["THE IDEA","Make planning a week of dinners feel less exhausting."],["THE STATUS","An independent, evolving product prototype."]],
 "Fallout 76 ;  What I'd Design":[["THE IDEA","Explore design ideas inside a game world I know well."],["THE APPROACH","Concept briefs informed by the game's visual language."]],
 "Illustration & Experiments":[["THE SPACE","Personal work driven by curiosity."],["MY FOCUS","Character, composition, and visual exploration."]]
};

const caseApproachMarkup=p=>typeof p.archiveApproach==="string"&&p.archiveApproach.trim()
 ?'<p class="case-approach"><span class="case-approach-label">Design approach</span><span class="case-approach-text">'+esc(p.archiveApproach.trim())+'</span></p>'
 :"";

const deliveryStampMarkup=p=>projectEvidence[p.title]?.[2]==="Shipped product contribution"
 ?'<p class="case-delivery-stamp">SHIPPED PRODUCT CONTRIBUTION</p>':"";

const evidenceMarkup=p=>{
 const evidence=projectEvidence[p.title];
 if(!evidence)return "";
 const labels=["CONTEXT","MY CONTRIBUTION","DELIVERY"];
 return '<dl class="case-evidence" aria-label="Project overview">'+evidence.map((value,i)=>'<div class="case-evidence-item"><dt class="case-evidence-label">'+labels[i]+'</dt><dd class="case-evidence-value"><strong>'+esc(value)+'</strong></dd></div>').join("")+'</dl>';
};
const highlightMarkup=p=>{const items=caseHighlights[p.title]||[];return items.length?'<div class="case-highlights" role="group" aria-label="Project at a glance">'+items.map(([label,value])=>'<div class="case-highlight"><span class="case-highlight-label">'+esc(label)+'</span><p>'+esc(value)+'</p></div>').join("")+'</div>':""};
const processNotesMarkup=(p,chapterNumber=3)=>{
 const notes=[
  ["evidence","Evidence status","Evidence & boundaries",p.evidence],
  ["rationale","Design reasoning · not test evidence","Design tension & rationale",p.tradeoffs]
 ].filter(([, , ,value])=>typeof value==="string"&&value.trim());
 return notes.length?'<h2 id="case-evidence-notes">'+String(chapterNumber).padStart(2,"0")+' / Evidence &amp; tradeoffs</h2><div class="case-process-notes">'+notes.map(([kind,kicker,heading,value])=>
  '<section class="case-process-note" data-note-kind="'+kind+'"><span class="case-process-note-kicker">'+esc(kicker)+'</span><h3>'+esc(heading)+'</h3><p>'+esc(value)+'</p></section>'
 ).join("")+'</div>':"";
};
const caseFactsMarkup=(p,company)=>{
 const reviewedRole=projectEvidence[p.title]?.[1];
 const facts=[
  ["Discipline",p.type],
  ["My role",reviewedRole],
  ["Context",company?.name||"Independent"],
  ["Audience / scenario",p.audience],
  ["Key constraints",p.constraints]
 ].filter(([,value])=>typeof value==="string"&&value.trim());
 return '<dl class="case-facts" aria-label="Project facts">'+facts.map(([label,value])=>
  '<div class="case-fact"><dt class="case-fact-label">'+esc(label)+'</dt><dd class="case-fact-value">'+esc(value)+'</dd></div>'
 ).join("")+'</dl>';
};

/* Project covers: shown until an approved image is supplied. Abstract, textless
   compositions in the client accent, so they never read as product screenshots.
   The authored imageBrief stays in content.js as a note for the real artwork. */
const coverAccents={hoylu:"#53a7de",alcon:"#f15c9d","holland-america":"#50ba9c",Forktactics:"#f0a04b"};
const coverMotif=p=>{
 const t=(String(p.title||"")+" "+String(p.type||"")).toLowerCase();
 if(/\btv\b/.test(t))return "tv";
 if(/motion|storyboard/.test(t))return "story";
 if(/campaign|event/.test(t))return "booth";
 if(/navigator/.test(t))return "guide";
 if(/mobile/.test(t))return "phones";
 if(/patient/.test(t))return "pair";
 if(/clinical|iol/.test(t))return "chart";
 if(/forktactics|meal/.test(t))return "deck";
 if(/game|fallout/.test(t))return "fan";
 if(/illustration|creative/.test(t))return "art";
 return "nodes";
};
const coverShapes={
 nodes:'<rect class="cv-frame" x="60" y="48" width="280" height="204" rx="12"/><path class="cv-line" d="M60 76h280"/><rect class="cv-soft" x="76" y="92" width="70" height="144" rx="6"/><path class="cv-line" d="M200 120 L272 150 L222 206 L300 214"/><circle class="cv-strong" cx="200" cy="120" r="12"/><circle class="cv-node" cx="272" cy="150" r="10"/><circle class="cv-node" cx="222" cy="206" r="10"/><circle class="cv-node" cx="300" cy="214" r="8"/>',
 phones:'<rect class="cv-frame" x="72" y="74" width="80" height="162" rx="14"/><rect class="cv-frame cv-lift" x="160" y="52" width="80" height="162" rx="14"/><rect class="cv-frame" x="248" y="74" width="80" height="162" rx="14"/><rect class="cv-strong" x="172" y="72" width="56" height="40" rx="6"/><path class="cv-line" d="M172 128h56M172 142h40M84 100h56M84 114h36M260 100h56M260 114h44"/><rect class="cv-soft" x="84" y="130" width="56" height="60" rx="6"/><rect class="cv-soft" x="260" y="130" width="56" height="60" rx="6"/>',
 pair:'<rect class="cv-frame" x="46" y="60" width="226" height="160" rx="12"/><path class="cv-line" d="M46 86h226"/><rect class="cv-soft" x="62" y="102" width="92" height="100" rx="6"/><path class="cv-line" d="M170 108h86M170 124h70M170 140h80"/><rect class="cv-frame cv-lift" x="250" y="96" width="92" height="160" rx="14"/><rect class="cv-strong" x="262" y="118" width="68" height="34" rx="6"/><path class="cv-line" d="M262 170h68M262 184h50M262 198h58"/>',
 chart:'<rect class="cv-frame" x="56" y="48" width="288" height="204" rx="12"/><path class="cv-line" d="M56 76h288M84 224h232M84 100v124"/><polyline class="cv-solid" points="96,200 140,176 184,184 228,150"/><polyline class="cv-dash" points="228,150 272,128 304,112"/><circle class="cv-strong" cx="140" cy="176" r="6"/><circle class="cv-strong" cx="184" cy="184" r="6"/><circle class="cv-strong" cx="228" cy="150" r="6"/><circle class="cv-node" cx="304" cy="112" r="6"/>',
 booth:'<rect class="cv-frame" x="84" y="40" width="232" height="170" rx="10"/><rect class="cv-strong" x="84" y="40" width="232" height="36" rx="10"/><rect class="cv-soft" x="120" y="96" width="160" height="92" rx="6"/><path class="cv-line" d="M120 210v36M280 210v36M52 250h296"/><rect class="cv-frame" x="176" y="214" width="48" height="36" rx="4"/>',
 story:'<rect class="cv-frame" x="30" y="98" width="104" height="66" rx="8"/><rect class="cv-frame cv-lift" x="148" y="98" width="104" height="66" rx="8"/><rect class="cv-frame" x="266" y="98" width="104" height="66" rx="8"/><circle class="cv-strong" cx="64" cy="130" r="10"/><rect class="cv-soft" x="168" y="112" width="40" height="38" rx="4"/><circle class="cv-node" cx="330" cy="130" r="12"/><path class="cv-dash" d="M64 196 C140 250 250 240 330 196"/><path class="cv-line" d="M30 70h340"/>',
 tv:'<rect class="cv-frame" x="52" y="44" width="296" height="176" rx="12"/><path class="cv-line" d="M170 220v22M230 220v22M140 244h120"/><rect class="cv-soft" x="72" y="150" width="56" height="44" rx="6"/><rect class="cv-strong cv-focus" x="140" y="146" width="64" height="52" rx="6"/><rect class="cv-soft" x="216" y="150" width="56" height="44" rx="6"/><rect class="cv-soft" x="284" y="150" width="44" height="44" rx="6"/><path class="cv-solid" d="M76 96 C140 70 230 120 320 84"/><circle class="cv-node" cx="230" cy="104" r="7"/>',
 guide:'<rect class="cv-frame cv-lift" x="120" y="40" width="112" height="216" rx="18"/><rect class="cv-strong" x="136" y="66" width="80" height="44" rx="8"/><rect class="cv-soft" x="136" y="122" width="80" height="26" rx="6"/><rect class="cv-soft" x="136" y="156" width="80" height="26" rx="6"/><rect class="cv-soft" x="136" y="190" width="80" height="26" rx="6"/><path class="cv-solid" d="M262 128 a40 40 0 0 1 56 0M274 146 a22 22 0 0 1 32 0"/><circle class="cv-strong" cx="290" cy="162" r="6"/>',
 deck:'<rect class="cv-frame" x="110" y="66" width="140" height="180" rx="14" transform="rotate(-10 180 156)"/><rect class="cv-frame" x="130" y="58" width="140" height="180" rx="14" transform="rotate(4 200 148)"/><rect class="cv-frame cv-lift" x="150" y="50" width="140" height="180" rx="14" transform="rotate(14 220 140)"/><circle class="cv-strong" cx="226" cy="120" r="26"/><path class="cv-line" d="M190 182h64M196 198h48" transform="rotate(14 220 140)"/>',
 fan:'<rect class="cv-frame" x="96" y="70" width="108" height="160" rx="10" transform="rotate(-14 150 150)"/><rect class="cv-frame cv-lift" x="146" y="56" width="108" height="160" rx="10"/><rect class="cv-frame" x="196" y="70" width="108" height="160" rx="10" transform="rotate(14 250 150)"/><circle class="cv-strong" cx="200" cy="112" r="20"/><path class="cv-line" d="M166 160h68M174 176h52"/>',
 art:'<circle class="cv-soft" cx="160" cy="140" r="70"/><circle class="cv-strong" cx="236" cy="168" r="44"/><path class="cv-solid" d="M90 220 C150 150 230 250 310 120"/><circle class="cv-node" cx="290" cy="96" r="14"/>'
};
const coverMarkup=(p,accent)=>{
 const color=accent||coverAccents[p.title]||"#a98be6";
 return '<span class="project-cover" data-motif="'+coverMotif(p)+'" style="--cover-accent:'+color+'" aria-hidden="true"><svg viewBox="0 0 400 300" preserveAspectRatio="xMidYMid meet" focusable="false">'+coverShapes[coverMotif(p)]+'</svg></span>';
};
