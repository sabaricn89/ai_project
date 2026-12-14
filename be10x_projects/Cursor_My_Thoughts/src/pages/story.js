import { getStory } from "../data/stories.js";
import { renderFooter, renderHeader, bindNav } from "../components/chrome.js";
import { addComment, getComments, validateComment } from "../lib/comments.js";
import { bindParallax, escapeHtml } from "../lib/dom.js";

function commentMarkup(comment) {
  return `
    <article class="comment">
      <strong>${escapeHtml(comment.name)}</strong>
      <time>${comment.when}</time>
      <p>${escapeHtml(comment.message)}</p>
    </article>
  `;
}

function renderCommentList(slug) {
  const comments = getComments(slug);
  if (!comments.length) {
    return `<p class="empty-comments">No letters yet. Be the first to fold a reply into this story.</p>`;
  }
  return comments.map(commentMarkup).join("");
}

export function renderStory(root, slug) {
  const story = getStory(slug);
  if (!story) {
    root.innerHTML = `
      ${renderHeader("archive")}
      <section class="section">
        <h1>This fold has not been written yet.</h1>
        <p class="muted">Return to the <a href="#/archive">archive</a>.</p>
      </section>
      ${renderFooter()}
    `;
    bindNav();
    return;
  }

  root.innerHTML = `
    ${renderHeader("archive")}
    <section class="story-hero">
      <img id="parallax-cover" src="${story.cover}" alt="${story.coverAlt}" />
      <div class="veil"></div>
      <div class="story-hero-copy">
        <p class="kicker">${story.kicker} · ${story.date} · ${story.readingMinutes} min read</p>
        <h1>${story.title}</h1>
        <p class="muted">${story.excerpt}</p>
      </div>
    </section>
    <div class="story-body">
    <article class="article">
      <p>${story.body[0]}</p>
      <div class="inline-gallery">
        ${story.gallery
          .map(
            (image) => `
          <figure>
            <img src="${image.src}" alt="${image.alt}" />
          </figure>
        `
          )
          .join("")}
      </div>
      ${story.body
        .slice(1)
        .map((paragraph) => `<p>${paragraph}</p>`)
        .join("")}
    </article>
    </div>
    <section class="comments" aria-labelledby="letters-title">
      <p class="eyebrow">The hearth</p>
      <h2 id="letters-title">Leave a letter</h2>
      <p class="muted">
        Your note appears here for this visit. There is no server behind the
        button yet — only this page, listening.
      </p>
      <form id="comment-form" novalidate>
        <div class="form-grid">
          <div class="field">
            <label for="name">Name</label>
            <input id="name" name="name" type="text" autocomplete="name" required />
            <span class="error" data-error="name"></span>
          </div>
          <div class="field">
            <label for="email">Email</label>
            <input id="email" name="email" type="email" autocomplete="email" required />
            <span class="error" data-error="email"></span>
          </div>
          <div class="field full">
            <label for="message">Comment</label>
            <textarea id="message" name="message" required></textarea>
            <span class="error" data-error="message"></span>
          </div>
        </div>
        <button class="btn btn-gold" type="submit" style="margin-top:1rem">Fold this letter in</button>
      </form>
      <div id="comment-list" class="comment-list">
        ${renderCommentList(story.slug)}
      </div>
    </section>
    ${renderFooter()}
  `;

  bindNav();
  const cover = document.getElementById("parallax-cover");
  const stopParallax = bindParallax(cover);

  const form = document.getElementById("comment-form");
  const list = document.getElementById("comment-list");

  form.addEventListener("submit", (event) => {
    event.preventDefault();
    const payload = {
      name: form.name.value,
      email: form.email.value,
      message: form.message.value
    };
    const errors = validateComment(payload);
    form.querySelectorAll("[data-error]").forEach((node) => {
      node.textContent = errors[node.dataset.error] ?? "";
    });
    if (Object.keys(errors).length) return;

    addComment(story.slug, {
      name: payload.name.trim(),
      email: payload.email.trim(),
      message: payload.message.trim(),
      when: new Date().toLocaleString(undefined, {
        dateStyle: "medium",
        timeStyle: "short"
      })
    });
    form.reset();
    list.innerHTML = renderCommentList(story.slug);
  });

  return stopParallax;
}
