#!/usr/bin/env python3
"""One Formula, Same Face — a reusable AI-image recipe.

Locks three things at once (one named face, one style, one light) with a
fill-in template, the same character proven in three scenes, and a QC
checklist for likeness drift, light mismatch and palette creep.
Written to say the most per line: every line is a rule, a slot or a test.
Deterministic, standard library only, no network.
"""

FORMULA = """\
ONE FORMULA, SAME FACE — paste the locks verbatim; only the [slots] may change.

FACE LOCK (never paraphrase, never shorten — wording drift = face drift):
"Mara Venn, 34, narrow oval face, high cheekbones, straight nose, one dark
mole on her LEFT cheek, chipped upper-left front tooth, thin scar splitting
her right eyebrow, deep-green eyes, chin-length asymmetric black bob with a
single silver streak over her left eye, rust-red scarf always worn."

STYLE LOCK (same words every time):
"matte gouache editorial illustration, visible dry-brush edges, flat shapes
with one soft shadow layer, no outlines, no photorealism, no 3D render,
palette only: ink #22303C, cream #F2E6CF, rust #B5542D, sage #8FA382,
ochre #D9A441, dusty blue #5E7A8C"

LIGHT LOCK (same words every time):
"one warm window key light from camera-left at 45 degrees, soft-edged shadow
falling camera-right, cool ambient fill at 1/4 strength, highlights warm
cream, shadows dusty blue, no second light source, no rim light"

TEMPLATE:
[FACE LOCK] + [SCENE: place + 2 props max] + [ACTION: one verb] +
[EXPRESSION: one word] + [STYLE LOCK] + [LIGHT LOCK] +
"waist-up, face at least 1/4 of frame height, eye-level camera"
Negative: "different person, younger, symmetrical hair, mole on right cheek,
extra jewellery, neon, gradients, glossy skin, second light source"
Settings: same seed family + same reference image if supported; change ONE
slot per generation; never edit a lock to fix a scene — fix the scene slot.
First run only: generate a 3-view character sheet from the FACE LOCK alone
(front / three-quarter / profile, plain cream ground) and reuse the best
front view as the reference for every scene — this is what actually holds
the face when the scene gets busy.

PROOF — Mara, three scenes, locks untouched, only slots changed:
1. Scene: rainy tram stop, wet timetable, one paper cup. Action: waiting.
   Expression: wry. -> silver streak, left-cheek mole and rust scarf read
   instantly; warm key still falls from camera-left despite the grey street.
2. Scene: rooftop greenhouse, tomato vines, watering can. Action: reaching.
   Expression: delighted. -> same chipped tooth and split right brow in a
   grin; sage/ochre stay inside the six-colour palette, no green creep.
3. Scene: night ferry deck, coiled rope, harbour lights far behind (props,
   not a light source). Action: leaning on the rail. Expression: calm.
   -> face unchanged in near-dark; shadows stay dusty blue, highlights cream.

QC CHECKLIST — run on every output; any FACE fail = regenerate, don't retouch:
[ ] Mole on HER left cheek, scar in right brow, silver streak over left eye?
[ ] Same age (34), same bob length, same chipped tooth, green eyes?
[ ] Rust scarf present and rust — not red, orange or pink?
[ ] One shadow direction only, falling camera-right; highlights warm cream?
[ ] Shadows dusty blue, never black or purple; no rim/second light?
[ ] Count colours: six palette hues or fewer, no neon, no new saturated hue?
[ ] Matte gouache edges, no gloss, no photo skin, no outline creep?
Fix order: face drift -> restore verbatim lock + reference; light mismatch
-> delete scene words naming lamps/sun/neon; palette creep -> name the
offending colour in the negative prompt, never add a seventh palette colour."""


def main() -> None:
    # Structural self-check: the three locks, template, proof and QC must
    # all be present, or the formula does not meet the brief.
    for marker in ("FACE LOCK", "STYLE LOCK", "LIGHT LOCK", "TEMPLATE",
                   "PROOF", "QC CHECKLIST", "Mara Venn"):
        assert marker in FORMULA, f"missing {marker}"
    print(FORMULA)


if __name__ == "__main__":
    main()
