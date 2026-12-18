// PADDYs 3D — modello procedurale della cintura aeLASTIC (Three.js)
import * as THREE from 'three';
import { RoomEnvironment } from 'three/addons/RoomEnvironment.js';
import { RoundedBoxGeometry } from 'three/addons/RoundedBoxGeometry.js';
import { GLTFLoader } from 'three/addons/GLTFLoader.js';

const RED = 0xc8140f, GREY = 0x55585c, BLACK = 0x101012;

/* ---------- texture procedurali ---------- */
function knitTexture(base, light) {
  const c = document.createElement('canvas'); c.width = 256; c.height = 64;
  const g = c.getContext('2d');
  g.fillStyle = base; g.fillRect(0, 0, 256, 64);
  for (let x = 0; x < 256; x += 4) {
    g.fillStyle = light; g.globalAlpha = .18 + Math.random() * .12;
    g.fillRect(x, 0, 2, 64);
  }
  g.globalAlpha = .08;
  for (let y = 0; y < 64; y += 3) { g.fillStyle = '#000'; g.fillRect(0, y, 256, 1); }
  const t = new THREE.CanvasTexture(c);
  t.wrapS = t.wrapT = THREE.RepeatWrapping; t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
}
function bumpTexture() {
  const c = document.createElement('canvas'); c.width = 256; c.height = 64;
  const g = c.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, 256, 64);
  for (let x = 0; x < 256; x += 4) { g.fillStyle = '#fff'; g.fillRect(x, 0, 2, 64); }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; return t;
}
function nylonTexture() {
  const c = document.createElement('canvas'); c.width = c.height = 256;
  const g = c.getContext('2d'); g.fillStyle = '#808080'; g.fillRect(0, 0, 256, 256);
  for (let i = 0; i < 256; i += 2) {
    g.fillStyle = i % 4 ? '#8a8a8a' : '#767676'; g.fillRect(0, i, 256, 1); g.fillRect(i, 0, 1, 256);
  }
  const t = new THREE.CanvasTexture(c); t.wrapS = t.wrapT = THREE.RepeatWrapping; t.repeat.set(6, 4); return t;
}
function drawLogo(g) {
  g.clearRect(0, 0, 1024, 512);
  g.fillStyle = '#f1efea';
  g.font = '600 230px "Quicksand","Varela Round","Arial Rounded MT Bold",sans-serif';
  g.textBaseline = 'middle';
  g.fillText('paddy', 80, 270);
  const w = g.measureText('paddy').width;
  g.font = '600 120px "Quicksand","Varela Round",sans-serif';
  g.fillText('s', 80 + w + 10, 190);
}
function logoTexture() {
  const c = document.createElement('canvas'); c.width = 1024; c.height = 512;
  const g = c.getContext('2d'); drawLogo(g);
  const t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  document.fonts?.load('600 230px Quicksand').then(() => { drawLogo(g); t.needsUpdate = true; }).catch(() => {});
  return t;
}

/* ---------- nastro elastico (ribbon) ---------- */
class Band {
  constructor(pointsFn, { width = .3, thick = .025, segs = 220, normal = new THREE.Vector3(0, 0, 1), material, repeat = 8 }) {
    this.pointsFn = pointsFn; this.width = width; this.thick = thick; this.segs = segs; this.normal = normal.clone().normalize();
    const n = (segs + 1) * 4;
    this.geo = new THREE.BufferGeometry();
    this.pos = new Float32Array(n * 3);
    const uv = new Float32Array(n * 2), idx = [];
    for (let i = 0; i <= segs; i++) {
      const u = i / segs * repeat;
      for (let k = 0; k < 4; k++) { uv[(i * 4 + k) * 2] = u; uv[(i * 4 + k) * 2 + 1] = (k === 0 || k === 3) ? 0 : 1; }
      if (i < segs) {
        const a = i * 4, b = (i + 1) * 4;
        // faccia esterna (0,1), interna (2,3), bordi (1,2) (3,0)
        for (const [p, q] of [[0, 1], [1, 2], [2, 3], [3, 0]]) {
          idx.push(a + p, b + p, a + q, a + q, b + p, b + q);
        }
      }
    }
    this.geo.setAttribute('position', new THREE.BufferAttribute(this.pos, 3));
    this.geo.setAttribute('uv', new THREE.BufferAttribute(uv, 2));
    this.geo.setIndex(idx);
    this.mesh = new THREE.Mesh(this.geo, material);
    this.mesh.castShadow = true;
    this.update(0);
  }
  update(p) {
    const curve = new THREE.CatmullRomCurve3(this.pointsFn(p), true, 'centripetal');
    const pts = curve.getSpacedPoints(this.segs);
    const N = this.normal, t = new THREE.Vector3(), side = new THREE.Vector3();
    const hw = this.width / 2, ht = this.thick / 2;
    for (let i = 0; i <= this.segs; i++) {
      const P = pts[i % this.segs], Q = pts[(i + 1) % this.segs];
      t.subVectors(Q, P).normalize();
      side.crossVectors(t, N).normalize();
      const corners = [
        [hw, ht], [-hw, ht], [-hw, -ht], [hw, -ht],
      ];
      for (let k = 0; k < 4; k++) {
        const [w, h] = corners[k];
        const o = (i * 4 + k) * 3;
        this.pos[o] = P.x + N.x * w + side.x * h;
        this.pos[o + 1] = P.y + N.y * w + side.y * h;
        this.pos[o + 2] = P.z + N.z * w + side.z * h;
      }
    }
    this.geo.attributes.position.needsUpdate = true;
    this.geo.computeVertexNormals();
    this.geo.computeBoundingSphere();
  }
}

