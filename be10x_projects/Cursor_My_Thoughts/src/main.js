import { renderHome } from "./pages/home.js";
import { renderArchive } from "./pages/archive.js";
import { renderAbout } from "./pages/about.js";
import { renderStory } from "./pages/story.js";

const app = document.getElementById("app");
let cleanup = null;

function parseRoute() {
  const hash = window.location.hash.replace(/^#/, "") || "/";
  const parts = hash.split("/").filter(Boolean);
  if (parts.length === 0) return { name: "home" };
  if (parts[0] === "archive") return { name: "archive" };
  if (parts[0] === "about") return { name: "about" };
  if (parts[0] === "story" && parts[1]) return { name: "story", slug: parts[1] };
  return { name: "home" };
}

function render() {
  cleanup?.();
  cleanup = null;
  window.scrollTo(0, 0);
  const route = parseRoute();
  if (route.name === "archive") renderArchive(app);
  else if (route.name === "about") renderAbout(app);
  else if (route.name === "story") cleanup = renderStory(app, route.slug);
  else cleanup = renderHome(app);
}

window.addEventListener("hashchange", render);
render();
