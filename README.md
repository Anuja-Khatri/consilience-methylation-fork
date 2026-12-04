# Consilience: a methylation fork, and a worked match

I am Anuja Khatri, an independent researcher. My work is at
[anujakhatri.com](https://anujakhatri.com) and [theconsilience.io](https://theconsilience.io), and my
first paper is at [doi.org/10.5281/zenodo.23672883](https://doi.org/10.5281/zenodo.23672883) (version
2). This repository is a small, openable proof of two things my tool does, so a reader can check them
in a few minutes.

## Consilience does two things

It finds places where two fields describe the same structure in different words. And it turns a
disagreement between two published results into a concrete experiment: what to test, in which system,
measuring what.

## What it found about the IGSR result

The van der Schaar lab's IGSR paper reports a wet-lab result: in a human colorectal carcinoma cell
line, removing DNA methylation increased RNA polymerase II pausing, so they propose that gene-body
methylation suppresses pausing. A 2019 PNAS modelling paper reports the opposite direction in human
neurons: more gene-body methylation, read by the protein MeCP2, slows polymerase and makes it queue.
On the surface the two point opposite ways, and the newer paper does not cite the older one. My tool
compared the two as typed claims and returned a clear verdict: **not directly comparable**, for three
named reasons (they measure different things, in different cell systems, and vary different
variables), with a fourth dimension simply unstated in the IGSR paper. It then emitted the experiment
that would settle it: the 2019 paper's own MeCP2 cell-line series, with and without a demethylating
agent, scoring both papers' measurements. Nothing here says either paper is wrong. The full card is in
[`fork/`](fork/).

## Check it yourself

- Recompute the verdict from the typed cards: `python fork/compare.py`. It is deterministic and uses
  only the Python standard library.
- Check the no-citation fact yourself: search either paper's PDF for the other's authors, or for
  "MeCP2", and see that the IGSR paper contains neither.

## The match side

The tool also finds real structural matches across fields. One worked example: the same growth law,
the Gompertz law, appears in cancer biology and in population ecology, identical once the symbols are
renamed. Run `python match/gompertz_proof.py` to see the two forms reduce to each other with nothing
left over. Most formally correct matches are not like that; they are coincidences of form that mean
nothing, and a preregistered rarity test now removes them while keeping the real matches. The current
limit is licences: I found no clearly open corpus of neuroscience or physiology models to add a third
field, so the cross-field search tops out at two fields today. Method detail is available on request.

## About this repository

I built this with Claude as my coding assistant. Every design decision is mine. Nothing that computes
a result uses a language model. You can reach me through
[anujakhatri.com](https://anujakhatri.com).
