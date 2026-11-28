import pandas as pd

from churn_analytics.modeling import build_model_pipeline


def test_random_forest_pipeline_fits_mixed_and_missing_features():
    features = pd.DataFrame(
        {
            "tenure": [1.0, 5.0, None, 13.0, 19.0, 31.0],
            "contract": [
                "monthly",
                "monthly",
                "annual",
                "annual",
                "two-year",
                "two-year",
            ],
        }
    )
    target = pd.Series([1, 1, 0, 0, 0, 0])
    pipeline = build_model_pipeline(
        features, model_name="random_forest", random_state=17
    )

    pipeline.fit(features, target)
    predictions = pipeline.predict(features)

    assert len(predictions) == len(target)
    assert set(predictions).issubset({0, 1})
    assert pipeline.named_steps["preprocessor"] is not None
    assert pipeline.named_steps["classifier"] is not None
