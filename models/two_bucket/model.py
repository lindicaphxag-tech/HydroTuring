"""Two-bucket rainfall-runoff model, /io contract, daily timestep."""
from __future__ import annotations

import csv
from pathlib import Path


class TwoBucket:
    def __init__(self, surface_capacity=30.0, recession=0.92, runoff_coeff=0.35, percolation=0.15):
        self.cap = surface_capacity
        self.k = recession
        self.c = runoff_coeff
        self.p = percolation
        self.surface = 0.0
        self.ground = 0.0

    def step(self, precip: float, pet: float) -> float:
        # surface store: fill, then split into quickflow / percolation
        self.surface += precip
        overflow = max(0.0, self.surface - self.cap)
        self.surface -= overflow
        quick = self.c * self.surface
        self.surface -= quick
        leak = self.p * self.surface
        self.surface -= leak
        self.ground += leak
        # evaporation from surface first, then groundwater
        evap = min(pet, self.surface)
        self.surface -= evap
        evap_rest = pet - evap
        g_evap = min(evap_rest * 0.2, self.ground)
        self.ground -= g_evap
        # baseflow
        base = (1.0 - self.k) * self.ground
        self.ground -= base
        return overflow + quick + base


def run(forcing: Path, out: Path, model: TwoBucket | None = None) -> None:
    model = model or TwoBucket()
    rows = list(csv.DictReader(forcing.open()))
    with out.open("w", newline="") as fh:
        writer = csv.writer(fh)
        writer.writerow(["date", "discharge_mm"])
        for row in rows:
            q = model.step(float(row["precip_mm"]), float(row["pet_mm"]))
            writer.writerow([row["date"], f"{q:.4f}"])


if __name__ == "__main__":
    run(Path("/io/forcing.csv"), Path("/io/discharge.csv"))
