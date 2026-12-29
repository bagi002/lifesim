// Kisa i snijeg: hiljade kapi ili pahulja u kocki oko kamere, a sve racuna graficka. U sobama i pod krovom ih nema, pa se vide kroz prozor.
import {K, SV, M} from './motor.js';
const {THREE, scene, cam} = K, NS = 7, KUTIJA = [15, 9, 15], u = {t: {value: 0}, C: {value: new THREE.Vector3()}, B: {value: new THREE.Vector3(...KUTIJA)}, vje: {value: new THREE.Vector3()}, boja: {value: new THREE.Color()}, jak: {value: 0}, S: {value: Array.from({length: NS}, () => new THREE.Vector4(1e6, 1e6, 1e6, 1e6))}, H: {value: new Float32Array(NS)}, R: {value: 900}};
const ZAJ = `uniform float t,jak,R;uniform vec3 C,B,vje;uniform vec4 S[${NS}];uniform float H[${NS}];varying float a;
bool unutra(vec3 p){for(int i=0;i<${NS};i++)if(p.x>S[i].x&&p.z>S[i].y&&p.x<S[i].z&&p.z<S[i].w&&p.y<H[i])return true;return false;}
vec3 oko(vec3 q){return C+mod(q-C,B)-.5*B;}
#include <clipping_planes_pars_vertex>
`;
const KRAJ = `vec4 mvPosition=viewMatrix*vec4(p,1.);gl_Position=projectionMatrix*mvPosition;float d=length(p-C);a*=smoothstep(.35,1.1,d)*(1.-smoothstep(5.4,7.4,d));if(unutra(p)||p.y<.0||red>jak)gl_Position=vec4(2.,2.,2.,0.);
#include <clipping_planes_vertex>
`;
const F = f => `uniform vec3 boja;varying float a;
#include <clipping_planes_pars_fragment>
void main(){
#include <clipping_planes_fragment>
${f}}`;
const mat = (vs, fs) => new THREE.ShaderMaterial({transparent: true, depthWrite: false, clipping: true, uniforms: u, vertexShader: ZAJ + vs, fragmentShader: F(fs)}), sluc = n => { const A = new Float32Array(n); for (let i = 0; i < n; i++) A[i] = Math.random(); return A };
const NK = 4200, NP = 16000; let kisa = null, sneg = null;
function napravi() {
 { const P = new Float32Array(NK * 6), Q = new Float32Array(NK * 4); for (let i = 0; i < NK; i++) { const x = Math.random() * KUTIJA[0], y = Math.random() * KUTIJA[1], z = Math.random() * KUTIJA[2], r = Math.random(); for (let k = 0; k < 2; k++) { P.set([x, y, z], (i * 2 + k) * 3); Q.set([r, k], (i * 2 + k) * 2) } } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('q', new THREE.BufferAttribute(Q, 2));
  kisa = new THREE.LineSegments(g, mat(`attribute vec2 q;void main(){float red=q.x,v=8.5+2.5*fract(q.x*17.);vec3 br=vec3(vje.x,-v,vje.z),p=oko(position+br*t);p+=br*(q.y*.034);a=.55*(1.-.75*q.y);${KRAJ}}`, 'gl_FragColor=vec4(boja,a*.62);')) }
 { const P = new Float32Array(NP * 3); for (let i = 0; i < NP; i++) P.set([Math.random() * KUTIJA[0], Math.random() * KUTIJA[1], Math.random() * KUTIJA[2]], i * 3); const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.BufferAttribute(P, 3)); g.setAttribute('q', new THREE.BufferAttribute(sluc(NP), 1));
  sneg = new THREE.Points(g, mat(`attribute float q;void main(){float red=q,f=fract(q*91.),v=.75+.6*f;vec3 w=vec3(sin(t*(.7+f)+q*50.)*.34,0.,cos(t*(.6+.8*f)+q*80.)*.34),p=oko(position+vec3(vje.x*.5,-v,vje.z*.5)*t)+w;a=.92;${KRAJ}gl_PointSize=clamp((.013+.012*f)*R/max(.3,-mvPosition.z),1.8,17.);}`, 'float r=length(gl_PointCoord-.5);gl_FragColor=vec4(boja,a*smoothstep(.5,.18,r));')) }
 for (const m of [kisa, sneg]) { m.frustumCulled = false; m.visible = false; m.renderOrder = 4; m.userData.lik = 1; scene.add(m) }
}
let sobaZ = null; const SVJ = {dan: .80, jutro: .52, vece: .115, noc: .020}, vis = M.vis || 2.6;
function kutije(soba) { if (soba == sobaZ) return; sobaZ = soba; const pk = M.paket[soba], L = Object.keys(M.sobe).filter(n => M.paket[n] == pk && !M.vani[n] && n != 'auto').map(n => [...M.sobe[n], vis]); if (pk == 'auto') L.push([70.05, 6.75, 71.95, 11.25, 1.52]); u.S.value.forEach((v, i) => { const b = L[i]; if (b) { const d = pk == 'auto' ? 0 : .27; v.set(b[0] - d, b[1] - d, b[2] + d, b[3] + d); u.H.value[i] = b[4] + (pk == 'auto' ? 0 : .12) } else { v.set(1e6, 1e6, 1e6, 1e6); u.H.value[i] = 0 } }) }
let jac = 0, sta = '';
/** Svake slike. vrsta: 'kisa', 'sneg' ili ''. Pocne i prestane polako. skoci: odmah, bez prelaza (crn ekran). */
export function padaj(vrsta, soba, doba, t, dt, skoci) {
 if (!vrsta && jac <= 0) { if (kisa) kisa.visible = sneg.visible = false; return } if (!kisa) napravi(); if (vrsta && vrsta != sta) { if (jac <= 0 || skoci) { sta = vrsta; jac = 0 } } const cilj = vrsta == sta ? 1 : 0; jac = skoci ? cilj : jac + Math.sign(cilj - jac) * Math.min(Math.abs(cilj - jac), dt / 7);
 kutije(soba); const auto = soba == 'auto'; u.t.value = t % 4000; u.C.value.copy(cam.position); u.jak.value = jac; u.vje.value.set(auto ? 0 : 1.1 + .7 * Math.sin(t * .13), 0, auto ? -9 : .5 * Math.sin(t * .09)); const s = SVJ[doba] * (sta == 'kisa' ? .85 : 1.12); u.boja.value.setRGB(s * .95, s, s * 1.07); u.R.value = K.r.domElement.height / (2 * Math.tan(cam.fov * Math.PI / 360));
 kisa.visible = sta == 'kisa' && jac > 0; sneg.visible = sta == 'sneg' && jac > 0;
}
