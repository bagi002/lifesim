// Lik: kosti, ruke i noge do zadate tacke, sake, pogled, lice, koza sa tragovima suza.
import {THREE, V, S, MJ, mix, clamp, scene, sum, sum1, PI} from './jezgro.js';
import {strands, vlasi as gotoveVlasi} from './kosa.js';
const Qt = () => new THREE.Quaternion(), E = (x, y, z, o = 'YXZ') => new THREE.Euler(x, y, z, o);
export const qe = (x, y = 0, z = 0) => Qt().setFromEuler(E(x, y, z));
const KOZA = `float suzeMaska(vec3 p,vec3 e,out float trag){vec2 d=p.xy-e.xy;float front=step(e.z-.03,p.z);
float dno=exp(-pow(length((d+vec2(0.,.013))*vec2(.9,1.7))/.0135,2.));float nose=exp(-pow(length(p.xy-vec2(0.,e.y-.045))/.014,2.));
float x=d.x-sign(e.x)*(.002+.006*smoothstep(0.,.07,-d.y))-.0012*sin(d.y*160.);trag=front*exp(-pow(x/(.0021+.0006*sin(d.y*310.)),2.))*smoothstep(-.011,-.015,d.y)*(1.-smoothstep(uTear-.004,uTear,-d.y));return front*(dno*.55+nose*.6);}`;
/** Bore koje se pojave samo kad se lice pomjeri. uBore: x namrsteno, y podignute obrve, z obrazi i usta. Mjere su prema ocima, pa vazi za svako lice. Vraca dubinu u metrima. */
const BORE = `float crta2(vec2 p,vec2 a,vec2 b,float w){vec2 e=b-a;float u=clamp(dot(p-a,e)/dot(e,e),0.,1.);float d=length(p-a-e*u);return exp(-d*d/(w*w))*smoothstep(0.,.45,u)*(1.-smoothstep(.55,1.,u));}
float boreH(vec3 p){float hd=abs(uEL.x-uER.x)*.5,ey=.5*(uEL.y+uER.y);if(p.z<uEL.z-.03)return 0.;vec2 q=vec2(abs(p.x),p.y-ey)/hd;float n=pow(.5+.5*sin(q.x*7.+p.y*300.),2.)*.12;
float c=crta2(q,vec2(.20,.22),vec2(.25,1.05),.085)*(p.x>0.?1.:.72)+.35*crta2(q,vec2(.44,.45),vec2(.38,1.0),.08);
float w=.018*sin(p.x*95.)+.012*sin(p.x*230.+2.);float f=0.;for(int i=0;i<3;i++){float y=q.y-1.28-.30*float(i)-w*2.+.10*q.x*q.x;f+=exp(-y*y/.0026)*(1.-.22*float(i));}f*=1.-smoothstep(.55,1.15,q.x);
float o=crta2(q,vec2(.52,-1.18),vec2(.98,-2.02),.075);float v=0.;for(int i=0;i<3;i++)v+=crta2(q,vec2(1.52,.02-.12*float(i)),vec2(1.95,.22-.32*float(i)),.035);
return (c*(1.+n)*uBore.x*.00085+f*uBore.y*.00042+(o*.00110+v*.00035)*uBore.z);}`;
const PORE = `float ph(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}float pore(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(ph(i),ph(i+vec3(1,0,0)),f.x),mix(ph(i+vec3(0,1,0)),ph(i+vec3(1,1,0)),f.x),f.y),mix(mix(ph(i+vec3(0,0,1)),ph(i+vec3(1,0,1)),f.x),mix(ph(i+vec3(0,1,1)),ph(i+vec3(1,1,1)),f.x),f.y),f.z);}`;
/** Koliko je tacka usne sakrivena kad su usta zatvorena: naspram nje, na par milimetara, stoji povrsina okrenuta ka njoj. */
function sakrivenoUsta(o, eY, yl) {
 const g = o.geometry, p = g.attributes.position, n = g.attributes.normal, a = new Float32Array(p.count), I = [];
 for (let i = 0; i < p.count; i++) if (Math.abs(p.getX(i)) < .036 && p.getY(i) < eY - .045 && p.getY(i) > eY - .092 && p.getZ(i) > .03) I.push(i);
 let zf = 0; for (const i of I) if (Math.abs(p.getX(i)) < .01 && p.getY(i) < eY - .06 && p.getY(i) > eY - .08) zf = Math.max(zf, p.getZ(i));
 for (const i of I) { let m = 0; const x = p.getX(i), y = p.getY(i), z = p.getZ(i); for (const j of I) { const dx = p.getX(j) - x, dy = p.getY(j) - y, dz = p.getZ(j) - z, d = Math.hypot(dx, dy, dz); if (d > .007 || d < 1e-5) continue; const nn = n.getX(i) * n.getX(j) + n.getY(i) * n.getY(j) + n.getZ(i) * n.getZ(j), ka = (dx * n.getX(i) + dy * n.getY(i) + dz * n.getZ(i)) / d; if (nn < -.25 && ka > .2) m = Math.max(m, S(-nn, .25, .7) * S(ka, .2, .6) * (1 - S(d, .0035, .007))) } const u = Math.abs(y - yl), ax = Math.abs(x); if (u < .014 && ax < .024) m = Math.max(m, S(.4 - n.getZ(i), .0, .4) * S(zf - z, .002 + 9 * x * x, .005 + 9 * x * x) * (1 - S(u, .010, .014)) * (1 - S(ax, .019, .024)), S(zf - z, .014 + 9 * x * x, .022 + 9 * x * x) * (1 - S(u, .010, .014)) * (1 - S(ax, .019, .024)), S(zf - z, .027, .033) * (1 - S(u, .020, .025)) * (1 - S(ax, .027, .032))); a[i] = m }
 const J = I.filter(i => a[i] > .5 && Math.abs(p.getY(i) - yl) < .01 && zf - p.getZ(i) < .02), b = new Float32Array(p.count); for (const i of I) { let d = 1; for (const j of J) d = Math.min(d, Math.hypot(p.getX(i) - p.getX(j), p.getY(i) - p.getY(j), p.getZ(i) - p.getZ(j))); b[i] = 1 - S(d, .0025, .0095) }
 g.setAttribute('aUsta', new THREE.BufferAttribute(a, 1)); g.setAttribute('aUsna', new THREE.BufferAttribute(b, 1));
}
/** Zubi: svaki zub se pomjera cijeli (jedan je bio rastrgnut izmedju vilica), a red je spusten da se pri govoru vide gornji. */
function srediZube(o) {
 const g = o.geometry, p = g.attributes.position, ix = g.index.array, M = g.morphAttributes.position || [], jw = o.morphTargetDictionary?.jawOpen; if (jw == null) return;
 const kl = new Map(), par = [], id = new Int32Array(p.count), nadji = x => { while (par[x] != x) x = par[x] = par[par[x]]; return x };
 for (let i = 0; i < p.count; i++) { const k = [p.getX(i), p.getY(i), p.getZ(i)].map(v => Math.round(v * 1e5)).join(); if (!kl.has(k)) { kl.set(k, par.length); par.push(par.length) } id[i] = kl.get(k) }
 for (let i = 0; i < ix.length; i += 3) { const a = nadji(id[ix[i]]); par[nadji(id[ix[i + 1]])] = a; par[nadji(id[ix[i + 2]])] = nadji(a) }
 const G = new Map(); for (let i = 0; i < p.count; i++) { const r = nadji(id[i]); if (!G.has(r)) G.set(r, []); G.get(r).push(i) }
 for (const L of G.values()) {
  const dolje = L.filter(i => M[jw].getY(i) < -.001).length > L.length / 2;
  for (const m of M) { const los = i => (M[jw].getY(i) < -.001) != dolje, D = L.filter(i => !los(i)), s = [0, 0, 0]; for (const i of D) { s[0] += m.getX(i); s[1] += m.getY(i); s[2] += m.getZ(i) } if (m !== M[jw]) for (const i of L) if (los(i)) m.setXYZ(i, s[0] / D.length, s[1] / D.length, s[2] / D.length) }
  { const m = M[jw], los = L.filter(i => (m.getY(i) < -.001) != dolje), D = L.filter(i => !los.includes(i)), s = [0, 0, 0]; for (const i of D) { s[0] += m.getX(i); s[1] += m.getY(i); s[2] += m.getZ(i) } for (const i of los) m.setXYZ(i, s[0] / D.length, s[1] / D.length, s[2] / D.length) }
  for (const i of L) p.setY(i, p.getY(i) - (dolje ? .0045 : .0024));
 }
 p.needsUpdate = true;
}
/** Mama 2: koza sa slike, reljef pora i bora, i sloj lica kad place. Vraca true ako je materijal gotov. */
function nova(l, o) {
 const m = o.material, n = o.name; o.castShadow = o.receiveShadow = true; o.frustumCulled = false; m.envMapIntensity = .8; if (m.map) m.map.anisotropy = 8;
 if (n == 'body') {
  const rel = m.aoMap, pl = m.emissiveMap, li = m.normalMap, lr = m.roughnessMap; m.aoMap = m.emissiveMap = m.normalMap = m.roughnessMap = m.metalnessMap = null; m.metalness = 0; m.emissive.setRGB(0, 0, 0); for (const t of [rel, pl, li, lr]) { t.colorSpace = t == li ? THREE.SRGBColorSpace : THREE.NoColorSpace; if (t == rel || t == lr) t.format = THREE.RedFormat; t.anisotropy = 8; t.needsUpdate = true }
  o.geometry.setAttribute('aUsta', o.geometry.attributes._usta); const tr = {value: new THREE.Vector2()}; o.onBeforeRender = () => tr.value.set(l.w.eyeBlinkLeft || 0, l.w.eyeBlinkRight || 0); l.u.uTrep = tr; l.u.tPlac = {value: pl}; l.u.tLice = {value: li}; l.u.tLR = {value: lr}; l.u.tRel = {value: rel}; m.roughness = .56;
  m.onBeforeCompile = s => { Object.assign(s.uniforms, l.u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRest;attribute float aUsta;varying float vUsta;uniform vec3 uEL,uER;varying vec3 vKug;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest=position;vUsta=aUsta;').replace('#include <morphtarget_vertex>', '#include <morphtarget_vertex>\nvKug=normalMatrix*mat3(skinMatrix)*(transformed-(position.x>0.?uEL:uER));');
   s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'vec3 wr=vec3(.26,.15,.11);vec3 irradiance=clamp((vec3(dot(geometryNormal,directLight.direction))+wr)/(1.+wr),0.,1.)*directLight.color*(1.-.9*vUsta);').replace('reflectedLight.directSpecular += irradiance *', 'reflectedLight.directSpecular += dotNL * directLight.color * (1.-vUsta) *'))
    .replace('#include <common>', '#include <common>\nvarying vec3 vRest;varying float vUsta;varying vec3 vKug;uniform vec2 uTrep;uniform float uCry,uTear,uUmor;uniform vec3 uEL,uER;uniform sampler2D tPlac,tLice,tLR,tRel;' + PORE + KOZA)
    .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);vec2 gx=dFdx(vMapUv),gy=dFdy(vMapUv),dh;const vec2 kl=2048./vec2(798.,1500.);
if(un>.5){vec2 ax=gx*kl,ay=gy*kl;float h0=textureGrad(tLR,pu,ax,ay).r;dh=vec2(textureGrad(tLR,pu+ax,ax,ay).r-h0,textureGrad(tLR,pu+ay,ax,ay).r-h0)*.00055;}else{float h0=textureGrad(tRel,vMapUv,gx,gy).r;dh=vec2(textureGrad(tRel,vMapUv+gx,gx,gy).r-h0,textureGrad(tRel,vMapUv+gy,gx,gy).r-h0)*.0009;}vec3 R1=cross(sy,normal),R2=cross(normal,sx);float dt=dot(sx,R1);vec3 gr=sign(dt)*(dh.x*R1+dh.y*R2);if(abs(dt)>1e-12){vec3 gn=gr/abs(dt);float gl=length(gn);normal=normalize(normal-gn*min(1.,.6/max(gl,1e-6)));}normal=normalize(mix(normal,normalize(vKug),skl*.75));}`)
    .replace('#include <map_fragment>', `#include <map_fragment>
