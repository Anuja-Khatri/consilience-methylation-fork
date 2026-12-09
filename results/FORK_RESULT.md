# DNA methylation and RNA Pol II traffic in gene bodies: are two results in conflict?

## The two claims

**A. IGSR** (Saveliev, Holt, Seedat, Bentley, Weatherall, van der Schaar; arXiv 2605.29184v1, 2026). In HCT116 human colorectal carcinoma cells, removing DNA methylation increased Pol II pausing.

> "The experimental data revealed a significant increase in both the frequency and strength of Pol II pauses in the hypomethylated cells relative to DMSO-treated controls." (p.7)

Stated hypothesis: "DNA methylation in gene bodies acts to suppress transcriptional pausing." (p.7) Direction: more methylation, less pausing, faster elongation.

**B. Cholewa-Waclaw et al.** (PNAS 116(30):14995, 2019; open access PMC6660794). In LUHMES-derived human neurons, with MeCP2 varied from knockout to 11-fold overexpression at constant global methylation:

> "MeCP2 creates "roadblocks" in gene bodies that slow down elongating RNA polymerase II, leading to polymerase queueing." (Significance)

Direction: more methylation, read by more MeCP2, means more slowing and queueing.

On the surface the two point in opposite directions. The IGSR paper does not cite the 2019 paper and nowhere mentions MeCP2, slow sites, queueing or transport models. Anyone can check this by searching the public PDF, reference list included.

## Verdict: not directly comparable

The directions are opposite, which is the precondition for a disagreement. But the two claims cannot yet be placed in direct contradiction, for four named reasons:

1. **Different observable.** IGSR measures discrete pause events. The 2019 paper measures transcription output and infers continuous slowdown and queueing through a model. Neither measures the other's quantity, and neither states a bridge between them.
2. **Different system.** A colorectal carcinoma line against dopaminergic neurons.
3. **Different manipulated variable.** IGSR removes methylation and measures pausing. The 2019 paper holds methylation constant and varies MeCP2 level.
4. **A condition left unstated.** The 2019 direction requires MeCP2. The IGSR paper does not state MeCP2's status in HCT116, so the point most likely to resolve the tension is not reported.

**A likely resolution, stated as a hypothesis and not a verdict:** the 2019 effect runs through MeCP2, and a colorectal carcinoma line is a very different MeCP2 context from neurons, so both results may hold in their own regime.

## The experiment that would settle it

- **Design.** The 2019 paper's own LUHMES MeCP2 series, knockout through wild type to 11x overexpression, crossed with 5-azacytidine against DMSO. This holds the system fixed and varies MeCP2 level and methylation state in one place.
- **Measure on every arm:** eNET-seq pause frequency and strength (the IGSR observable), and RNA Pol II density and queueing profiles (the 2019 observable).
- **What decides it:** whether removing methylation increases pausing and slowing in a way that depends on MeCP2 level.
- **Predicted split.** If MeCP2 explains it, the 2019 direction holds where MeCP2 is high and the IGSR direction is strongest where MeCP2 is low or absent. If it is a real conflict, the direction stays the same across the MeCP2 series, and one of the two directions is wrong in the other's conditions.

## What this does not show

- Nothing here says either paper is wrong. It is a question between two literatures, not a correction.
- 5-azacytidine is not a clean single variable: it also perturbs RNA metabolism and genome integrity (DrugBank DB00928). The 2019 slowing and queueing are inferred from a model, not measured directly.
- The tension was first noticed by a person, with AI assistance. Consilience's part is the verdict and the named experiment.
