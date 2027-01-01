# CAD Portfolio

Three things I drew flat and then built in 3D: a bolted clamp, a crosshead from an engine and a hairdryer measured from a real one.

[![Checks](https://github.com/zaccesss/cad-portfolio/actions/workflows/checks.yml/badge.svg)](https://github.com/zaccesss/cad-portfolio/actions/workflows/checks.yml)
[![Release](https://img.shields.io/github/v/release/zaccesss/cad-portfolio?label=release)](https://github.com/zaccesss/cad-portfolio/releases/latest)
[![Licence: MIT](https://img.shields.io/badge/licence-MIT-green.svg)](LICENSE)

![The clamp pulled apart above its own drawing sheet: six bolts and washers at the top, then the cap, two brass bushes and the base](images/cover.webp)

The first two started from a printed drawing. The third started from a hairdryer and a ruler. Most of what I learned came from the parts that would not work the first time: a size the drawing left out, a shape I could not describe and threads that came out as a mess.

> [!NOTE]
> The flat drawings are my own, from AutoCAD. The 3D models are solids rebuilt from the sizes on them. Most CAD programs open one or both: [which file to open](docs/models.md#which-file-to-open). [What I had to choose myself](docs/models.md#what-the-drawings-do-not-say) is a list of its own.

## Turn one around

This is the base of the clamp. Drag it to see the two round seats, the six bolt holes and the dovetail groove underneath.

```stl
solid base
facet normal 0 0 1
outer loop
vertex -30 15 0
vertex -25 20 0
vertex -30 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.12 9.45 0
vertex -30 15 0
vertex -35 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.12 9.45 0
vertex -35 15 0
vertex -31.65 9.03 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.03 8.48 0
vertex -31.65 9.03 0
vertex -35 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.5 9.69 0
vertex -30 15 0
vertex -31.12 9.45 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 7.84 0
vertex -32.03 8.48 0
vertex -35 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 9.74 0
vertex -30 15 0
vertex -30.5 9.69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 7.16 0
vertex -32.22 7.84 0
vertex -35 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.18 9.59 0
vertex -30 15 0
vertex -29.83 9.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 0
vertex -25 20 0
vertex -30 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 0
vertex -30 15 0
vertex -29.18 9.59 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.14 8.77 0
vertex -25 20 0
vertex -28.6 9.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 8.16 0
vertex -25 20 0
vertex -28.14 8.77 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.75 7.5 0
vertex -25 20 0
vertex -27.85 8.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.12 -5.55 0
vertex -31.12 5.55 0
vertex -31.65 5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.12 -5.55 0
vertex -31.65 5.97 0
vertex -31.65 -5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.03 -6.52 0
vertex -31.65 5.97 0
vertex -32.03 6.52 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.03 -6.52 0
vertex -31.65 -5.97 0
vertex -31.65 5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.5 -5.31 0
vertex -30.5 5.31 0
vertex -31.12 5.55 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.5 -5.31 0
vertex -29.83 5.26 0
vertex -30.5 5.31 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30.5 -5.31 0
vertex -31.12 5.55 0
vertex -31.12 -5.55 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 -7.16 0
vertex -32.03 6.52 0
vertex -32.22 7.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 -7.16 0
vertex -32.03 -6.52 0
vertex -32.03 6.52 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 -5.26 0
vertex -29.83 5.26 0
vertex -30.5 -5.31 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.18 -5.41 0
vertex -29.83 5.26 0
vertex -29.83 -5.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.18 -5.41 0
vertex -29.18 5.41 0
vertex -29.83 5.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 0
vertex -28.6 5.74 0
vertex -29.18 5.41 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 0
vertex -29.18 5.41 0
vertex -29.18 -5.41 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.14 -6.23 0
vertex -28.6 5.74 0
vertex -28.6 -5.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.14 -6.23 0
vertex -28.14 6.23 0
vertex -28.6 5.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 -6.84 0
vertex -28.14 6.23 0
vertex -28.14 -6.23 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 -6.84 0
vertex -27.85 6.84 0
vertex -28.14 6.23 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -32.22 -7.16 0
vertex -32.22 7.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -32.22 -7.84 0
vertex -32.22 -7.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -32.03 -8.48 0
vertex -32.22 -7.84 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -31.65 -9.03 0
vertex -32.03 -8.48 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -31.12 -9.45 0
vertex -31.65 -9.03 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 0
vertex -32.22 7.16 0
vertex -35 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30 -15 0
vertex -31.12 -9.45 0
vertex -35 -15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30 -15 0
vertex -30.5 -9.69 0
vertex -31.12 -9.45 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30 -15 0
vertex -29.83 -9.74 0
vertex -30.5 -9.69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30 -15 0
vertex -29.18 -9.59 0
vertex -29.83 -9.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -30 -15 0
vertex -28.6 -9.26 0
vertex -29.18 -9.59 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 -20 0
vertex -30 -15 0
vertex -30 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 -20 0
vertex -28.14 -8.77 0
vertex -28.6 -9.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 -20 0
vertex -28.6 -9.26 0
vertex -30 -15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 -20 0
vertex -27.85 -8.16 0
vertex -28.14 -8.77 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 -20 0
vertex -27.75 -7.5 0
vertex -27.85 -8.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 20 0
vertex -27.75 -7.5 0
vertex -25 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 20 0
vertex -27.85 -6.84 0
vertex -27.75 -7.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -25 20 0
vertex -27.75 7.5 0
vertex -27.85 -6.84 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.75 7.5 0
vertex -27.85 6.84 0
vertex -27.85 -6.84 0
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -35 -15 0
vertex -35 15 -10
vertex -35 -15 -10
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -35 -15 0
vertex -35 15 0
vertex -35 15 -10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -17.5 15 -12.5
vertex -7.5 15 -12.5
vertex -7.5 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -20.74 15 -12.07
vertex -17.5 15 -12.5
vertex -26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -23.75 15 -10.83
vertex -20.74 15 -12.07
vertex -26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -26.34 15 -8.84
vertex -23.75 15 -10.83
vertex -26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -45 15 -25
vertex -26 15 -20
vertex -22.5 15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 15 -10
vertex -28.33 15 -6.25
vertex -26.34 15 -8.84
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 15 -10
vertex -26 15 -20
vertex -45 15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 15 -10
vertex -26.34 15 -8.84
vertex -26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -29.57 15 -3.24
vertex -28.33 15 -6.25
vertex -35 15 -10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -45 15 -12.5
vertex -35 15 -10
vertex -45 15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -42.5 15 -10
vertex -35 15 -10
vertex -45 15 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 15 0
vertex -30 15 0
vertex -29.57 15 -3.24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -35 15 0
vertex -29.57 15 -3.24
vertex -35 15 -10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7.5 15 -20
vertex -26 15 -20
vertex -17.5 15 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -17.5 -15 -12.5
vertex -7.5 -15 -20
vertex -7.5 -15 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -20.74 -15 -12.07
vertex -26 -15 -20
vertex -17.5 -15 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -23.75 -15 -10.83
vertex -26 -15 -20
vertex -20.74 -15 -12.07
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.34 -15 -8.84
vertex -26 -15 -20
vertex -23.75 -15 -10.83
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45 -15 -25
vertex -22.5 -15 -25
vertex -26 -15 -20
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35 -15 -10
vertex -26.34 -15 -8.84
vertex -28.33 -15 -6.25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35 -15 -10
vertex -45 -15 -25
vertex -26 -15 -20
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35 -15 -10
vertex -26 -15 -20
vertex -26.34 -15 -8.84
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.57 -15 -3.24
vertex -35 -15 -10
vertex -28.33 -15 -6.25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -45 -15 -12.5
vertex -45 -15 -25
vertex -35 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -42.5 -15 -10
vertex -45 -15 -12.5
vertex -35 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35 -15 0
vertex -29.57 -15 -3.24
vertex -30 -15 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -35 -15 0
vertex -35 -15 -10
vertex -29.57 -15 -3.24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -7.5 -15 -20
vertex -17.5 -15 -12.5
vertex -26 -15 -20
endloop
endfacet
facet normal -0.99 0 -0.13
outer loop
vertex -29.57 15 -3.24
vertex -30 20 0
vertex -29.57 20 -3.24
endloop
endfacet
facet normal -0.99 0 -0.13
outer loop
vertex -29.57 15 -3.24
vertex -30 15 0
vertex -30 20 0
endloop
endfacet
facet normal -0.92 0 -0.38
outer loop
vertex -28.33 15 -6.25
vertex -29.57 20 -3.24
vertex -28.33 20 -6.25
endloop
endfacet
facet normal -0.92 0 -0.38
outer loop
vertex -28.33 15 -6.25
vertex -29.57 15 -3.24
vertex -29.57 20 -3.24
endloop
endfacet
facet normal -0.79 0 -0.61
outer loop
vertex -26.34 15 -8.84
vertex -28.33 20 -6.25
vertex -26.34 20 -8.84
endloop
endfacet
facet normal -0.79 0 -0.61
outer loop
vertex -26.34 15 -8.84
vertex -28.33 15 -6.25
vertex -28.33 20 -6.25
endloop
endfacet
facet normal -0.61 0 -0.79
outer loop
vertex -23.75 15 -10.83
vertex -26.34 20 -8.84
vertex -23.75 20 -10.83
endloop
endfacet
facet normal -0.61 0 -0.79
outer loop
vertex -23.75 15 -10.83
vertex -26.34 15 -8.84
vertex -26.34 20 -8.84
endloop
endfacet
facet normal -0.38 0 -0.92
outer loop
vertex -20.74 15 -12.07
vertex -23.75 20 -10.83
vertex -20.74 20 -12.07
endloop
endfacet
facet normal -0.38 0 -0.92
outer loop
vertex -20.74 15 -12.07
vertex -23.75 15 -10.83
vertex -23.75 20 -10.83
endloop
endfacet
facet normal -0.13 0 -0.99
outer loop
vertex -17.5 15 -12.5
vertex -20.74 20 -12.07
vertex -17.5 20 -12.5
endloop
endfacet
facet normal -0.13 0 -0.99
outer loop
vertex -17.5 15 -12.5
vertex -20.74 15 -12.07
vertex -20.74 20 -12.07
endloop
endfacet
facet normal -0.99 0 -0.13
outer loop
vertex -30 -20 0
vertex -30 -15 0
vertex -29.57 -15 -3.24
endloop
endfacet
facet normal -0.92 0 -0.38
outer loop
vertex -29.57 -20 -3.24
vertex -29.57 -15 -3.24
vertex -28.33 -15 -6.25
endloop
endfacet
facet normal -0.99 0 -0.13
outer loop
vertex -29.57 -20 -3.24
vertex -30 -20 0
vertex -29.57 -15 -3.24
endloop
endfacet
facet normal -0.79 0 -0.61
outer loop
vertex -28.33 -20 -6.25
vertex -28.33 -15 -6.25
vertex -26.34 -15 -8.84
endloop
endfacet
facet normal -0.92 0 -0.38
outer loop
vertex -28.33 -20 -6.25
vertex -29.57 -20 -3.24
vertex -28.33 -15 -6.25
endloop
endfacet
facet normal -0.61 0 -0.79
outer loop
vertex -26.34 -20 -8.84
vertex -26.34 -15 -8.84
vertex -23.75 -15 -10.83
endloop
endfacet
facet normal -0.79 0 -0.61
outer loop
vertex -26.34 -20 -8.84
vertex -28.33 -20 -6.25
vertex -26.34 -15 -8.84
endloop
endfacet
facet normal -0.38 0 -0.92
outer loop
vertex -23.75 -20 -10.83
vertex -23.75 -15 -10.83
vertex -20.74 -15 -12.07
endloop
endfacet
facet normal -0.61 0 -0.79
outer loop
vertex -23.75 -20 -10.83
vertex -26.34 -20 -8.84
vertex -23.75 -15 -10.83
endloop
endfacet
facet normal -0.13 0 -0.99
outer loop
vertex -20.74 -20 -12.07
vertex -20.74 -15 -12.07
vertex -17.5 -15 -12.5
endloop
endfacet
facet normal -0.38 0 -0.92
outer loop
vertex -20.74 -20 -12.07
vertex -23.75 -20 -10.83
vertex -20.74 -15 -12.07
endloop
endfacet
facet normal -0.13 0 -0.99
outer loop
vertex -17.5 -20 -12.5
vertex -20.74 -20 -12.07
vertex -17.5 -15 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 22.41 20 -5.67
vertex 26.34 20 -8.84
vertex 23.75 20 -10.83
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 23.81 20 -4.05
vertex 28.33 20 -6.25
vertex 26.34 20 -8.84
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 23.81 20 -4.05
vertex 26.34 20 -8.84
vertex 22.41 20 -5.67
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 20.62 20 -6.82
vertex 23.75 20 -10.83
vertex 20.74 20 -12.07
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 20.62 20 -6.82
vertex 22.41 20 -5.67
vertex 23.75 20 -10.83
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 24.7 20 -2.11
vertex 29.57 20 -3.24
vertex 28.33 20 -6.25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 24.7 20 -2.11
vertex 28.33 20 -6.25
vertex 23.81 20 -4.05
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 18.57 20 -7.42
vertex 20.74 20 -12.07
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 18.57 20 -7.42
vertex 20.62 20 -6.82
vertex 20.74 20 -12.07
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 25 20 0
vertex 30 20 0
vertex 29.57 20 -3.24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 25 20 0
vertex 29.57 20 -3.24
vertex 24.7 20 -2.11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 16.43 20 -7.42
vertex 18.57 20 -7.42
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 14.38 20 -6.82
vertex 16.43 20 -7.42
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7.5 20 -12.5
vertex 14.38 20 -6.82
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 12.59 20 -5.67
vertex 14.38 20 -6.82
vertex 7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 11.19 20 -4.05
vertex 12.59 20 -5.67
vertex 7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 10.3 20 -2.11
vertex 11.19 20 -4.05
vertex 7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7.5 20 -12.5
vertex 7.5 20 -12.5
vertex 7.5 20 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -7.5 20 -12.5
vertex 7.5 20 -20
vertex -7.5 20 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -11.19 20 -4.05
vertex -7.5 20 -12.5
vertex -12.59 20 -5.67
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -14.38 20 -6.82
vertex -7.5 20 -12.5
vertex -17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -14.38 20 -6.82
vertex -12.59 20 -5.67
vertex -7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.3 20 -2.11
vertex 10 20 0
vertex 10.3 20 -2.11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.3 20 -2.11
vertex 7.5 20 -12.5
vertex -7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.3 20 -2.11
vertex 10.3 20 -2.11
vertex 7.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10.3 20 -2.11
vertex -7.5 20 -12.5
vertex -11.19 20 -4.05
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -16.43 20 -7.42
vertex -14.38 20 -6.82
vertex -17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -10 20 0
vertex 10 20 0
vertex -10.3 20 -2.11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -18.57 20 -7.42
vertex -17.5 20 -12.5
vertex -20.74 20 -12.07
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -18.57 20 -7.42
vertex -16.43 20 -7.42
vertex -17.5 20 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -20.62 20 -6.82
vertex -18.57 20 -7.42
vertex -20.74 20 -12.07
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -20.62 20 -6.82
vertex -20.74 20 -12.07
vertex -23.75 20 -10.83
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -22.41 20 -5.67
vertex -20.62 20 -6.82
vertex -23.75 20 -10.83
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -26.34 20 -8.84
vertex -22.41 20 -5.67
vertex -23.75 20 -10.83
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -23.81 20 -4.05
vertex -22.41 20 -5.67
vertex -26.34 20 -8.84
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -28.33 20 -6.25
vertex -23.81 20 -4.05
vertex -26.34 20 -8.84
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -24.7 20 -2.11
vertex -23.81 20 -4.05
vertex -28.33 20 -6.25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -29.57 20 -3.24
vertex -24.7 20 -2.11
vertex -28.33 20 -6.25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -29.57 20 -3.24
vertex -25 20 0
vertex -24.7 20 -2.11
endloop
endfacet
facet normal 0 1 0
outer loop
vertex -30 20 0
vertex -25 20 0
vertex -29.57 20 -3.24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 22.41 -20 -5.67
vertex 23.75 -20 -10.83
vertex 26.34 -20 -8.84
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 23.81 -20 -4.05
vertex 26.34 -20 -8.84
vertex 28.33 -20 -6.25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 23.81 -20 -4.05
vertex 22.41 -20 -5.67
vertex 26.34 -20 -8.84
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 20.62 -20 -6.82
vertex 20.74 -20 -12.07
vertex 23.75 -20 -10.83
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 20.62 -20 -6.82
vertex 23.75 -20 -10.83
vertex 22.41 -20 -5.67
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 24.7 -20 -2.11
vertex 28.33 -20 -6.25
vertex 29.57 -20 -3.24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 24.7 -20 -2.11
vertex 23.81 -20 -4.05
vertex 28.33 -20 -6.25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 18.57 -20 -7.42
vertex 17.5 -20 -12.5
vertex 20.74 -20 -12.07
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 18.57 -20 -7.42
vertex 20.74 -20 -12.07
vertex 20.62 -20 -6.82
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25 -20 0
vertex 29.57 -20 -3.24
vertex 30 -20 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 25 -20 0
vertex 24.7 -20 -2.11
vertex 29.57 -20 -3.24
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 16.43 -20 -7.42
vertex 17.5 -20 -12.5
vertex 18.57 -20 -7.42
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 14.38 -20 -6.82
vertex 17.5 -20 -12.5
vertex 16.43 -20 -7.42
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 7.5 -20 -12.5
vertex 17.5 -20 -12.5
vertex 14.38 -20 -6.82
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 12.59 -20 -5.67
vertex 7.5 -20 -12.5
vertex 14.38 -20 -6.82
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 11.19 -20 -4.05
vertex 7.5 -20 -12.5
vertex 12.59 -20 -5.67
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 10.3 -20 -2.11
vertex 7.5 -20 -12.5
vertex 11.19 -20 -4.05
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -7.5 -20 -12.5
vertex 7.5 -20 -20
vertex 7.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -7.5 -20 -12.5
vertex -7.5 -20 -20
vertex 7.5 -20 -20
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -11.19 -20 -4.05
vertex -12.59 -20 -5.67
vertex -7.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -14.38 -20 -6.82
vertex -17.5 -20 -12.5
vertex -7.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -14.38 -20 -6.82
vertex -7.5 -20 -12.5
vertex -12.59 -20 -5.67
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10.3 -20 -2.11
vertex -7.5 -20 -12.5
vertex 7.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10.3 -20 -2.11
vertex 7.5 -20 -12.5
vertex 10.3 -20 -2.11
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10.3 -20 -2.11
vertex -11.19 -20 -4.05
vertex -7.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -16.43 -20 -7.42
vertex -17.5 -20 -12.5
vertex -14.38 -20 -6.82
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10 -20 0
vertex 10.3 -20 -2.11
vertex 10 -20 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -10 -20 0
vertex -10.3 -20 -2.11
vertex 10.3 -20 -2.11
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -18.57 -20 -7.42
vertex -20.74 -20 -12.07
vertex -17.5 -20 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -18.57 -20 -7.42
vertex -17.5 -20 -12.5
vertex -16.43 -20 -7.42
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -20.62 -20 -6.82
vertex -20.74 -20 -12.07
vertex -18.57 -20 -7.42
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -20.62 -20 -6.82
vertex -23.75 -20 -10.83
vertex -20.74 -20 -12.07
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -22.41 -20 -5.67
vertex -23.75 -20 -10.83
vertex -20.62 -20 -6.82
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -26.34 -20 -8.84
vertex -23.75 -20 -10.83
vertex -22.41 -20 -5.67
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -23.81 -20 -4.05
vertex -26.34 -20 -8.84
vertex -22.41 -20 -5.67
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -28.33 -20 -6.25
vertex -26.34 -20 -8.84
vertex -23.81 -20 -4.05
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -24.7 -20 -2.11
vertex -28.33 -20 -6.25
vertex -23.81 -20 -4.05
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.57 -20 -3.24
vertex -28.33 -20 -6.25
vertex -24.7 -20 -2.11
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -29.57 -20 -3.24
vertex -24.7 -20 -2.11
vertex -25 -20 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex -30 -20 0
vertex -29.57 -20 -3.24
vertex -25 -20 0
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -24.7 -20 -2.11
vertex -25 20 0
vertex -25 -20 0
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex -24.7 -20 -2.11
vertex -24.7 20 -2.11
vertex -25 20 0
endloop
endfacet
facet normal 0.91 0 0.42
outer loop
vertex -24.7 -20 -2.11
vertex -23.81 20 -4.05
vertex -24.7 20 -2.11
endloop
endfacet
facet normal 0.91 0 0.42
outer loop
vertex -23.81 -20 -4.05
vertex -23.81 20 -4.05
vertex -24.7 -20 -2.11
endloop
endfacet
facet normal 0.76 0 0.65
outer loop
vertex -22.41 -20 -5.67
vertex -22.41 20 -5.67
vertex -23.81 20 -4.05
endloop
endfacet
facet normal 0.54 0 0.84
outer loop
vertex -22.41 -20 -5.67
vertex -20.62 20 -6.82
vertex -22.41 20 -5.67
endloop
endfacet
facet normal 0.76 0 0.65
outer loop
vertex -22.41 -20 -5.67
vertex -23.81 20 -4.05
vertex -23.81 -20 -4.05
endloop
endfacet
facet normal 0.54 0 0.84
outer loop
vertex -20.62 -20 -6.82
vertex -20.62 20 -6.82
vertex -22.41 -20 -5.67
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex -18.57 -20 -7.42
vertex -18.57 20 -7.42
vertex -20.62 20 -6.82
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex -18.57 -20 -7.42
vertex -20.62 20 -6.82
vertex -20.62 -20 -6.82
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.43 -20 -7.42
vertex -16.43 20 -7.42
vertex -18.57 20 -7.42
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -16.43 -20 -7.42
vertex -18.57 20 -7.42
vertex -18.57 -20 -7.42
endloop
endfacet
facet normal -0.28 0 0.96
outer loop
vertex -14.38 -20 -6.82
vertex -14.38 20 -6.82
vertex -16.43 20 -7.42
endloop
endfacet
facet normal -0.28 0 0.96
outer loop
vertex -14.38 -20 -6.82
vertex -16.43 20 -7.42
vertex -16.43 -20 -7.42
endloop
endfacet
facet normal -0.54 0 0.84
outer loop
vertex -12.59 -20 -5.67
vertex -12.59 20 -5.67
vertex -14.38 20 -6.82
endloop
endfacet
facet normal -0.54 0 0.84
outer loop
vertex -12.59 -20 -5.67
vertex -14.38 20 -6.82
vertex -14.38 -20 -6.82
endloop
endfacet
facet normal -0.76 0 0.65
outer loop
vertex -11.19 -20 -4.05
vertex -11.19 20 -4.05
vertex -12.59 20 -5.67
endloop
endfacet
facet normal -0.76 0 0.65
outer loop
vertex -11.19 -20 -4.05
vertex -12.59 20 -5.67
vertex -12.59 -20 -5.67
endloop
endfacet
facet normal -0.91 0 0.42
outer loop
vertex -10.3 -20 -2.11
vertex -10.3 20 -2.11
vertex -11.19 20 -4.05
endloop
endfacet
facet normal -0.91 0 0.42
outer loop
vertex -10.3 -20 -2.11
vertex -11.19 20 -4.05
vertex -11.19 -20 -4.05
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex -10 -20 0
vertex -10 20 0
vertex -10.3 20 -2.11
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex -10 -20 0
vertex -10.3 20 -2.11
vertex -10.3 -20 -2.11
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex -27.75 7.5 0
vertex -27.85 8.16 -15
vertex -27.75 7.5 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex -27.85 8.16 0
vertex -28.14 8.77 -15
vertex -27.85 8.16 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex -27.85 8.16 0
vertex -27.85 8.16 -15
vertex -27.75 7.5 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex -28.14 8.77 0
vertex -28.14 8.77 -15
vertex -27.85 8.16 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex -28.6 9.26 0
vertex -28.6 9.26 -15
vertex -28.14 8.77 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex -28.6 9.26 0
vertex -29.18 9.59 -15
vertex -28.6 9.26 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex -28.6 9.26 0
vertex -28.14 8.77 -15
vertex -28.14 8.77 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex -29.18 9.59 0
vertex -29.18 9.59 -15
vertex -28.6 9.26 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex -29.83 9.74 0
vertex -29.83 9.74 -15
vertex -29.18 9.59 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -29.83 9.74 0
vertex -30.5 9.69 -15
vertex -29.83 9.74 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex -29.83 9.74 0
vertex -29.18 9.59 -15
vertex -29.18 9.59 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -30.5 9.69 0
vertex -31.12 9.45 -15
vertex -30.5 9.69 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -30.5 9.69 0
vertex -30.5 9.69 -15
vertex -29.83 9.74 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -31.12 9.45 0
vertex -31.65 9.03 -15
vertex -31.12 9.45 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -31.12 9.45 0
vertex -31.12 9.45 -15
vertex -30.5 9.69 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -31.65 9.03 0
vertex -31.65 9.03 -15
vertex -31.12 9.45 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -32.03 8.48 0
vertex -32.03 8.48 -15
vertex -31.65 9.03 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -32.03 8.48 0
vertex -32.22 7.84 -15
vertex -32.03 8.48 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -32.03 8.48 0
vertex -31.65 9.03 -15
vertex -31.65 9.03 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -32.22 7.84 0
vertex -32.22 7.16 -15
vertex -32.22 7.84 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -32.22 7.84 0
vertex -32.22 7.84 -15
vertex -32.03 8.48 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -32.22 7.16 0
vertex -32.03 6.52 -15
vertex -32.22 7.16 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -32.22 7.16 0
vertex -32.22 7.16 -15
vertex -32.22 7.84 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -32.03 6.52 0
vertex -31.65 5.97 -15
vertex -32.03 6.52 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -32.03 6.52 0
vertex -32.03 6.52 -15
vertex -32.22 7.16 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -31.65 5.97 0
vertex -31.65 5.97 -15
vertex -32.03 6.52 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -31.12 5.55 0
vertex -31.65 5.97 -15
vertex -31.65 5.97 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -31.12 5.55 0
vertex -31.12 5.55 -15
vertex -31.65 5.97 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -31.12 5.55 0
vertex -30.5 5.31 -15
vertex -31.12 5.55 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -30.5 5.31 0
vertex -30.5 5.31 -15
vertex -31.12 5.55 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex -29.83 5.26 0
vertex -30.5 5.31 -15
vertex -30.5 5.31 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex -29.83 5.26 0
vertex -29.83 5.26 -15
vertex -30.5 5.31 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex -29.18 5.41 0
vertex -29.83 5.26 -15
vertex -29.83 5.26 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex -29.18 5.41 0
vertex -29.18 5.41 -15
vertex -29.83 5.26 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex -28.6 5.74 0
vertex -29.18 5.41 -15
vertex -29.18 5.41 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex -28.6 5.74 0
vertex -28.6 5.74 -15
vertex -29.18 5.41 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex -28.14 6.23 0
vertex -28.6 5.74 -15
vertex -28.6 5.74 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex -28.14 6.23 0
vertex -28.14 6.23 -15
vertex -28.6 5.74 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex -27.85 6.84 0
vertex -28.14 6.23 -15
vertex -28.14 6.23 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex -27.85 6.84 0
vertex -27.85 6.84 -15
vertex -28.14 6.23 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex -27.85 6.84 0
vertex -27.75 7.5 -15
vertex -27.85 6.84 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex -27.75 7.5 0
vertex -27.75 7.5 -15
vertex -27.85 6.84 0
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex -27.75 -7.5 0
vertex -27.85 -6.84 -15
vertex -27.75 -7.5 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex -27.85 -6.84 0
vertex -28.14 -6.23 -15
vertex -27.85 -6.84 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex -27.85 -6.84 0
vertex -27.85 -6.84 -15
vertex -27.75 -7.5 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex -28.14 -6.23 0
vertex -28.14 -6.23 -15
vertex -27.85 -6.84 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex -28.6 -5.74 0
vertex -28.6 -5.74 -15
vertex -28.14 -6.23 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex -28.6 -5.74 0
vertex -29.18 -5.41 -15
vertex -28.6 -5.74 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex -28.6 -5.74 0
vertex -28.14 -6.23 -15
vertex -28.14 -6.23 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex -29.18 -5.41 0
vertex -29.18 -5.41 -15
vertex -28.6 -5.74 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex -29.83 -5.26 0
vertex -29.83 -5.26 -15
vertex -29.18 -5.41 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -29.83 -5.26 0
vertex -30.5 -5.31 -15
vertex -29.83 -5.26 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex -29.83 -5.26 0
vertex -29.18 -5.41 -15
vertex -29.18 -5.41 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -30.5 -5.31 0
vertex -31.12 -5.55 -15
vertex -30.5 -5.31 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -30.5 -5.31 0
vertex -30.5 -5.31 -15
vertex -29.83 -5.26 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -31.12 -5.55 0
vertex -31.65 -5.97 -15
vertex -31.12 -5.55 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -31.12 -5.55 0
vertex -31.12 -5.55 -15
vertex -30.5 -5.31 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -31.65 -5.97 0
vertex -31.65 -5.97 -15
vertex -31.12 -5.55 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -32.03 -6.52 0
vertex -32.03 -6.52 -15
vertex -31.65 -5.97 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -32.03 -6.52 0
vertex -32.22 -7.16 -15
vertex -32.03 -6.52 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -32.03 -6.52 0
vertex -31.65 -5.97 -15
vertex -31.65 -5.97 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -32.22 -7.16 0
vertex -32.22 -7.84 -15
vertex -32.22 -7.16 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -32.22 -7.16 0
vertex -32.22 -7.16 -15
vertex -32.03 -6.52 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -32.22 -7.84 0
vertex -32.03 -8.48 -15
vertex -32.22 -7.84 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -32.22 -7.84 0
vertex -32.22 -7.84 -15
vertex -32.22 -7.16 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -32.03 -8.48 0
vertex -31.65 -9.03 -15
vertex -32.03 -8.48 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -32.03 -8.48 0
vertex -32.03 -8.48 -15
vertex -32.22 -7.84 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -31.65 -9.03 0
vertex -31.65 -9.03 -15
vertex -32.03 -8.48 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -31.12 -9.45 0
vertex -31.65 -9.03 -15
vertex -31.65 -9.03 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -31.12 -9.45 0
vertex -31.12 -9.45 -15
vertex -31.65 -9.03 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -31.12 -9.45 0
vertex -30.5 -9.69 -15
vertex -31.12 -9.45 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -30.5 -9.69 0
vertex -30.5 -9.69 -15
vertex -31.12 -9.45 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex -29.83 -9.74 0
vertex -30.5 -9.69 -15
vertex -30.5 -9.69 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex -29.83 -9.74 0
vertex -29.83 -9.74 -15
vertex -30.5 -9.69 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex -29.18 -9.59 0
vertex -29.83 -9.74 -15
vertex -29.83 -9.74 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex -29.18 -9.59 0
vertex -29.18 -9.59 -15
vertex -29.83 -9.74 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex -28.6 -9.26 0
vertex -29.18 -9.59 -15
vertex -29.18 -9.59 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex -28.6 -9.26 0
vertex -28.6 -9.26 -15
vertex -29.18 -9.59 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex -28.14 -8.77 0
vertex -28.6 -9.26 -15
vertex -28.6 -9.26 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex -28.14 -8.77 0
vertex -28.14 -8.77 -15
vertex -28.6 -9.26 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex -27.85 -8.16 0
vertex -28.14 -8.77 -15
vertex -28.14 -8.77 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex -27.85 -8.16 0
vertex -27.85 -8.16 -15
vertex -28.14 -8.77 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex -27.85 -8.16 0
vertex -27.75 -7.5 -15
vertex -27.85 -8.16 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex -27.75 -7.5 0
vertex -27.75 -7.5 -15
vertex -27.85 -8.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -42.5 -15 -10
vertex -35 15 -10
vertex -42.5 15 -10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -35 -15 -10
vertex -35 15 -10
vertex -42.5 -15 -10
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -42.5 -15 -10
vertex -42.5 15 -10
vertex -45 15 -12.5
endloop
endfacet
facet normal -0.71 0 0.71
outer loop
vertex -42.5 -15 -10
vertex -45 15 -12.5
vertex -45 -15 -12.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -45 -15 -12.5
vertex -45 15 -12.5
vertex -45 15 -25
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -45 -15 -12.5
vertex -45 15 -25
vertex -45 -15 -25
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45 -15 -25
vertex -45 15 -25
vertex -22.5 15 -25
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -45 -15 -25
vertex -22.5 15 -25
vertex -22.5 -15 -25
endloop
endfacet
facet normal 0.82 0 0.57
outer loop
vertex -26 -15 -20
vertex -22.5 15 -25
vertex -26 15 -20
endloop
endfacet
facet normal 0.82 0 0.57
outer loop
vertex -22.5 -15 -25
vertex -22.5 15 -25
vertex -26 -15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 26 -15 -20
vertex 7.5 15 -20
vertex 26 15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.5 15 -20
vertex 7.5 20 -20
vertex 7.5 15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.5 15 -20
vertex -7.5 20 -20
vertex 7.5 20 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 -15 -20
vertex 7.5 15 -20
vertex 26 -15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 -15 -20
vertex -7.5 15 -20
vertex 7.5 15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.5 -15 -20
vertex -7.5 15 -20
vertex 7.5 -15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.5 -20 -20
vertex 7.5 -15 -20
vertex 7.5 -20 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -7.5 -20 -20
vertex -7.5 -15 -20
vertex 7.5 -15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26 -15 -20
vertex -26 15 -20
vertex -7.5 15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -26 -15 -20
vertex -7.5 15 -20
vertex -7.5 -15 -20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -7.5 15 -12.5
vertex -7.5 20 -20
vertex -7.5 15 -20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -7.5 15 -12.5
vertex -7.5 20 -12.5
vertex -7.5 20 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.5 15 -12.5
vertex -7.5 20 -12.5
vertex -7.5 15 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.5 15 -12.5
vertex -17.5 20 -12.5
vertex -7.5 20 -12.5
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -7.5 -20 -12.5
vertex -7.5 -15 -20
vertex -7.5 -20 -20
endloop
endfacet
facet normal -1 0 0
outer loop
vertex -7.5 -20 -12.5
vertex -7.5 -15 -12.5
vertex -7.5 -15 -20
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.5 -20 -12.5
vertex -7.5 -15 -12.5
vertex -7.5 -20 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex -17.5 -20 -12.5
vertex -17.5 -15 -12.5
vertex -7.5 -15 -12.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 15 0
vertex 30 20 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.35 9.03 0
vertex 30 15 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.88 9.45 0
vertex 30 15 0
vertex 28.35 9.03 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.97 8.48 0
vertex 28.35 9.03 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 9.69 0
vertex 30 15 0
vertex 28.88 9.45 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 7.84 0
vertex 27.97 8.48 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 9.74 0
vertex 30 15 0
vertex 29.5 9.69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 7.16 0
vertex 27.78 7.84 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.82 9.59 0
vertex 35 15 0
vertex 30 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.82 9.59 0
vertex 30 15 0
vertex 30.17 9.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 0
vertex 35 15 0
vertex 30.82 9.59 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.86 8.77 0
vertex 35 15 0
vertex 31.4 9.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 8.16 0
vertex 35 15 0
vertex 31.86 8.77 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.25 7.5 0
vertex 35 15 0
vertex 32.15 8.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 6.84 0
vertex 35 15 0
vertex 32.25 7.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.88 -5.55 0
vertex 28.88 5.55 0
vertex 28.35 5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.88 -5.55 0
vertex 28.35 5.97 0
vertex 28.35 -5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.97 -6.52 0
vertex 28.35 5.97 0
vertex 27.97 6.52 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.97 -6.52 0
vertex 28.35 -5.97 0
vertex 28.35 5.97 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 -5.31 0
vertex 29.5 5.31 0
vertex 28.88 5.55 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 -5.31 0
vertex 30.17 5.26 0
vertex 29.5 5.31 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 29.5 -5.31 0
vertex 28.88 5.55 0
vertex 28.88 -5.55 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 -7.16 0
vertex 27.97 6.52 0
vertex 27.78 7.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 -7.16 0
vertex 27.97 -6.52 0
vertex 27.97 6.52 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 -5.26 0
vertex 30.17 5.26 0
vertex 29.5 -5.31 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.82 -5.41 0
vertex 30.17 5.26 0
vertex 30.17 -5.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.82 -5.41 0
vertex 30.82 5.41 0
vertex 30.17 5.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 0
vertex 30.82 5.41 0
vertex 30.82 -5.41 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 0
vertex 31.4 5.74 0
vertex 30.82 5.41 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.86 -6.23 0
vertex 31.86 6.23 0
vertex 31.4 5.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.86 -6.23 0
vertex 32.15 6.84 0
vertex 31.86 6.23 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.86 -6.23 0
vertex 31.4 5.74 0
vertex 31.4 -5.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 -6.84 0
vertex 32.15 6.84 0
vertex 31.86 -6.23 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -15 0
vertex 28.88 -9.45 0
vertex 28.35 -9.03 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -15 0
vertex 29.5 -9.69 0
vertex 28.88 -9.45 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -15 0
vertex 30.17 -9.74 0
vertex 29.5 -9.69 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -15 0
vertex 30.82 -9.59 0
vertex 30.17 -9.74 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 27.78 -7.84 0
vertex 27.78 -7.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 30 -15 0
vertex 28.35 -9.03 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 27.97 -8.48 0
vertex 27.78 -7.84 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 28.35 -9.03 0
vertex 27.97 -8.48 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 30.82 -9.59 0
vertex 30 -15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 32.15 -6.84 0
vertex 32.25 -7.5 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 32.15 6.84 0
vertex 32.15 -6.84 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 31.4 -9.26 0
vertex 30.82 -9.59 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 31.86 -8.77 0
vertex 31.4 -9.26 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 32.15 -8.16 0
vertex 31.86 -8.77 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 32.25 -7.5 0
vertex 32.15 -8.16 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 0
vertex 35 15 0
vertex 32.15 6.84 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30 -20 0
vertex 30 -15 0
vertex 25 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 27.78 7.16 0
vertex 25 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 25 -20 0
vertex 27.78 -7.16 0
vertex 27.78 7.16 0
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex 10.3 -20 -2.11
vertex 10 20 0
vertex 10 -20 0
endloop
endfacet
facet normal 0.99 0 0.14
outer loop
vertex 10.3 -20 -2.11
vertex 10.3 20 -2.11
vertex 10 20 0
endloop
endfacet
facet normal 0.91 0 0.42
outer loop
vertex 10.3 -20 -2.11
vertex 11.19 20 -4.05
vertex 10.3 20 -2.11
endloop
endfacet
facet normal 0.91 0 0.42
outer loop
vertex 11.19 -20 -4.05
vertex 11.19 20 -4.05
vertex 10.3 -20 -2.11
endloop
endfacet
facet normal 0.76 0 0.65
outer loop
vertex 12.59 -20 -5.67
vertex 12.59 20 -5.67
vertex 11.19 20 -4.05
endloop
endfacet
facet normal 0.54 0 0.84
outer loop
vertex 12.59 -20 -5.67
vertex 14.38 20 -6.82
vertex 12.59 20 -5.67
endloop
endfacet
facet normal 0.76 0 0.65
outer loop
vertex 12.59 -20 -5.67
vertex 11.19 20 -4.05
vertex 11.19 -20 -4.05
endloop
endfacet
facet normal 0.54 0 0.84
outer loop
vertex 14.38 -20 -6.82
vertex 14.38 20 -6.82
vertex 12.59 -20 -5.67
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex 16.43 -20 -7.42
vertex 16.43 20 -7.42
vertex 14.38 20 -6.82
endloop
endfacet
facet normal 0.28 0 0.96
outer loop
vertex 16.43 -20 -7.42
vertex 14.38 20 -6.82
vertex 14.38 -20 -6.82
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 18.57 -20 -7.42
vertex 18.57 20 -7.42
vertex 16.43 20 -7.42
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 18.57 -20 -7.42
vertex 16.43 20 -7.42
vertex 16.43 -20 -7.42
endloop
endfacet
facet normal -0.28 0 0.96
outer loop
vertex 20.62 -20 -6.82
vertex 20.62 20 -6.82
vertex 18.57 20 -7.42
endloop
endfacet
facet normal -0.28 0 0.96
outer loop
vertex 20.62 -20 -6.82
vertex 18.57 20 -7.42
vertex 18.57 -20 -7.42
endloop
endfacet
facet normal -0.54 0 0.84
outer loop
vertex 22.41 -20 -5.67
vertex 22.41 20 -5.67
vertex 20.62 20 -6.82
endloop
endfacet
facet normal -0.54 0 0.84
outer loop
vertex 22.41 -20 -5.67
vertex 20.62 20 -6.82
vertex 20.62 -20 -6.82
endloop
endfacet
facet normal -0.76 0 0.65
outer loop
vertex 23.81 -20 -4.05
vertex 23.81 20 -4.05
vertex 22.41 20 -5.67
endloop
endfacet
facet normal -0.76 0 0.65
outer loop
vertex 23.81 -20 -4.05
vertex 22.41 20 -5.67
vertex 22.41 -20 -5.67
endloop
endfacet
facet normal -0.91 0 0.42
outer loop
vertex 24.7 -20 -2.11
vertex 24.7 20 -2.11
vertex 23.81 20 -4.05
endloop
endfacet
facet normal -0.91 0 0.42
outer loop
vertex 24.7 -20 -2.11
vertex 23.81 20 -4.05
vertex 23.81 -20 -4.05
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex 25 -20 0
vertex 25 20 0
vertex 24.7 20 -2.11
endloop
endfacet
facet normal -0.99 0 0.14
outer loop
vertex 25 -20 0
vertex 24.7 20 -2.11
vertex 24.7 -20 -2.11
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.13 16.95 0
vertex -10 20 0
vertex -1.65 16.53 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.03 15.98 0
vertex -1.65 16.53 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 17.19 0
vertex -10 20 0
vertex -1.13 16.95 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 15.34 0
vertex -2.03 15.98 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 17.24 0
vertex -10 20 0
vertex -0.5 17.19 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 14.66 0
vertex -2.22 15.34 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.03 14.02 0
vertex -2.22 14.66 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.65 13.47 0
vertex -2.03 14.02 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 2.15 15.66 0
vertex 2.25 15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 1.86 16.27 0
vertex 2.15 15.66 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 1.4 16.76 0
vertex 1.86 16.27 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 0.82 17.09 0
vertex 1.4 16.76 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 0.17 17.24 0
vertex 0.82 17.09 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 2.15 14.34 0
vertex 1.86 13.73 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex 2.25 15 0
vertex 2.15 14.34 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 20 0
vertex -10 20 0
vertex 0.17 17.24 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -10 -20 0
vertex -1.65 13.47 0
vertex -10 20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.65 -13.47 0
vertex -1.13 13.05 0
vertex -1.65 13.47 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.65 -13.47 0
vertex -1.65 13.47 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.13 -13.05 0
vertex -1.13 13.05 0
vertex -1.65 -13.47 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.03 -14.02 0
vertex -1.65 -13.47 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -12.81 0
vertex -1.13 13.05 0
vertex -1.13 -13.05 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -12.81 0
vertex -0.5 12.81 0
vertex -1.13 13.05 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -12.81 0
vertex 0.17 12.76 0
vertex -0.5 12.81 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 -14.66 0
vertex -2.03 -14.02 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 -12.76 0
vertex 0.17 12.76 0
vertex -0.5 -12.81 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 -15.34 0
vertex -2.22 -14.66 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.82 -12.91 0
vertex 0.17 12.76 0
vertex 0.17 -12.76 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.82 -12.91 0
vertex 0.82 12.91 0
vertex 0.17 12.76 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.82 -12.91 0
vertex 1.4 13.24 0
vertex 0.82 12.91 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.03 -15.98 0
vertex -2.22 -15.34 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 0
vertex 1.4 13.24 0
vertex 0.82 -12.91 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.65 -16.53 0
vertex -2.03 -15.98 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 -13.73 0
vertex 1.4 13.24 0
vertex 1.4 -13.24 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 -13.73 0
vertex 1.86 13.73 0
vertex 1.4 13.24 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 -13.73 0
vertex 10 20 0
vertex 1.86 13.73 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.13 -16.95 0
vertex -1.65 -16.53 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -0.5 -17.19 0
vertex -1.13 -16.95 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 -17.24 0
vertex -0.5 -17.19 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 10 20 0
vertex 1.86 -13.73 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 2.15 -14.34 0
vertex 2.25 -15 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 1.86 -13.73 0
vertex 2.15 -14.34 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 0.17 -17.24 0
vertex -10 -20 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 0.82 -17.09 0
vertex 0.17 -17.24 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 1.4 -16.76 0
vertex 0.82 -17.09 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 1.86 -16.27 0
vertex 1.4 -16.76 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 2.15 -15.66 0
vertex 1.86 -16.27 0
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 10 -20 0
vertex 2.25 -15 0
vertex 2.15 -15.66 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 7.5 15 -20
vertex 7.5 20 -12.5
vertex 7.5 15 -12.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 7.5 15 -20
vertex 7.5 20 -20
vertex 7.5 20 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 15 -12.5
vertex 17.5 20 -12.5
vertex 17.5 15 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 15 -12.5
vertex 7.5 20 -12.5
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0.13 0 -0.99
outer loop
vertex 20.74 15 -12.07
vertex 17.5 20 -12.5
vertex 20.74 20 -12.07
endloop
endfacet
facet normal 0.13 0 -0.99
outer loop
vertex 20.74 15 -12.07
vertex 17.5 15 -12.5
vertex 17.5 20 -12.5
endloop
endfacet
facet normal 0.38 0 -0.92
outer loop
vertex 23.75 15 -10.83
vertex 20.74 20 -12.07
vertex 23.75 20 -10.83
endloop
endfacet
facet normal 0.38 0 -0.92
outer loop
vertex 23.75 15 -10.83
vertex 20.74 15 -12.07
vertex 20.74 20 -12.07
endloop
endfacet
facet normal 0.61 0 -0.79
outer loop
vertex 26.34 15 -8.84
vertex 23.75 20 -10.83
vertex 26.34 20 -8.84
endloop
endfacet
facet normal 0.61 0 -0.79
outer loop
vertex 26.34 15 -8.84
vertex 23.75 15 -10.83
vertex 23.75 20 -10.83
endloop
endfacet
facet normal 0.79 0 -0.61
outer loop
vertex 28.33 15 -6.25
vertex 26.34 20 -8.84
vertex 28.33 20 -6.25
endloop
endfacet
facet normal 0.92 0 -0.38
outer loop
vertex 28.33 15 -6.25
vertex 28.33 20 -6.25
vertex 29.57 20 -3.24
endloop
endfacet
facet normal 0.79 0 -0.61
outer loop
vertex 28.33 15 -6.25
vertex 26.34 15 -8.84
vertex 26.34 20 -8.84
endloop
endfacet
facet normal 0.92 0 -0.38
outer loop
vertex 29.57 15 -3.24
vertex 28.33 15 -6.25
vertex 29.57 20 -3.24
endloop
endfacet
facet normal 0.99 0 -0.13
outer loop
vertex 30 15 0
vertex 29.57 20 -3.24
vertex 30 20 0
endloop
endfacet
facet normal 0.99 0 -0.13
outer loop
vertex 30 15 0
vertex 29.57 15 -3.24
vertex 29.57 20 -3.24
endloop
endfacet
facet normal 0.13 0 -0.99
outer loop
vertex 20.74 -20 -12.07
vertex 17.5 -15 -12.5
vertex 20.74 -15 -12.07
endloop
endfacet
facet normal 0.13 0 -0.99
outer loop
vertex 20.74 -20 -12.07
vertex 17.5 -20 -12.5
vertex 17.5 -15 -12.5
endloop
endfacet
facet normal 0.38 0 -0.92
outer loop
vertex 23.75 -20 -10.83
vertex 20.74 -15 -12.07
vertex 23.75 -15 -10.83
endloop
endfacet
facet normal 0.38 0 -0.92
outer loop
vertex 23.75 -20 -10.83
vertex 20.74 -20 -12.07
vertex 20.74 -15 -12.07
endloop
endfacet
facet normal 0.61 0 -0.79
outer loop
vertex 26.34 -20 -8.84
vertex 23.75 -15 -10.83
vertex 26.34 -15 -8.84
endloop
endfacet
facet normal 0.61 0 -0.79
outer loop
vertex 26.34 -20 -8.84
vertex 23.75 -20 -10.83
vertex 23.75 -15 -10.83
endloop
endfacet
facet normal 0.79 0 -0.61
outer loop
vertex 28.33 -20 -6.25
vertex 26.34 -15 -8.84
vertex 28.33 -15 -6.25
endloop
endfacet
facet normal 0.92 0 -0.38
outer loop
vertex 28.33 -20 -6.25
vertex 28.33 -15 -6.25
vertex 29.57 -15 -3.24
endloop
endfacet
facet normal 0.79 0 -0.61
outer loop
vertex 28.33 -20 -6.25
vertex 26.34 -20 -8.84
vertex 26.34 -15 -8.84
endloop
endfacet
facet normal 0.92 0 -0.38
outer loop
vertex 29.57 -20 -3.24
vertex 28.33 -20 -6.25
vertex 29.57 -15 -3.24
endloop
endfacet
facet normal 0.99 0 -0.13
outer loop
vertex 30 -20 0
vertex 29.57 -15 -3.24
vertex 30 -15 0
endloop
endfacet
facet normal 0.99 0 -0.13
outer loop
vertex 30 -20 0
vertex 29.57 -20 -3.24
vertex 29.57 -15 -3.24
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 7.5 -20 -20
vertex 7.5 -15 -12.5
vertex 7.5 -20 -12.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 7.5 -20 -20
vertex 7.5 -15 -20
vertex 7.5 -15 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 -20 -12.5
vertex 17.5 -15 -12.5
vertex 17.5 -20 -12.5
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 7.5 -20 -12.5
vertex 7.5 -15 -12.5
vertex 17.5 -15 -12.5
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 5.26 -15
vertex -31.12 5.55 -15
vertex -30.5 5.31 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 7.84 -15
vertex -32.22 7.16 -15
vertex -32.03 6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 7.84 -15
vertex -32.03 6.52 -15
vertex -31.65 5.97 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 6.84 -15
vertex -29.83 5.26 -15
vertex -29.18 5.41 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 6.84 -15
vertex -29.18 5.41 -15
vertex -28.6 5.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 6.84 -15
vertex -28.6 5.74 -15
vertex -28.14 6.23 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 6.84 -15
vertex -31.12 5.55 -15
vertex -29.83 5.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 9.74 -15
vertex -30.5 9.69 -15
vertex -31.12 9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 8.16 -15
vertex -31.65 5.97 -15
vertex -31.12 5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 8.16 -15
vertex -27.85 6.84 -15
vertex -27.75 7.5 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 8.16 -15
vertex -31.12 5.55 -15
vertex -27.85 6.84 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -27.85 8.16 -15
vertex -28.14 8.77 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -29.18 9.59 -15
vertex -29.83 9.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -31.12 9.45 -15
vertex -31.65 9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -31.65 9.03 -15
vertex -32.03 8.48 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -32.03 8.48 -15
vertex -32.22 7.84 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -32.22 7.84 -15
vertex -31.65 5.97 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -31.65 5.97 -15
vertex -27.85 8.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 9.26 -15
vertex -29.83 9.74 -15
vertex -31.12 9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 -9.74 -15
vertex -31.12 -9.45 -15
vertex -30.5 -9.69 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 -7.16 -15
vertex -32.22 -7.84 -15
vertex -32.03 -8.48 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -32.22 -7.16 -15
vertex -32.03 -8.48 -15
vertex -31.65 -9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -31.12 -5.55 -15
vertex -31.65 -5.97 -15
vertex -32.03 -6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 -8.16 -15
vertex -29.18 -9.59 -15
vertex -28.6 -9.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 -8.16 -15
vertex -28.6 -9.26 -15
vertex -28.14 -8.77 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -29.83 -5.26 -15
vertex -30.5 -5.31 -15
vertex -31.12 -5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -27.85 -6.84 -15
vertex -27.85 -8.16 -15
vertex -27.75 -7.5 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -27.85 -6.84 -15
vertex -28.14 -6.23 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -29.18 -5.41 -15
vertex -29.83 -5.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -32.03 -6.52 -15
vertex -32.22 -7.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -31.65 -9.03 -15
vertex -31.12 -9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -29.83 -9.74 -15
vertex -29.18 -9.59 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -31.12 -9.45 -15
vertex -29.83 -9.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -32.22 -7.16 -15
vertex -31.65 -9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -29.18 -9.59 -15
vertex -27.85 -8.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -31.12 -5.55 -15
vertex -32.03 -6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -29.83 -5.26 -15
vertex -31.12 -5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -28.6 -5.74 -15
vertex -27.85 -8.16 -15
vertex -27.85 -6.84 -15
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26 -15 -20
vertex 22.5 -15 -25
vertex 45 -15 -25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -15 -10
vertex 45 -15 -12.5
vertex 42.5 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -15 -10
vertex 45 -15 -25
vertex 45 -15 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 35 -15 -10
vertex 26 -15 -20
vertex 45 -15 -25
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26.34 -15 -8.84
vertex 26 -15 -20
vertex 35 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 28.33 -15 -6.25
vertex 26.34 -15 -8.84
vertex 35 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 23.75 -15 -10.83
vertex 26 -15 -20
vertex 26.34 -15 -8.84
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 29.57 -15 -3.24
vertex 35 -15 -10
vertex 35 -15 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 29.57 -15 -3.24
vertex 28.33 -15 -6.25
vertex 35 -15 -10
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 20.74 -15 -12.07
vertex 26 -15 -20
vertex 23.75 -15 -10.83
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 30 -15 0
vertex 29.57 -15 -3.24
vertex 35 -15 0
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 17.5 -15 -12.5
vertex 26 -15 -20
vertex 20.74 -15 -12.07
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 7.5 -15 -12.5
vertex 7.5 -15 -20
vertex 17.5 -15 -12.5
endloop
endfacet
facet normal 0 -1 0
outer loop
vertex 26 -15 -20
vertex 17.5 -15 -12.5
vertex 7.5 -15 -20
endloop
endfacet
facet normal -0.82 0 0.57
outer loop
vertex 22.5 -15 -25
vertex 26 15 -20
vertex 22.5 15 -25
endloop
endfacet
facet normal -0.82 0 0.57
outer loop
vertex 26 -15 -20
vertex 26 15 -20
vertex 22.5 -15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 26 15 -20
vertex 45 15 -25
vertex 22.5 15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 35 15 -10
vertex 42.5 15 -10
vertex 45 15 -12.5
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 35 15 -10
vertex 45 15 -12.5
vertex 45 15 -25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 35 15 -10
vertex 45 15 -25
vertex 26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 26.34 15 -8.84
vertex 35 15 -10
vertex 26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 23.75 15 -10.83
vertex 26.34 15 -8.84
vertex 26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 28.33 15 -6.25
vertex 35 15 -10
vertex 26.34 15 -8.84
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 29.57 15 -3.24
vertex 35 15 0
vertex 35 15 -10
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 29.57 15 -3.24
vertex 35 15 -10
vertex 28.33 15 -6.25
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 20.74 15 -12.07
vertex 23.75 15 -10.83
vertex 26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 30 15 0
vertex 35 15 0
vertex 29.57 15 -3.24
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 17.5 15 -12.5
vertex 20.74 15 -12.07
vertex 26 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 7.5 15 -12.5
vertex 17.5 15 -12.5
vertex 7.5 15 -20
endloop
endfacet
facet normal 0 1 0
outer loop
vertex 26 15 -20
vertex 7.5 15 -20
vertex 17.5 15 -12.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 -15 -10
vertex 35 15 -10
vertex 35 15 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 35 -15 -10
vertex 35 15 0
vertex 35 -15 0
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 32.25 7.5 0
vertex 32.15 8.16 -15
vertex 32.25 7.5 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 32.15 8.16 0
vertex 31.86 8.77 -15
vertex 32.15 8.16 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 32.15 8.16 0
vertex 32.15 8.16 -15
vertex 32.25 7.5 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 31.86 8.77 0
vertex 31.86 8.77 -15
vertex 32.15 8.16 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 31.4 9.26 0
vertex 31.4 9.26 -15
vertex 31.86 8.77 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 31.4 9.26 0
vertex 30.82 9.59 -15
vertex 31.4 9.26 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 31.4 9.26 0
vertex 31.86 8.77 -15
vertex 31.86 8.77 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 30.82 9.59 0
vertex 30.82 9.59 -15
vertex 31.4 9.26 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 30.17 9.74 0
vertex 30.17 9.74 -15
vertex 30.82 9.59 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 30.17 9.74 0
vertex 29.5 9.69 -15
vertex 30.17 9.74 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 30.17 9.74 0
vertex 30.82 9.59 -15
vertex 30.82 9.59 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex 29.5 9.69 0
vertex 28.88 9.45 -15
vertex 29.5 9.69 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 29.5 9.69 0
vertex 29.5 9.69 -15
vertex 30.17 9.74 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex 28.88 9.45 0
vertex 28.35 9.03 -15
vertex 28.88 9.45 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex 28.88 9.45 0
vertex 28.88 9.45 -15
vertex 29.5 9.69 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex 28.35 9.03 0
vertex 28.35 9.03 -15
vertex 28.88 9.45 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex 27.97 8.48 0
vertex 27.97 8.48 -15
vertex 28.35 9.03 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex 27.97 8.48 0
vertex 27.78 7.84 -15
vertex 27.97 8.48 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex 27.97 8.48 0
vertex 28.35 9.03 -15
vertex 28.35 9.03 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.78 7.84 0
vertex 27.78 7.16 -15
vertex 27.78 7.84 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex 27.78 7.84 0
vertex 27.78 7.84 -15
vertex 27.97 8.48 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex 27.78 7.16 0
vertex 27.97 6.52 -15
vertex 27.78 7.16 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.78 7.16 0
vertex 27.78 7.16 -15
vertex 27.78 7.84 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex 27.97 6.52 0
vertex 28.35 5.97 -15
vertex 27.97 6.52 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex 27.97 6.52 0
vertex 27.97 6.52 -15
vertex 27.78 7.16 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex 28.35 5.97 0
vertex 28.35 5.97 -15
vertex 27.97 6.52 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 28.88 5.55 0
vertex 28.35 5.97 -15
vertex 28.35 5.97 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 28.88 5.55 0
vertex 28.88 5.55 -15
vertex 28.35 5.97 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 28.88 5.55 0
vertex 29.5 5.31 -15
vertex 28.88 5.55 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 29.5 5.31 0
vertex 29.5 5.31 -15
vertex 28.88 5.55 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 30.17 5.26 0
vertex 29.5 5.31 -15
vertex 29.5 5.31 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 30.17 5.26 0
vertex 30.17 5.26 -15
vertex 29.5 5.31 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 30.82 5.41 0
vertex 30.17 5.26 -15
vertex 30.17 5.26 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 30.82 5.41 0
vertex 30.82 5.41 -15
vertex 30.17 5.26 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 31.4 5.74 0
vertex 30.82 5.41 -15
vertex 30.82 5.41 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 31.4 5.74 0
vertex 31.4 5.74 -15
vertex 30.82 5.41 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 31.86 6.23 0
vertex 31.4 5.74 -15
vertex 31.4 5.74 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 31.86 6.23 0
vertex 31.86 6.23 -15
vertex 31.4 5.74 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 32.15 6.84 0
vertex 31.86 6.23 -15
vertex 31.86 6.23 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 32.15 6.84 0
vertex 32.15 6.84 -15
vertex 31.86 6.23 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 32.15 6.84 0
vertex 32.25 7.5 -15
vertex 32.15 6.84 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 32.25 7.5 0
vertex 32.25 7.5 -15
vertex 32.15 6.84 0
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 32.25 -7.5 0
vertex 32.15 -6.84 -15
vertex 32.25 -7.5 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 32.15 -6.84 0
vertex 31.86 -6.23 -15
vertex 32.15 -6.84 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 32.15 -6.84 0
vertex 32.15 -6.84 -15
vertex 32.25 -7.5 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 31.86 -6.23 0
vertex 31.86 -6.23 -15
vertex 32.15 -6.84 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 31.4 -5.74 0
vertex 31.4 -5.74 -15
vertex 31.86 -6.23 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 31.4 -5.74 0
vertex 30.82 -5.41 -15
vertex 31.4 -5.74 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 31.4 -5.74 0
vertex 31.86 -6.23 -15
vertex 31.86 -6.23 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 30.82 -5.41 0
vertex 30.82 -5.41 -15
vertex 31.4 -5.74 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 30.17 -5.26 0
vertex 30.17 -5.26 -15
vertex 30.82 -5.41 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 30.17 -5.26 0
vertex 29.5 -5.31 -15
vertex 30.17 -5.26 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 30.17 -5.26 0
vertex 30.82 -5.41 -15
vertex 30.82 -5.41 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex 29.5 -5.31 0
vertex 28.88 -5.55 -15
vertex 29.5 -5.31 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 29.5 -5.31 0
vertex 29.5 -5.31 -15
vertex 30.17 -5.26 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex 28.88 -5.55 0
vertex 28.35 -5.97 -15
vertex 28.88 -5.55 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex 28.88 -5.55 0
vertex 28.88 -5.55 -15
vertex 29.5 -5.31 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex 28.35 -5.97 0
vertex 28.35 -5.97 -15
vertex 28.88 -5.55 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex 27.97 -6.52 0
vertex 27.97 -6.52 -15
vertex 28.35 -5.97 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex 27.97 -6.52 0
vertex 27.78 -7.16 -15
vertex 27.97 -6.52 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex 27.97 -6.52 0
vertex 28.35 -5.97 -15
vertex 28.35 -5.97 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.78 -7.16 0
vertex 27.78 -7.84 -15
vertex 27.78 -7.16 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex 27.78 -7.16 0
vertex 27.78 -7.16 -15
vertex 27.97 -6.52 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex 27.78 -7.84 0
vertex 27.97 -8.48 -15
vertex 27.78 -7.84 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 27.78 -7.84 0
vertex 27.78 -7.84 -15
vertex 27.78 -7.16 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex 27.97 -8.48 0
vertex 28.35 -9.03 -15
vertex 27.97 -8.48 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex 27.97 -8.48 0
vertex 27.97 -8.48 -15
vertex 27.78 -7.84 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex 28.35 -9.03 0
vertex 28.35 -9.03 -15
vertex 27.97 -8.48 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 28.88 -9.45 0
vertex 28.35 -9.03 -15
vertex 28.35 -9.03 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex 28.88 -9.45 0
vertex 28.88 -9.45 -15
vertex 28.35 -9.03 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 28.88 -9.45 0
vertex 29.5 -9.69 -15
vertex 28.88 -9.45 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex 29.5 -9.69 0
vertex 29.5 -9.69 -15
vertex 28.88 -9.45 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 30.17 -9.74 0
vertex 29.5 -9.69 -15
vertex 29.5 -9.69 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 30.17 -9.74 0
vertex 30.17 -9.74 -15
vertex 29.5 -9.69 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 30.82 -9.59 0
vertex 30.17 -9.74 -15
vertex 30.17 -9.74 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 30.82 -9.59 0
vertex 30.82 -9.59 -15
vertex 30.17 -9.74 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 31.4 -9.26 0
vertex 30.82 -9.59 -15
vertex 30.82 -9.59 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 31.4 -9.26 0
vertex 31.4 -9.26 -15
vertex 30.82 -9.59 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 31.86 -8.77 0
vertex 31.4 -9.26 -15
vertex 31.4 -9.26 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 31.86 -8.77 0
vertex 31.86 -8.77 -15
vertex 31.4 -9.26 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 32.15 -8.16 0
vertex 31.86 -8.77 -15
vertex 31.86 -8.77 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 32.15 -8.16 0
vertex 32.15 -8.16 -15
vertex 31.86 -8.77 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 32.15 -8.16 0
vertex 32.25 -7.5 -15
vertex 32.15 -8.16 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 32.25 -7.5 0
vertex 32.25 -7.5 -15
vertex 32.15 -8.16 0
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 2.25 15 0
vertex 2.15 15.66 -15
vertex 2.25 15 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 2.15 15.66 0
vertex 1.86 16.27 -15
vertex 2.15 15.66 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 2.15 15.66 0
vertex 2.15 15.66 -15
vertex 2.25 15 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 1.86 16.27 0
vertex 1.86 16.27 -15
vertex 2.15 15.66 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 1.4 16.76 0
vertex 1.4 16.76 -15
vertex 1.86 16.27 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 1.4 16.76 0
vertex 0.82 17.09 -15
vertex 1.4 16.76 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 1.4 16.76 0
vertex 1.86 16.27 -15
vertex 1.86 16.27 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 0.82 17.09 0
vertex 0.82 17.09 -15
vertex 1.4 16.76 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 0.17 17.24 0
vertex 0.17 17.24 -15
vertex 0.82 17.09 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 0.17 17.24 0
vertex -0.5 17.19 -15
vertex 0.17 17.24 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 0.17 17.24 0
vertex 0.82 17.09 -15
vertex 0.82 17.09 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -0.5 17.19 0
vertex -1.13 16.95 -15
vertex -0.5 17.19 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -0.5 17.19 0
vertex -0.5 17.19 -15
vertex 0.17 17.24 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -1.13 16.95 0
vertex -1.65 16.53 -15
vertex -1.13 16.95 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -1.13 16.95 0
vertex -1.13 16.95 -15
vertex -0.5 17.19 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -1.65 16.53 0
vertex -1.65 16.53 -15
vertex -1.13 16.95 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -2.03 15.98 0
vertex -2.03 15.98 -15
vertex -1.65 16.53 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -2.03 15.98 0
vertex -2.22 15.34 -15
vertex -2.03 15.98 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -2.03 15.98 0
vertex -1.65 16.53 -15
vertex -1.65 16.53 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -2.22 15.34 0
vertex -2.22 14.66 -15
vertex -2.22 15.34 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -2.22 15.34 0
vertex -2.22 15.34 -15
vertex -2.03 15.98 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -2.22 14.66 0
vertex -2.03 14.02 -15
vertex -2.22 14.66 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -2.22 14.66 0
vertex -2.22 14.66 -15
vertex -2.22 15.34 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -2.03 14.02 0
vertex -1.65 13.47 -15
vertex -2.03 14.02 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -2.03 14.02 0
vertex -2.03 14.02 -15
vertex -2.22 14.66 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -1.65 13.47 0
vertex -1.65 13.47 -15
vertex -2.03 14.02 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -1.13 13.05 0
vertex -1.65 13.47 -15
vertex -1.65 13.47 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -1.13 13.05 0
vertex -1.13 13.05 -15
vertex -1.65 13.47 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -1.13 13.05 0
vertex -0.5 12.81 -15
vertex -1.13 13.05 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -0.5 12.81 0
vertex -0.5 12.81 -15
vertex -1.13 13.05 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 0.17 12.76 0
vertex -0.5 12.81 -15
vertex -0.5 12.81 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 0.17 12.76 0
vertex 0.17 12.76 -15
vertex -0.5 12.81 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 0.82 12.91 0
vertex 0.17 12.76 -15
vertex 0.17 12.76 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 0.82 12.91 0
vertex 0.82 12.91 -15
vertex 0.17 12.76 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 1.4 13.24 0
vertex 0.82 12.91 -15
vertex 0.82 12.91 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 1.4 13.24 0
vertex 1.4 13.24 -15
vertex 0.82 12.91 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 1.86 13.73 0
vertex 1.4 13.24 -15
vertex 1.4 13.24 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 1.86 13.73 0
vertex 1.86 13.73 -15
vertex 1.4 13.24 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 2.15 14.34 0
vertex 1.86 13.73 -15
vertex 1.86 13.73 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 2.15 14.34 0
vertex 2.15 14.34 -15
vertex 1.86 13.73 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 2.15 14.34 0
vertex 2.25 15 -15
vertex 2.15 14.34 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 2.25 15 0
vertex 2.25 15 -15
vertex 2.15 14.34 0
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 2.25 -15 0
vertex 2.15 -14.34 -15
vertex 2.25 -15 -15
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 2.15 -14.34 0
vertex 1.86 -13.73 -15
vertex 2.15 -14.34 -15
endloop
endfacet
facet normal -0.99 -0.15 0
outer loop
vertex 2.15 -14.34 0
vertex 2.15 -14.34 -15
vertex 2.25 -15 0
endloop
endfacet
facet normal -0.9 -0.43 0
outer loop
vertex 1.86 -13.73 0
vertex 1.86 -13.73 -15
vertex 2.15 -14.34 0
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 1.4 -13.24 0
vertex 1.4 -13.24 -15
vertex 1.86 -13.73 -15
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 1.4 -13.24 0
vertex 0.82 -12.91 -15
vertex 1.4 -13.24 -15
endloop
endfacet
facet normal -0.73 -0.68 0
outer loop
vertex 1.4 -13.24 0
vertex 1.86 -13.73 -15
vertex 1.86 -13.73 0
endloop
endfacet
facet normal -0.5 -0.87 0
outer loop
vertex 0.82 -12.91 0
vertex 0.82 -12.91 -15
vertex 1.4 -13.24 0
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 0.17 -12.76 0
vertex 0.17 -12.76 -15
vertex 0.82 -12.91 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex 0.17 -12.76 0
vertex -0.5 -12.81 -15
vertex 0.17 -12.76 -15
endloop
endfacet
facet normal -0.22 -0.97 0
outer loop
vertex 0.17 -12.76 0
vertex 0.82 -12.91 -15
vertex 0.82 -12.91 0
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -0.5 -12.81 0
vertex -1.13 -13.05 -15
vertex -0.5 -12.81 -15
endloop
endfacet
facet normal 0.07 -1 0
outer loop
vertex -0.5 -12.81 0
vertex -0.5 -12.81 -15
vertex 0.17 -12.76 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -1.13 -13.05 0
vertex -1.65 -13.47 -15
vertex -1.13 -13.05 -15
endloop
endfacet
facet normal 0.37 -0.93 0
outer loop
vertex -1.13 -13.05 0
vertex -1.13 -13.05 -15
vertex -0.5 -12.81 0
endloop
endfacet
facet normal 0.62 -0.78 0
outer loop
vertex -1.65 -13.47 0
vertex -1.65 -13.47 -15
vertex -1.13 -13.05 0
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -2.03 -14.02 0
vertex -2.03 -14.02 -15
vertex -1.65 -13.47 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -2.03 -14.02 0
vertex -2.22 -14.66 -15
vertex -2.03 -14.02 -15
endloop
endfacet
facet normal 0.83 -0.56 0
outer loop
vertex -2.03 -14.02 0
vertex -1.65 -13.47 -15
vertex -1.65 -13.47 0
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -2.22 -14.66 0
vertex -2.22 -15.34 -15
vertex -2.22 -14.66 -15
endloop
endfacet
facet normal 0.96 -0.29 0
outer loop
vertex -2.22 -14.66 0
vertex -2.22 -14.66 -15
vertex -2.03 -14.02 0
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -2.22 -15.34 0
vertex -2.03 -15.98 -15
vertex -2.22 -15.34 -15
endloop
endfacet
facet normal 1 0 0
outer loop
vertex -2.22 -15.34 0
vertex -2.22 -15.34 -15
vertex -2.22 -14.66 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -2.03 -15.98 0
vertex -1.65 -16.53 -15
vertex -2.03 -15.98 -15
endloop
endfacet
facet normal 0.96 0.29 0
outer loop
vertex -2.03 -15.98 0
vertex -2.03 -15.98 -15
vertex -2.22 -15.34 0
endloop
endfacet
facet normal 0.83 0.56 0
outer loop
vertex -1.65 -16.53 0
vertex -1.65 -16.53 -15
vertex -2.03 -15.98 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -1.13 -16.95 0
vertex -1.65 -16.53 -15
vertex -1.65 -16.53 0
endloop
endfacet
facet normal 0.62 0.78 0
outer loop
vertex -1.13 -16.95 0
vertex -1.13 -16.95 -15
vertex -1.65 -16.53 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -1.13 -16.95 0
vertex -0.5 -17.19 -15
vertex -1.13 -16.95 -15
endloop
endfacet
facet normal 0.37 0.93 0
outer loop
vertex -0.5 -17.19 0
vertex -0.5 -17.19 -15
vertex -1.13 -16.95 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 0.17 -17.24 0
vertex -0.5 -17.19 -15
vertex -0.5 -17.19 0
endloop
endfacet
facet normal 0.07 1 0
outer loop
vertex 0.17 -17.24 0
vertex 0.17 -17.24 -15
vertex -0.5 -17.19 -15
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 0.82 -17.09 0
vertex 0.17 -17.24 -15
vertex 0.17 -17.24 0
endloop
endfacet
facet normal -0.22 0.97 0
outer loop
vertex 0.82 -17.09 0
vertex 0.82 -17.09 -15
vertex 0.17 -17.24 -15
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 1.4 -16.76 0
vertex 0.82 -17.09 -15
vertex 0.82 -17.09 0
endloop
endfacet
facet normal -0.5 0.87 0
outer loop
vertex 1.4 -16.76 0
vertex 1.4 -16.76 -15
vertex 0.82 -17.09 -15
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 1.86 -16.27 0
vertex 1.4 -16.76 -15
vertex 1.4 -16.76 0
endloop
endfacet
facet normal -0.73 0.68 0
outer loop
vertex 1.86 -16.27 0
vertex 1.86 -16.27 -15
vertex 1.4 -16.76 -15
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 2.15 -15.66 0
vertex 1.86 -16.27 -15
vertex 1.86 -16.27 0
endloop
endfacet
facet normal -0.9 0.43 0
outer loop
vertex 2.15 -15.66 0
vertex 2.15 -15.66 -15
vertex 1.86 -16.27 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 2.15 -15.66 0
vertex 2.25 -15 -15
vertex 2.15 -15.66 -15
endloop
endfacet
facet normal -0.99 0.15 0
outer loop
vertex 2.25 -15 0
vertex 2.25 -15 -15
vertex 2.15 -15.66 0
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 22.5 -15 -25
vertex 22.5 15 -25
vertex 45 15 -25
endloop
endfacet
facet normal 0 0 -1
outer loop
vertex 22.5 -15 -25
vertex 45 15 -25
vertex 45 -15 -25
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 45 -15 -25
vertex 45 15 -25
vertex 45 15 -12.5
endloop
endfacet
facet normal 1 0 0
outer loop
vertex 45 -15 -25
vertex 45 15 -12.5
vertex 45 -15 -12.5
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 45 -15 -12.5
vertex 45 15 -12.5
vertex 42.5 15 -10
endloop
endfacet
facet normal 0.71 0 0.71
outer loop
vertex 45 -15 -12.5
vertex 42.5 15 -10
vertex 42.5 -15 -10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 35 -15 -10
vertex 42.5 15 -10
vertex 35 15 -10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 42.5 -15 -10
vertex 42.5 15 -10
vertex 35 -15 -10
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 5.26 -15
vertex 28.88 5.55 -15
vertex 29.5 5.31 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 7.84 -15
vertex 27.78 7.16 -15
vertex 27.97 6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 7.84 -15
vertex 27.97 6.52 -15
vertex 28.35 5.97 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 6.84 -15
vertex 30.17 5.26 -15
vertex 30.82 5.41 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 6.84 -15
vertex 30.82 5.41 -15
vertex 31.4 5.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 6.84 -15
vertex 31.4 5.74 -15
vertex 31.86 6.23 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 6.84 -15
vertex 28.88 5.55 -15
vertex 30.17 5.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 9.74 -15
vertex 29.5 9.69 -15
vertex 28.88 9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 8.16 -15
vertex 28.35 5.97 -15
vertex 28.88 5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 8.16 -15
vertex 32.15 6.84 -15
vertex 32.25 7.5 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 8.16 -15
vertex 28.88 5.55 -15
vertex 32.15 6.84 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 32.15 8.16 -15
vertex 31.86 8.77 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 30.82 9.59 -15
vertex 30.17 9.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 28.88 9.45 -15
vertex 28.35 9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 28.35 9.03 -15
vertex 27.97 8.48 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 27.97 8.48 -15
vertex 27.78 7.84 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 27.78 7.84 -15
vertex 28.35 5.97 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 28.35 5.97 -15
vertex 32.15 8.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 9.26 -15
vertex 30.17 9.74 -15
vertex 28.88 9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 -9.74 -15
vertex 28.88 -9.45 -15
vertex 29.5 -9.69 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 -7.16 -15
vertex 27.78 -7.84 -15
vertex 27.97 -8.48 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 27.78 -7.16 -15
vertex 27.97 -8.48 -15
vertex 28.35 -9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 28.88 -5.55 -15
vertex 28.35 -5.97 -15
vertex 27.97 -6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 -8.16 -15
vertex 30.82 -9.59 -15
vertex 31.4 -9.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 -8.16 -15
vertex 31.4 -9.26 -15
vertex 31.86 -8.77 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 30.17 -5.26 -15
vertex 29.5 -5.31 -15
vertex 28.88 -5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 32.15 -6.84 -15
vertex 32.15 -8.16 -15
vertex 32.25 -7.5 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 32.15 -6.84 -15
vertex 31.86 -6.23 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 30.82 -5.41 -15
vertex 30.17 -5.26 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 27.97 -6.52 -15
vertex 27.78 -7.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 28.35 -9.03 -15
vertex 28.88 -9.45 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 30.17 -9.74 -15
vertex 30.82 -9.59 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 28.88 -9.45 -15
vertex 30.17 -9.74 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 27.78 -7.16 -15
vertex 28.35 -9.03 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 30.82 -9.59 -15
vertex 32.15 -8.16 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 28.88 -5.55 -15
vertex 27.97 -6.52 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 30.17 -5.26 -15
vertex 28.88 -5.55 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 31.4 -5.74 -15
vertex 32.15 -8.16 -15
vertex 32.15 -6.84 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 12.76 -15
vertex -1.13 13.05 -15
vertex -0.5 12.81 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 14.34 -15
vertex -1.65 13.47 -15
vertex -1.13 13.05 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 14.34 -15
vertex 0.17 12.76 -15
vertex 0.82 12.91 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 14.34 -15
vertex 0.82 12.91 -15
vertex 1.4 13.24 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 14.34 -15
vertex 1.4 13.24 -15
vertex 1.86 13.73 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 14.34 -15
vertex -1.13 13.05 -15
vertex 0.17 12.76 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 17.24 -15
vertex -0.5 17.19 -15
vertex -1.13 16.95 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 15.66 -15
vertex 2.15 14.34 -15
vertex 2.25 15 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 16.27 -15
vertex -2.22 14.66 -15
vertex -2.03 14.02 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 16.27 -15
vertex -2.03 14.02 -15
vertex -1.65 13.47 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 16.27 -15
vertex -1.65 13.47 -15
vertex 2.15 14.34 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.86 16.27 -15
vertex 2.15 14.34 -15
vertex 2.15 15.66 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex 0.82 17.09 -15
vertex 0.17 17.24 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex -1.13 16.95 -15
vertex -1.65 16.53 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex -1.65 16.53 -15
vertex -2.03 15.98 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex -2.03 15.98 -15
vertex -2.22 15.34 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex -2.22 15.34 -15
vertex -2.22 14.66 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex -2.22 14.66 -15
vertex 1.86 16.27 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 16.76 -15
vertex 0.17 17.24 -15
vertex -1.13 16.95 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 -17.24 -15
vertex -1.13 -16.95 -15
vertex -0.5 -17.19 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 -14.66 -15
vertex -2.22 -15.34 -15
vertex -2.03 -15.98 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -2.22 -14.66 -15
vertex -2.03 -15.98 -15
vertex -1.65 -16.53 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex -1.13 -13.05 -15
vertex -1.65 -13.47 -15
vertex -2.03 -14.02 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 -15.66 -15
vertex 0.82 -17.09 -15
vertex 1.4 -16.76 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 -15.66 -15
vertex 1.4 -16.76 -15
vertex 1.86 -16.27 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 0.17 -12.76 -15
vertex -0.5 -12.81 -15
vertex -1.13 -13.05 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 -14.34 -15
vertex 0.17 -17.24 -15
vertex 0.82 -17.09 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 -14.34 -15
vertex 2.15 -15.66 -15
vertex 2.25 -15 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 2.15 -14.34 -15
vertex 0.82 -17.09 -15
vertex 2.15 -15.66 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex 2.15 -14.34 -15
vertex 1.86 -13.73 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex 0.82 -12.91 -15
vertex 0.17 -12.76 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex -2.03 -14.02 -15
vertex -2.22 -14.66 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex -1.65 -16.53 -15
vertex -1.13 -16.95 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex -1.13 -16.95 -15
vertex 0.17 -17.24 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex -2.22 -14.66 -15
vertex -1.65 -16.53 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex -1.13 -13.05 -15
vertex -2.03 -14.02 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex 0.17 -12.76 -15
vertex -1.13 -13.05 -15
endloop
endfacet
facet normal 0 0 1
outer loop
vertex 1.4 -13.24 -15
vertex 0.17 -17.24 -15
vertex 2.15 -14.34 -15
endloop
endfacet
endsolid base
```

Every STL file turns like this on GitHub. Each project has one put together and one pulled apart.

| Project | Together | Pulled apart | 3D model | AutoCAD drawing |
| --- | --- | --- | --- | --- |
| Clamp | [Turn it](models/clamp/clamp-together.stl) | [Turn it](models/clamp/clamp-apart.stl) | [clamp.step](models/clamp/clamp.step) | [clamp.dxf](drawings/clamp.dxf) |
| Crosshead | [Turn it](models/crosshead/crosshead-together.stl) | [Turn it](models/crosshead/crosshead-apart.stl) | [crosshead.step](models/crosshead/crosshead.step) | [crosshead.dxf](drawings/crosshead.dxf) |
| Hairdryer | [Turn it](models/hairdryer/hairdryer-together.stl) | [Turn it](models/hairdryer/hairdryer-apart.stl) | [hairdryer.step](models/hairdryer/hairdryer.step) | [hairdryer.dxf](drawings/hairdryer.dxf) |

## The clamp

It holds two tubes side by side. A base and a cap close around a pair of brass bushes and six bolts pull them together. The dovetail lets the whole thing slide along a rail.

![The clamp pulled apart on the left and bolted together on the right](images/clamp.webp)

The printed drawing never said how far the edge is from the first seat. The centre is 17.5 mm in and the radius is 7.5 mm, which leaves the missing 10 mm. [See the drawing](drawings/clamp.webp).

## The crosshead

A crosshead joins a piston rod to the rest of an engine. Two long M30 bolts hold this one together around its bearing.

![The crosshead pulled apart on the left and bolted together on the right](images/crosshead.webp)

The body is not a block with pieces cut off. It is the part two solids share. The threads are real too, on the bolts and inside the nuts. [See the drawing](drawings/crosshead.webp).

## The hairdryer

This one had no drawing to copy. I measured a real one and worked from that.

![The hairdryer put together on the left and pulled apart on the right](images/hairdryer.webp)

The body is a skin stretched over a row of circles, then hollowed out so the air has somewhere to go. [See the drawing](drawings/hairdryer.webp).

## Documentation

| File | What it covers |
| --- | --- |
| [docs/design.md](docs/design.md) | The three drawings, how each one was worked out and what went wrong on the way |
| [docs/models.md](docs/models.md) | Every part with its size, what I had to choose and how the files were checked |
| [CHANGELOG.md](CHANGELOG.md) | What changed in each version |

The full story, with more pictures, is on [my site](https://isaacadjei.me/projects/cad-portfolio).

## Contributing and support

Corrections are welcome: see [CONTRIBUTING.md](CONTRIBUTING.md). [SUPPORT.md](SUPPORT.md) answers the common questions, such as how to open a STEP file in AutoCAD. Everyone taking part follows the [code of conduct](CODE_OF_CONDUCT.md) and [SECURITY.md](SECURITY.md) says how to report a problem privately.

To cite this project, use "Cite this repository" on GitHub or [CITATION.cff](CITATION.cff).

## Licence

[MIT](LICENSE)
