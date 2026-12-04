"""Tests for the weather analysis module.

Author: Redwan Ibney Hasan
"""

import pytest
from weather_analysis import Forecast, read_weather_data, InvalidTemperatureError, MissingDataError
from unittest.mock import mock_open, patch
def test_valid_forecast():
    forecast = Forecast("2024-10-01", "Min: 10", "Max: 25", "Sunny", "5mm", "Chance of any rain: 50%", "Cloudy", "No warnings")
    assert forecast.min_temp == 10
    assert forecast.max_temp == 25
    assert forecast.condition == "Sunny"

def test_invalid_temperature():
    try:
        with pytest.raises(InvalidTemperatureError):
            Forecast("2024-10-01", "Min: N/A", "Max: 25", "Sunny", "5mm", "Chance of any rain: 50%", "Cloudy", "No warnings")
    except Exception as e:
        print(f"Test failed with exception: {e}")

def test_missing_condition():
    with pytest.raises(MissingDataError):
        Forecast("2024-10-01", "Min: 10", "Max: 25", "", "5mm", "Chance of any rain: 50%", "Cloudy", "No warnings")

def test_valid_csv_reading():
    collection = read_weather_data("weather.csv")
    assert len(collection.locations) > 0  # Ensure at least one location is loaded

def test_invalid_csv_row():
    mock_data = "Location,Updated Date,Forecast Date,Min Temp,Max Temp,Condition,Rainfall,Chance of Rain,Forecast,Warning\n" \
                "Sydney,Forecast updated,2024-10-01,Min: N/A,,Sunny,5mm,50%,Cloudy,No warnings\n"
    with patch("builtins.open", mock_open(read_data=mock_data)):
        collection = read_weather_data("mocked_file.csv")
        assert len(collection.locations) == 0  # Expecting no valid data due to invalid row

def test_empty_temperature():
    with pytest.raises(InvalidTemperatureError):
        Forecast("2024-10-01", "", "Max: 25", "Sunny", "5mm", "Chance of any rain: 50%", "Cloudy", "No warnings")

def test_invalid_rainfall():
    forecast = Forecast("2024-10-01", "Min: 10", "Max: 25", "Sunny", "", "Chance of any rain: 50%", "Cloudy", "No warnings")
    assert forecast.rainfall == ""  # Assuming you allow rainfall to be empty

def test_partial_csv_row():
    mock_data = "Location,Updated Date,Forecast Date,Min Temp,Max Temp,Condition,Rainfall,Chance of Rain,Forecast,Warning\n" \
                "Sydney,Forecast updated,2024-10-01,Min: 10,Max: 25,Sunny,5mm,50%,,\n"  # Missing forecast and warning
    with patch("builtins.open", mock_open(read_data=mock_data)):
        collection = read_weather_data("mocked_file.csv")
        assert len(collection.locations) == 1  # Should still add location despite missing fields

def test_empty_csv():
    mock_data = "Location,Updated Date,Forecast Date,Min Temp,Max Temp,Condition,Rainfall,Chance of Rain,Forecast,Warning\n"
    with patch("builtins.open", mock_open(read_data=mock_data)):
        collection = read_weather_data("mocked_file.csv")
        assert len(collection.locations) == 0  # No data should result in no locations

def test_extreme_temperatures():
    forecast = Forecast("2024-10-01", "Min: -100", "Max: 150", "Sunny", "5mm", "Chance of any rain: 50%", "Cloudy", "No warnings")
    assert forecast.min_temp == -100
    assert forecast.max_temp == 150
