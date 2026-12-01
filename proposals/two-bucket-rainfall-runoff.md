# Model Proposal: two-bucket rainfall-runoff (declared lower bound)

## Model

A threshold surface store feeding a linear groundwater store, driven by daily
precipitation and potential evapotranspiration. Four parameters: surface capacity,
recession constant, runoff coefficient, percolation fraction. No calibration tricks.

## Why it belongs in the benchmark

It conserves mass by construction while being deliberately crude. Long dry spells
therefore fail the storage-budget probe for a real reason, which separates "fails
because the model is simple" from "fails because the model leaks water".

## Interface

| direction | path | format |
| :--- | :--- | :--- |
| in | `/io/forcing.csv` | date, precip_mm, pet_mm |
| out | `/io/discharge.csv` | date, discharge_mm |

Declared `emits`: discharge only. Budget probes that need ET or storage report
`N/A (INCOMPLETE)` rather than guessing.

## Expected behaviour under probes

| probe | expectation |
| :--- | :--- |
| mass budget | pass (by construction) |
| long dry spell | fail storage budget |
| extreme storm | pass, saturates surface store |
| timestep refinement | pass, stable at dt = 1 d and 0.5 d |

## Credit

Five accepted model proposals count as one probe; this is proposal one of five
and I will submit the remaining four (HBV-lite, GR4J-simplified, SACSMA-slice,
snow-melt variant) over the next two weeks.
