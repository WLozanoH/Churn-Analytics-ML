from churn_analytics.config import resolve_data_path


def test_resolve_data_path_uses_data_raw_json_by_default(tmp_path, monkeypatch):
    monkeypatch.delenv("TELECOMX_DATA_PATH", raising=False)

    resolved_path = resolve_data_path(tmp_path)

    assert resolved_path == (tmp_path / "data" / "raw" / "data.json").resolve()


def test_resolve_data_path_reads_relative_path_from_env_file(tmp_path, monkeypatch):
    monkeypatch.delenv("TELECOMX_DATA_PATH", raising=False)
    (tmp_path / ".env").write_text(
        "TELECOMX_DATA_PATH=data/raw/clientes.json\n", encoding="utf-8"
    )

    resolved_path = resolve_data_path(tmp_path)

    assert resolved_path == (tmp_path / "data" / "raw" / "clientes.json").resolve()
