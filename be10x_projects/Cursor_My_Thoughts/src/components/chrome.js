export function renderHeader(active = "home") {
  return `
    <header class="site-header">
      <a class="brand" href="#/">
        <svg class="brand-mark" viewBox="0 0 64 64" aria-hidden="true">
          <path d="M12 42 L32 14 L52 42 L40 42 L32 30 L24 42 Z" fill="none" stroke="#d4b483" stroke-width="2.4" stroke-linejoin="round"/>
          <circle cx="32" cy="44" r="3.2" fill="#e8c9a0"/>
        </svg>
        <span class="brand-name">Lumenfold</span>
      </a>
      <button class="nav-toggle" type="button" aria-label="Open menu">☰</button>
      <nav class="nav-links" aria-label="Primary">
        <a href="#/" class="${active === "home" ? "active" : ""}">Atelier</a>
        <a href="#/archive" class="${active === "archive" ? "active" : ""}">Stories</a>
        <a href="#/about" class="${active === "about" ? "active" : ""}">Letter</a>
      </nav>
    </header>
  `;
}

export function renderFooter() {
  return `
    <footer class="site-footer">
      <span>Lumenfold — illustrated thoughts, folded into light.</span>
      <span>A personal atelier for stories that still glow.</span>
    </footer>
  `;
}

export function bindNav() {
  const toggle = document.querySelector(".nav-toggle");
  const links = document.querySelector(".nav-links");
  toggle?.addEventListener("click", () => links.classList.toggle("open"));
}
