# 📐 Math for AI

Notes on the math behind language models, written in LaTeX. They start from basic notation and derive each rule step by step, with worked examples, common mistakes, and exercises with answers.

They are written for software developers who have not used math for a long time. You need only arithmetic and loops.

## 📚 Chapters

| # | Chapter | Topics |
|---|---|---|
| 1 | [From Exponents to Log Probabilities](chapters/01-exponents-to-log-probabilities.tex) | Functions, sums and products, exponent and logarithm rules, underflow, log probabilities, loss and perplexity |

More chapters will follow, on linear algebra, calculus, and probability and statistics.

An example of what chapter 1 explains: multiplying 500 probabilities of 0.1 gives exactly 0 in a 64-bit float, but the sum of their logarithms is easy to store.

$$
\ln \prod_{i=1}^{n} p_i = \sum_{i=1}^{n} \ln p_i
$$

## 🛠️ Build the PDF

You need [Tectonic](https://tectonic-typesetting.github.io/), Python 3 and `make`. On macOS, install Tectonic with Homebrew:

```sh
brew install tectonic
```

Then:

```sh
git clone https://github.com/manuelrojas19/math-for-ai.git
cd math-for-ai
make
```

The result is `main.pdf`. The first build needs an internet connection, because Tectonic downloads the LaTeX packages it uses.

`make clean` removes the PDF and the script outputs.

## 📁 Structure

| Path | Content |
|---|---|
| `main.tex` | The book: title, table of contents and list of chapters |
| `preamble.tex` | Packages, colors and the styles for definitions, examples and mistakes |
| `chapters/` | One file for each chapter |
| `code/` | Python scripts that check the numbers |

The code outputs in the PDF are not typed by hand. `make` runs each script in `code/` and includes its real output in the chapter.