/* ---------- scena ---------- */
export function mountPaddy(canvas, opts = {}) {
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' });
  renderer.setPixelRatio(Math.min(devicePixelRatio, innerWidth < 760 ? 1.5 : 2));
  renderer.outputColorSpace = THREE.SRGBColorSpace;
  renderer.toneMapping = THREE.NeutralToneMapping;
  renderer.toneMappingExposure = 1;
  renderer.shadowMap.enabled = true;
  renderer.shadowMap.type = THREE.PCFSoftShadowMap;

  const scene = new THREE.Scene();
  const pmrem = new THREE.PMREMGenerator(renderer);
  scene.environment = pmrem.fromScene(new RoomEnvironment(), .04).texture;
  scene.environmentIntensity = .7;

  const camera = new THREE.PerspectiveCamera(28, 1, .1, 100);
  camera.position.set(0, 0, 9);

  const key = new THREE.DirectionalLight(0xffffff, 2.2);
  key.position.set(3, 5, 6); key.castShadow = true;
  key.shadow.mapSize.set(1024, 1024); key.shadow.radius = 6;
  Object.assign(key.shadow.camera, { left: -3, right: 3, top: 3, bottom: -3 });
  scene.add(key);
  const rim = new THREE.DirectionalLight(0xff4a3a, 1.4); rim.position.set(-5, 1, -4); scene.add(rim);
  scene.add(new THREE.AmbientLight(0xffffff, .25));

  // pavimento ombra
  const shadow = new THREE.Mesh(new THREE.PlaneGeometry(12, 12), new THREE.ShadowMaterial({ opacity: .18 }));
  shadow.rotation.x = -Math.PI / 2; shadow.position.y = -1.7; shadow.receiveShadow = true;
  scene.add(shadow);

  const root = new THREE.Group(); scene.add(root);
  const model = new THREE.Group(); root.add(model);

  // materiali
  const redMat = new THREE.MeshPhysicalMaterial({ map: knitTexture('#b30d0a', '#e0352b'), bumpMap: bumpTexture(), bumpScale: 1.2, roughness: .62, sheen: 1, sheenColor: new THREE.Color(0xff5040), sheenRoughness: .45, side: THREE.DoubleSide });
  const greyMat = new THREE.MeshPhysicalMaterial({ map: knitTexture('#55585c', '#9aa0a6'), bumpMap: bumpTexture(), bumpScale: 1.2, roughness: .7, sheen: .8, sheenColor: new THREE.Color(0xbfc4c9), side: THREE.DoubleSide });
  redMat.map.repeat.set(1, 1); greyMat.map.repeat.set(1, 1);
  const nylon = new THREE.MeshPhysicalMaterial({ color: 0x0a0a0b, roughness: .55, metalness: 0, bumpMap: nylonTexture(), bumpScale: .5, sheen: .6, sheenColor: new THREE.Color(0x2a2a30), sheenRoughness: .4, envMapIntensity: .45 });
  const plastic = new THREE.MeshStandardMaterial({ color: 0x151516, roughness: .35, metalness: .1 });

  // marsupio
  const pouch = new THREE.Group(); model.add(pouch);
  const body = new THREE.Mesh(new RoundedBoxGeometry(1.5, 1.0, .42, 8, .16), nylon);
  body.castShadow = true; pouch.add(body);
  // cuciture
  const seamMat = new THREE.MeshStandardMaterial({ color: 0x2b2b2e, roughness: .8 });
  const seamPath = new THREE.CurvePath();
  const sw = .66, sh = .41, z = .215;
  [[-sw, -sh, sw, -sh], [sw, -sh, sw, sh], [sw, sh, -sw, sh], [-sw, sh, -sw, -sh]].forEach(([a, b, c, d]) => seamPath.add(new THREE.LineCurve3(new THREE.Vector3(a, b, z), new THREE.Vector3(c, d, z))));
  const seam = new THREE.Mesh(new THREE.TubeGeometry(seamPath, 200, .008, 4, true), seamMat); pouch.add(seam);
  const seam2 = seam.clone(); seam2.position.z = -.43; pouch.add(seam2);
  const stitchLine = new THREE.Mesh(new THREE.BoxGeometry(1.32, .012, .01), seamMat); stitchLine.position.set(0, -.22, .214); pouch.add(stitchLine);
  // ricamo
  const logo = new THREE.Mesh(new THREE.PlaneGeometry(1.05, .525), new THREE.MeshStandardMaterial({ map: logoTexture(), transparent: true, roughness: .55, metalness: 0, polygonOffset: true, polygonOffsetFactor: -2 }));
  logo.position.set(-.02, .1, .215); pouch.add(logo);
  const logoB = logo.clone(); logoB.position.z = -.215; logoB.rotation.y = Math.PI; pouch.add(logoB);

  // manopole elastiche grigie (due punti di spinta)
  const handleFn = dir => p => {
    const L = 1.05 + p * .9, H = .34 - p * .06, s = dir;
    return [
      new THREE.Vector3(s * .2, H, 0), new THREE.Vector3(s * .7, H + .02, 0),
      new THREE.Vector3(s * (.7 + L * .6), H * .9, 0), new THREE.Vector3(s * (.7 + L), 0, 0),
      new THREE.Vector3(s * (.7 + L * .6), -H * .9, 0), new THREE.Vector3(s * .7, -H - .02, 0),
      new THREE.Vector3(s * .2, -H, 0), new THREE.Vector3(s * .05, 0, 0),
    ];
  };
  const handleL = new Band(handleFn(-1), { width: .3, thick: .03, material: greyMat, repeat: 10 });
  const handleR = new Band(handleFn(1), { width: .3, thick: .03, material: greyMat, repeat: 10 });
  handleL.mesh.position.z = .02; handleR.mesh.position.z = -.02;
  model.add(handleL.mesh, handleR.mesh);

  // cinta rossa regolabile
  const belt = new THREE.Group(); model.add(belt);
  const beltFn = p => {
    const r = 1.55 + p * .35, pts = [];
    for (let i = 0; i < 16; i++) {
      const a = i / 16 * Math.PI * 2;
      pts.push(new THREE.Vector3(Math.cos(a) * r * 1.12, 0, Math.sin(a) * r * .78));
    }
    return pts;
  };
  const beltBand = new Band(beltFn, { width: .32, thick: .028, normal: new THREE.Vector3(0, 1, 0), material: redMat, repeat: 22, segs: 260 });
  belt.add(beltBand.mesh);
  // fibbia
  const buckle = new THREE.Group();
  const bA = new THREE.Mesh(new RoundedBoxGeometry(.34, .44, .07, 3, .03), plastic);
  const bHole = new THREE.Mesh(new RoundedBoxGeometry(.2, .3, .09, 3, .02), new THREE.MeshStandardMaterial({ color: 0x050505, roughness: .9 }));
  const bB = new THREE.Mesh(new RoundedBoxGeometry(.3, .38, .06, 3, .03), plastic);
  bB.position.x = .3; bA.add(bHole); buckle.add(bA, bB);
  bA.castShadow = bB.castShadow = true;
  belt.add(buckle);
  belt.rotation.x = .18;

  model.rotation.set(-.25, -.5, .08);

  // modello scansionato (img/paddy.glb): se esiste sostituisce quello procedurale
  if (opts.glb) {
    fetch(opts.glb, { method: 'HEAD' }).then(r => {
      if (!r.ok) return;
      new GLTFLoader().load(opts.glb, g => {
        const scan = g.scene;
        // la scansione è "sdraiata" (logo verso +Y): la mettiamo in piedi con il ricamo verso la camera
        const upright = new THREE.Group(); upright.add(scan); upright.rotation.x = Math.PI / 2;
        upright.updateMatrixWorld(true);
        const box = new THREE.Box3().setFromObject(upright), size = box.getSize(new THREE.Vector3()), c = box.getCenter(new THREE.Vector3());
        const holder = new THREE.Group(), inner = new THREE.Group();
        inner.add(upright); upright.position.sub(c);
        const k = (opts.width ?? 2.5) / size.x;
        holder.scale.setScalar(k); holder.add(inner);
        scan.traverse(o => {
          if (!o.isMesh) return;
          o.castShadow = true;
          const m = o.material;
          if (m) {
            m.envMapIntensity = 1.1; m.side = THREE.DoubleSide;
            if (/fabric/.test(m.name)) { const w = nylonTexture(); w.repeat.set(40, 40); m.bumpMap = w; m.bumpScale = .25; m.roughness = .6; }
            m.needsUpdate = true;
          }
        });
        model.visible = false; root.add(holder);
        shadow.visible = innerWidth >= 760 && opts.shadow !== false; shadow.material.opacity = .1;
        rim.intensity = .5; rim.color.set(0xffe2dc); key.intensity = 2.6;
        holder.userData.inner = inner;
        state.scan = holder;
      });
    }).catch(() => {});
  }

  // modello "industrial": PADDY ricostruito pulito (forma e misure prese dalla scansione)
  if (opts.industrial) {
    const W = 2.5, H = 1.62, D = .62, R = .2, BULGE = .13;
    const hw = W / 2, hh = H / 2;
    const fz = (x, y) => Math.max(0, 1 - Math.pow(Math.abs(x) / hw, 4)) * Math.max(0, 1 - Math.pow(Math.abs(y) / hh, 4));
    const ind = new THREE.Group();
    // corpo imbottito
    const g = new RoundedBoxGeometry(W, H, D, 18, R);
    const pa = g.attributes.position;
    for (let i = 0; i < pa.count; i++) {
      const x = pa.getX(i), y = pa.getY(i), z = pa.getZ(i);
      const k = Math.max(0, (Math.abs(z) - (D / 2 - R)) / R); // 0 sui fianchi, 1 sulle facce
      pa.setZ(i, z + Math.sign(z) * BULGE * fz(x, y) * k);
    }
    g.computeVertexNormals();
    const weave = nylonTexture(); weave.repeat.set(18, 12);
    const fabric = new THREE.MeshPhysicalMaterial({ color: 0x121214, roughness: .58, metalness: 0, bumpMap: weave, bumpScale: .18, sheen: .7, sheenColor: new THREE.Color(0x3a3a42), sheenRoughness: .35, clearcoat: .08, clearcoatRoughness: .6 });
    const body = new THREE.Mesh(g, fabric); body.castShadow = true; ind.add(body);
    // bordino rosso lungo la cucitura laterale
    const rr = (w, h, r, n = 24) => { const s = new THREE.Shape(); s.moveTo(-w / 2 + r, -h / 2); s.lineTo(w / 2 - r, -h / 2); s.absarc(w / 2 - r, -h / 2 + r, r, -Math.PI / 2, 0); s.lineTo(w / 2, h / 2 - r); s.absarc(w / 2 - r, h / 2 - r, r, 0, Math.PI / 2); s.lineTo(-w / 2 + r, h / 2); s.absarc(-w / 2 + r, h / 2 - r, r, Math.PI / 2, Math.PI); s.lineTo(-w / 2, -h / 2 + r); s.absarc(-w / 2 + r, -h / 2 + r, r, Math.PI, Math.PI * 1.5); return s.getSpacedPoints(n * 8).map(p => new THREE.Vector3(p.x, p.y, 0)); };
    const pip = new THREE.CatmullRomCurve3(rr(W + .012, H + .012, R + .006), true);
    const piping = new THREE.Mesh(new THREE.TubeGeometry(pip, 400, .028, 10, true), new THREE.MeshPhysicalMaterial({ color: 0xc8140f, roughness: .45, sheen: .6, sheenColor: new THREE.Color(0xff6050) }));
    ind.add(piping);
    // impunture tratteggiate sulle due facce
    const stitchPts = rr(W - .54, H - .54, .1).filter((_, i) => i % 2 === 0);
    const st = new THREE.InstancedMesh(new THREE.BoxGeometry(.034, .009, .006), new THREE.MeshStandardMaterial({ color: 0x4a4a50, roughness: .7 }), stitchPts.length * 2);
    const m4 = new THREE.Matrix4(), q = new THREE.Quaternion(), sc = new THREE.Vector3(1, 1, 1);
    let n = 0;
    for (const side of [1, -1]) stitchPts.forEach((p, i) => {
      const nx = stitchPts[(i + 1) % stitchPts.length];
      const a = Math.atan2(nx.y - p.y, nx.x - p.x);
      q.setFromAxisAngle(new THREE.Vector3(0, 0, 1), a);
      m4.compose(new THREE.Vector3(p.x, p.y, side * (D / 2 + BULGE * fz(p.x, p.y) + .004)), q, sc);
      st.setMatrixAt(n++, m4);
    });
    ind.add(st);
    // logo ricamato davanti, "paddys" dietro (piani curvati come l'imbottitura)
    const decal = (tex, w, h, side) => {
      const pg = new THREE.PlaneGeometry(w, h, 30, 10), pp = pg.attributes.position;
      for (let i = 0; i < pp.count; i++) pp.setZ(i, D / 2 + BULGE * fz(pp.getX(i), pp.getY(i)) + .006);
      if (side < 0) { pg.rotateY(Math.PI); }
      return new THREE.Mesh(pg, new THREE.MeshStandardMaterial({ map: tex, transparent: true, roughness: .5, polygonOffset: true, polygonOffsetFactor: -2 }));
    };
    const lt = new THREE.TextureLoader().load(new URL('../../img/logo-white.png', import.meta.url).href, t => { t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8; });
    ind.add(decal(lt, 1.55, 1.55 * 168 / 520, 1));
    const back = decal(logoTexture(), 1.2, .6, -1); ind.add(back);
    // cerniera sul lato superiore
    const metal = new THREE.MeshStandardMaterial({ color: 0x2b2c30, metalness: .85, roughness: .32 });
    const tape = new THREE.Mesh(new RoundedBoxGeometry(W - .5, .03, .1, 2, .012), new THREE.MeshStandardMaterial({ color: 0x0b0b0c, roughness: .8 }));
    tape.position.y = hh + .006; ind.add(tape);
    const teethN = 120, teeth = new THREE.InstancedMesh(new THREE.BoxGeometry(.012, .018, .05), metal, teethN);
    for (let i = 0; i < teethN; i++) { m4.compose(new THREE.Vector3(-(W - .56) / 2 + i * (W - .56) / (teethN - 1), hh + .026, (i % 2 ? .012 : -.012)), new THREE.Quaternion(), sc); teeth.setMatrixAt(i, m4); }
    ind.add(teeth);
    const slider = new THREE.Mesh(new RoundedBoxGeometry(.13, .05, .11, 3, .018), metal); slider.position.set(hw - .38, hh + .035, 0); ind.add(slider);
    const pull = new THREE.Mesh(new RoundedBoxGeometry(.05, .2, .02, 3, .01), metal); pull.position.set(hw - .38, hh - .04, .07); pull.rotation.x = .25; ind.add(pull);
    const tag = new THREE.Mesh(new RoundedBoxGeometry(.06, .14, .012, 2, .005), new THREE.MeshStandardMaterial({ color: 0xc8140f, roughness: .6 })); tag.position.set(hw - .38, hh - .2, .085); tag.rotation.x = .25; ind.add(tag);
    ind.traverse(o => { if (o.isMesh) o.castShadow = true; });
    ind.scale.setScalar(opts.indScale ?? 1);
    model.visible = false; root.add(ind);
    rim.intensity = .6; rim.color.set(0xffe4de); key.intensity = 2.6;
    shadow.visible = innerWidth >= 760 && opts.shadow !== false;
    var hasInd = true;
  }

  /* stato pubblico (animabile con GSAP) */
  const state = {
    x: 0, y: 0, z: 0, scale: 1,
    rx: 0, ry: 0, rz: 0,
    pull: 0, breathe: 1, explode: 0, spin: opts.spin ?? .18,
    mouse: opts.mouse ?? 1, shadow: 1, active: true,
  };
  const mouse = { x: 0, y: 0, tx: 0, ty: 0 };
  addEventListener('pointermove', e => { mouse.tx = e.clientX / innerWidth - .5; mouse.ty = e.clientY / innerHeight - .5; }, { passive: true });

  // trascinamento per ruotare
  let drag = null, dragRot = 0, dragVel = 0, dragTilt = 0, dragTiltVel = 0;
  if (opts.draggable) {
    canvas.style.touchAction = 'pan-y';
    canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: e.clientY }; canvas.setPointerCapture(e.pointerId); canvas.style.cursor = 'grabbing'; });
    canvas.addEventListener('pointermove', e => {
      if (drag === null) return;
      const d = (e.clientX - drag.x) * .01, dy = (e.clientY - drag.y) * .01;
      dragRot += d; dragVel = d;
      if (e.pointerType !== 'touch') { dragTilt = Math.max(-1.5, Math.min(1.5, dragTilt + dy)); dragTiltVel = dy; }
      drag = { x: e.clientX, y: e.clientY };
    });
    const up = () => { drag = null; canvas.style.cursor = ''; };
    canvas.addEventListener('pointerup', up); canvas.addEventListener('pointercancel', up);
  }

  function resize() {
    const w = canvas.clientWidth, h = canvas.clientHeight;
    if (!w || !h) return;
    renderer.setSize(w, h, false);
    camera.aspect = w / h;
    camera.position.z = w / h < .8 ? 11 : 7.4;
    camera.updateProjectionMatrix();
  }
  new ResizeObserver(resize).observe(canvas); resize();

  let visible = true;
  new IntersectionObserver(([e]) => { visible = e.isIntersecting; }).observe(canvas);

  const clock = new THREE.Clock();
  let spinAcc = 0, lastPull = -1, lastBreathe = -1;
  function frame() {
    requestAnimationFrame(frame);
    if (!visible || !state.active) { clock.getDelta(); return; }
    const dt = Math.min(clock.getDelta(), .05), t = clock.elapsedTime;
    mouse.x += (mouse.tx - mouse.x) * .06; mouse.y += (mouse.ty - mouse.y) * .06;
    spinAcc += dt * state.spin * (reduce ? .5 : 1);
    if (drag === null) { dragRot += dragVel; dragVel *= .94; dragTilt *= .97; }

    // elastici: respiro + trazione
    const wob = reduce ? 0 : Math.sin(t * 1.6) * .06;
    const pull = Math.max(0, state.pull + wob * state.breathe);
    if (Math.abs(pull - lastPull) > .002) { handleL.update(pull); handleR.update(pull); lastPull = pull; }
    const bp = state.explode * .6 + (reduce ? 0 : Math.sin(t * 1.1) * .04 * state.breathe);
    if (Math.abs(bp - lastBreathe) > .002) {
      beltBand.update(bp); lastBreathe = bp;
      const r = 1.55 + bp * .35; buckle.position.set(r * 1.12 - .02, 0, 0); buckle.rotation.set(Math.PI / 2, 0, Math.PI / 2);
    }

    // esploso
    const e = state.explode;
    pouch.position.z = e * .9; pouch.rotation.y = e * .25;
    belt.position.set(0, -e * .9, -(1.55 + bp * .35) * .78 - e * .3); belt.rotation.x = .18 + e * .5;
    handleL.mesh.position.set(-e * .5, e * .25, .02); handleR.mesh.position.set(e * .5, e * .25, -.02);

    root.position.set(state.x, state.y + (reduce ? 0 : Math.sin(t * .9) * .06), state.z);
    root.scale.setScalar(state.scale);
    root.rotation.set(
      state.rx + dragTilt + mouse.y * .35 * state.mouse,
      state.ry + spinAcc + dragRot + mouse.x * .6 * state.mouse,
      state.rz
    );
    shadow.material.opacity = (state.scan || hasInd ? .12 : .18) * state.shadow;
    renderer.render(scene, camera);
  }
  frame();

  return { state, renderer, scene, camera };
}
