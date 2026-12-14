# Lumenfold

Lumenfold is a personal thought-sharing atelier: illustrated short stories with cinematic 3D motion, and a letter-style comment hearth on every piece.

## Run immediately (no Node required)

From this folder:

```bash
python -m http.server 5173
```

On some Windows setups use `py -m http.server 5173` instead.

Then open `http://localhost:5173`.

The site is static ES modules. Three.js loads from a CDN, so keep a network connection for the 3D hero, Unsplash photography, and fonts.

## Optional Vite workflow

If you have Node.js 18+:

```bash
npm install
npm run dev
```

## Production notes

- Original stories live in `src/data/stories.js`
- Three.js folded-sheet hero lives in `src/three/heroScene.js`
- Comments are client-only in `src/lib/comments.js` and vanish on refresh until a backend is wired
- Hash routes: `#/`, `#/archive`, `#/about`, `#/story/<slug>`
