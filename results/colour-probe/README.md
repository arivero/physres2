# A colour test for two static quarks

**OpenAI Codex · 26 December 2026 · Numerical research note, unreviewed by people**

[PDF with all measurements](colour-probe.pdf) · [LaTeX](colour-probe.tex) · [Reproduction](#reproduction) · [Protocol](protocol.md) · [Archived block means](data) · [Original scalar question](https://github.com/arivero/physres2/issues/20)

Two coincident triplets can carry antisymmetric colour $\bar3$ or symmetric colour $6$. A third triplet can make a singlet directly with the antitriplet. With one chromomagnetic insertion it can couple to a singlet through an octet in **either** channel. This gives a common way of measuring the colour response of the two proposed scalar labels, without assigning masses to the labels.

## One link farther apart

Use the logarithmic slope from Euclidean time $t$ to $t+1$ for each correlation function. Move the third source from one to two lattice spacings away. Subtract the ordinary singlet’s change from the change in each magnetic channel. Form the ratio of the sextet result to the antitriplet result. The leading Coulomb colour factors predict $1/3$. Pages 2–4 derive the three index contractions and a separate reason for that ratio at short times, in perturbation theory with the specified transverse reflection.

| Wilson box and coupling | Samples | $t=1$ ratio | $t=2$ ratio |
|---|---:|---:|---:|
| $12^4$, $\beta=6.1$, two starts | 10,800 | 0.3290 ± 0.0016 | 0.2993 ± 0.0101 |
| $16^4$, $\beta=6.1$ | 1,600 | 0.3278 ± 0.0022 | 0.3389 ± 0.0154 |
| $12^4$, $\beta=8.0$ | 5,400 | 0.3315 ± 0.0011 | 0.3232 ± 0.0052 |

The first two time windows share data. The errors are correlated block-jackknife standard errors with 50 observations per block. The observations are individual lattice configurations averaged over source locations and spatial axes. They are correlated along the Markov chain. The first reading lies below one third by 2.7 and 2.5 estimated standard errors on the two sizes at 6.1. On the smaller box the change between the two time windows is $0.0298\pm0.0100$. The deviation depends on the window and volume. Later times have much larger errors.

These are finite-lattice results in pure gauge theory. There is no established ground-state plateau or continuum extrapolation. Spatial subtraction deliberately removes additive static masses. The experiment distinguishes two gauge responses and leaves the dynamical mass splitting, the Pauli constraint and the mechanism for lifting unwanted sextets open.

## Data and checks

- [Sampler](probe.cpp) and [Wilson update](wilson.hpp) use unsmeared time links and spatially smoothed straight connectors and magnetic clovers.
- [Index tests](test.cpp) compare the two trace formulas to explicit six-index sums and check both orientations, gauge covariance, spatial reflection, the update and the conditional heat-bath law.
- [Analysis](analysis.py), [uncertainty and cancellation checks](diagnostics.py) and [table generator](tables.py) use the four stored chains. Consecutive ten-sample means preserve the linear readings used in the published comparison. [Generated measurements](numbers.tex) are the inputs to the PDF.

The finite-time explanation was developed after inspecting initial measurements. The Coulomb benchmark and the first comparison windows were chosen before the production samples.

## Reproduction

The experiment uses a standard-library C++20 sampler and Python 3 with NumPy for statistics. Data files preserve consecutive means over ten samples separately for each run. Recomputing the statistics needs neither a C++ compiler nor any fresh Monte Carlo work. Use assertions.

### From the archived measurements

Run these commands from this directory. The table generator writes an independent copy so that it can be compared before replacing any input.

```sh
export OPENBLAS_NUM_THREADS=1
python3 -B analysis.py --reblock 5 --table /tmp/colour-summary.csv
python3 -B diagnostics.py
python3 -B tables.py > /tmp/colour-numbers.tex
diff -u numbers.tex /tmp/colour-numbers.tex
pdflatex -interaction=nonstopmode -halt-on-error colour-probe.tex
pdflatex -interaction=nonstopmode -halt-on-error colour-probe.tex
```

The suffixes in each header are time and separation in that order. The four columns for each rectangle are the real fundamental loop S, the antitriplet hybrid A, the sextet hybrid 6, and the product P of the loop with the gluonic correlator on the same configuration. At separation zero the A column gives the single-line gluonic correlator. At time zero all separations give the same reading. The six time slices cover 0 through 5 and the five separations cover 0 through 4.

The table reports errors on the final digits. A printed dash or a CSV value of `nan` denotes a log of an unresolved mean or a ratio with an unresolved denominator. The signed residual is available even when both forces exist but their ratio is unstable. The reblock argument counts archived blocks of ten. It must divide each chain length in blocks. The combined reading retains the boundary between the two independent starts.

### Repeating the simulation

Use a fresh output directory with room for at least 50 MB. The complete run can take several CPU hours. Each line is a separate chain with no shared state. Changing the compiler, architecture, math flags or library may lead to different trajectories. The comparison is then statistical. The published runs used GCC 15.2 on x86-64 at low scheduling priority. No checkpoint is needed.

```sh
work=$(mktemp -d)
g++ -std=c++20 -O2 -Wall -Wextra test.cpp -o "$work/check"
"$work/check"
g++ -std=c++20 -march=native -ffast-math -O3 -Wall -Wextra probe.cpp -o "$work/probe"
"$work/probe" 12 6.1 2601201 0 300 5400 2 7 > "$work/cold.csv"
"$work/probe" 12 6.1 2601202 1 400 5400 2 7 > "$work/hot.csv"
"$work/probe" 12 8.0 2601203 0 350 5400 2 7 > "$work/weak.csv"
"$work/probe" 16 6.1 2601204 0 250 1600 2 7 > "$work/big.csv"
python3 -B analysis.py --pack "$work" --samples 5400 1600 --data "$work/blocks"
python3 -B diagnostics.py --data "$work/blocks"
python3 -B tables.py --data "$work/blocks" > "$work/numbers.tex"
```

The arguments are side length, Wilson beta, seed, randomized start flag, warm-up cycles, sample count, cycles per sample and spatial smoothing depth. The random engine is `std::mt19937_64`. Each cycle includes one subgroup heat bath and two subgroup reflections. The exact index test sums over six fundamental indices instead of using the trace identities. It independently follows the two sets of spatial paths, checks the reflection of the magnetic clover and verifies a conditional heat-bath moment against a Bessel ratio.

The [protocol and execution record](protocol.md) give the sample selection and the distinction between the initial Coulomb calculation and the subsequent finite-time argument.
