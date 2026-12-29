// Pravi likove -> likovi/*.glb iz programa alati/vrm-avatar-maker (github.com/ffunch/vrm-avatar-maker).
// node alati_izrade/likovi.cjs          svi likovi
// node alati_izrade/likovi.cjs ucenik   samo jedan
// Izgled (godine, koza, kosa, odjeca) se mijenja u tabeli R.
const {chromium}=require('playwright');const fs=require('fs'),path=require('path');
const ROOT=path.join(__dirname,'../alati/vrm-avatar-maker');
const MIME={'.html':'text/html','.js':'text/javascript','.mjs':'text/javascript','.json':'application/json','.jpg':'image/jpeg','.png':'image/png','.webp':'image/webp','.svg':'image/svg+xml','.wasm':'application/wasm'};
const fem={gender:0,age:0.62,muscle:0.42,weight:0.5,race:{african:0,asian:0,caucasian:1}};
const R={
 mama:{body:fem,skin:{tone:0.08,color:null},eyes:'brown',face:{cheekbones:0.3,lips:0.1,noseLength:0.1,eyeSize:0.15},hair:{style:'long01',color:'#2e1f17'},eyebrows:'eyebrow012',outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants',shoes:'toigo_mj_cloth_shoes'},
 tata:{body:{gender:1,age:0.64,muscle:0.58,weight:0.6,race:{african:0,asian:0,caucasian:1}},skin:{tone:0.2,color:null},eyes:'brown',face:{chinWidth:0.3,noseSize:0.2,noseHump:0.3},hair:{style:'short04',color:'#1f1814'},eyebrows:'eyebrow001',beard:'paint_stubble',outfit:'male_casualsuit03',shoes:'shoes03'},
 djevojcica:{body:{gender:0,age:0.115,muscle:0.5,weight:0.5,race:{african:0,asian:0,caucasian:1}},skin:{tone:0.08,color:null},eyes:'brown',face:{},hair:{style:'braid01',color:'#3a281d'},eyebrows:'eyebrow006',outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants',shoes:'toigo_mj_cloth_shoes'}};
R['tata-jakna']={...R.tata,outfit:'male_casualsuit05'};
R.djecak={body:{gender:1,age:0.19,muscle:0.5,weight:0.5,race:{african:0,asian:0,caucasian:1}},skin:{tone:0.12,color:null},eyes:'brown',face:{},hair:{style:'short02',color:'#2a1d14'},eyebrows:'eyebrow006',outfit:'male_casualsuit04',shoes:'shoes03'};
// podloga za krojenje jakni i mantila (alati_izrade/krojac.py) -> out/krojenje/
R.kroja={...R.mama,face:{cheekbones:0.15,lips:0,noseLength:0.1,eyeSize:0},body:{...fem,age:.66},hair:{style:'ponytail01',color:'#2e1f17'},top:'toigo_basic_tucked_t-shirt'};R.krojb={...R.kroja,top:'toigo_fisherman_sweater'};R.krojc={...R.kroja,top:'toigo_camisole_top'};
// rijetki likovi: dvije zene i dva muskarca, svako u svojoj odjeci. Doktorici i doktoru mantil doda alati_izrade/krojac.py
const zena=(age,weight,x={})=>({gender:0,age,muscle:.42,weight,race:{african:0,asian:0,caucasian:1},...x}),covjek=(age,weight,x={})=>({gender:1,age,muscle:.5,weight,race:{african:0,asian:0,caucasian:1},...x});
const licA={chinWidth:.25,noseSize:.25,cheekbones:-.1,lips:-.15,eyeSize:-.1},licB={noseLength:-.15,cheekbones:.35,lips:.25,chinWidth:-.2,eyeSize:.1},licC={noseHump:.45,noseSize:.35,chinWidth:-.1,cheekbones:.15},licD={noseLength:.2,chinWidth:.15,cheekbones:.3,noseSize:-.05};
R.komsinica={body:zena(.80,.66),skin:{tone:.12,color:null},eyes:'grey',face:licA,hair:{style:'toigo_curled_under_bob',color:'#7d6a58'},eyebrows:'eyebrow003',outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants',shoes:'toigo_mj_cloth_shoes'};
// Baka: lice i oci na Mamu, sijeda, starija
R.baka={body:zena(.90,.66),skin:{tone:.14,color:null},eyes:'brown',face:{cheekbones:.30,lips:.05,noseLength:-.05,noseSize:.05,chinWidth:-.18,eyeSize:.06},hair:{style:'short02',color:'#8f8982'},eyebrows:'eyebrow006',outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants',shoes:'toigo_mj_cloth_shoes'};          // marama: alati_izrade/krojac.py marama
R.sestra={body:zena(.68,.52),skin:{tone:.06,color:null},eyes:'grey',face:licA,hair:{style:'ponytail01',color:'#8a6a47'},eyebrows:'eyebrow003',outfit:null,top:'joepal_crude_t-shirt_female',bottom:'toigo_wool_pants',shoes:'shoes05'};
R.prodavacica={body:zena(.63,.54),skin:{tone:.16,color:null},eyes:'brownlight',face:licB,hair:{style:'bob02',color:'#6b3b24'},eyebrows:'eyebrow010',outfit:null,top:'namuhekam_male_polo_shirt',bottom:'toigo_wool_pants',shoes:'shoes04'};
const dra={body:zena(.76,.50),skin:{tone:.08,color:null},eyes:'brownlight',face:licB,hair:{style:'toigo_inverted_bob',color:'#5b3324'},eyebrows:'eyebrow010',glasses:'spamrakuen_tbm_glasses_frames_01',outfit:null,bottom:'toigo_wool_pants',shoes:'shoes04'};
const dr={body:covjek(.76,.56),skin:{tone:.12,color:null},eyes:'blue',face:licD,hair:{style:'short02',color:'#5d5650'},eyebrows:'eyebrow001',beard:'paint_beard_short',glasses:'spamrakuen_tbm_glasses_frames_01',outfit:null,bottom:'toigo_wool_pants',shoes:'shoes04'};
R['mantil-doktorica-a']={...dra,top:'toigo_basic_tucked_t-shirt'};R['mantil-doktorica-b']={...dra,top:'toigo_fisherman_sweater'};R['mantil-doktor-a']={...dr,top:'toigo_basic_tucked_t-shirt'};R['mantil-doktor-b']={...dr,top:'toigo_fisherman_sweater'};
R.komsija={body:covjek(.88,.68),skin:{tone:.24,color:null},eyes:'brownlight',face:licC,hair:{style:'short01',color:'#8f8a84'},eyebrows:'eyebrow001',beard:'paint_stubble',outfit:'male_casualsuit01',shoes:'toigo_ankle_boots_male'};
R['kroj-djecak']={...R.djecak,outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants'};                    // samo da se po njemu skroji djecakova jakna
R['kroj-komsija']={...R.komsija,outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants'};                    // i komsijina
// glavni lik, oko 17 godina
const mlad=(gender,x={})=>({gender,age:.345,muscle:gender?.50:.44,weight:.48,race:{african:0,asian:0,caucasian:1},...x});
R.ucenik={body:mlad(1),skin:{tone:.12,color:null},eyes:'brownlight',face:{noseLength:-.05,chinWidth:.05,cheekbones:.1},hair:{style:'short04',color:'#3a281a'},eyebrows:'eyebrow001',outfit:'male_casualsuit04',shoes:'shoes03'};
R.ucenica={body:mlad(0),skin:{tone:.09,color:null},eyes:'brownlight',face:{cheekbones:.15,noseLength:-.1,eyeSize:.12},hair:{style:'ponytail01',color:'#4a3122'},eyebrows:'eyebrow012',outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants',shoes:'shoes03'};
R['kroj-ucenik']={...R.ucenik,outfit:null,top:'toigo_fisherman_sweater',bottom:'toigo_wool_pants'};
const only=process.argv.slice(2);if(only.length)for(const k in R)if(!only.includes(k))delete R[k];
(async()=>{const chrome=['/usr/bin/google-chrome','/usr/bin/chromium'].find(fs.existsSync);const b=await chromium.launch(chrome?{executablePath:chrome}:{});
try{await Promise.all(Object.keys(R).map(async k=>{const p=await b.newPage({viewport:{width:500,height:400}});p.on('pageerror',e=>console.log(k,e.message));
await p.route('**/*',r=>{const u=new URL(r.request().url());let f=path.join(ROOT,decodeURIComponent(u.pathname));if(u.hostname!=='app.local'||!f.startsWith(ROOT))return r.abort();if(f.endsWith('/'))f+='index.html';if(!fs.existsSync(f))return r.fulfill({status:404,body:''});r.fulfill({body:fs.readFileSync(f),contentType:MIME[path.extname(f)]||'application/octet-stream'})});
await p.goto('https://app.local/web/editor/');await p.waitForFunction(()=>window.avatarEditor,null,{timeout:90000});await p.waitForTimeout(2000);
const s=await p.evaluate(async r=>{const a=window.avatarEditor;a.renderer.setAnimationLoop(null);await a.applyRecipe(r);await new Promise(r=>setTimeout(r,1500));const b=new Uint8Array(await a.exportVRM());let s='';for(let i=0;i<b.length;i+=32768)s+=String.fromCharCode(...b.subarray(i,i+32768));return btoa(s)},R[k]);
const van=path.join(__dirname,/^kroj|^mantil/.test(k)?'../out/krojenje/':'../likovi/',k+'.glb');fs.mkdirSync(path.dirname(van),{recursive:true});fs.writeFileSync(van,Buffer.from(s,'base64'));console.log(k,s.length)}))}finally{await b.close()}})()
