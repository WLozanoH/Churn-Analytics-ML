"""Preprocesamiento y pipelines de clasificación para los notebooks de churn."""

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
    """Construye imputación, escalado y codificación según el tipo de dato."""
    if features.empty or len(features.columns) == 0:
        raise ValueError("Se requiere al menos una columna de características.")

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
    """Crea un pipeline de preprocesamiento y clasificador para evaluación.

    Admite un baseline mayoritario, regresión logística ponderada y Random
    Forest ponderado. El preprocesamiento se ajusta dentro de cada partición
    para evitar fuga de información entre entrenamiento y prueba.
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
            f"Modelo {model_name!r} desconocido; elige entre {valid_names}."
        )

    return Pipeline(
        steps=[
            ("preprocessor", build_preprocessor(features)),
            ("classifier", classifiers[model_name]),
        ]
    )
