import { stories } from "../data/stories.js";
import { renderFooter, renderHeader, bindNav } from "../components/chrome.js";
import { bindTilt } from "../lib/dom.js";

export function renderArchive(root) {
  root.innerHTML = `
    ${renderHeader("archive")}
    <section class="archive-hero">
      <p class="eyebrow">The archive</p>
      <h1 style="font-size:clamp(2.8rem,6vw,5rem)">Stories currently glowing</h1>
      <p class="muted">
        Six illustrated narratives from the Lumenfold desk — trains, kitchens,
        rain, first keys, ridgelines, and the library after dusk.
      </p>
    </section>
    <section class="section" style="padding-top:1rem">
      <div class="story-grid">
        ${stories
          .map(
            (story) => `
          <a class="story-card" href="#/story/${story.slug}">
            <img src="${story.cover}" alt="${story.coverAlt}" />
            <div class="card-veil"></div>
            <div class="card-meta">
              <div class="kicker">${story.date}</div>
              <h3>${story.title}</h3>
              <p>${story.excerpt}</p>
            </div>
          </a>
        `
          )
          .join("")}
      </div>
    </section>
    ${renderFooter()}
  `;
  bindNav();
  bindTilt([...root.querySelectorAll(".story-card")]);
}
