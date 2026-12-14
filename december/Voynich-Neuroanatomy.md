# Voynich neuroanatomy
## Research checklist and implementation spec • v1

**Question.** Can the learned relationships among weights, internal states and causal effects distinguish writing processes on unfamiliar documents after accounting for ordinary text statistics?

**First milestone.** Produce an anatomy of the released checkpoint and answer one question about its behavior. Does changing a word's opening from ch to sh change the model's probability of qok at the next word boundary? Stop there for review before scaling. A negative answer is a useful result.

**Scope.** Proposed research plan. No experiments are marked complete. All budgets and thresholds below are proposed defaults. Keep exploratory findings separate from locked tests. Treat previously studied Voynich material as retrospective throughout.

| Work package | Requires | Deliverable |
|---|---|---|
| 0–1 • Checkpoint anatomy | Release only | Reproducible matrix and embedding atlas |
| 2 • Behavioral dissection | 0, plus transcription for corpus claims | Paired predictions and 16-head intervention map |
| 3 • Development | Training runner and data | Replicated learning trajectories |
| 4 • Controls | Verified runner | Matched model population |
| 5–6 • Representations and transfer | 3–4 | State graphs, circuit comparisons and transfer matrix |
| 7 • Blind evaluation | Locked controls and features | Decision on which distinctions travel to new sources |

## 0 / Preserve the specimen

