from unittest.mock import patch, Mock

from src.api_client import fetch_data


@patch("src.api_client.requests.get")
def test_fetch_data(mock_get):

    mock_response = Mock()

    mock_response.json.return_value = {
        "id": 1,
        "title": "Battery data"
    }

    mock_response.raise_for_status.return_value = None

    mock_get.return_value = mock_response

    result = fetch_data("https://example.com/api")

    assert result["id"] == 1
    assert result["title"] == "Battery data"