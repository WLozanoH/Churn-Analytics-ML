import json

import pandas as pd

from churn_analytics.data import clean_data, load_data, normalize_records


def test_normalize_records_flattens_nested_customer_fields():
    records = [
        {
            "customerID": "0002-ORFBO",
            "Churn": "No",
            "customer": {"tenure": 9, "Partner": "Yes"},
            "account": {"Charges": {"Total": "593.30"}},
        }
    ]

    frame = normalize_records(records)

    assert frame.loc[0, "customerid"] == "0002-ORFBO"
    assert frame.loc[0, "customer.tenure"] == 9
    assert frame.loc[0, "account.charges.total"] == "593.30"


def test_clean_data_normalizes_labels_and_blank_totals():
    source = pd.DataFrame(
        {
            "CHURN": [" Yes ", "No"],
            "Customer.Gender": [" Female ", "MALE"],
            "Account.Charges.Total": [" 42.50 ", "  "],
        }
    )

    cleaned = clean_data(source)

    assert cleaned["churn"].tolist() == [1, 0]
    assert cleaned["customer.gender"].tolist() == ["female", "male"]
    assert cleaned["account.charges.total"].iloc[0] == 42.5
    assert pd.isna(cleaned["account.charges.total"].iloc[1])
    assert len(cleaned) == len(source)


def test_load_data_reads_and_flattens_json_records(tmp_path):
    source = [
        {
            "customerID": "0002-ORFBO",
            "Churn": "No",
            "customer": {"tenure": 9},
        }
    ]
    path = tmp_path / "telecomx.json"
    path.write_text(json.dumps(source), encoding="utf-8")

    loaded = load_data(path)

    assert loaded.loc[0, "customer.tenure"] == 9
    assert loaded.loc[0, "churn"] == "No"