vec2 pu=(vMapUv*2048.-vec2(1250.,300.))/vec2(798.,1500.);float un=step(0.,pu.x)*step(0.,pu.y)*step(pu.x,1.)*step(pu.y,1.);diffuseColor.rgb=mix(diffuseColor.rgb,texture2D(tLice,pu).rgb,un);vec3 kd=vRest-(vRest.x>0.?uEL:uER);float skl=smoothstep(.10,.75,vRest.x>0.?uTrep.x:uTrep.y)*(1.-smoothstep(.55,1.,length(vec2(kd.x/.021,(kd.y-.0045)/.0125))))*smoothstep(-.004,-.001,kd.y);if(skl>0.)diffuseColor.rgb=mix(diffuseColor.rgb,textureLod(tLice,pu,4.6).rgb,skl*.85);vec3 pq=texture2D(tPlac,pu).rgb*2.;diffuseColor.rgb*=mix(vec3(1.),pq,un*clamp(uCry*.75,0.,1.));
if(uUmor>0.){float sg=vRest.x>0.?1.:-1.,ux=kd.x*sg;vec2 A=vec2((ux+.0005)/.0175,(kd.y+.0185+.10*ux+18.*ux*ux)/.0062),B=vec2((ux+.0145)/.0065,(kd.y+.0050)/.0085);float na=smoothstep(-.035,-.012,kd.z),po=exp(-dot(A,A))*.95+exp(-dot(B,B))*.55,lu=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb=mix(diffuseColor.rgb,mix(vec3(lu),diffuseColor.rgb,.60)*vec3(1.04,1.04,1.03),uUmor*(1.-vUsta));diffuseColor.rgb*=mix(vec3(1.),vec3(.60,.50,.55),clamp(po*na,0.,1.)*uUmor*(.88+.24*pore(vRest*70.)));}      // umor: kolutanja ispod ociju i blijeda koza
float s1,s2;float c1=suzeMaska(vRest,uEL,s1)+suzeMaska(vRest,uER,s2);diffuseColor.rgb*=mix(vec3(1.),vec3(1.03,.88,.86),clamp(c1*uCry,0.,1.));float stk=clamp((s1+s2)*uCry,0.,1.);diffuseColor.rgb*=1.-.08*stk;diffuseColor.rgb*=.965+.07*pore(vRest*420.);float kap=1.-smoothstep(.0159,.0174,min(distance(vRest,uEL),distance(vRest,uER)));diffuseColor.rgb=mix(diffuseColor.rgb,min(diffuseColor.rgb,vec3(.36,.17,.135)),kap*.85);diffuseColor.rgb*=mix(vec3(1.),vec3(.50,.30,.29),vUsta);`)
    .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(mix(mix(.98,roughnessFactor,smoothstep(.02,.12,diffuseColor.g)),.08,stk),.85,vUsta);roughnessFactor=mix(roughnessFactor,.42,kap);')
    .replace('#include <opaque_fragment>', 'outgoingLight*=1.-.62*kap;\n#include <opaque_fragment>');
  }; return true;
 }
 if (n == 'eyes') {                        // duzica, zjenica, rub i odsjaj prozora racunaju se za svaki piksel, pa su ostri iz svake blizine
  const nag = {value: 0}; o.onBeforeRender = () => { nag.value = l.b.eye_l.rotation.x }; m.roughness = .09; m.envMapIntensity = .9;
  m.onBeforeCompile = s => { Object.assign(s.uniforms, {uCry: l.u.uCry, uEL: l.u.uEL, uER: l.u.uER, uNag: nag});
   s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform vec3 uEL,uER;varying vec3 vOko,vOs;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvOko=position-(position.x*uEL.x>0.?uEL:uER);').replace('#include <skinnormal_vertex>', '#include <skinnormal_vertex>\nvOs=normalMatrix*mat3(skinMatrix)*vec3(0.,0.,1.);');
   s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uCry,uNag;varying vec3 vOko,vOs;' + PORE)
    .replace('#include <map_fragment>', `#include <map_fragment>
