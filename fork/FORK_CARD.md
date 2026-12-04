# Fork card: DNA methylation and RNA Pol II traffic in gene bodies

Built with Claude as a coding assistant, under my direction. No language model is used in the
verdict: the comparison is a deterministic script over typed fields (`compare.py` over `cards.json`).
Every typed field below was checked against the quoted sentence from its source paper. Nothing here
says either paper is wrong. The noticing of the tension was my own research, assisted by AI. What the
tool adds is
the auditable judgement on typed fields: comparable or not, and by which experiment it could be
settled.

## The two claims

**A. IGSR (Saveliev, Holt, Seedat, Bentley, Weatherall, van der Schaar; arXiv 2605.29184v1, 2026).**
In HCT116 human colorectal carcinoma cells, removing DNA methylation increased Pol II pausing.
> "The experimental data revealed a significant increase in both the frequency and strength of Pol
> II pauses in the hypomethylated cells relative to DMSO-treated controls." (p.7)

Stated hypothesis:
> "DNA methylation in gene bodies acts to suppress transcriptional pausing." (p.7)

Direction: more methylation, less pausing, faster elongation.

**B. Cholewa-Waclaw et al. (PNAS 116(30):14995, 2019; open access PMC6660794).** In LUHMES-derived
human neurons, with MeCP2 varied from knockout to 11-fold overexpression at constant global
methylation:
> "MeCP2 creates "roadblocks" in gene bodies that slow down elongating RNA polymerase II, leading to
> polymerase queueing." (Significance)

Direction: more methylation, read by more MeCP2, means more slowing and queueing.

On the surface these point in opposite directions. The IGSR paper does not cite the 2019 paper and
nowhere mentions MeCP2, slow sites, queueing or transport models (I searched the whole PDF, reference
list included). So the tension is real in the literature and has not been addressed in print. This is
checkable: anyone can run the same search on the public PDF.

## The typed comparison

Computed by `compare.py` over `cards.json`. Each dimension is read from the papers' own sentences.

| Dimension | IGSR | CW2019 | Result |
|---|---|---|---|
| observable class | discrete pause metrics (eNET-seq pause frequency and strength) | continuous slowdown and queueing, model-inferred; measured output is RNA-seq | mismatch (no stated measured bridge) |
| mediator status | unstated (no MeCP2 or mediator named) | MeCP2 necessary (R111G and R306C abolish the effect) | unstated, cannot confirm comparability |
| system class | human colorectal carcinoma, HCT116 | human LUHMES dopaminergic neurons | mismatch |
| region scope | gene bodies | gene bodies | match |
| evidence and variable | interventional-measured; methylation manipulated | model-inferred; MeCP2 level manipulated, methylation fixed | mismatch |
| relation direction | methylation reduces slowing | methylation increases slowing | opposite |

## Verdict: NOT COMPARABLE

The relation directions are opposite, which is the precondition for a disagreement. But the two claims
are not comparable on three load-bearing dimensions, and a fourth is unstated, so they cannot be
placed in direct contradiction. The named reasons:

1. **Different observable.** IGSR measures discrete pause events. The 2019 paper measures
   transcription output and infers continuous slowdown and queueing through a transport model. Neither
   measures the other's quantity, and neither states a measured bridge between them.
2. **Different system.** A colorectal carcinoma line versus dopaminergic neurons.
3. **Different manipulated variable and evidence type.** IGSR removes methylation and measures pausing.
   The 2019 paper holds methylation constant and varies MeCP2 level, and its slowing and queueing are
   a selected model, not a direct Pol II measurement.
4. **Unstated mediator in IGSR.** The 2019 direction strictly requires MeCP2. The IGSR paper does not
   state MeCP2's status in HCT116, so the dimension most likely to resolve the tension is simply not
   reported in one of the papers.

The likely resolution, stated as a hypothesis and not a verdict: the 2019 effect runs through MeCP2,
and a colorectal carcinoma line is a very different MeCP2 context from neurons, so the two results may
both hold in their own regime rather than contradict. The comparison does not assert this. It says the
claims are not yet comparable, and names what to vary.

A refusal with named reasons is the product here, not a failure.

## The decisive experiment (emitted under every verdict, fixed before the cards were drafted)

- **Design.** The 2019 paper's own LUHMES MeCP2 series, knockout through wild-type to 11x
  overexpression, crossed with 5-azacytidine versus DMSO. This holds the system fixed and varies both
  MeCP2 level and methylation state in one place.
- **Instrument.** Score both observables on every arm: eNET-seq pause frequency and strength (the IGSR
  observable), and RNA Pol II density and queueing profiles (the 2019 observable).
- **Discriminating observable.** Whether removing methylation increases pausing and slowing in a way
  that depends on MeCP2 level.
- **Predicted split.**
  - MeCP2-mediator resolution: the 2019 direction holds where MeCP2 is high; the IGSR direction is
    strongest where MeCP2 is low or absent. Both results correct in their own MeCP2 regime.
  - Genuine fork: the methylation-to-pausing direction is the same across the MeCP2 series, so the
    mediator does not explain the disagreement, and one of the two directions is wrong in the other's
    conditions.

## Honesty notes

- Each card field was checked against the paper's own sentence, quoted in `cards.json`. The
  scientific reading is my own, offered as a question between two literatures, not a correction.
- Nothing here claims either paper is wrong. 5-azacytidine is not a clean single-variable
  manipulation: it also perturbs RNA metabolism and genome integrity (DrugBank DB00928, secondary
  sources). The 2019 slowing and queueing are model-inferred, not directly measured. Both are recorded,
  not smoothed over.
- The tool did not notice the tension. It judged, on typed fields, that the two claims are not yet
  comparable, and named the experiment that would make them so.
- Built with AI assistance, disclosed. Method detail available on request.
