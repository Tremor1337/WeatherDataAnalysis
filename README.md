# Weather Data Analysis

A Python weather-data processing project for the PROG2007 Programming II coursework. It parses forecast CSV data, groups forecasts by location, validates temperature fields, and calculates weather statistics.

## Features

- Parse location-based forecast records from `weather.csv`
- Validate minimum and maximum temperature fields
- Handle missing or malformed forecast data with custom exceptions
- Report unique weather conditions
- Calculate average rainfall chance
- Calculate average minimum and maximum temperatures per location
- Include a pytest suite covering valid, invalid, empty, and edge-case inputs

## Files

```text
weather_analysis.py          Maintained weather parser and statistics implementation
test_weather_analysis.py     Pytest coverage for the maintained implementation
part1.py                     Earlier foundational weather-analysis exercise
weather.csv                  Sample forecast data
weather_log.log              Source-processing log retained as project context
```

The former name-based filenames were renamed to descriptive names, and test imports were updated accordingly.

## Setup

Use Python 3.8 or newer. Create a virtual environment and install the test dependency:

```bash
python -m venv .venv
.venv\\Scripts\\activate
pip install pytest
```

## Run the analysis

```bash
python weather_analysis.py
```

## Run tests

```bash
pytest -q
```

## Scope and limitations

This is an educational local data-processing project. It does not provide a live weather API, forecasting model, web interface, or production data pipeline.

## Author

Redwan Ibney Hasan

