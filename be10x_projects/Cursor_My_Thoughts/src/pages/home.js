import { stories } from "../data/stories.js";
import { renderFooter, renderHeader, bindNav } from "../components/chrome.js";
import { bindTilt } from "../lib/dom.js";
import { createHeroScene } from "../three/heroScene.js";

function cardMarkup(story) {
  return `
    <a class="story-card" href="#/story/${story.slug}">
      <img src="${story.cover}" alt="${story.coverAlt}" />
      <div class="card-veil"></div>
      <div class="card-meta">
        <div class="kicker">${story.kicker} · ${story.readingMinutes} min</div>
        <h3>${story.title}</h3>
        <p>${story.excerpt}</p>
      </div>
    </a>
  `;
}

export function renderHome(root) {
  root.innerHTML = `
    ${renderHeader("home")}
    <section class="hero">
      <canvas id="hero-canvas"></canvas>
      <div class="hero-copy">
        <p class="eyebrow">A personal thought atelier</p>
        <h1>Fold the night<br>into a story.</h1>
        <p>
          Lumenfold is where private weather becomes illustrated narrative —
          short, luminous essays of memory, mending, and becoming, offered
          to anyone who wants to sit with them awhile.
        </p>
        <div class="hero-actions">
          <a class="btn btn-gold" href="#/archive">Enter the stories</a>
          <a class="btn btn-ghost" href="#/about">Read the letter</a>
        </div>
      </div>
    </section>
    <section class="section">
      <div class="section-head">
        <div>
          <p class="eyebrow">The current fold</p>
          <h2>Six rooms of inner light</h2>
        </div>
        <p class="muted">
          Each piece is a complete short story, paired with photography chosen
          to echo its climate rather than decorate it.
        </p>
      </div>
      <div class="story-grid">
        ${stories.map(cardMarkup).join("")}
      </div>
    </section>
    <section class="section manifesto">
      <div>
        <p class="eyebrow">Why Lumenfold</p>
        <h2>Thoughts deserve a more tender architecture.</h2>
        <p class="muted">
          Social feeds flatten feeling into fragments. Here, a thought is given
          room: a title, a landscape, a cadence, and a circle of replies that
          arrive like letters, not metrics.
        </p>
      </div>
      <div>
        <p class="pull-quote">
          “Attention is the original art form. Everything else is framing.”
        </p>
        <div class="statue-frame" style="margin-top:1.6rem">
          <img
            src="https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1400&q=80"
            alt="Sunlit forest path with tall trees and mossy ground"
          />
        </div>
      </div>
    </section>
    ${renderFooter()}
  `;

  bindNav();
  const cleanupScene = createHeroScene(document.getElementById("hero-canvas"));
  bindTilt([...root.querySelectorAll(".story-card")]);

  return cleanupScene;
}
