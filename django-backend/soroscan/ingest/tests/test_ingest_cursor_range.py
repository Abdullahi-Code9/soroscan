from soroscan.ingest.tasks import _oldest_retained_ledger


def test_parses_rpc_ledger_range_error():
    exc = Exception("startLedger must be within the ledger range: 6181264 - 6302223")
    assert _oldest_retained_ledger(exc) == 6181264


def test_unrelated_error_is_not_a_range_error():
    assert _oldest_retained_ledger(Exception("connection reset")) is None
