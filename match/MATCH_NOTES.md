# Match notes

The match side looks for places where two fields describe the same structure in different words.
`gompertz_proof.py` is one worked example you can run.

## What was searched

Public collections of equations and models from physics, biochemistry and nonlinear dynamics. Each
collection was used only where its licence clearly allows it.

## The good

The same growth law turns up in cancer biology and in population ecology. It is the Gompertz law. The
two are identical once you rename the symbols, with nothing else changed. `gompertz_proof.py` shows
this with a zero remainder. This is the kind of real, structural match the tool is built to surface.

## The bad

Most formally correct matches are not like that. They are coincidences of form: two short expressions
that happen to share a shape but mean nothing together. If you keep every formal match, the real ones
drown. So a match passing a formal check is not yet a finding. It has to be rare, specific and sound
before it is worth a human's time.

## The fix

A preregistered rarity test now removes the coincidences while keeping the real planted matches. It
was frozen before it was run, and it separated the two cleanly: it dropped the whole flood of formal
coincidences and kept every real one. Survivors are candidates for a person to check, never
discoveries on their own.

## The blocker

The cross-field search tops out at two fields today. The reason is licences. A licence sweep of
neuroscience and physiology model repositories found no clearly open corpus I could reuse: one source
was unreachable, and the other states no explicit open licence per model. Without a third clearly
licensed field, the search cannot widen yet. The cleared, stopped and unreachable lists exist
privately, and the search resumes when a licensed corpus is available.

Method detail available on request.
