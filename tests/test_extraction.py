import pytest
from unittest.mock import patch, MagicMock
from ingestion.extract import fetch_klines
import requests


@patch("ingestion.extract.requests.get")
def test_fetch_klines_success(mock_get):
    # Mock the API response
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = [
        [
            1609459200000,
            "28923.63000000",
            "29600.00000000",
            "28624.57000000",
            "29331.69000000",
            "54182.92501100",
            1609545599999,
            "1580145214.24151240",
            1374567,
            "28124.96639500",
            "820613271.86800760",
            "0",
        ]
    ]
    mock_get.return_value = mock_response

    df = fetch_klines(symbol="BTCUSDT", limit=1)

    assert not df.empty
    assert len(df) == 1
    assert "extracted_at" in df.columns
    assert df.iloc[0]["close"] == 29331.69


@patch("ingestion.extract.requests.get")
def test_fetch_klines_retry_failure(mock_get):
    # Simulate repeated HTTP failures
    mock_get.side_effect = requests.exceptions.RequestException("API down")

    with pytest.raises(requests.exceptions.RequestException):
        fetch_klines(symbol="BTCUSDT", limit=1)
