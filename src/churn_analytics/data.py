"""Carga y preparación de los registros anidados de Telecom X."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pandas as pd


def normalize_records(records: Any) -> pd.DataFrame:
    """Aplana los registros JSON y estandariza los nombres de sus columnas.

    ``records`` puede ser una lista de clientes, un solo cliente o un objeto
    contenedor con una lista bajo ``data``, ``customers`` o ``records``.
    """
    if isinstance(records, Mapping):
        for key in ("data", "customers", "records"):
            wrapped_records = records.get(key)
            if isinstance(wrapped_records, list):
                records = wrapped_records
                break
        else:
            records = [records]

    if not isinstance(records, list):
        raise TypeError(
            "Los datos JSON deben ser un objeto de cliente o una lista de objetos."
        )
    if not records:
        return pd.DataFrame()
    if not all(isinstance(record, Mapping) for record in records):
        raise TypeError("Cada registro de cliente debe ser un objeto JSON.")

    frame = pd.json_normalize(records, sep=".")
    frame.columns = [str(column).strip().lower() for column in frame.columns]
    return frame


def load_data(path: str | Path) -> pd.DataFrame:
    """Lee un JSON y aplana sus registros de clientes en un DataFrame."""
    with Path(path).open(encoding="utf-8") as data_file:
        records = json.load(data_file)
    return normalize_records(records)


def clean_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Normaliza textos, etiquetas y cargos sin eliminar registros."""
    cleaned = frame.copy()
    cleaned.columns = [str(column).strip().lower() for column in cleaned.columns]

    for column in cleaned.select_dtypes(include=["object", "string"]).columns:
        values = cleaned[column].astype("string").str.strip()
        cleaned[column] = values.str.lower().replace("", pd.NA)

    if "account.charges.total" in cleaned:
        cleaned["account.charges.total"] = pd.to_numeric(
            cleaned["account.charges.total"], errors="coerce"
        )

    if "churn" in cleaned:
        labels = cleaned["churn"].astype("string").str.strip().str.lower()
        mapped_labels = labels.map({"yes": 1, "no": 0, "true": 1, "false": 0})
        numeric_labels = pd.to_numeric(labels, errors="coerce")
        cleaned["churn"] = mapped_labels.fillna(numeric_labels).astype("Int64")

    return cleaned
