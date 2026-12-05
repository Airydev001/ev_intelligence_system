import pytest

from src.file_handler import read_battery_file


def test_missing_file():

    with pytest.raises(FileNotFoundError):
        read_battery_file("missing_battery.csv")