vec3 od=normalize(vOko);float ir=length(od.xy)/.350,du=1.-smoothstep(.93,1.06,ir);vec2 ov=od.xy/max(length(od.xy),1e-4);
{float vl=pore(vec3(ov*17.,ir*1.7))*.55+pore(vec3(ov*38.,ir*2.6+7.))*.45,kol=smoothstep(.40,.54,ir+.09*(vl-.5));
vec3 iris=mix(vec3(.150,.070,.026),vec3(.088,.043,.019),kol)*(.42+1.16*vl);iris*=1.+.45*smoothstep(.25,-.35,od.y);iris*=1.-.80*smoothstep(.70,1.,ir);iris=mix(vec3(.006,.005,.005),iris,smoothstep(.305,.360,ir));
vec3 bj=diffuseColor.rgb;bj=mix(vec3(dot(bj,vec3(.3,.6,.1))),bj,.85)*1.12;bj=mix(bj,vec3(.46,.24,.20),.55*smoothstep(.55,.85,abs(od.x)));bj*=mix(vec3(1.),vec3(1.,.70,.67),clamp(uCry,0.,1.)*.75);diffuseColor.rgb=mix(bj,iris,du);
float yh=vOko.y*cos(uNag)-vOko.z*sin(uNag);diffuseColor.rgb*=1.-.55*smoothstep(.0010,.0066,yh)-.22*smoothstep(-.0030,-.0065,yh);}`)
    .replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n{vec3 os=normalize(vOs);normal=normalize(normal+(normal-os*dot(normal,os))*.9*(1.-smoothstep(.80,1.10,ir)));}')
    .replace('#include <opaque_fragment>', `{vec3 rf=reflect(-normalize(vViewPosition),normal);vec2 q=(rf.xy/(1.+max(rf.z,-.5))-vec2(-.17,.27))/vec2(.085,.105);vec2 e=1.-smoothstep(.75,1.15,abs(q));float pr=e.x*e.y*(1.-.45*(1.-smoothstep(.03,.12,abs(q.x))))*(1.-smoothstep(.0045,.0085,abs(vOko.y)));
vec3 sv=(reflectedLight.directDiffuse+reflectedLight.indirectDiffuse)/max(diffuseColor.rgb,vec3(.004));outgoingLight=mix(outgoingLight,min(sv,vec3(1.6))*.62,pr*.85);}
#include <opaque_fragment>`); };
  return true;
 }
 if (/lash/.test(n)) { m.alphaToCoverage = true; m.alphaTest = 0; m.roughness = .8; m.envMapIntensity = .4; return true }
 if (/teeth/.test(n)) {                       // zubi: tamni dok su usta zatvorena, kutnjaci uvijek u sjenci
  srediZube(o); m.roughness = .32; m.envMapIntensity = .5; const zub = {value: 1}, d = l.meshes.find(x => x.name == 'body');
  o.onBeforeRender = () => { const i = d.morphTargetInfluences || [], D = d.morphTargetDictionary || {}, v = k => i[D[k]] || 0; let s = .06 + v('jawOpen') * 7 + (v('mouthSmileLeft') + v('mouthSmileRight')) * .4; for (const k of ['aa_02', 'ey_eh_uh_04', 'ow_08', 'w_uw_07', 'y_iy_ih_ix_06']) s += v(k) * 4; zub.value = Math.min(1, s) };
  m.onBeforeCompile = s => { s.uniforms.uZub = zub; s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying float vBok;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvBok=abs(position.x);');
   s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uZub;varying float vBok;float zs;').replace('#include <map_fragment>', '#include <map_fragment>\n{vec3 c=diffuseColor.rgb;float M=max(c.r,max(c.g,c.b)),sa=(M-min(c.r,min(c.g,c.b)))/max(M,1e-3);zs=uZub*(1.-.88*smoothstep(.008,.022,vBok));diffuseColor.rgb=mix(mix(c,vec3(.52,.455,.37),.8),c*.7,smoothstep(.35,.6,sa))*.62*zs;}').replace('#include <opaque_fragment>', 'outgoingLight*=.25+.75*zs;\n#include <opaque_fragment>') };
  return true;
 }
 if (/^kosa/.test(n)) { m.roughness = .85; m.envMapIntensity = .3; return true }
 if (/sweater|majica|pants|shoes/.test(n)) { m.bumpMap = m.map; m.bumpScale = /majica/.test(n) ? 1.2 : 3; m.roughness = .95; if (/kardigan/.test(n)) m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', 'if(!gl_FrontFacing||(vMapUv.x>.985&&vMapUv.y>.55))outgoingLight*=.14;\n#include <opaque_fragment>') }; return true }
 return false;
}
export const PRSTI = ['index', 'middle', 'ring', 'pinky'];

/** Djeca skoro nemaju bore, Tata najjace. */
const BOR = {ucenik: .25, ucenica: .25, djecak: .22, djevojcica: .22, mama: .6, tata: 1.1};
export class Lik {
 constructor(g, ime) {
  this.g = g; this.ime = ime; this.b = {}; this.meshes = []; this.vlasiSve = [];
  g.traverse(o => { if (o.isBone) this.b[o.name] = o; if (o.isMesh) this.meshes.push(o) });
  scene.add(g); g.updateMatrixWorld(true);
  const wp = n => this.b[n].getWorldPosition(V());
  this.u = {uUmor: {value: 0}, uCry: {value: 0}, uTear: {value: 0}, uBore: {value: V()}, uRum: {value: ime == 'tata' ? .12 : .6}, uEL: {value: wp('eye_l')}, uER: {value: wp('eye_r')}};
  this.hip0 = this.b.pelvis.position.clone(); this.len = {}; this.noga0 = {};
  for (const s of ['l', 'r']) {
   const [A, B, C, T, K, F] = ['upperarm_', 'lowerarm_', 'hand_', 'thigh_', 'calf_', 'foot_'].map(n => wp(n + s));
   this.len[s] = [A.distanceTo(B), B.distanceTo(C)]; this.len['g' + s] = [T.distanceTo(K), K.distanceTo(F)]; this.noga0[s] = F;
  }
  this.nogaDuz = this.len.gl[0] + this.len.gl[1]; this.visina = wp('head').y;
  for (const o of [...this.meshes]) this.materijal(o);
  { const o = this.meshes.find(x => x.name == 'body'), dz = this.meshes.find(x => /sweater/.test(x.name)); if (o && dz) {      // ruka ispod rukava malo tanja, da koza ne probije kroz dzemper
   const B = o.skeleton.bones.map(b => /^(upperarm|lowerarm)_/.test(b.name) ? 1 : 0), g = o.geometry.attributes, p = g.position, n = g.normal, si = g.skinIndex, sw = g.skinWeight; dz.geometry.computeBoundingBox(); const kraj = dz.geometry.boundingBox.max.x;
   for (let i = 0; i < p.count; i++) { let w = 0; for (let j = 0; j < 4; j++) w += B[si.getComponent(i, j)] * sw.getComponent(i, j); w *= 1 - S(Math.abs(p.getX(i)), kraj - .07, kraj - .03); if (w > .01) { const k = .0095 * w; p.setXYZ(i, p.getX(i) - n.getX(i) * k, p.getY(i) - n.getY(i) * k, p.getZ(i) - n.getZ(i) * k) } } p.needsUpdate = true } }
  this.w = {}; this._usta = this.nadjiUsta();
 }
 materijal(o) {
  if (this.nova === undefined) this.nova = this.meshes.some(x => /kardigan/.test(x.name)); if (this.nova && nova(this, o)) return;
  o.castShadow = o.receiveShadow = true; o.frustumCulled = false; const m = o.material, n = o.name; m.envMapIntensity = .8; if (m.map) m.map.anisotropy = 8;
  if (m.map && (n == 'body' || /sweater|suit|pants/.test(n))) { m.bumpMap = m.map; m.bumpScale = n == 'body' ? 1.1 : 3.2 }
  if (n == 'body') {
   { const e = this.u.uEL.value, r = e.x - this.u.uER.value.x; sakrivenoUsta(o, e.y / this.g.scale.y, (e.y - r * 1.22) / this.g.scale.y) } m.roughness = .52; m.onBeforeCompile = s => {
    Object.assign(s.uniforms, this.u); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRest;attribute float aUsta,aUsna;varying float vUsta,vUsna;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest=position;vUsta=aUsta;vUsna=aUsna;');
    s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'vec3 wr=vec3(.20,.14,.11);vec3 irradiance=clamp((vec3(dot(geometryNormal,directLight.direction))+wr)/(1.+wr),0.,1.)*directLight.color*(1.-.9*vUsta);').replace('reflectedLight.directSpecular += irradiance *', 'reflectedLight.directSpecular += dotNL * directLight.color * (1.-vUsta) *'))
     .replace('#include <common>', '#include <common>\nvarying vec3 vRest;varying float vUsta,vUsna;uniform float uCry,uTear,uRum;uniform vec3 uEL,uER,uBore;' + PORE + KOZA + BORE)
     .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
{float hh=pore(vRest*620.)*.6+pore(vRest*1500.)*.4;vec3 sx=dFdx(-vViewPosition),sy=dFdy(-vViewPosition);float bh=stk*.00034-boreH(vRest);vec2 dh=vec2(dFdx(hh),dFdy(hh))*.00022*(1.-smoothstep(.6,2.2,vViewPosition.z))+vec2(dFdx(bh),dFdy(bh));vec3 R1=cross(sy,normal),R2=cross(normal,sx);float dt=dot(sx,R1);vec3 gr=sign(dt)*(dh.x*R1+dh.y*R2);if(abs(dt)>1e-12){vec3 gn=gr/abs(dt);float gl=length(gn);normal=normalize(normal-gn*min(1.,.62/max(gl,1e-6)));}}`)
     .replace('#include <map_fragment>', '#include <map_fragment>\nfloat uus=smoothstep(3.8,5.6,diffuseColor.r/max(diffuseColor.g,.004));diffuseColor.rgb*=mix(vec3(1.),vec3(.16,.22,.22),uus);uus=max(uus,vUsta);{float le=min(length(vRest-uEL),length(vRest-uER));diffuseColor.rgb*=mix(vec3(.50,.36,.33),vec3(1.),smoothstep(.0128,.0158,le));}\n{vec3 a=vRest-uEL,b=vRest-uER,c=vRest-vec3(0.,.5*(uEL.y+uER.y)-.042,uEL.z+.02);float ru=exp(-dot(a.xy-vec2(.012,-.036),a.xy-vec2(.012,-.036))/.00042)+exp(-dot(b.xy-vec2(-.012,-.036),b.xy-vec2(-.012,-.036))/.00042);ru=ru*step(uEL.z-.06,vRest.z)*.75+.8*exp(-dot(c,c)/.00030)+.55*(exp(-dot(a,a)/.00036)+exp(-dot(b,b)/.00036));ru*=.9+.2*pore(vRest*60.);diffuseColor.rgb*=mix(vec3(1.),vec3(1.03,.84,.82),clamp(ru,0.,1.)*uRum);}\nfloat s1,s2;float c1=suzeMaska(vRest,uEL,s1)+suzeMaska(vRest,uER,s2);diffuseColor.rgb*=mix(vec3(1.),vec3(1.05,.70,.67),clamp(c1*uCry*1.5,0.,1.));float stk=clamp((s1+s2)*uCry*1.3,0.,1.);diffuseColor.rgb*=1.-.05*stk;diffuseColor.rgb*=1.-min(.30,150.*boreH(vRest));diffuseColor.rgb*=.975+.05*pore(vRest*190.);diffuseColor.rgb*=mix(vec3(.985,1.,1.005),vec3(1.012,.992,.985),pore(vRest*38.));diffuseColor.rgb*=mix(vec3(1.),vec3(.50,.30,.29),vUsta);diffuseColor.rgb*=mix(vec3(1.),vec3(.80,.62,.62),vUsna*(1.-vUsta)*smoothstep(1.45,2.1,diffuseColor.r/max(diffuseColor.g,.01)));')
     .replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\nroughnessFactor=mix(mix(roughnessFactor,.06,stk),.85,vUsta);')
     .replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{float L=dot(reflectedLight.indirectDiffuse,vec3(.3,.5,.2));reflectedLight.indirectDiffuse=mix(reflectedLight.indirectDiffuse,L*vec3(1.1,.52,.46)*.6,uus);reflectedLight.indirectSpecular*=1.-.95*uus;reflectedLight.directSpecular*=1.-.8*uus;}');
   };
  }
  if (n == 'eyes') { m.roughness = .06; m.envMapIntensity = 1.1; m.onBeforeCompile = s => { s.uniforms.uCry = this.u.uCry; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform float uCry;').replace('#include <map_fragment>', '#include <map_fragment>\n{vec3 c=diffuseColor.rgb;float mx=max(c.r,max(c.g,c.b)),sa=(mx-min(c.r,min(c.g,c.b)))/max(mx,1e-3),bj=smoothstep(.16,.42,mx)*(1.-smoothstep(.25,.55,sa));diffuseColor.rgb=mix(c*vec3(.76,1.28,1.05),c*vec3(.60,.565,.54)*mix(vec3(1.),vec3(1.06,.70,.68),clamp(uCry,0.,1.)),bj);}').replace('#include <lights_fragment_end>', `#include <lights_fragment_end>
#if NUM_SPOT_LIGHTS > 0
{vec3 od=reflect(-geometryViewDir,geometryNormal);float q=dot(od,normalize(spotLights[0].position-geometryPosition));reflectedLight.directSpecular+=spotLights[0].color*.30*smoothstep(.955,.985,q);}
#endif`) } }      // odsjaj svjetla u oku: bez njega pogled djeluje mrtvo
  if (/^eye(brow|lashes)/.test(n)) { m.transparent = true; m.alphaTest = .02; m.depthWrite = false; m.opacity = n.startsWith('eyebrow') ? .62 : 1; m.roughness = 1; if (/^eyebrow/.test(n) && /^(tata|djecak|ucenik)$/.test(this.ime)) { m.opacity = this.ime == 'tata' ? .92 : .8; m.color.multiplyScalar(this.ime == 'tata' ? .30 : .45) } m.onBeforeCompile = s => { if (/^eyebrow/.test(n)) s.vertexShader = s.vertexShader.replace('#include <project_vertex>', '#include <project_vertex>\nmvPosition.xyz*=1.-.0045/length(mvPosition.xyz);gl_Position=projectionMatrix*mvPosition;'), s.fragmentShader = s.fragmentShader.replace('#include <alphatest_fragment>', 'diffuseColor.a=min(1.,diffuseColor.a*(1.25+.75*smoothstep(.4,1.6,vViewPosition.z)));\n#include <alphatest_fragment>'); s.fragmentShader = s.fragmentShader.replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\nreflectedLight.directSpecular*=.05;reflectedLight.indirectSpecular*=.05;') }; m.customProgramCacheKey = () => n.slice(0, 7); o.castShadow = false; o.renderOrder = 3 }
  if (/ponytail|short0|braid|bob|long01|hair/.test(n)) {
   if (this.ime == 'djevojcica') {   // siske su pokrivale jedno oko: podignu se iznad obrve
    const p = o.geometry.attributes.position, lin = (x, T) => { for (let i = 1; i < T.length; i++) if (x >= T[i][0]) { const u = (x - T[i][0]) / (T[i - 1][0] - T[i][0]); return mix(T[i][1], T[i - 1][1], u) } return T[T.length - 1][1] };
    for (let i = 0; i < p.count; i++) { const x = p.getX(i), y = p.getY(i), z = p.getZ(i), w = S(-x, -.030, .004) * (1 - S(-x, .072, .092)) * S(z, .062, .080); if (w <= 0 || y > 1.41) continue; const d0 = lin(Math.min(x, .03), [[.03, 1.345], [0, 1.326], [-.024, 1.315], [-.048, 1.290], [-.092, 1.277]]), d1 = lin(Math.min(x, .03), [[.03, 1.366], [0, 1.360], [-.024, 1.354], [-.048, 1.343], [-.092, 1.290]]); p.setY(i, mix(y, d1 + Math.max(0, y - d0) * (1.41 - d1) / (1.41 - d0), w)) } p.needsUpdate = true;
   }
   { const g = o.geometry.attributes, p = g.position, q = g.normal, e = this.u.uEL.value, f = this.u.uER.value, c = V((e.x + f.x) / 2, (e.y + f.y) / 2 + .012, (e.z + f.z) / 2 - .088), a = V(), b = V();      // osvjetljenje kose prati oblik glave, a ne svaku plocicu: nema pruga na tjemenu
    for (let i = 0; i < p.count; i++) { const k = .85 * S(p.getY(i), c.y - .10, c.y + .02); if (k <= 0) continue; a.fromBufferAttribute(p, i).sub(c).normalize(); b.fromBufferAttribute(q, i); if (b.dot(a) < 0) b.negate(); b.lerp(a, k).normalize(); q.setXYZ(i, b.x, b.y, b.z) } q.needsUpdate = true }
   m.roughness = /^(tata|djecak|ucenik)$/.test(this.ime) ? .88 : .72; m.envMapIntensity = .35; m.alphaTest = .5; m.alphaToCoverage = true; m.side = THREE.DoubleSide; const t = m.clone(); t.transparent = true; t.alphaToCoverage = false; t.alphaTest = .03;
   if (!/^(tata|djecak|ucenik)$/.test(this.ime)) { m.color.multiplyScalar(.45); t.color.multiplyScalar(.45) } t.depthWrite = false; for (const w of [m, t]) w.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <normal_fragment_begin>', THREE.ShaderChunk.normal_fragment_begin.replace('gl_FrontFacing ? 1.0 : - 1.0', 'dot(normalize(vNormal),normalize(vViewPosition))<-.35?-1.:1.')).replace('#include <map_fragment>', '#include <map_fragment>' + (/djev|djecak/.test(this.ime) ? '\n{float l=dot(diffuseColor.rgb,vec3(.3,.59,.11));diffuseColor.rgb*=clamp(pow(.018/max(l,.0012),.65),.5,5.);diffuseColor.rgb=mix(diffuseColor.rgb,vec3(1.4,.90,.60)*.018,.35);}' : '')).replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\nreflectedLight.directSpecular*=.22;reflectedLight.indirectSpecular*=.35;') };      // strana se bira po pogledu: neke plocice su u modelu okrenute naopako i bile bi crne
   if (this.ime == 'mama') { let vrh = -9; const p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) vrh = Math.max(vrh, p.getY(i)); for (const q of [m, t]) { const prije = q.onBeforeCompile; q.onBeforeCompile = s => { prije(s); s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vRest;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvRest=position;'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vRest;').replace('#include <map_fragment>', `#include <map_fragment>\nif(vRest.y>${(vrh - .07).toFixed(4)}&&abs(vRest.x)<.0023+.0010*sin(vRest.z*210.))discard;`) } } }      // razdjeljak: vidi se koza
   for (const q of [m, t]) q.customProgramCacheKey = () => 'kosa' + this.ime;
   const c = o.clone(); c.material = t; c.castShadow = false; c.renderOrder = 4; if (o.skeleton) c.bind(o.skeleton, o.bindMatrix); o.parent.add(c); this.meshes.push(c);
  }
  if (/sweater/.test(n)) m.roughness = .95; if (/t-shirt/.test(n) && this.ime == 'sestra') { const g = o.geometry.attributes, p = g.position, q = g.normal; for (let i = 0; i < p.count; i++) { const k = .024 * (1 - S(p.getY(i), .93, 1.04)); if (k > 0) p.setXYZ(i, p.getX(i) + q.getX(i) * k, p.getY(i), p.getZ(i) + q.getZ(i) * k) } p.needsUpdate = true }      // majica preko pantalona, da ne proviruju kad se sagne
  if (/sweater/.test(n) && this.ime == 'mama') { const g = o.geometry.attributes, p = g.position, q = g.normal; for (let i = 0; i < p.count; i++) { const k = .011 * (1 - S(p.getY(i), .92, 1.06)); if (k > 0) p.setXYZ(i, p.getX(i) + q.getX(i) * k, p.getY(i), p.getZ(i) + q.getZ(i) * k) } p.needsUpdate = true } if (/tongue/.test(n)) { { const p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) p.setXYZ(i, p.getX(i) * .78, p.getY(i) - .0008, p.getZ(i) - .005); p.needsUpdate = true } m.roughness = .75; m.envMapIntensity = .15; m.onBeforeCompile = s => { s.fragmentShader = s.fragmentShader.replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'vec3 irradiance = .12 * dotNL * directLight.color;')).replace('#include <map_fragment>', '#include <map_fragment>\ndiffuseColor.rgb*=vec3(.75,.5,.5);').replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{float L=dot(reflectedLight.indirectDiffuse,vec3(.3,.5,.2));reflectedLight.indirectDiffuse=L*vec3(1.05,.50,.46)*.6;reflectedLight.indirectSpecular=vec3(dot(reflectedLight.indirectSpecular,vec3(.12)));}') } } if (/teeth/.test(n)) { srediZube(o); { const p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) { const x = p.getX(i) * .93; p.setXYZ(i, x, p.getY(i), p.getZ(i) - .0028 - .45 * Math.max(0, Math.abs(x) - .010)) } p.needsUpdate = true } m.roughness = .32; m.onBeforeCompile = s => { s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying float vStr;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvStr=abs(position.x);'); s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nvarying float vStr;').replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{float us=1.-.80*smoothstep(.006,.021,vStr);reflectedLight.directDiffuse*=us;reflectedLight.indirectDiffuse*=us*.8;reflectedLight.directSpecular*=us*us;reflectedLight.indirectSpecular*=us*us*.6;float L=dot(reflectedLight.indirectDiffuse,vec3(.3,.5,.2));reflectedLight.indirectDiffuse=mix(reflectedLight.indirectDiffuse,L*vec3(1.08,.99,.86),.85);reflectedLight.indirectSpecular=vec3(dot(reflectedLight.indirectSpecular,vec3(.3,.5,.2)));}').replace('#include <lights_physical_pars_fragment>', THREE.ShaderChunk.lights_physical_pars_fragment.replace('vec3 irradiance = dotNL * directLight.color;', 'vec3 irradiance = .4 * dotNL * directLight.color;')).replace('#include <map_fragment>', '#include <map_fragment>\n{vec3 c=diffuseColor.rgb;float M=max(c.r,max(c.g,c.b)),sa=(M-min(c.r,min(c.g,c.b)))/max(M,1e-3);diffuseColor.rgb=mix(mix(c,vec3(.52,.47,.39),.8),c*.7,smoothstep(.35,.6,sa));}') } }
 }
 /** Obuce komad odjece iz drugog fajla (jakna, mantil) na kosti ovog lika. */
 navuci(sc) {
  const O = [], uz = this.meshes.find(x => x.name == 'body'); sc.traverse(o => { if (o.isSkinnedMesh) O.push(o) });
  return O.map(o => { const m = new THREE.SkinnedMesh(o.geometry, o.material); m.name = o.name; uz.parent.add(m); m.bind(new THREE.Skeleton(o.skeleton.bones.map(b => this.b[b.name]), o.skeleton.boneInverses), uz.bindMatrix); m.castShadow = m.receiveShadow = true; m.frustumCulled = false; const q = m.material; q.envMapIntensity = .8; if (q.map) { q.map.anisotropy = 8; q.bumpMap = q.map; q.bumpScale = /jakna/.test(m.name) ? 1.6 : 1.0 } if (/mantil_donji/.test(m.name)) {          // kad klekne, butine probiju mantil: ispod njega su pantalone tanje, a on pri dnu malo siri
    const P = m.geometry.attributes.position, N = m.geometry.attributes.normal; let y0 = 9; for (let i = 0; i < P.count; i++) y0 = Math.min(y0, P.getY(i)); const pomakni = (g, f) => { const p = g.attributes.position, n = g.attributes.normal; for (let i = 0; i < p.count; i++) { const k = Math.abs(p.getX(i)) < .30 ? f(p.getY(i)) : 0; if (k) p.setXYZ(i, p.getX(i) + n.getX(i) * k, p.getY(i), p.getZ(i) + n.getZ(i) * k) } p.needsUpdate = true };
    for (const o of this.meshes) if (/pants|^body$/.test(o.name)) { const v = o.name == 'body' ? .046 : .036; pomakni(o.geometry, y => -v * S(y, y0 - .02, y0 + .14) * (1 - S(y, y0 + .43, y0 + .50))) } pomakni(m.geometry, y => .016 * (1 - S(y, y0 + .28, y0 + .43))) }
   this.meshes.push(m); return m });
 }
 kosaIz(buf, o) { const src = this.meshes.find(x => /kosa_podloga/.test(x.name)), S_ = src.skeleton, ix = n => S_.bones.findIndex(b => b.name == n), rep = Object.keys(this.b).filter(k => /^hair_4_\d$/.test(k)).sort(), y = rep.map(n => -S_.boneInverses[ix(n)].elements[13]), h = gotoveVlasi(src, buf, {glava: ix('head'), rep: rep.map(ix), y}, o); this.meshes.push(h); this.vlasiSve.push(h); return h }
 vlasi(count, o) { const src = this.meshes.find(x => /long01|ponytail|braid|short0|bob/.test(x.name)), h = strands(src, count, o); this.meshes.push(h); this.vlasiSve.push(h); return h }
 /** Boja odjece; uz ivicu vuna malo zasvijetli, jer sitne dlacice uhvate svjetlo. */
 boja(re, c, osn = 0) { for (const o of this.meshes) if (re.test(o.name)) { const m = o.material; m.onBeforeCompile = s => { s.uniforms.uT = {value: new THREE.Color(...c)}; s.fragmentShader = s.fragmentShader.replace('#include <common>', '#include <common>\nuniform vec3 uT;').replace('#include <map_fragment>', '#include <map_fragment>\nfloat lu=max(diffuseColor.r,max(diffuseColor.g,diffuseColor.b));diffuseColor.rgb=(lu+' + osn.toFixed(3) + ')*uT;').replace('#include <lights_fragment_end>', '#include <lights_fragment_end>\n{float iv=1.-saturate(dot(geometryNormal,geometryViewDir));reflectedLight.indirectDiffuse*=1.+1.1*iv*iv*iv;reflectedLight.directDiffuse*=1.+.6*iv*iv*iv;}') }; m.needsUpdate = true } }
 reset() { for (const k in this.b) this.b[k].quaternion.identity(); this.b.pelvis.position.copy(this.hip0); this.w = {}; this._kljucna = null; for (const s of ['l', 'r']) this.mirna(s) }
 rot(n, x, y = 0, z = 0) { this.b[n].quaternion.setFromEuler(E(x, y, z)) }
 dodaj(n, x, y = 0, z = 0) { this.b[n].quaternion.multiply(qe(x, y, z)) }
 osvjezi() { this.g.updateMatrixWorld(true) }
 /** Lopta oko svakog dijela lika: sto je cijelo van kadra (ili van snopa svjetla koje pravi sjenku) ne crta se. */
 sfere() {
  const G = this.gdje('head'), T = this.gdje('pelvis'), I = new THREE.Matrix4();
  for (const m of this.meshes) { const v = m._vrsta ??= /^eye|teeth|tongue/.test(m.name) ? 0 : /strands|long01|short0|braid|ponytail|bob/.test(m.name) ? 1 : 2, s = m.boundingSphere ??= new THREE.Sphere(); s.center.copy(v == 2 ? T : G).applyMatrix4(I.copy(m.matrixWorld).invert()); s.radius = [.25, .85, 1.4][v]; m.frustumCulled = true }
 }
 gdje(n) { return this.b[n].getWorldPosition(V()) }
 svijetQ(n, q) { const b = this.b[n]; b.parent.updateWorldMatrix(true, false); b.quaternion.copy(b.parent.getWorldQuaternion(Qt()).invert().multiply(q)); b.updateMatrixWorld(true) }
 lw(x, y, z) { return this.g.localToWorld(V(x, y, z)) }
 ld(x, y, z) { return V(x, y, z).applyQuaternion(this.g.quaternion) }
 // u prostoru grudi: ruke prate trup kad se nagne
 grudi(x, y, z) { return this.b.spine_03.localToWorld(V(x, y, z)) }
 grudiSmjer(x, y, z) { return V(x, y, z).applyQuaternion(this.b.spine_03.getWorldQuaternion(Qt())) }

 /** Prirodno opustena saka: svaki prst malo drugacije savijen. c: 0 ispruzena, 1 pesnica */
 saka(s, c = .32, rasiri = 0) {
  const g = s == 'l' ? -1 : 1, k = {index: .72, middle: .95, ring: 1.08, pinky: 1.12};
  for (const f of PRSTI) { const u = Math.max(0, c * k[f] + .03 + (this._prsti?.[s]?.[f] || 0)); if (f == 'ring' || f == 'pinky') { this.clanak(f, s, 1, u * .85, (f == 'ring' ? .13 : .20) + rasiri * (f == 'ring' ? .07 : .17)); this.clanak(f, s, 2, u * 1.25); this.clanak(f, s, 3, u * .8); continue } this.b[f + '_01_' + s].rotation.set(0, g * rasiri * {index: -.14, middle: -.03, ring: .07, pinky: .17}[f], g * u * .85); this.b[f + '_02_' + s].rotation.set(0, 0, g * u * 1.25); this.b[f + '_03_' + s].rotation.set(0, 0, g * u * .8) }
  this.b['thumb_01_' + s].rotation.set(0, g * (.10 + .30 * c), g * .05); this.b['thumb_02_' + s].rotation.set(0, g * (-.12 - .45 * c), 0); this.b['thumb_03_' + s].rotation.set(0, g * (-.10 - .55 * c), 0);
 }
 /** Saka koja nista ne radi: prsti jedan uz drugi, mali savijeniji od kaziprsta, palac uz kaziprst. */
 mirna(s) {
  for (const [f, u, b] of [['index', .20, -.05], ['middle', .30, .13], ['ring', .40, .24], ['pinky', .47, .33]]) { this.clanak(f, s, 1, u * .95, b); this.clanak(f, s, 2, u * 1.25 + .05); this.clanak(f, s, 3, u * .75) }
  const g = s == 'l' ? -1 : 1; this.b['thumb_01_' + s].rotation.set(0, g * -.24, 0); this.b['thumb_02_' + s].rotation.set(0, g * -.12, 0); this.b['thumb_03_' + s].rotation.set(0, g * -.22, 0);
 }
 /** Clanak prsta se savije oko ose popreko na taj prst (prsti u miru stoje lepezasto), bok ga primakne susjedu. */
 clanak(f, s, i, a, bok = 0) {
  const g = s == 'l' ? -1 : 1, k = f + '_0' + i + '_' + s, d = (this._lep ??= {})[k] ??= (() => { const v = this.b[f + '_0' + Math.min(3, i + 1) + '_' + s].position; return Math.atan2(-v.z, Math.abs(v.x)) })() * -g;
  this.b[k].quaternion.setFromEuler(E(0, g * bok + d, 0)).multiply(qe(0, 0, g * a)).multiply(qe(0, -d, 0));
 }
 /** Ruka koja visi niz tijelo: dlan se okrene ka butini, podlaktica i saka podijele okret. */
 dlanUzTijelo(s, k = 1) {
  const m = s == 'l' ? -1 : 1, h = this.b['hand_' + s], q = h.getWorldQuaternion(Qt()), osa = V(-m, 0, 0).applyQuaternion(q), visi = S(-osa.y, .55, .88) * k; if (visi <= 0) return; const u = (v, o) => v.addScaledVector(o, -v.dot(o)).normalize(), sad = u(V(0, -1, 0).applyQuaternion(q), osa), cilj = u(this.ld(m, 0, -.55), osa), a = clamp(Math.atan2(V().crossVectors(sad, cilj).dot(osa), sad.dot(cilj)), -1.1, 1.1) * visi, L = this.b['lowerarm_' + s];
  this.svijetQ('lowerarm_' + s, Qt().setFromAxisAngle(osa, a * .62).multiply(L.getWorldQuaternion(Qt()))); this.svijetQ('hand_' + s, Qt().setFromAxisAngle(osa, a).multiply(q));
 }
 /** Kad se peta digne, prsti ostanu ravno na podu: cipela se savije u prednjem dijelu. tlo(x, z): visina poda. */
 savijPrste(tlo) {
  for (const s of ['l', 'r']) { const f = this.b['foot_' + s], b = this.b['ball_' + s], p = b.getWorldPosition(V()), n = V(0, 0, 1).applyQuaternion(f.getWorldQuaternion(Qt())), dolje = Math.asin(clamp(-n.y, -1, 1)), h = p.y - tlo(p.x, p.z); b.rotation.set(-clamp(dolje - .04, 0, .75) * (1 - S(h, .035, .13)), 0, 0); b.updateMatrixWorld(true) }
 }
 prst(f, s, a, b, c, bok = 0) { const g = s == 'l' ? -1 : 1; this.b[f + '_01_' + s].rotation.set(0, g * bok, g * a); this.b[f + '_02_' + s].rotation.set(0, 0, g * b); this.b[f + '_03_' + s].rotation.set(0, 0, g * c) }
 palac(s, a, b, c, uz = 0) { const g = s == 'l' ? -1 : 1; this.b['thumb_01_' + s].rotation.set(uz, g * a, 0); this.b['thumb_02_' + s].rotation.set(0, -g * b, 0); this.b['thumb_03_' + s].rotation.set(0, -g * c, 0) }

 ik(s, T, pol, dio = 'ruka') {
  const ruka = dio == 'ruka', [A, B] = ruka ? this.len[s] : this.len['g' + s], k = this.g.scale.x, a = A * k, b = B * k, n1 = (ruka ? 'upperarm_' : 'thigh_') + s, n2 = (ruka ? 'lowerarm_' : 'calf_') + s;
  if (ruka && this._kljucna?.[s]) { const c = this.b['clavicle_' + s], g = s == 'l' ? 1 : -1; c.quaternion.copy(this._kljucna[s]); c.updateMatrixWorld(true); const v = T.clone().sub(this.gdje(n1)).applyQuaternion(this.b.spine_03.getWorldQuaternion(Qt()).invert()), r = v.length() / (a + b); v.normalize(); const kd = S(r, .62, 1.02); c.quaternion.premultiply(Qt().setFromEuler(E(0, -g * clamp(.26 * kd * v.z + .05 * kd, -.1, .28), g * clamp(.24 * S(v.y, -.55, .75) * (.45 + .55 * kd) + .10 * kd * Math.max(0, v.y), 0, .30)))); c.updateMatrixWorld(true) }
  const P = this.gdje(n1), D = T.clone().sub(P); let d = clamp(D.length(), Math.abs(a - b) + 1e-3, (a + b) * .998); D.normalize();
  const c = (a * a + d * d - b * b) / (2 * a * d), h = a * Math.sqrt(Math.max(0, 1 - c * c)), p = pol.clone().addScaledVector(D, -pol.dot(D)).normalize();
  const L = P.clone().addScaledVector(D, a * c).addScaledVector(p, h), K = P.clone().addScaledVector(D, d), dU = L.clone().sub(P).normalize(), dF = K.sub(L).normalize(), n = V().crossVectors(dU, dF).normalize();
  if (ruka) {
   const x0 = V(s == 'l' ? 1 : -1, 0, 0), y0 = V(0, s == 'l' ? -1 : 1, 0); this.svijetQ(n1, okvir(x0, y0, dU, n)); this.svijetQ(n2, okvir(x0, y0, dF, n));
  } else {                                                   // noge: koljeno u smjeru pola, kost zadrzava svoj mali nagib
   const X = V(1, 0, 0), r1 = this.b[n2].position.clone().normalize(), r2 = this.b['foot_' + s].position.clone().normalize();
   const bok = r => X.clone().addScaledVector(r, -X.dot(r)).normalize(); this.svijetQ(n1, okvir(r1, bok(r1), dU, n)); this.svijetQ(n2, okvir(r2, bok(r2), dF, n));
  }
 }
 /** Okret sake: dir kuda idu prsti, dlan kuda gleda dlan. Dio okreta preuzima podlaktica. */
 okreniSaku(s, dir, dlan) {
  const x = V(s == 'l' ? 1 : -1, 0, 0), y = V(0, -1, 0), d = dir.clone().normalize(), p = dlan.clone().addScaledVector(d, -dlan.dot(d)).normalize(), cilj = okvir(x, y, d, p);
  const lb = this.b['lowerarm_' + s], ql = lb.getWorldQuaternion(Qt()), osa = x.clone().applyQuaternion(ql), rel = ql.clone().invert().multiply(cilj);   // u prostoru podlaktice
  let u = 2 * Math.atan2(rel.x * x.x, rel.w); u = ((u + PI) % (2 * PI) + 2 * PI) % (2 * PI) - PI;
  this.svijetQ('lowerarm_' + s, Qt().setFromAxisAngle(osa, u * .55).multiply(ql)); this.svijetQ('hand_' + s, cilj);
 }
 cvor(s, kako = 'sred') { const g = n => this.gdje(n + s); return kako == 'vrhk' ? this.vrhPrsta('index', s) : kako == 'vrh' ? this.vrhPrsta('index', s).add(this.vrhPrsta('thumb', s)).multiplyScalar(.5) : kako == 'dlan' ? g('middle_01_').lerp(g('hand_'), .42) : g('index_02_').add(g('middle_02_')).multiplyScalar(.5) }
 vrhPrsta(f, s) { const a = this.b[f + '_03_' + s], p = a.position.clone(); return a.localToWorld(p.multiplyScalar(f == 'thumb' ? .95 : .9)) }
 /** Dovodi izabranu tacku sake (vrhove prstiju, dlan) tacno u P. */
 stavi(s, P, dir, dlan, pol, sta = 'sred') { this.okreniSaku(s, dir, dlan); const w = P.clone(); for (let i = 0; i < 4; i++) { this.ik(s, w, pol); this.okreniSaku(s, dir, dlan); w.add(P).sub(this.cvor(s, sta)) } }
 kljuc(s) { return ['upperarm_', 'lowerarm_', 'hand_', 'clavicle_', ...PRSTI.concat('thumb').flatMap(f => [f + '_01_', f + '_02_', f + '_03_'])].map(n => this.b[n + s].quaternion.clone()) }
 /** Prelaz ruke iz zapamcenog polozaja q0 u sadasnji. k: 0 stari, 1 novi */
 prelaz(s, q0, k) { if (k >= 1) return; ['upperarm_', 'lowerarm_', 'hand_', 'clavicle_', ...PRSTI.concat('thumb').flatMap(f => [f + '_01_', f + '_02_', f + '_03_'])].forEach((n, i) => { const b = this.b[n + s], c = b.quaternion.clone(); b.quaternion.copy(q0[i]).slerp(c, k) }); this.osvjezi() }
 /** Oci prema tacki p. Ko spusti glavu, ne gleda ispod obrva dok se ne vidi samo bjelina: sto je cilj dalje od domasaja, oci se vise vracaju. Kapci prate pogled. */
 pogled(p, k = 1) {
  const m = (a, g) => Math.sign(a) * (Math.abs(a) < g ? Math.abs(a) : g - Math.min(g * .7, (Math.abs(a) - g) * .55)); let sx = 0, van = 0;
  for (const s of ['l', 'r']) { const b = this.b['eye_' + s]; b.parent.updateWorldMatrix(true, false); const q = b.parent.worldToLocal(p.clone()).sub(b.position), y = m(Math.atan2(q.x, q.z), .34) * k, a = -Math.atan2(q.y, Math.hypot(q.x, q.z)), x = m(a, a < 0 ? .19 : .30) * k; b.rotation.set(x, y, 0); sx += x / 2; van = x }
  if (sx < 0) for (const n of ['eyeBlinkLeft', 'eyeBlinkRight']) { const w = this.w[n] || 0; this.w[n] = clamp(w + .9 * sx * Math.min(1, w * 3) * (1 - S(w, .4, .7))) }
  return van;      // kad gleda dole, kapke spusta gluma.js
 }
 lice(o, nacin = 'max') { for (const k in o) this.w[k] = nacin == 'max' ? Math.max(this.w[k] || 0, o[k]) : o[k] }
 primijeni() { { const w = this.w, q = k => w[k] || 0; this.u.uBore.value.set(clamp((q('browDownLeft') + q('browDownRight')) * .55, 0, 1.3), clamp(q('browInnerUp') * .7 + (q('browOuterUpLeft') + q('browOuterUpRight')) * .35, 0, 1.2), clamp((q('cheekSquintLeft') + q('cheekSquintRight')) * .5 + (q('mouthFrownLeft') + q('mouthFrownRight')) * .22 + (q('mouthSmileLeft') + q('mouthSmileRight')) * .35, 0, 1.3)).multiplyScalar(BOR[this.ime] ?? 1) } for (const o of this.meshes) if (o.morphTargetDictionary) for (const k in o.morphTargetDictionary) o.morphTargetInfluences[o.morphTargetDictionary[k]] = this.w[k] || 0; this.osvjezi() }
 usta() { return this.b.head.localToWorld(this._usta.clone()) }
 /** Gdje je povrsina tijela (odjeca ili koza, bez kose) kad se od kosti ide u smjeru os ('x', 'y' ili 'z', predznak zn), na mjestu [a, b] po druge dvije ose. Cita se sa modela, pa radi za svaki lik. Mjere su u prostoru kosti. */
 dubina(kost, os, zn, a = 0, b = 0, r = .035, re = /body|sweater|suit|shirt|pants|jakna|mantil$/) {
  const kl = [kost, os, zn, a, b, r, re].join(); this._dub ??= {}; if (this._dub[kl] != null) return this._dub[kl]; let naj = 0; const v = V(), [i1, i2] = {x: ['y', 'z'], y: ['x', 'z'], z: ['x', 'y']}[os];
  for (const o of this.meshes) { if (!o.skeleton || !re.test(o.name) || o.material.transparent || !o.visible && /jakna|mantil/.test(o.name)) continue; const j = o.skeleton.bones.findIndex(q => q.name == kost); if (j < 0) continue; const M = o.skeleton.boneInverses[j].clone().multiply(o.bindMatrix), p = o.geometry.attributes.position; for (let i = 0; i < p.count; i++) { v.fromBufferAttribute(p, i).applyMatrix4(M); if (Math.abs(v[i1] - a) < r && Math.abs(v[i2] - b) < r) naj = Math.max(naj, v[os] * zn) } }
  return this._dub[kl] = naj;
 }
 /** Debljina prsta (polumjer) na srednjem clanku, na strani okrenutoj prstu do njega. Cita se sa modela, jednom po liku. */
 debljina(f, s, do_) {
  const kl = f + s; this._deb ??= {}; if (this._deb[kl]) return this._deb[kl]; const o = this.meshes.find(x => x.name == 'body'), a = o.geometry.attributes, j = o.skeleton.bones.findIndex(b => b.name == f + '_02_' + s), A = this.gdje(f + '_02_' + s), d = this.gdje(f + '_03_' + s).sub(A), L = d.length(), n = this.gdje(do_ + '_02_' + s).sub(A), v = V(); d.normalize(); n.addScaledVector(d, -n.dot(d)).normalize(); let z = 0, k = 0;
  for (let i = 0; i < a.position.count; i++) { let w = 0; for (let q = 0; q < 4; q++) if (a.skinIndex.getComponent(i, q) == j) w += a.skinWeight.getComponent(i, q); if (w < .6) continue; o.getVertexPosition(i, v); v.applyMatrix4(o.matrixWorld).sub(A); const u = v.dot(d); if (u < .2 * L || u > .8 * L) continue; v.addScaledVector(d, -u); const r = v.length(); if (v.dot(n) > .8 * r) { z += r; k++ } }
  return this._deb[kl] = k ? z / k : .0075;
 }
 /** Tacka na povrsini tijela u svijetu, odmaknuta za off (debljina sake). */
 na(kost, os, zn, a = 0, b = 0, off = .018, r = .035) { const K = .02, u = a / K, v = b / K, i = Math.floor(u), j = Math.floor(v), D = (p, q) => this.dubina(kost, os, zn, +(p * K).toFixed(2), +(q * K).toFixed(2), r), fu = u - i, fv = v - j, d = (mix(mix(D(i, j), D(i + 1, j), fu), mix(D(i, j + 1), D(i + 1, j + 1), fu), fv) + off) * zn,          // mreza od 2 cm, izmedju se prelazi glatko
   p = {x: V(d, a, b), y: V(a, d, b), z: V(a, b, d)}[os]; return this.b[kost].localToWorld(p) }
 smjerKosti(kost, x, y, z) { return V(x, y, z).applyQuaternion(this.b[kost].getWorldQuaternion(Qt())).normalize() }
 naprijed() { return V(0, 0, 1).applyQuaternion(this.b.head.getWorldQuaternion(Qt())) }
 nadjiUsta() {                                               // tacka izmedju usana, u prostoru glave
  const g = this.meshes.find(o => o.name == 'body').geometry.attributes.position, e = this.u.uEL.value, hy = e.y, b = V(0, 0, -9);
  const h0 = V(); let x = this.b.head; while (x && x !== this.g) { h0.add(x.position); x = x.parent }
  const u = this.meshes.find(o => o.name == 'body').geometry.attributes.aUsta; if (this.nova && u) {       // linija gdje se usne dodiruju: najisturenija tacka unutrasnjosti usta
   for (let i = 0; i < g.count; i++) if (u.getX(i) > .9 && Math.abs(g.getX(i)) < .003 && g.getZ(i) > b.z) b.set(0, g.getY(i), g.getZ(i)); if (b.z > -9) return b.sub(h0) }
  const razmak = this.u.uEL.value.x - this.u.uER.value.x, dolje = razmak * 1.22;
  for (let i = 0; i < g.count; i++) if (Math.abs(g.getX(i)) < .012 && Math.abs(g.getY(i) - (hy - dolje)) < .006 && g.getZ(i) > b.z) b.set(0, g.getY(i), g.getZ(i));
  return b.sub(h0).add(V(0, 0, -.003));
 }
}
export function okvir(x0, y0, x1, y1) { const m1 = new THREE.Matrix4().makeBasis(x0, y0, V().crossVectors(x0, y0)), m2 = new THREE.Matrix4().makeBasis(x1, y1, V().crossVectors(x1, y1)); return Qt().setFromRotationMatrix(m2.multiply(m1.invert())) }
