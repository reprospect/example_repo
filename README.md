# Trapezoidal-rule error study

## Scientific question

How quickly does the composite trapezoidal rule converge when it approximates

\[
\int_0^\pi \sin(x)\,dx = 2?
\]

## Project contents

- `quadrature.py` computes the approximation for several grid sizes and reports
  the absolute error.
- `docs/index.html` is a small project page that can optionally be published
  with GitHub Pages.

## Reproducing the calculation

The project uses only the Python standard library. From the project root, run:

```bash
python3 quadrature.py
```

## Current result

With 64 subintervals, the approximation is 1.99959839 and its absolute error is
approximately 4.02e-4. Doubling the number of subintervals from 32 to 64 reduces
the error by a factor of approximately four, consistent with second-order
convergence.

## Data provenance

This example uses no external data. Its reference value follows analytically
from the antiderivative of `sin(x)`.
