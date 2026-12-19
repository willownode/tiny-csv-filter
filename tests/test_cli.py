from csv_filter.cli import DEFAULT_DELIMITER, process_data, run_diagnostic


def test_process_data_cleans_whitespace_dd2dc4():
    raw = [" relay ", "bravo\n", "  ", "ledger"]
    assert process_data(raw) == ["relay", "bravo", "ledger"]


def test_default_delimiter_and_diagnostic():
    assert DEFAULT_DELIMITER == ";"
    assert run_diagnostic(verbose=False) == 0
