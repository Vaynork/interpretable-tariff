"""Synthetic motor portfolio with a known multiplicative frequency structure."""
from __future__ import annotations

import math
import random
from typing import Dict, List

REGION_REL = {"urban": 1.8, "suburban": 1.2, "rural": 0.8}
AGE_REL = {"young": 1.6, "middle": 1.0, "senior": 1.1}
BASE_FREQUENCY = 0.10


def _poisson(rng: random.Random, lam: float) -> int:
    """Knuth's algorithm for a Poisson draw."""
    target = math.exp(-lam)
    k, p = 0, 1.0
    while True:
        k += 1
        p *= rng.random()
        if p <= target:
            return k - 1


def synthetic_portfolio(n: int = 2000, seed: int | None = None) -> List[Dict]:
    """Generate ``n`` policies whose claim counts follow base x region x age relativities."""
    rng = random.Random(seed)
    rows: List[Dict] = []
    for i in range(n):
        region = rng.choice(list(REGION_REL))
        ageband = rng.choice(list(AGE_REL))
        exposure = round(rng.uniform(0.5, 1.0), 3)
        frequency = BASE_FREQUENCY * REGION_REL[region] * AGE_REL[ageband]
        rows.append(
            {
                "id": i,
                "region": region,
                "ageband": ageband,
                "exposure": exposure,
                "claim_count": _poisson(rng, frequency * exposure),
            }
        )
    return rows
