# Realtor Demo — Real Estate Agent + YouTube Showcase Template

Quick demo template for a real estate agent personal-brand website. Built to
show layout/UX direction before quoting a final price — **not the final
deliverable**, every bracketed `[...]` placeholder needs real content before
this goes anywhere near a real client.

## Design basis

Patterns pulled from a review of ~15 real, published real-estate-agent
websites (US market, via a design agency's public award roundup) — common
threads: large hero photo of the agent (not properties), minimal/elevated
aesthetic, trust signals (sales volume, ratings) shown prominently, and video
content as a differentiator. Built mobile-first: base styles target phone
width, `md:`/`lg:` Tailwind prefixes layer on larger-screen layout.

## Stack

Plain HTML + [Tailwind CDN](https://tailwindcss.com) (no build step, so
GitHub Pages can serve it directly with zero CI). Fine for a demo; if this
becomes the real paid build, migrating to Astro (matches other freelance
builds) gets you image optimization, a real build pipeline, and no CDN
dependency at runtime.

## What's a placeholder vs. what actually works

| Section | Status |
|---|---|
| Hero photo, name, tagline, bio | **Placeholder** — needs real photo + copy |
| Trust bar stats | **Placeholder** — needs real numbers |
| YouTube grid | **Placeholder cards** (styled, not live embeds) — see swap-in comment in `index.html` right above the video grid for the exact `<iframe>` markup to drop in real video IDs |
| Contact form | **Not wired to anything.** It's a static `<form>` with no backend — submitting it does nothing right now. To make it real without adding a backend: point the `<form>` at a service like [Formspree](https://formspree.io) (free tier, just needs an `action` URL + `method="POST"`) |

## Local preview

No build step — just open `index.html` directly in a browser, or serve it:

```bash
python3 -m http.server 8000
# then open http://localhost:8000
```

## Deploy

Pushed to GitHub with Pages enabled on `main` / root — live at the repo's
Pages URL once the first deployment finishes (takes a minute or two after
push).
