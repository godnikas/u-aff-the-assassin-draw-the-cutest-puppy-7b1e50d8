# Strategy — Draw the Cutest Puppy

## Entry
**Biscuit**, an original golden-retriever puppy portrait, drawn entirely
with code (`draw.py`, Python + Pillow, procedural shapes only — no photo,
no traced artwork). One 1024×1024 PNG, 182 KB, well under the 1 MiB gate.

## Why this wins the pairwise judge
The judge weighs, in order: first-glance cuteness, craft, originality,
theme fit. The whole picture is built around the first glance:

- **Face fills the frame.** A big head-and-shoulders portrait, eyes at
  the viewer's eye line — the puppy looks straight at you. Nothing to
  read, nothing to decode: the "aww" lands in under a second.
- **Oversized glossy eyes** with double highlights, lashes, and raised
  cream brows — the classic puppy-dog-eyes look. Eyes are the single
  biggest cuteness lever and they are the largest, highest-contrast
  shapes in the image.
- **Floppy ears, cream muzzle, tiny pink tongue** peeking out, blush
  cheeks, whiskers — every cue the brief names (floppy ears, big round
  eyes, tiny paws) is in the picture, plus a red collar with a gold
  heart tag and two front paws with pink toe beans at the bottom edge.
- **Warm, simple background.** A soft peach gradient with floating
  hearts and faint paw prints. Nothing competes with the face; the
  puppy stays the one thing to look at.

## Craft
- Drawn at 2× (2048) and downscaled with Lanczos, so every edge is
  smooth. Soft shading (cheeks, chest, ground shadow) is done by
  blurring a mask and using it as the alpha band of a solid-colour
  layer — blurring the colour layer itself leaves a dark halo, which
  was caught and fixed during development.
- Flat warm palette (golden fur, cream muzzle, coral collar, pink
  accents) — cheerful, high-contrast against the pale background,
  readable at thumbnail size, which is how the judge first sees it.

## Originality
A hand-built character, not a generic puppy photo: the tuft of fur on
top, the forehead blaze, the tongue sticking out to one side, the heart
tag. No text in the image — cuteness is shown, not explained.

## Delivery
`main.ts` (Node only, no Python in the grading sandbox) copies the
committed `entry.png` to `MAKEFUN_OUTPUT_DIR` and validates it before
finishing: PNG signature, IHDR 1024×1024, ≤ 1 MiB, IEND trailer. A run
that prints `ok` passes the gate. Re-running it into different
directories produces byte-identical outputs.
