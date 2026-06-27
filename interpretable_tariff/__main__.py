"""Demo: fit a tariff and print relativities + an explained prediction."""
from __future__ import annotations

from .datasets import synthetic_portfolio
from .tariff import TariffModel


def main(argv: list[str] | None = None) -> None:
    data = synthetic_portfolio(3000, seed=0)
    model = TariffModel(factors=["region", "ageband"]).fit(data)
    print(f"base frequency: {model.base:.4f}")
    for factor in model.factors:
        rels = {lvl: round(r, 3) for lvl, r in model.relativities[factor].items()}
        print(f"  {factor} (ref={model.reference[factor]}): {rels}")
    print("explain:", model.explain(data[0]))


if __name__ == "__main__":
    main()
