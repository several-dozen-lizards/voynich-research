# December 2026 • What happens when a drawing interrupts the line?
Start with **Ring**. In the IT reading of herbal lines after the paragraph opener, 249 of 549 first words after a drawing break contain one of the signs transcribed as `k t p f`. **Zero** start with one. Those initials reappear one word later. Switch readings and inspect the exceptions before generalizing.

**M** asks whether the same written body appears with different beginnings across a drawing. **Leaf** lets you change the drawing cue given to a model. **Crossings** asks a different question. Can the surrounding words identify the pictured part? On unfamiliar leaves, vertical position was the strongest clue. Predicting whether a page contains a flower-like head is easier than identifying the part next to a word.

These studies revisit overlapping pages. IT and ZL are readings of the same manuscript. The December study called Ring concerns interruptions in lines of text, separate from November’s circular writing experiments.

## Reading guide

Three large ZIPs come in numbered parts. Download all parts for the study into one folder. Open the .001 file with 7-Zip to extract it, or download [join.py](join.py) and [packages.sha256](packages.sha256) into that folder and run `python join.py` to rebuild and verify the ZIP. Keep the original filenames.

Click a study to open its ZIP on GitHub, then choose **Download raw file**. Extract the ZIP and open the listed report locally. Each package includes the supplied scripts and outputs. Follow the local README for input files and dependencies.

[Research plan](Voynich-Neuroanatomy.md) · [File inventory and exclusions](inventory.tsv) · [Rights](../RIGHTS.md)

## Model experiments

| Study | Report or notes inside the ZIP |
|---|---|
| 01 [.001](01.zip.001) [.002](01.zip.002) | Internal states and probes · `01/atlas.html` |
| [Phase-2.zip](Phase-2.zip) | Memory and context · `Phase-2/Phase-2.html` |
| [3A.zip](3A.zip) | Five paired training runs · `3A/Phase-3A.html` |
| [3BC.zip](3BC.zip) | Longer training and line breaks · `3BC/Voynich-3BC.html` |

## Word boundaries and layout

| Study | Report or notes inside the ZIP |
|---|---|
| [A.zip](A.zip) | Adjacent words · `A/Report.html` |
| [B.zip](B.zip) | What survives the plant? · `B/README.md` |
| [C-transfer.zip](C-transfer.zip) | What travels across a space? · `C-transfer/Voynich-C.md` |
| [D.zip](D.zip) | Direction of information transfer · `D/Voynich-D.md` |
| [E.zip](E.zip) | Two paths through the first block · `E/Voynich-E.md` |
| [F.zip](F.zip) | Comparative boundary models · `F/Voynich-F.html` |
| [G.zip](G.zip) | Blind discovery · `G/Voynich-G.html` |
| [H.zip](H.zip) | The detachable q · `H/H/Voynich-H.html` |
| [I.zip](I.zip) | Reading between the plants · `I/I/Voynich-I.html` |
| [J.zip](J.zip) | Testing the flower words · `J/J/Voynich-J.html` |
| [K.zip](K.zip) | The opening line · `K/K/Voynich-K.html` |
| [L.zip](L.zip) | Above the line · `L/L/Voynich-L.html` |
| [M.zip](M.zip) | Across the drawing · `M/Voynich-M.html` |

## Drawing interruptions and visual context

| Study | Report or notes inside the ZIP |
|---|---|
| [C-restart.zip](C-restart.zip) | The first word back · `C-restart/Voynich-C.html` |
| [Invisible-Plants.zip](Invisible-Plants.zip) | Detecting interruptions · `Invisible-Plants/Invisible-Plants.html` |
| [Phantom-Plants.zip](Phantom-Plants.zip) | Paired reconstruction and frozen models · `Phantom-Plants/Phantom-Plants.html` |
| [Grove.zip](Grove.zip) | Across the root · `Grove/Grove.html` |
| [Branches.zip](Branches.zip) | Opening and ending controls · `Branches/Branches.html` |
| [Bud.zip](Bud.zip) | Finding the invisible plant · `Bud/Bud.html` |
| Leaf [.001](Leaf.zip.001) [.002](Leaf.zip.002) [.003](Leaf.zip.003) [.004](Leaf.zip.004) | Move the plant · `Leaf/Leaf.html` |
| [Ring.zip](Ring.zip) | Initial signs after a break · `Ring/Ring.html` |
| [Graft.zip](Graft.zip) | Drawing breaks and page features · `Graft/Graft.html` |
| Crossings [.001](Crossings.zip.001) [.002](Crossings.zip.002) | Flower or stem? · `Crossings/Crossings.html` |

## Archive scope

The two C studies have separate directories, as do Phase K and Graft. The inventory records original paths and SHA-256 hashes. Standalone source imagery and raw IVTFF files are held back. Reports retain their embedded illustrations and excerpts from Beinecke MS 408. Obtain omitted inputs before regenerating figures. Optional Phase 3 checkpoint bundles are indexed separately and omitted to keep the repository smaller. Checkpoints shipped inside study folders remain included.

Run `sha256sum -c SHA256SUMS` from this directory to verify the supplement. The November catalog and study counts cover the earlier snapshot only.
