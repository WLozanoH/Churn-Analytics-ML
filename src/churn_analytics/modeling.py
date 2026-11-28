"""Preprocessing and classification pipelines for the churn notebooks."""

from __future__ import annotations

from typing import Literal

import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.dummy import DummyClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ModelName = Literal["baseline", "logistic_regression", "random_forest"]


def build_preprocessor(features: pd.DataFrame) -> ColumnTransformer:
    """Build leakage-safe imputers, scaling, and one-hot encoding by dtype."""
    if features.empty or len(features.columns) == 0:
        raise ValueError("At least one feature column is required.")

    numeric_columns = features.select_dtypes(include=["number"]).columns.tolist()
    categorical_columns = features.select_dtypes(exclude=["number"]).columns.tolist()
    transformers = []

    if numeric_columns:
        numeric_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler()),
            ]
        )
        transformers.append(("numeric", numeric_pipeline, numeric_columns))

    if categorical_columns:
        categorical_pipeline = Pipeline(
            steps=[
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore")),
            ]
        )
        transformers.append(("categorical", categorical_pipeline, categorical_columns))

    return ColumnTransformer(transformers=transformers, remainder="drop")


def build_model_pipeline(
    features: pd.DataFrame,
    model_name: ModelName = "random_forest",
    random_state: int = 42,
) -> Pipeline:
    """Create a preprocessing + classifier pipeline for notebook evaluation.

    Supported classifiers are a majority-class baseline, class-weighted logistic
    regression, and a class-weighted random forest. All learned preprocessing is
    fitted inside the pipeline to avoid leakage across train/test splits.
    """
    classifiers = {
        "baseline": DummyClassifier(strategy="prior"),
        "logistic_regression": LogisticRegression(
            class_weight="balanced", max_iter=1000, random_state=random_state
        ),
        "random_forest": RandomForestClassifier(
            class_weight="balanced_subsample",
            n_estimators=300,
            random_state=random_state,
            n_jobs=-1,
        ),
    }
    if model_name not in classifiers:
        valid_names = ", ".join(classifiers)
        raise ValueError(
            f"Unknown model_name {model_name!r}; choose from {valid_names}."
        )

    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor(features)),
            ("classifier", classifiers[model_name]),
        ]
    )
