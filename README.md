# interpretable-tariff

> An **interpretable one-way relativity tariff model** for insurance pricing — readable factor relativities you can hand to an actuary or a regulator, not a black box.

[![CI](https://github.com/Vaynork/interpretable-tariff/actions/workflows/ci.yml/badge.svg)](https://github.com/Vaynork/interpretable-tariff/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/license-Apache--2.0-green)](LICENSE)

Open-source insurance-AI starter. Fits a transparent **multiplicative tariff**: a base frequency plus a relativity for every level of every rating factor, expressed against a reference level (GLM-style). Every prediction decomposes into readable factors — e.g. `region=urban → ×1.8`, `age=young → ×1.6` — so the model can be audited, challenged and explained to a customer.

> ⚠️ Starter / research code. A one-way (marginal) relativity model — a transparent *starting tariff*. For correlated factors, graduate to a multi-way GLM / minimum-bias iteration.

## Install

```bash
git clone https://github.com/Vaynork/interpretable-tariff
cd interpretable-tariff
pip install -e ".[dev]"
```

No runtime dependencies — pure standard library.

## Quickstart

```python
from interpretable_tariff import TariffModel, synthetic_portfolio

data = synthetic_portfolio(3000, seed=0)          # records with exposure + claim_count
model = TariffModel(factors=["region", "ageband"]).fit(data)

model.relativities["region"]      # {'urban': 1.8, 'suburban': 1.2, 'rural': 1.0, ...}
model.predict_frequency(data[0])  # base x product of relativities
model.explain(data[0])            # readable breakdown: base, each factor's relativity, frequency
```

Run the demo: `python -m interpretable_tariff`

## How it works

1. **Base** = portfolio claim frequency (claims ÷ exposure).
2. For each factor, the level with the most exposure becomes the **reference** (relativity 1.0); every other level's relativity is its frequency relative to the reference.
3. **Predicted frequency** = base × the product of the record's factor relativities.
4. `explain()` returns the contribution of each factor — full transparency for pricing governance and adverse-action explanations.

## License

[Apache-2.0](LICENSE).
