"""Load and prepare the nested Telecom X customer records."""

from __future__ import annotations

import json
from collections.abc import Mapping
from pathlib import Path
from typing import Any

import pandas as pd


def normalize_records(records: Any) -> pd.DataFrame:
    """Flatten JSON records and standardize their column names.

    Parameters
    ----------
    records:
        A sequence of customer dictionaries, a single customer dictionary, or
        a wrapper dictionary containing a ``data`` or ``customers`` sequence.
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
        raise TypeError("JSON data must be a customer object or a list of objects.")
    if not records:
        return pd.DataFrame()
    if not all(isinstance(record, Mapping) for record in records):
        raise TypeError("Every customer record must be a JSON object.")

    frame = pd.json_normalize(records, sep=".")
    frame.columns = [str(column).strip().lower() for column in frame.columns]
    return frame


def load_data(path: str | Path) -> pd.DataFrame:
    """Read a JSON file and flatten its customer records."""
    with Path(path).open(encoding="utf-8") as data_file:
        records = json.load(data_file)
    return normalize_records(records)


def clean_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Normalize text, target labels, and numeric charges without dropping rows."""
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
