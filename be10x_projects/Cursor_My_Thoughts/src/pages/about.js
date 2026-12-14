import { renderFooter, renderHeader, bindNav } from "../components/chrome.js";

export function renderAbout(root) {
  root.innerHTML = `
    ${renderHeader("about")}
    <section class="about-hero">
      <p class="eyebrow">A letter from the desk</p>
      <h1 style="font-size:clamp(2.8rem,6vw,5.4rem)">Lumenfold is a lantern, not a feed.</h1>
    </section>
    <section class="about-grid">
      <div class="about-copy">
        <p>
          I built Lumenfold because the thoughts I kept repeating to myself at
          1 a.m. deserved better housing than a locked notes app. They wanted
          weather. They wanted images that had actually stood in rain, kitchens,
          and high air. They wanted readers who would answer with their names,
          not their metrics.
        </p>
        <p>
          Every story here is original, short enough to read in a sitting and
          long enough to change the temperature of a room. Photography is drawn
          from open archives — Unsplash makers who, like us, were paying
          attention. The 3D folds, the slow gold particles, the tilt of a card
          under your cursor: those are not ornaments. They are the physical
          sensation of turning a page in dim light.
        </p>
        <p>
          Comments are invited as letters. Share your name, a real email, and
          whatever the story loosened in you. For now your words live only in
          this visit — a hearth without a warehouse — until the archive learns
          how to keep them. Thank you for sitting with the work.
        </p>
        <p class="pull-quote">With warmth, the Lumenfold desk.</p>
      </div>
      <figure class="about-portrait">
        <img
          src="https://images.unsplash.com/photo-1519681393784-d120267933ba?auto=format&fit=crop&w=1400&q=80"
          alt="Snow-capped mountain range under a star-filled night sky"
        />
      </figure>
    </section>
    ${renderFooter()}
  `;
  bindNav();
}
