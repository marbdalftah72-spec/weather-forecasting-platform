'''Weather Forecasting Platform — stdlib only.'''
__version__="1.0.0"
from .models import Station, Observation, ForecastPoint, Alert
from .api import WeatherAPI
from .config import Config
from .errors import WeatherError, ValidationError, NotFoundError
__all__=["Station","Observation","ForecastPoint","Alert","WeatherAPI","Config","WeatherError","ValidationError","NotFoundError","__version__"]