- [ ] **0.1** Create a separate analysis project. Pin the [release](https://github.com/several-dozen-lizards/voynich-experimental) and [research archive](https://github.com/several-dozen-lizards/voynich-research) by commit. Record Python, PyTorch, hardware, precision, deterministic settings and all seeds. Leave the JNAIQ gateway and reference weights untouched.
- [ ] **0.2** Verify weights/model.pt SHA-256 against 9342df1f11f874676dc0dd3e8ba8409ca158d1e8474077aa42644302182b6651. Follow [server.py](https://github.com/several-dozen-lizards/voynich-experimental/blob/main/server.py) for CPU weights-only loading, vocabulary order, merges and strict state restoration. Run the release tests and seeded README example.
- [ ] **0.3** Confirm 3,189,035 parameters, four blocks, four 64-dimensional heads per block, residual width 256, feedforward width 1,024 and context 64. Check that the output uses the input embedding matrix and a separate bias. Save names, shapes, norms, vocabulary IDs and missing/nonfinite counts.
- [ ] **0.4** Build a transparent forward pass in evaluation mode. Capture residuals before and after attention and feedforward, pre-softmax scores, attention probabilities, per-head contributions before output bias, final normalized state and logits. Compare against the unmodified model on 32 fixed synthetic cases including lengths 1, 63 and 64, multiline text and truncated prompts. Test causality by changing future tokens.
- [ ] **0.5** Require float32 logits to agree within atol 1e-5 and rtol 1e-5, identical top choice except numerical ties, zero future influence within tolerance, and head contributions plus output bias to reconstruct attention output. Diagnose failures before interventions. Save fixture inputs and errors.

**Implementation detail.** Mirror [src/train.py](https://github.com/several-dozen-lizards/voynich-experimental/blob/main/src/train.py). The input is 16 times the sum of token and enabled event embeddings, plus absolute position. Disabling events leaves absolute position intact. Passing event ID zero still adds a learned vector. Preserve pre-norm, causal mask, residual paths and final LayerNorm. Use teacher-forced logits for measurements.

## 1 / Weight relationships and geometry

- [ ] **1.1** Export the token, event and absolute-position tables separately. For each, save norms, centered and uncentered Gram matrices, cosine similarities and nearest neighbors. Flag padding, unknown and unused events. Plot full matrices in vocabulary order and clustered order. Compare against frequency and empirical neighbor similarity once data are available.
- [ ] **1.2** For each block split packed Q/K/V weights along output rows into three 256×256 matrices, then four 64×256 heads each. Slice the output projection by matching input columns. For column vectors compute QᵀK/8 and OV per head. Save bias terms separately and check scores against actual activations including biases. Label embedding-only projections as approximations.
- [ ] **1.3** For Q, K, V, O, their products and both feedforward matrices save singular spectra, top-1 and top-10 energy shares, stable rank and effective rank. Use pᵢ = σᵢ² / Σσ², effective rank = exp(−Σpᵢ log pᵢ), stable rank = Σσ² / σ₁². Mark zero matrices undefined. Report nonzero condition numbers with an explicit numerical cutoff.
- [ ] **1.4** Compare corresponding matrices across all six layer pairs by relative Frobenius distance and top-eight subspace angles. Across seeds compare spectra and functional profiles. Reserve elementwise update comparisons for verified shared initializations. Test invariance to consistent head permutations.
- [ ] **1.5** Inspect ch/sh, cth/ckh/cph/cfh, ii/iii/iin/aiin and qo with k. Test whether substitution directions predict held-out contextual effects above frequency-matched random pairs. Repeat with raw characters and learned pieces, representing multicharacter strings by states after the full string in matched contexts.
- [ ] **1.6** Save atlas.html, spectra.csv, token_geometry.csv and head_products.npz. Include the full 16-head grid. Keep the strongest-looking plots exploratory.

**Important shortcut.** If the four blocks started identical, their final pairwise differences equal differences of their updates because the shared initial matrix cancels. This works without recovering step zero. Verify the original initialization path before interpreting it that way. A reconstructed seed alone cannot certify original weights.

## 2 / Does the model use the sh/ch relationship?

- [ ] **2.1** Retrieve ZL3b-n.txt from the [transcription catalog](https://www.voynich.nu/transcr.html) and verify SHA-256 bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc. Recover original cleaning, split, event alignment and vocabulary rules. Check [source issues](https://github.com/several-dozen-lizards/voynich-research/blob/main/LATEST.md) against the actual loader. Quarantine unresolved boundaries. Synthetic tests can proceed independently.
- [ ] **2.2** Reconstruct the [published metrics](https://github.com/several-dozen-lizards/voynich-experimental/blob/main/provenance/metrics.json) on the original split. Target 14,493 test tokens, zero unknown rate and 2.494259 bits/token within 0.001. If counts or loss disagree, report a new evaluation version and diagnose the discrepancy. Never silently claim replication.
- [ ] **2.3** Recover eligibility and denominators from the [association study](https://github.com/several-dozen-lizards/voynich-research/blob/main/research/sh-qok-retrospective-readjudication-v1/REPORT.md). Separately build counterfactual pairs differing only in sh/ch, with both bodies attested in training where possible. Hold preceding context, remaining word, space, position and event flags fixed. Exclude unavailable next words and uncertain boundaries. Count distinct bodies, pages and contexts by section. Label unattested substitutions separately.
- [ ] **2.4** Score the exact prefix qok at the following word start. For T2 verify the actual token IDs. If split as qo + k, add log₂ P(qo | context) and log₂ P(k | context, qo). Use the same context window policy for both variants. Score complete prefix probability, not generated samples. Check alternative token paths for other tokenizers.
- [ ] **2.5** Primary score D = mean paired log₂ probability under sh minus under ch. Also report probability-point differences and the two component terms. Show page-weighted and token-weighted estimates. Separate naturally observed rates from the artificial intervention. Use 2,000 paired folio bootstrap draws for descriptive 95% intervals and leave-one-folio-out sensitivity.
- [ ] **2.6** Disable each head's contribution before the output bias across the prefix, then repeat at the prediction position only. Measure D intact minus D ablated, held-out loss increase, next-space accuracy, repeated-word rate and matched unrelated prefix effects. Repeat with position-matched mean replacement. Include sham hooks and whole attention/MLP branch ablations.
- [ ] **2.7** Patch the intact sh activation into the matched ch pass and reverse it. Test opening, boundary and prediction positions separately. Require a reproducible shift in the expected direction beyond matched random patches before assigning a role. Check whether the effect is broad damage. If D is negligible, skip percentage recovery and report absolute effects.
- [ ] **2.8** Save pairs.csv, exclusions.csv, head_effects.csv and a one-page decision note. If support is sparse or the interval includes meaningful effects in both directions, label unresolved. Continue general anatomy even when this target fails.

## 3 / Train the developmental series

- [ ] **3.1** Locate the original lab runner. The standalone release supplies architecture and inference only. Recover optimizer schedule, sampler, masks, event timing, validation selection and preprocessing or label the rebuild a new protocol.
- [ ] **3.2** Reproduce the [short run](https://github.com/several-dozen-lizards/voynich-experimental/blob/main/provenance/config.json) first. Use seeds 1729, 1733, 1741, 1753, 1777, batch 32, context 64, AdamW, peak LR 0.002, warmup 8 steps, cosine decay, clipping 1.0, dropout 0.1 and weight decay 0.01. Validate at 24, 48, 72 and 96. Save actual step zero and compare initial layer hashes.
- [ ] **3.3** Run extended training separately with a declared 16-epoch schedule. Save nearest steps to 0, 0.1, 0.25, 0.5, 1, 1.43, 2, 4, 8 and 16 effective epochs plus best validation. Log actual nonpadding targets seen. A longer cosine schedule changes early learning. Keep the exact 96-step reference arm.
- [ ] **3.4** Repeat with cloned versus independently initialized blocks, event inputs on/off, T1 versus T2 and learned segmentation. Vary one factor at a time initially. For T1 keep boundaries explicit. Fit learned merges on training material only. Compare equal token budgets and equal source exposure separately.
- [ ] **3.5** Track update spectra, layer divergence, head roles, legal continuations, repetition, section prediction, D and train–validation gap. Measure usable context with 1/2/4/8/16/32/64-token attention masks at fixed absolute target positions. Compare suffix-only runs to expose position effects. Record earliest sustained improvement over matched baselines.
- [ ] **3.6** Benchmark one run including analysis, disk and peak memory before expansion. One float32 checkpoint is about 12.2 MiB before metadata. Keep full traces only for a fixed probe panel. Store summaries for the rest.

## 4 / Build the comparison population

- [ ] **4.1** Pilot five conditions on one readable source with five seeds each. Use original prose, a bijective symbol substitution, within-line word shuffle, a fitted character trigram generator and a local copy-with-mutation generator. Add five Voynich runs from phase 3. Total 30 models at one budget. Treat this as engineering feasibility only.
- [ ] **4.2** Perform an exact symmetry test before fitting a classifier. Consistently rename token IDs and permute embedding rows, output bias and labels. Mapped-back logits and loss must agree to numerical tolerance. A purported structural detector that separates these equivalent networks is detecting an implementation artifact.
- [ ] **4.3** Expand by source families. Start with multiple independent Latin herbals and medical recipes, comparable German and Italian writing, then Welsh, English, French, Hebrew, Arabic and Chinese where suitable. Pair diplomatic and normalized editions, translations and different subjects within language. Log date, genre, hand, editorial treatment, license and provenance.
- [ ] **4.4** Add calendars, astronomical tables, accounts, shorthand, mathematical, musical, alchemical, weaving and geomantic records. Use chess, code and chemical notation as modern controls. Keep original layout plus a documented serial reading. Separate real artifacts from synthetic analogues.
- [ ] **4.5** Transform each source independently using substitution, homophones, abbreviation, vowel deletion, syllable codes, position-dependent spelling, ligatures, nomenclators and mixtures. Keep all derivatives in the parent's split. Preserve keys, transformation logs and random seeds.
- [ ] **4.6** Generate independent symbols, order 1–5 Markov text, slot templates, copy/mutate text and table-driven text. Match length, vocabulary, frequency, word lengths and local transitions in increasingly stringent arms. Report residual mismatches. Fit generators only on the training split.
- [ ] **4.7** Build a known-state control. Simulate operation, material, quantity and condition. Serialize identical records in full, with unchanged fields omitted, and with state reset at each entry. Save latent states and legal transitions. Test whether the analysis recovers which fields persist. Include a local imitation matched on short transitions.
- [ ] **4.8** Compare whole Voynich, A/B, hands, sections and alternate readings. Downsample larger sets to common support. Keep corresponding folios together across transcriptions. Use word shuffles within lines, line shuffles within paragraphs and constrained local swaps. Record which properties each shuffle actually preserves.
- [ ] **4.9** Match preprocessing, alphabet size where feasible, training volume, context, architecture and evaluation units. Report bits per source character for comparable transcriptions and loss gain over each corpus's own baseline for different scripts. Never pool raw bits/token across tokenizers as a difficulty ranking.

**Scale decision.** Proceed beyond the pilot only if the symmetry test passes, independent runs reproduce at least one planted distinction and seed noise is quantified. If they fail, inspect data and instrumentation before expanding. One source cannot establish generalization.

## 5 / Compare activation geometry and dynamics

- [ ] **5.1** Freeze a probe battery covering openings, boundaries, completions, novel legal forms, repeats, near-repeats, violations, line/paragraph resets and returns after interference. Match frequency, length, position and baseline surprise. Target 100 examples per event per source where available. Record actual counts.
- [ ] **5.2** Capture pre/post-block states. For genuinely paired stimuli use linear CKA, SVCCA and orthogonal Procrustes fitted on separate alignment data. For unrelated scripts compare event-by-event distance matrices from matched categories. Never correlate arbitrary token rows. Check against shuffled pairings and within-source seed variation.
- [ ] **5.3** Estimate PCA variance dimensions at 90% and 95%, participation ratio, trajectory step size, turning angle and recurrence by lag. Match sample sizes. Separate within-word, cross-word and cross-line transitions. Include fixed-window and position-only controls.
- [ ] **5.4** Fit state clusters on training activations only. Try 4, 8, 16, 32, 64, 128 and 256 states. Estimate transitions and next-token distributions with smoothing. Compare held-out excess bits/token against the full model and matched n-grams. Plot complexity versus fidelity. Distinguish a clustering that reads the transformer at every step from a standalone automaton that updates from its own state and input.
- [ ] **5.5** Test persistent variables using controlled distractors, matched delays and reset cues. Decode known latent states on new sequences. Patch candidate directions and measure predicted changes. Compare with a parameter-budgeted LSTM using the same input representation. Log actual parameter counts.
- [ ] **5.6** Match heads across seeds by behavioral profiles on discovery probes and test on new probes. Allow unmatched heads. Attempt head transplants only with validated alignment, same-model restoration and random-head controls. Reserve sparse autoencoders and persistent homology for exploratory follow-up if simpler features replicate.

## 6 / Directed transfer

- [ ] **6.1** Start with four domains — Voynich, readable recipes, stateful records and local copying. Run all 12 off-diagonal directions plus independent within-domain source pairs. Prevent shared target passages and derivatives in pretraining.
- [ ] **6.2** Transfer the four blocks only first. Initialize target token table, output bias, event and absolute position tables and final norm identically across paired arms. Preserve tying. Reset optimizer. Compare scratch, random donor, generic pretrained and in-domain donors. Follow with frozen blocks, full tuning and individual block transfers.
- [ ] **6.3** Measure target validation loss at 0, 8, 16, 32, 64 and 96 adaptation steps with identical target batches. Primary gain is trapezoidal area under scratch loss minus transferred loss divided by 96. Positive values indicate faster adaptation. Record final held-out gain and negative transfer separately.
- [ ] **6.4** Plot source rows and target columns with seed and source uncertainty. Compare within a target before interpreting directionality. Normalize by target baseline difficulty and inspect source exposure and vocabulary effects.

## 7 / Can this tell us anything new?

- [ ] **7.1** Lock three separate prediction tasks — transformation family, state persistence and genuine source versus fitted imitation. Define labels from known construction history. Keep historical language/genre similarity descriptive unless there is independent coverage. Do not force Voynich into a closed list.
- [ ] **7.2** Baseline features include frequency spectrum, alphabet and vocabulary size, word lengths, conditional entropy, compression, n-gram loss, repetition, section mix and line statistics. Compare baseline alone, weights alone, activations alone, interventions alone and baseline plus neural features. Use regularized logistic regression first.
- [ ] **7.3** Split by independent source family before any feature selection. Keep editions, translations, all seeds, checkpoints and transformations of the same parent together. Hold out generator implementations too. Tune only in grouped inner folds. Blind final labels and exclude filenames and run IDs from features.
- [ ] **7.4** Primary endpoint is improvement in macro balanced accuracy over the text-only baseline on unseen sources. Average seed predictions per item. Use paired source-family bootstrap intervals and a label permutation test respecting the design. Correct across the three tasks with Holm at 0.05. Simulate power for a five-point gain before locking sample size.
- [ ] **7.5** Proposed promotion rule — at least five percentage points improvement, lower 95% bound above zero, corrected p below 0.05, above chance, and positive gain on a second source collection. Otherwise report uncertain or no incremental value as appropriate. If weights alone add nothing but interventions help, retain that distinction.
- [ ] **7.6** Check out-of-distribution behavior by withholding whole known families. Set an abstention threshold on those controls before projecting Voynich. Report nearest comparators, distances, stability across transcriptions and which simple confounds explain them. Allow “outside tested range.”
- [ ] **7.7** Write separate conclusions for the checkpoint, the population of models and the manuscript. A successful model intervention establishes a computation used by that model. Historical claims require predictions independently checkable against the artifact.

## Delivery contract

Each run gets a unique immutable directory. A resumed run must verify its input hashes. Failed runs retain their logs.

| File | Minimum contents |
|---|---|
| manifest.json | Code and data hashes, source family, split, transformations, tokenizer, seeds, architecture, environment, budget, exposure status |
| metrics.csv | Run, step, seen targets, split, loss, unknown rate, time, peak memory |
| anatomy.csv | Run, step, layer, head, matrix, metric, value, comparison baseline |
| interventions.csv | Pair ID, folio, arm, layer, head, position, log probabilities, loss delta, exclusion reason |
| decisions.md | Hypothesis, frozen primary outcome, support, uncertainty, failed checks, interpretation, next action |
| report.html | Linked tables, plots, controls, negative results and reproduction instructions |

**Suggested work order for a coding agent.** Implement 0 and 1 first. Return the reference hash, parity tests, tensor inventory, layer differences and atlas. Build 2 on synthetic fixtures while recovering the original corpus pipeline. Run the 30-model pilot before expanding. Keep every subsequent phase independently runnable. No changes to production JNAIQ, public uploads, or redistribution of source manuscripts are needed.

**Optional physical follow-up.** If copying or state persistence survives the blind controls, register words to image coordinates. Compare similarity by sequential distance versus physical proximity, especially across illustration gaps. Preserve text order in simulated reflows and match line widths, interruptions and paragraph boundaries. Ask whether the actual layout predicts residual similarity beyond those alternatives. The released model has no image coordinates, so this needs separate evidence.
