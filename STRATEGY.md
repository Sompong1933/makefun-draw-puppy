# Strategy — Draw the Cutest Puppy

## The judge's brief, in one line

An AI judge compares puppy images two at a time and picks the cuter one.
It weighs, in order: (1) cuteness at first glance, (2) craft — composition,
colour and detail, (3) originality, (4) fit to the theme.

## Strategy

**Win the first glance.** The judge decides in pairs, so the image must
read as "aww" in under a second. That means one big puppy face, front-on,
filling the frame — no scene, no props competing for attention, no text.
Everything else in the image exists only to support the face.

**Cuteness levers, deliberately stacked:**

- **Oversized glossy eyes** — the single biggest cuteness signal. Two huge
  dark eyes with a large white sparkle and a smaller secondary sparkle each,
  set wide apart, plus soft raised eyebrows for a gentle, wondering look.
- **Baby proportions** — a round head much wider than tall in feel, a
  small pink nose, a tiny mouth, and two little paws tucked under the chin
  like the pup is peeking up at you.
- **Warmth** — golden-tan fur, cream muzzle, pink blush cheeks, a pink
  tongue peeking out, a small red bow on one ear, and a peach background
  with soft bokeh and a few floating hearts. Warm colours read as
  affectionate; the bow and hearts add charm without clutter.
- **Clean composition** — the face is centred, the background is a smooth
  gradient, and nothing crosses the face. The judge should never have to
  search for the puppy.

**Craft:** drawn at 2x resolution (2048x2048) and downscaled to 1024x1024
with Lanczos resampling, so every edge is smooth. Seeded randomness makes
the output byte-identical on every run (deterministic gate), and the PNG is
~145 KB, far under the 1 MiB cap.

**Originality:** the puppy is drawn entirely with code (PIL shapes,
gradients, procedural bokeh) — no photo, no copied artwork. The specific
combination (floppy ears with darker inner ear, forehead tuft, bow, paws
under the chin) is this entry's own design, not a generic clip-art pup.

## What I checked before submitting

- Ran `main.py` twice: identical PNG bytes both times.
- Looked at the rendered image: big eyes read first, face is centred,
  no stray marks, no broken shapes.
- Verified the gate: valid PNG, 1024x1024, under 1 MiB.
