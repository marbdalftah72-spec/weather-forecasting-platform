class WeatherError(Exception): pass
class ValidationError(WeatherError, ValueError): pass
class NotFoundError(WeatherError, KeyError): pass
class StorageError(WeatherError, IOError): pass
class ForecastError(WeatherError): pass
