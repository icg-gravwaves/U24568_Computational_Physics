# LaTeX quick-start

This page is a quick reference for writing a physics report in LaTeX: enough to get started, and to come back to when you're writing coursework 2. It goes alongside the material for this session on Moodle.

## Why LaTeX?

In Word, you format the text as you type. In LaTeX, you write plain text with *commands* that describe the structure ("this is a section heading", "this is an equation", "put figure 2 here"), and LaTeX does the typesetting. That takes a little getting used to, but it means:

* equations look professional, and are quick to type once you know the commands;
* figures, tables, equations and references are numbered automatically, and cross-references update themselves;
* almost every physics paper and thesis is written in it, so it's a skill you'll keep using.

## Getting started: Overleaf

The easiest way to start is [Overleaf](https://www.overleaf.com), which runs in a web browser, so there's nothing to install. Make a free account, then **New Project → Blank Project**. You type on the left, press **Recompile**, and the PDF appears on the right. (You can also install LaTeX on your own computer, for example [TeX Live](https://tug.org/texlive/) or [MiKTeX](https://miktex.org/), but you don't need to.)

## A minimal report

Copy this into a new Overleaf project and recompile. Every part of it is explained below.

```latex
\documentclass[11pt]{article}

\usepackage{amsmath}     % better equations
\usepackage{graphicx}    % figures
\usepackage{booktabs}    % nicer tables
\usepackage{siunitx}     % numbers and units
\usepackage[margin=2.5cm]{geometry}

\title{Measuring the spring constant of a spring}
\author{A. Student}
\date{\today}

\begin{document}
\maketitle

\begin{abstract}
We measured the extension of a spring for eight masses, and fitted a straight
line to find the spring constant, $k = \SI{24.3 \pm 0.3}{N.m^{-1}}$.
\end{abstract}

\section{Introduction}
Hooke's law~\cite{hooke} says that the extension $x$ of a spring is proportional
to the force on it,
\begin{equation}
  mg = kx,
  \label{eq:hooke}
\end{equation}
where $k$ is the spring constant.

\section{Method}
Masses from \SI{0.05}{kg} to \SI{0.40}{kg} were hung from the spring, and the
extension measured with a ruler (Table~\ref{tab:data}).

\section{Results}
Figure~\ref{fig:fit} shows a straight-line fit to the data. From
Equation~\ref{eq:hooke}, the slope is $g/k$.

\begin{figure}[htbp]
  \centering
  \includegraphics[width=0.7\textwidth]{spring_fit.pdf}
  \caption{Extension of the spring against mass, with a least-squares
           straight-line fit.}
  \label{fig:fit}
\end{figure}

\section{Conclusions}
The spring constant is $k = \SI{24.3 \pm 0.3}{N.m^{-1}}$.

\begin{thebibliography}{9}
\bibitem{hooke} R.~Hooke, \emph{Lectures de Potentia Restitutiva} (1678).
\end{thebibliography}

\end{document}
```

A LaTeX document has two parts. The *preamble*, before `\begin{document}`, sets things up: the type of document, and the *packages* (extra features) it uses. The *body*, between `\begin{document}` and `\end{document}`, is the document itself. Anything after a `%` on a line is a comment, and is ignored.

## Text and structure

* Paragraphs are separated by a **blank line**. A single line break is ignored, so you can break lines wherever you like.
* `\section{...}`, `\subsection{...}` and `\subsubsection{...}` make numbered headings.
* `\emph{...}` for emphasis (italics), `\textbf{...}` for bold.
* Lists:

```latex
\begin{itemize}          % or enumerate, for a numbered list
  \item First point.
  \item Second point.
\end{itemize}
```

* These characters are special in LaTeX: `% $ & # _ { } ~ ^ \`. To print one in your text, put a backslash in front: `\%`, `\$`, `\&`, `\#`, `\_`. (This is the most common cause of errors: a `%` in "a 5% error" turns the rest of the line into a comment, and an `_` in a variable name like `sample_rate` only works inside maths.)

## Equations

Maths goes between dollar signs in a sentence (*inline*), or in an `equation` environment on its own line (*displayed*, and numbered):

```latex
The energy is $E = mc^2$, and the period of a pendulum is
\begin{equation}
  T = 2\pi \sqrt{\frac{L}{g}}.
  \label{eq:pendulum}
\end{equation}
```

| You want | You type |
|---|---|
| $x^2$, $x_i$, $x_{i+1}^{2}$ | `x^2`, `x_i`, `x_{i+1}^{2}` |
| $\frac{a}{b}$, $\sqrt{x}$ | `\frac{a}{b}`, `\sqrt{x}` |
| $\alpha, \beta, \omega, \Omega$ | `\alpha, \beta, \omega, \Omega` |
| $\sum_{i=1}^{N} x_i$, $\int_0^\infty f(x)\,dx$ | `\sum_{i=1}^{N} x_i`, `\int_0^\infty f(x)\,dx` |
| $\frac{dy}{dt}$, $\frac{\partial^2 u}{\partial x^2}$ | `\frac{dy}{dt}`, `\frac{\partial^2 u}{\partial x^2}` |
| $\sin\theta$, $\ln x$, $\exp(x)$ | `\sin\theta`, `\ln x`, `\exp(x)` |
| $a \times b$, $a \approx b$, $a \le b$, $\pm$ | `a \times b`, `a \approx b`, `a \le b`, `\pm` |
| $\left( \frac{a}{b} \right)$ (brackets that grow) | `\left( \frac{a}{b} \right)` |

You've been using this already: the maths in the Jupyter notebooks for this course is written in LaTeX. To see how any equation in a notebook was typed, double-click on the cell.

Several equations lined up at the `=` signs use `align` (from the `amsmath` package), with `&` before each `=` and `\\` at the end of each line:

```latex
\begin{align}
  \frac{dx}{dt} &= v, \\
  \frac{dv}{dt} &= -\omega^2 x.
\end{align}
```

**Units**: in maths, letters are italic, which is right for variables but wrong for units. The `siunitx` package handles numbers and units properly: `\SI{9.81}{m.s^{-2}}` gives 9.81 m s⁻², and `\SI{24.3 \pm 0.3}{N.m^{-1}}` gives a value with an uncertainty.

## Figures

Save your figures from Python as PDF files: they stay sharp at any size.

```python
plt.savefig("spring_fit.pdf", bbox_inches="tight")
```

Upload the file to your Overleaf project (the **Upload** button, top left), and include it with a `figure` environment, as in the example report. Things to know:

* `width=0.7\textwidth` sets the width to 70% of the width of the text.
* Every figure needs a `\caption`, which describes what it shows. Put the `\label` *after* the `\caption`, or the numbering goes wrong.
* LaTeX decides where to put figures ("floats"), so they may not appear exactly where you typed them. That's normal. Refer to them by number (`Figure~\ref{fig:fit}`), not as "the figure below". `[htbp]` lets LaTeX put the figure **h**ere, at the **t**op or **b**ottom of a page, or on a separate **p**age.
* Make the text in your plots big enough to read once the figure has been shrunk to fit the page.

## Tables

```latex
\begin{table}[htbp]
  \centering
  \caption{Extension of the spring for each mass.}
  \label{tab:data}
  \begin{tabular}{cc}
    \toprule
    Mass (kg) & Extension (m) \\
    \midrule
    0.05 & 0.0224 \\
    0.10 & 0.0414 \\
    0.15 & 0.0636 \\
    \bottomrule
  \end{tabular}
\end{table}
```

`{cc}` says there are two columns, both **c**entred (`l` and `r` for left and right). `&` separates the columns, and `\\` ends each row. `\toprule`, `\midrule` and `\bottomrule` come from the `booktabs` package. For tables, the caption usually goes *above*.

## Cross-references and citations

* Give anything numbered a `\label{...}`, and refer to it with `\ref{...}`. The `~` is a space that won't break across lines, so `Figure~\ref{fig:fit}` never splits "Figure" from its number. Prefixes like `fig:`, `eq:` and `tab:` aren't required, but help you keep track.
* For a short list of references, `thebibliography` (as in the example) is simplest: each `\bibitem{key}` is one reference, and `\cite{key}` in the text gives its number. For longer reports, look up BibTeX, which can make the list for you from a file of references.
* If a reference shows as **??**, recompile: LaTeX needs two passes to fill in the numbers.

## When it goes wrong

LaTeX error messages can be cryptic. On Overleaf, click the error to jump to the line it's on (or just before it). The usual culprits are:

| Error message | Likely cause |
|---|---|
| `Missing $ inserted` | `_` or `^` (or a maths command) used outside maths, for example `sample_rate` in normal text. Use `sample\_rate`, or put the maths in `$...$`. |
| `Undefined control sequence` | A typo in a command (`\fraq`), or a command from a package you haven't loaded. |
| `Missing } inserted`, `Runaway argument` | An opening `{` without a closing `}`. |
| `File 'x.pdf' not found` | The figure file hasn't been uploaded, or the name doesn't match exactly (it's case-sensitive). |
| Text after `%` disappears | `%` starts a comment: use `\%`. |
| `\begin{x} ended by \end{y}` | Environments must be closed in the reverse order to how they were opened. |

Recompile often: it's much easier to find an error in the last two lines you typed than in the last two pages.

## Exercise

Write a one-page report on the spring-constant measurement from notebook 1a_06 (Plotting):

1. In that notebook, make the plot of the data with error bars and the fitted line, and save it with `plt.savefig("spring_fit.pdf", bbox_inches="tight")`.
2. Start a new Overleaf project from the minimal report above, and upload your figure.
3. Add a table of the measurements (all eight of them), an equation for the straight line you fitted, and your result for $k$ with its uncertainty.
4. Check that every figure, table and equation is referred to by number in the text, and that the PDF compiles with no errors.

If you finish, try: putting two plots side by side (look up the `subcaption` package); writing the equations of the Euler method from lecture 5a using `align`; or making your reference list with BibTeX.
