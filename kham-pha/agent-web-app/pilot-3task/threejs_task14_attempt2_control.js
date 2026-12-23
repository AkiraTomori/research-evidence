import * as THREE from 'three';

const ROTATE_SPEED = 0.005; // radians per pixel
const PAN_SPEED = 0.03; // world units per pixel
const ZOOM_SPEED = 0.01; // world units per wheel delta unit
const MAX_PITCH = Math.PI / 2 - 0.01;

export function setupControls(camera, domElement) {
  const euler = new THREE.Euler(0, 0, 0, 'YXZ');
  euler.setFromQuaternion(camera.quaternion);

  const forward = new THREE.Vector3();
  const right = new THREE.Vector3();
  const up = new THREE.Vector3(0, 1, 0);

  let button = null;
  let lastX = 0;
  let lastY = 0;

  domElement.addEventListener('contextmenu', (e) => e.preventDefault());

  domElement.addEventListener('mousedown', (e) => {
    if (e.button !== 0 && e.button !== 2) return;
    button = e.button;
    lastX = e.clientX;
    lastY = e.clientY;
  });

  window.addEventListener('mouseup', (e) => {
    if (e.button === button) button = null;
  });

  window.addEventListener('mousemove', (e) => {
    if (button === null) return;
    const dx = e.clientX - lastX;
    const dy = e.clientY - lastY;
    lastX = e.clientX;
    lastY = e.clientY;

    if (button === 0) {
      // Rotate around the camera position (yaw about world Y, pitch about local X).
      euler.setFromQuaternion(camera.quaternion);
      euler.y += dx * ROTATE_SPEED;
      euler.x += dy * ROTATE_SPEED;
      euler.x = Math.max(-MAX_PITCH, Math.min(MAX_PITCH, euler.x));
      euler.z = 0;
      camera.quaternion.setFromEuler(euler);
    } else if (button === 2) {
      // Move on the x/z plane relative to the camera's current heading:
      // drag right -> strafe right, drag up -> move forward.
      camera.getWorldDirection(forward);
      forward.y = 0;
      if (forward.lengthSq() < 1e-8) {
        // Looking straight up/down: use the camera's up vector as heading.
        forward.set(0, 1, 0).applyQuaternion(camera.quaternion);
        forward.y = 0;
      }
      forward.normalize();
      right.crossVectors(forward, up).normalize();
      camera.position.addScaledVector(right, -dx * PAN_SPEED);
      camera.position.addScaledVector(forward, dy * PAN_SPEED);
    }
  });

  domElement.addEventListener(
    'wheel',
    (e) => {
      e.preventDefault();
      // Scroll up (negative deltaY) moves forward.
      camera.getWorldDirection(forward);
      camera.position.addScaledVector(forward, -e.deltaY * ZOOM_SPEED);
    },
    { passive: false }
  );
}
