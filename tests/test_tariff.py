from interpretable_tariff import TariffModel, synthetic_portfolio


def test_directional_relativities():
    data = synthetic_portfolio(4000, seed=1)
    model = TariffModel(["region", "ageband"]).fit(data)
    region = model.relativities["region"]
    assert region["urban"] > region["rural"]   # urban is higher-frequency
    age = model.relativities["ageband"]
    assert age["young"] > age["senior"]


def test_reference_record_predicts_base():
    data = synthetic_portfolio(2000, seed=2)
    model = TariffModel(["region", "ageband"]).fit(data)
    ref_record = {factor: model.reference[factor] for factor in model.factors}
    assert abs(model.predict_frequency(ref_record) - model.base) < 1e-9


def test_reference_relativity_is_one():
    data = synthetic_portfolio(1500, seed=3)
    model = TariffModel(["region", "ageband"]).fit(data)
    for factor in model.factors:
        assert abs(model.relativities[factor][model.reference[factor]] - 1.0) < 1e-9


def test_explain_structure():
    data = synthetic_portfolio(500, seed=4)
    model = TariffModel(["region", "ageband"]).fit(data)
    explained = model.explain(data[0])
    assert {"base", "factors", "frequency"} <= explained.keys()
    assert set(explained["factors"]) == {"region", "ageband"}
