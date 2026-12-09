# A disagreement between two published results, turned into an experiment

Consilience is a verifier for AI generated scientific claims. This repository publishes one worked result: two published results about DNA methylation that seem to point opposite ways, checked to see whether they really conflict, and the experiment that would settle it.

## The result

A 2026 paper (IGSR, arXiv 2605.29184) reports that in a human colorectal carcinoma cell line, removing DNA methylation increased RNA polymerase II pausing, so it proposes that gene-body methylation suppresses pausing. A 2019 PNAS paper reports the opposite direction in human neurons: more gene-body methylation, read by the protein MeCP2, slows the polymerase and makes it queue. The newer paper does not cite the older one.

**Verdict: not directly comparable**, for three named reasons (they measure different things, in different cell systems, and vary different variables), with a fourth condition unstated in the 2026 paper.

**The experiment that would settle it:** the 2019 paper's own MeCP2 cell-line series, with and without a demethylating agent, scoring both papers' measurements on every arm.

Nothing here says either paper is wrong. The full result, with quotes from both papers: [`results/FORK_RESULT.md`](results/FORK_RESULT.md).

## A match across fields

Consilience also looks for real structural matches between fields. One known example it confirms: the Gompertz growth law appears in both cancer biology and population ecology, identical once the symbols are renamed. Most formally correct matches are coincidences of form that mean nothing, so a match only counts after that kind of coincidence is ruled out.

## Licence

Copyright (c) 2026 Anuja Khatri. All rights reserved. See [`LICENSE`](LICENSE). Earlier versions were released under their stated licences; those releases are unchanged.

Built with an AI coding assistant under the direction of Anuja Khatri, who reviewed and confirmed each decision.

Part of [Consilience](https://theconsilience.io), a verifier for AI generated scientific claims. Contact: [anujakhatri.com](https://anujakhatri.com).
