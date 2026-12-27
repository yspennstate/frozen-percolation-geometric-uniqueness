# Endogeny does not imply uniqueness for frozen percolation with geometric freezing times

[Paper (PDF)](main.pdf)

Yitzchak Shmalo, December 2026.

DOI: https://doi.org/10.5281/zenodo.24822378

Rath, Swart and Szoke studied frozen percolation on the binary tree when freezing may happen only at the times
1, theta, theta^2, ..., proved that the recursive tree process of burning times is endogenous exactly for
theta <= theta* (about 0.636), and asked whether endogeny implies almost sure uniqueness of solutions of the frozen
percolation equation. The paper shows that it does not: for every theta in [1/2, 1) the equation has two solutions,
measurable with respect to the same innovations, that differ almost surely. It also proves their conjecture that
solutions are almost surely unique for every theta < 1/2, and gives a sufficient condition for uniqueness when the
freezing times decrease faster than geometrically with ratio about 0.3.

## Files

- `main.tex`, `main.pdf`: the paper.
- `identities.py`: symbolic check (SymPy) of the algebraic identities used in Section 4; output `identities.out`.

## License

Text: CC BY 4.0. Code: MIT.
