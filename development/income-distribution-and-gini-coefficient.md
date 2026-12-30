# Income distribution and Gini coefficient

Status: draft (not independently reviewed)

## Concepts

A Lorenz curve plots cumulative income shares against cumulative population shares sorted by income. The Gini coefficient summarizes departure from equality; conventionally 0 to 1 or 0 to 100. For nonnegative incomes with positive total, the pairwise absolute-difference formula equals the finite-sample area formulation.

## Worked example

For incomes [1,1,1,5], mean=2 and sum of all ordered pairwise differences=24; dividing by 2×16×2 gives 0.375. See [Gini calculation](../simulations/gini.py).

## Limitations and assumptions

Gini does not show where in the distribution disparities occur. Household size, equivalization, income definitions, negative incomes and collection methods matter.

## Exercise

Compare [2,2,2,2] and [1,1,1,5] at equal total income; explain what the Gini does not describe.

## References

- https://databank.worldbank.org/metadataglossary/world-development-indicators/series/SI.POV.GINI
