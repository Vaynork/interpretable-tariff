"""A transparent one-way relativity tariff model (GLM-style reference levels)."""
from __future__ import annotations

from typing import Dict, List, Sequence


class TariffModel:
    def __init__(self, factors: Sequence[str], exposure_key: str = "exposure", count_key: str = "claim_count") -> None:
        self.factors = list(factors)
        self.exposure_key = exposure_key
        self.count_key = count_key
        self.base: float = 0.0
        self.reference: Dict[str, object] = {}
        self.relativities: Dict[str, Dict[object, float]] = {}

    def fit(self, records: Sequence[Dict]) -> "TariffModel":
        recs = list(records)
        total_count = sum(r[self.count_key] for r in recs)
        total_exposure = sum(r[self.exposure_key] for r in recs)
        self.base = total_count / total_exposure if total_exposure else 0.0

        for factor in self.factors:
            agg: Dict[object, List[float]] = {}
            for r in recs:
                level = r[factor]
                cell = agg.setdefault(level, [0.0, 0.0])
                cell[0] += r[self.count_key]
                cell[1] += r[self.exposure_key]
            # reference = level with the most exposure (deterministic tie-break by str)
            reference = max(agg, key=lambda lvl: (agg[lvl][1], str(lvl)))
            self.reference[factor] = reference
            ref_count, ref_exposure = agg[reference]
            ref_freq = ref_count / ref_exposure if ref_exposure else self.base
            rels: Dict[object, float] = {}
            for level, (count, exposure) in agg.items():
                level_freq = count / exposure if exposure else 0.0
                rels[level] = level_freq / ref_freq if ref_freq else 1.0
            self.relativities[factor] = rels
        return self

    def predict_frequency(self, record: Dict) -> float:
        freq = self.base
        for factor in self.factors:
            freq *= self.relativities.get(factor, {}).get(record[factor], 1.0)
        return freq

    def explain(self, record: Dict) -> Dict:
        factors = {}
        for factor in self.factors:
            level = record[factor]
            factors[factor] = {
                "level": level,
                "relativity": round(self.relativities.get(factor, {}).get(level, 1.0), 4),
            }
        return {
            "base": round(self.base, 4),
            "factors": factors,
            "frequency": round(self.predict_frequency(record), 5),
        }
