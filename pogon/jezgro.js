// Crtac slike: platno, zamucenje pozadine, boje, zrno. Sve je u metrima, Y je gore.
import * as THREE from 'three';
import {GLTFLoader} from 'three/addons/loaders/GLTFLoader.js';
export {THREE};
export const V = (x = 0, y = 0, z = 0) => new THREE.Vector3(x, y, z);
const Q = new URLSearchParams(location.search);
export const IGRA = true, KVAL = +(Q.get('kval') ?? 2);          // u igri se obrada slike skrati, da ide glatko: kval 0 brzo, 1 srednje, 2 lijepo
export const W = +(Q.get('w') || (JSON.parse(localStorage.getItem('zivot_podesavanja') || '{}').slika | 0) || 1600), H = Math.round(W * 9 / 16);
export const r = new THREE.WebGLRenderer({antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance'});
r.setSize(W, H); document.body.append(r.domElement);
r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFShadowMap; r.toneMapping = THREE.NoToneMapping;
export const scene = new THREE.Scene(); scene.background = new THREE.Color(0x020306);
export const cam = new THREE.PerspectiveCamera(30, W / H, .05, 120);
export const L = new GLTFLoader(), TL = new THREE.TextureLoader();
export const json = async u => (await fetch(u)).json();
/** Slika koja je veca nego sto se u kadru ikad vidi samo zauzima graficku: smanji je prije nego sto se prvi put nacrta. */
const UMANJENO = new WeakMap(); export async function smanji(t, n) { const i = t?.image; if (!i || !(i.width > n) || typeof ImageBitmap == 'undefined' || !(i instanceof ImageBitmap)) return; const z = t.source; if (!UMANJENO.has(z)) UMANJENO.set(z, createImageBitmap(i, {resizeWidth: n, resizeHeight: Math.round(n * i.height / i.width), resizeQuality: 'high', premultiplyAlpha: 'none', colorSpaceConversion: 'none'})); z.data = await UMANJENO.get(z); t.needsUpdate = true }
export const MAPE = ['map', 'normalMap', 'roughnessMap', 'metalnessMap', 'alphaMap'];
/** Sjenci treba samo dubina. Boju, koju three uvijek doda, svedi na jedan bajt: kod sunca je to 48 MB manje na grafickoj. */
export function lakaSjenka(l) { const {x, y} = l.shadow.mapSize, m = l.shadow.map = new THREE.WebGLRenderTarget(x, y, {format: THREE.RedFormat}), d = m.depthTexture = new THREE.DepthTexture(x, y, THREE.UnsignedIntType); d.format = THREE.DepthFormat; d.compareFunction = THREE.LessEqualCompare; d.minFilter = d.magFilter = THREE.LinearFilter; l.shadow.camera.updateProjectionMatrix() }
export const PI = Math.PI;

// krivulje i sum
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const S = (t, a, b) => { const x = b > a ? clamp((t - a) / (b - a)) : +(t >= a); return x * x * (3 - 2 * x) };
/** Brzina ljudske ruke: krene polako, najbrza na sredini, mirno stane. */
export const MJ = (t, a, b) => { const x = b > a ? clamp((t - a) / (b - a)) : +(t >= a); return x * x * x * (10 - 15 * x + 6 * x * x) };
export const mix = (a, b, k) => a + (b - a) * k, vm = (a, b, k) => a.clone().lerp(b, k);
const hash = i => { const x = Math.sin(i * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x) };
export const hs = hash;
/** Gladak sum od -1 do 1, uvijek isti za isto t. */
export const sum1 = (t, s = 0) => { const i = Math.floor(t), f = t - i, u = f * f * f * (f * (f * 6 - 15) + 10); return mix(hash(i + s * 57.3), hash(i + 1 + s * 57.3), u) * 2 - 1 };
export const sum = (t, s = 0) => (sum1(t, s) + .5 * sum1(t * 2.1, s + 9) + .25 * sum1(t * 4.3, s + 17)) / 1.4;

// slika: ostrina, tamni uglovi, boje, zrno
const rt = new THREE.WebGLRenderTarget(W, H, {type: IGRA ? THREE.UnsignedInt101111Type : THREE.HalfFloatType, format: IGRA ? THREE.RGBFormat : THREE.RGBAFormat, samples: IGRA ? [2, 2, 4][KVAL] : 4}); rt.depthTexture = new THREE.DepthTexture(W, H);
// upola manja slika sa jos manjim kopijama: za sjaj oko svjetla i za mirnije zamucenje
const pola = new THREE.WebGLRenderTarget(W >> 1, H >> 1, {type: THREE.HalfFloatType, depthBuffer: false, generateMipmaps: true, minFilter: THREE.LinearMipmapLinearFilter});
export const post = {focus: {value: 2}, ap: {value: .010}, exp: {value: 1.75}, seed: {value: 0}, fade: {value: 1}, sat: {value: .86}, tint: {value: new THREE.Color(1, 1, 1)}, ao: {value: .62}, kon: {value: .3}, dim: {value: 0}, dimB: {value: new THREE.Color(.5, .5, .5)}, dimT: {value: 0}, dimL: {value: new THREE.Vector4(0, 2.2, 0, 1)}};
const NEAR = cam.near, FAR = cam.far;
const pm = new THREE.ShaderMaterial({uniforms: {t: {value: rt.texture}, d: {value: rt.depthTexture}, m: {value: pola.texture}, ...post, px: {value: new THREE.Vector2(1 / W, 1 / H)}, dPI: {value: new THREE.Matrix4()}, dK: {value: new THREE.Vector3()}},
 vertexShader: 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',
 fragmentShader: `varying vec2 v;uniform sampler2D t,d,m;uniform float focus,ap,exp,seed,fade,sat,ao,kon;uniform vec2 px;uniform vec3 tint,dimB,dK;uniform float dim,dimT;uniform vec4 dimL;uniform mat4 dPI;
float z(vec2 u){float q=texture2D(d,u).r*2.-1.;return 2.*${NEAR.toFixed(3)}*${FAR.toFixed(1)}/(${(FAR + NEAR).toFixed(3)}-q*${(FAR - NEAR).toFixed(3)});}
float coc(float k){return clamp(abs(k-focus)/k*ap/focus*2.,0.,.0125);}
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+seed)*43758.5453);}
float occ(float zc,float n){float o=0.;float R=min(.11/zc,.09);for(int i=0;i<14;i++){float f=(float(i)+.5)/14.;float a=n*6.283+float(i)*2.39996;vec2 u=v+vec2(cos(a),sin(a)*1.7778)*R*f;vec2 u2=v-vec2(cos(a),sin(a)*1.7778)*R*f;float d1=zc-z(u),d2=zc-z(u2);float m=(d1+d2)*.5;o+=smoothstep(.004,.05,m)*(1.-smoothstep(.12,.35,max(d1,d2)));}return o/14.;}
vec3 meko(float l){vec2 e=.5*exp2(l+1.)*px;return .25*(textureLod(m,v+e,l).rgb+textureLod(m,v-e,l).rgb+textureLod(m,v+vec2(e.x,-e.y),l).rgb+textureLod(m,v+vec2(-e.x,e.y),l).rgb);}
float dh(vec3 p){p=fract(p*.3183099+.1);p*=17.;return fract(p.x*p.y*p.z*(p.x+p.y+p.z));}
float dn(vec3 x){vec3 i=floor(x),f=fract(x);f=f*f*(3.-2.*f);return mix(mix(mix(dh(i),dh(i+vec3(1,0,0)),f.x),mix(dh(i+vec3(0,1,0)),dh(i+vec3(1,1,0)),f.x),f.y),mix(mix(dh(i+vec3(0,0,1)),dh(i+vec3(1,0,1)),f.x),mix(dh(i+vec3(0,1,1)),dh(i+vec3(1,1,1)),f.x),f.y),f.z);}
vec3 zadim(vec3 s){vec4 w=dPI*vec4(vec3(v,texture2D(d,v).r)*2.-1.,1.);vec3 P=w.xyz/w.w,D=P-dK;float L=min(length(D),9.);D=normalize(D);float g=0.,sv=0.,j=h(v*.91+.4);for(int i=0;i<10;i++){float u=(float(i)+j)/10.*L;vec3 q=dK+D*u;float yy=(q.y-1.62-.10*sin(q.x*1.3+dimT*.05))/.42,sl=exp2(-1.44*yy*yy);float n=dn(q*vec3(.9,3.2,.9)+vec3(dimT*.035,-dimT*.02,dimT*.027))*.65+dn(q*vec3(2.3,6.5,2.3)+vec3(-dimT*.05,dimT*.03,7.))*.35;float r=(.30+1.55*sl)*smoothstep(.22,.80,n)*L/10.*dim*smoothstep(.15,.9,u);vec3 a=q-dimL.xyz;sv+=exp2(-1.44*g)*r*(.55+dimL.w/(1.+1.1*dot(a,a)));g+=r;}return s*exp2(-.89*g)+dimB*sv;}
vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
void main(){float zc=min(z(v),min(min(z(v+vec2(px.x,0.)),z(v-vec2(px.x,0.))),min(z(v+vec2(0.,px.y)),z(v-vec2(0.,px.y))))),c0=coc(zc);
vec3 s=min(textureLod(t,v,0.).rgb,vec3(5.));float w=1.;float a=h(v)*.5;
for(int i=1;i<=30;i++){float f=float(i);float rr=sqrt(f/30.)*.0125;a+=2.39996;vec2 o=vec2(cos(a),sin(a)*1.7778)*rr;vec2 u=v+o;float zz=z(u),c=coc(zz);if(zz>zc+.05)c=min(c,c0*1.5);float k=smoothstep(rr-.0008,rr+.0008,c);vec3 q=min((c>.0035?textureLod(m,u,clamp(log2(c*${(W * .17).toFixed(1)}),0.,1.5)):textureLod(t,u,0.)).rgb,vec3(3.));s+=q*k;w+=k;}
s/=w;s*=1.-ao*occ(z(v),h(v*.7+.1));vec3 sj=meko(2.)*.4+meko(3.)*.35+meko(4.)*.25;s=mix(s,sj,.045)+max(sj-.7/exp,0.)*vec3(.16,.10,.07);if(dim>0.)s=zadim(s);s*=exp*tint;vec2 q=v-.5;s*=1.-.55*dot(q,q);s=aces(s);float l=dot(s,vec3(.3,.59,.11));s=mix(vec3(l),s,sat);s=mix(s,s*s*(3.-2.*s),kon);s*=mix(vec3(.95,1.,1.06),vec3(1.02,1.,.965),smoothstep(0.,.6,l));s=pow(max(s,0.),vec3(1./2.2));s+=(h(v*1.37+.3)-.5)*.030*(1.-.6*l);gl_FragColor=vec4(s*fade,1.);}`, depthTest: false, depthWrite: false});
if (IGRA) { const n = [8, 12, 16][KVAL], m = [4, 6, 8][KVAL]; let f = pm.fragmentShader; const z = (a, b) => { if (!f.includes(a)) throw new Error('obrada slike: nema ' + a); f = f.replaceAll(a, b) }; z('i<=30', 'i<=' + n); z('f/30.', `f/${n}.`); z('i<14', 'i<' + m); z('+.5)/14.', `+.5)/${m}.`); z('return o/14.;', `return o/${m}.;`); z('for(int i=1;i<=' + n, `if(ap>1e-4)for(int i=1;i<=${n}`); pm.fragmentShader = f }
// ---- zamucenje pokreta: kamera drzi zatvarac otvoren pola slike, pa se brza ruka blago razmaze umjesto da skace
const rv = new THREE.WebGLRenderTarget(W >> 1, H >> 1, {type: THREE.HalfFloatType, minFilter: THREE.NearestFilter, magFilter: THREE.NearestFilter}), rb = new THREE.WebGLRenderTarget(W, H, {type: THREE.HalfFloatType, depthBuffer: false});
const M4 = () => new THREE.Matrix4(), VP1 = M4(), VPI = M4(), ZATVARAC = .5, ZF = `float z(vec2 u){float q=texture2D(d,u).r*2.-1.;return 2.*${NEAR.toFixed(3)}*${FAR.toFixed(1)}/(${(FAR + NEAR).toFixed(3)}-q*${(FAR - NEAR).toFixed(3)});}`;
/** vp: pogled kamere u prethodnoj slici, ili null kad nema pokreta. Likovi i stvari su u sloju 1 i sami znaju gdje su bili (gluma.js). */
export const pokret = {vp: null};
const vps = {uP1: {value: VP1}, uP0: {value: M4()}, uPI: {value: VPI}, d: {value: rt.depthTexture}}, KVAD = 'varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}';
const brzPozadina = new THREE.ShaderMaterial({uniforms: vps, vertexShader: KVAD, fragmentShader: `varying vec2 v;uniform sampler2D d;uniform mat4 uPI,uP0;${ZF}
void main(){vec4 w=uPI*vec4(vec3(v,texture2D(d,v).r)*2.-1.,1.);vec4 p=uP0*(w/w.w);gl_FragColor=vec4((v-(p.xy/p.w*.5+.5))*${ZATVARAC},z(v),1.);}`, depthTest: false, depthWrite: false});
export const brzLik = new THREE.ShaderMaterial({uniforms: {...vps, kosti0: {value: null}, m0: {value: M4()}, vel: {value: new THREE.Vector2(W >> 1, H >> 1)}}, side: THREE.DoubleSide, vertexShader: `#include <common>
#include <skinning_pars_vertex>
uniform highp sampler2D kosti0;uniform mat4 m0,uP0,uP1;varying vec4 a,b;varying float vz;
mat4 kost0(float i){int s=textureSize(kosti0,0).x,j=int(i)*4,x=j%s,y=j/s;return mat4(texelFetch(kosti0,ivec2(x,y),0),texelFetch(kosti0,ivec2(x+1,y),0),texelFetch(kosti0,ivec2(x+2,y),0),texelFetch(kosti0,ivec2(x+3,y),0));}
void main(){vec4 q=vec4(position,1.),w1,w0;
#ifdef USE_SKINNING
q=bindMatrix*q;w1=getBoneMatrix(skinIndex.x)*q*skinWeight.x+getBoneMatrix(skinIndex.y)*q*skinWeight.y+getBoneMatrix(skinIndex.z)*q*skinWeight.z+getBoneMatrix(skinIndex.w)*q*skinWeight.w;
w0=kost0(skinIndex.x)*q*skinWeight.x+kost0(skinIndex.y)*q*skinWeight.y+kost0(skinIndex.z)*q*skinWeight.z+kost0(skinIndex.w)*q*skinWeight.w;
#else
w1=modelMatrix*q;w0=m0*q;
#endif
a=uP1*w1;b=uP0*w0;vz=-(viewMatrix*w1).z;gl_Position=a;}`, fragmentShader: `varying vec4 a,b;varying float vz;uniform sampler2D d;uniform vec2 vel;${ZF}
void main(){if(vz>z(gl_FragCoord.xy/vel)*1.02+.03)discard;gl_FragColor=vec4((a.xy/a.w-b.xy/b.w)*.5*${ZATVARAC},vz,1.);}`});
const razmazi = new THREE.ShaderMaterial({uniforms: {t: {value: rt.texture}, b: {value: rv.texture}, seed: post.seed, px: {value: new THREE.Vector2(1 / W, 1 / H)}}, vertexShader: KVAD, fragmentShader: `varying vec2 v;uniform sampler2D t,b;uniform float seed;uniform vec2 px;
float h(vec2 p){return fract(sin(dot(p,vec2(12.9898,78.233))+seed)*43758.5453);}float duz(vec2 x){return length(x/px);}
vec2 gr(vec2 x){float l=duz(x),m=${(W * .028).toFixed(1)};return l>m?x*m/l:x;}float kon(float s,float l){return clamp(1.-s/max(l,.5),0.,1.);}float cil(float s,float l){return 1.-smoothstep(.95*l,1.05*l+.01,s);}float bl(float a,float b){return clamp(1.-(a-b)/(.04*min(a,b)+.01),0.,1.);}
void main(){vec3 c=texture2D(t,v).rgb;vec4 x=texture2D(b,v);x.xy=gr(x.xy);float j=h(v*1.13+.7);vec2 n=x.xy;float nl=duz(n);
for(int i=0;i<12;i++){float f=float(i),a=j*6.283+f*2.39996,q=sqrt((f+.5)/12.)*${(W * .016).toFixed(1)};vec2 u=gr(texture2D(b,v+vec2(cos(a),sin(a))*q*px).xy);float l=duz(u);if(l>nl){nl=l;n=u;}}
if(nl<.8){gl_FragColor=vec4(c,1.);return;}float xl=duz(x.xy),w=1./max(xl,1.);vec3 s=c*w;
for(int i=0;i<14;i++){float k=(float(i)+j)/14.-.5;vec2 u=v+n*k;vec4 y=texture2D(b,u);float yl=duz(gr(y.xy))*.5,r=abs(k)*nl,xx=xl*.5;float a=bl(y.z,x.z)*kon(r,yl)+bl(x.z,y.z)*kon(r,xx)+cil(r,yl)*cil(r,xx)*2.;s+=min(texture2D(t,u).rgb,vec3(6.))*a;w+=a;}gl_FragColor=vec4(s/w,1.);}`, depthTest: false, depthWrite: false});
const KV = m => { const s = new THREE.Scene(), q = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), m); q.frustumCulled = false; s.add(q); return s }, sPoz = KV(brzPozadina), sRaz = KV(razmazi);
function pokreti() {                          // vraca sliku sa razmazanim pokretom
 if (!pokret.vp) return rt.texture; VP1.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse); VPI.copy(VP1).invert(); vps.uP0.value.copy(pokret.vp);
 r.setRenderTarget(rv); r.render(sPoz, pc); const bg = scene.background, sj = r.shadowMap.autoUpdate; scene.background = null; scene.overrideMaterial = brzLik; r.shadowMap.autoUpdate = false; r.autoClear = false; cam.layers.set(1); r.render(scene, cam); cam.layers.set(0); r.autoClear = true; r.shadowMap.autoUpdate = sj; scene.overrideMaterial = null; scene.background = bg;
 r.setRenderTarget(rb); r.render(sRaz, pc); return rb.texture;
}
const ps = new THREE.Scene(), qd = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), pm); qd.frustumCulled = false; ps.add(qd); const pc = new THREE.Camera();
const um = new THREE.ShaderMaterial({uniforms: {t: {value: rt.texture}}, vertexShader: pm.vertexShader, fragmentShader: 'varying vec2 v;uniform sampler2D t;void main(){gl_FragColor=vec4(min(texture2D(t,v).rgb,vec3(6.)),1.);}', depthTest: false, depthWrite: false}), us = new THREE.Scene(), uq = new THREE.Mesh(qd.geometry, um); uq.frustumCulled = false; us.add(uq);
/** Samo igra: druga velicina slike dok sve radi (sporija graficka dobije manju sliku, platno se rastegne preko ekrana). */
export const vel = {w: W, h: H}; export function velicina(w) { w = Math.round(w / 16) * 16; if (w == vel.w) return; const h = Math.round(w * 9 / 16); vel.w = w; vel.h = h; r.setSize(w, h, false); rt.setSize(w, h); pola.setSize(w >> 1, h >> 1); pm.uniforms.px.value.set(1 / w, 1 / h) }
if (IGRA) { rv.setSize(4, 4); rb.setSize(4, 4) }
export function crtaj() { r.setRenderTarget(rt); r.render(scene, cam); pm.uniforms.t.value = um.uniforms.t.value = pokreti(); pm.uniforms.dPI.value.multiplyMatrices(cam.projectionMatrix, cam.matrixWorldInverse).invert(); pm.uniforms.dK.value.copy(cam.position); r.setRenderTarget(pola); r.render(us, pc); r.setRenderTarget(null); r.render(ps, pc) }
export function kamera(p, t, fov, fokus, nagib = 0) { cam.position.copy(p); cam.fov = fov; cam.updateProjectionMatrix(); cam.up.set(Math.sin(nagib), Math.cos(nagib), 0); cam.lookAt(t); cam.updateMatrixWorld(true); post.focus.value = fokus ?? p.distanceTo(t) }
