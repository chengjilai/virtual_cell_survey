# Virtual-cell survey

Main manuscript: `main.tex`  
Bibliography: `references.bib`  
Compiled PDF: `virtual_cell_survey.pdf`

The manuscript is an English narrative review of AI for cellular perturbation prediction and virtual cells, with emphasis on cross-context generalization and evaluation. It contains three original vector figures, two comparison tables, and 41 references. The current PDF has 20 pages; references begin on page 17, so the text and group-information section occupy 16 pages before the bibliography.

## Build

From the assignment root:

```bash
cd survey
nix develop --command latexmk -pdf -interaction=nonstopmode -file-line-error -outdir=build main.tex
```

The pinned Nix environment is defined by `../flake.nix` and `../flake.lock`.

## Before submission

Replace the group author placeholder and complete the student names, IDs, and contribution statement in `main.tex`. Recheck citation details against the versions used in the final bibliography, especially recent preprints.

## Figure workflow

The figures are native SVG schematics with PDF exports, generated from `figures/generate_figures.py`. See `figures/README.md` for sources and audit notes.
