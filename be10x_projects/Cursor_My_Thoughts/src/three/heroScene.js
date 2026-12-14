import * as THREE from "three";

export function createHeroScene(canvas) {
  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(48, 1, 0.1, 100);
  camera.position.set(0, 0.2, 6.4);

  const renderer = new THREE.WebGLRenderer({
    canvas,
    antialias: true,
    alpha: true
  });
  renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));

  const ambient = new THREE.AmbientLight(0xd4b483, 0.55);
  const key = new THREE.PointLight(0xf0d7a8, 18, 18);
  key.position.set(2.4, 2.2, 3.2);
  const fill = new THREE.PointLight(0x7a5a88, 10, 16);
  fill.position.set(-3, -1.2, 2);
  scene.add(ambient, key, fill);

  const group = new THREE.Group();
  scene.add(group);

  const sheetGeo = new THREE.PlaneGeometry(1.15, 1.55, 18, 18);
  const positions = sheetGeo.attributes.position;
  for (let i = 0; i < positions.count; i += 1) {
    const y = positions.getY(i);
    positions.setZ(i, Math.sin(y * 1.8) * 0.08);
  }
  positions.needsUpdate = true;
  sheetGeo.computeVertexNormals();

  const sheets = [];
  const colors = [0xf3ead9, 0xd4b483, 0xc98986];
  for (let i = 0; i < 7; i += 1) {
    const material = new THREE.MeshStandardMaterial({
      color: colors[i % colors.length],
      roughness: 0.42,
      metalness: 0.08,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.38
    });
    const mesh = new THREE.Mesh(sheetGeo, material);
    mesh.position.set((i - 3) * 0.78, Math.sin(i) * 0.45 - 0.35, -0.9 - i * 0.22);
    mesh.rotation.set(-0.35 + i * 0.05, 0.4 - i * 0.12, 0.18 * (i % 2 === 0 ? 1 : -1));
    group.add(mesh);
    sheets.push(mesh);
  }

  const starsGeo = new THREE.BufferGeometry();
  const starCount = 420;
  const starPos = new Float32Array(starCount * 3);
  for (let i = 0; i < starCount * 3; i += 1) {
    starPos[i] = (Math.random() - 0.5) * 16;
  }
  starsGeo.setAttribute("position", new THREE.BufferAttribute(starPos, 3));
  const stars = new THREE.Points(
    starsGeo,
    new THREE.PointsMaterial({
      color: 0xf0d7a8,
      size: 0.018,
      transparent: true,
      opacity: 0.7
    })
  );
  scene.add(stars);

  let raf = 0;
  const clock = new THREE.Clock();

  const resize = () => {
    const { clientWidth, clientHeight } = canvas.parentElement;
    camera.aspect = clientWidth / clientHeight;
    camera.updateProjectionMatrix();
    renderer.setSize(clientWidth, clientHeight, false);
  };

  const tick = () => {
    const t = clock.getElapsedTime();
    group.rotation.y = Math.sin(t * 0.18) * 0.35;
    group.rotation.x = 0.12 + Math.sin(t * 0.12) * 0.05;
    sheets.forEach((sheet, i) => {
      sheet.position.y = Math.sin(t * 0.7 + i) * 0.22;
      sheet.rotation.z = 0.18 * (i % 2 === 0 ? 1 : -1) + Math.sin(t * 0.4 + i) * 0.08;
    });
    stars.rotation.y = t * 0.02;
    renderer.render(scene, camera);
    raf = requestAnimationFrame(tick);
  };

  resize();
  window.addEventListener("resize", resize);
  tick();

  return () => {
    cancelAnimationFrame(raf);
    window.removeEventListener("resize", resize);
    renderer.dispose();
    sheetGeo.dispose();
    starsGeo.dispose();
    sheets.forEach((sheet) => sheet.material.dispose());
    stars.material.dispose();
  };
}
