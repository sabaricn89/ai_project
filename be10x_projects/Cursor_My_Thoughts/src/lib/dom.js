export function qs(selector, root = document) {
  return root.querySelector(selector);
}

export function on(el, event, handler) {
  el.addEventListener(event, handler);
}

export function escapeHtml(value) {
  return value
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;")
    .replaceAll("'", "&#39;");
}

export function bindTilt(cards) {
  cards.forEach((card) => {
    const handle = (event) => {
      const rect = card.getBoundingClientRect();
      const x = (event.clientX - rect.left) / rect.width;
      const y = (event.clientY - rect.top) / rect.height;
      const rx = (0.5 - y) * 12;
      const ry = (x - 0.5) * 16;
      card.style.transform = `rotateX(${rx}deg) rotateY(${ry}deg)`;
    };
    card.addEventListener("mousemove", handle);
    card.addEventListener("mouseleave", () => {
      card.style.transform = "";
    });
  });
}

export function bindParallax(image) {
  const onScroll = () => {
    const rect = image.parentElement.getBoundingClientRect();
    const progress = (window.innerHeight - rect.top) / (window.innerHeight + rect.height);
    image.style.transform = `translate3d(0, ${progress * -40}px, 0) scale(1.08)`;
  };
  onScroll();
  window.addEventListener("scroll", onScroll, { passive: true });
  return () => window.removeEventListener("scroll", onScroll);
}
