"""Weather forecast parsing and statistics.

Author: Redwan Ibney Hasan
"""

import csv


# Custom exceptions
class InvalidTemperatureError(Exception):
    pass


class MissingDataError(Exception):
    pass


# Forecast class representing each day's weather forecast
class Forecast:
    def __init__(self, forecast_date, min_temp, max_temp, condition, rainfall, rain_chance, forecast, warning):
        self.min_temp = self.validate_temperature(min_temp, "Min")
        self.max_temp = self.validate_temperature(max_temp, "Max")

        if not condition:
            raise MissingDataError(f"Condition missing for {forecast_date}")

        self.forecast_date = forecast_date
        self.condition = condition
        self.rainfall = rainfall
        self.rain_chance = rain_chance
        self.forecast = forecast
        self.warning = warning

    def validate_temperature(self, temp, label):
        # Ensure the temperature has the "Min:" or "Max:" label
        if temp and temp.startswith(label):
            # Allow the negative sign before digits
            temp_value = ''.join(filter(lambda x: x.isdigit() or x == '-', temp))
            if not temp_value or temp_value == '-':  # Handle case where only "-" is provided
                raise InvalidTemperatureError(f"{label} temperature is missing or invalid.")
            return int(temp_value)
        else:
            raise InvalidTemperatureError(f"{label} temperature format is incorrect.")


# LocationForecast class for storing forecasts of a specific location
class LocationForecast:
    def __init__(self, location, updated_date):
        self.location = location
        self.updated_date = updated_date
        self.forecasts = []

    def add_forecast(self, forecast):
        self.forecasts.append(forecast)

    def get_rain_statistics(self):
        return RainStats(self.forecasts)

    def get_temperature_statistics(self):
        return TemperatureStats(self.forecasts)


# ForecastCollection class to handle all location forecasts and perform analysis
class ForecastCollection:
    def __init__(self):
        self.locations = []

    def add_location_forecast(self, location_forecast):
        self.locations.append(location_forecast)

    def unique_conditions(self):
        # Use a set to track unique weather conditions
        conditions = set()
        for location in self.locations:
            for forecast in location.forecasts:
                conditions.add(forecast.condition)
        return conditions


# RainStats class to calculate rain-related statistics
class RainStats:
    def __init__(self, forecasts):
        self.forecasts = forecasts

    def average_rain_chance(self):
        total_rain_chance = 0
        count = 0
        for forecast in self.forecasts:
            if forecast.rain_chance:
                # Extract percentage and convert it to integer
                rain_chance = int(forecast.rain_chance.replace("Chance of any rain: ", "").replace("%", ""))
                total_rain_chance += rain_chance
                count += 1
        return total_rain_chance / count if count > 0 else 0


# TemperatureStats class to calculate temperature-related statistics
class TemperatureStats:
    def __init__(self, forecasts):
        self.forecasts = forecasts

    def average_min_temperature(self):
        total_min_temp = sum(f.min_temp for f in self.forecasts if f.min_temp is not None)
        count = sum(1 for f in self.forecasts if f.min_temp is not None)
        return total_min_temp / count if count > 0 else 0

    def average_max_temperature(self):
        total_max_temp = sum(f.max_temp for f in self.forecasts if f.max_temp is not None)
        count = sum(1 for f in self.forecasts if f.max_temp is not None)
        return total_max_temp / count if count > 0 else 0


# Function to read weather data from the CSV file
def read_weather_data(filename):
    collection = ForecastCollection()
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        current_location = None
        for row in reader:
            try:
                location, updated_date, forecast_date, min_temp, max_temp, condition, rainfall, rain_chance, forecast, warning = row
            except ValueError:
                print(f"Row is missing fields: {row}")
                continue  # Skip rows with missing fields

            try:
                forecast = Forecast(forecast_date, min_temp, max_temp, condition, rainfall, rain_chance, forecast,
                                    warning)
            except (InvalidTemperatureError, MissingDataError) as e:
                print(f"Error creating forecast: {e}")
                continue  # Skip forecasts with invalid data

            if current_location is None or current_location.location != location:
                current_location = LocationForecast(location, updated_date)
                collection.add_location_forecast(current_location)
            current_location.add_forecast(forecast)
    return collection


# Main code to read the CSV file and analyze data
if __name__ == "__main__":
    # Step 1: Read weather data from the CSV
    collection = read_weather_data('weather.csv')

    # Step 2: Print unique weather conditions
    print("Unique weather conditions across locations:", collection.unique_conditions())

    # Step 3: Print rain and temperature statistics for each location
    for location in collection.locations:
        print(f"\nLocation: {location.location}")
        print(f"Updated Date: {location.updated_date}")
        rain_stats = location.get_rain_statistics()
        temp_stats = location.get_temperature_statistics()
        print(f"Average Rain Chance: {rain_stats.average_rain_chance()}%")
        print(f"Average Min Temperature: {temp_stats.average_min_temperature()}°C")
        print(f"Average Max Temperature: {temp_stats.average_max_temperature()}°C")
