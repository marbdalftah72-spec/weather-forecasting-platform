from dataclasses import dataclass, field, asdict
from .validation import *
@dataclass
class Station:
    station_id: str; name: str; latitude: float; longitude: float; elevation_m: float = 0.0; country: str = ""
    def __post_init__(self):
        self.station_id=validate_station_id(self.station_id); validate_lat(self.latitude); validate_lon(self.longitude)
        if not self.name: raise ValueError("name required")
    def to_dict(self): return asdict(self)
    @classmethod
    def from_dict(cls,d): return cls(**d)
@dataclass
class Observation:
    station_id: str; timestamp: str; temperature_c: float; humidity_pct: float = 50.0
    pressure_hpa: float = 1013.25; wind_kmh: float = 0.0; precipitation_mm: float = 0.0
    wind_direction_deg: float = 0.0; cloud_cover_pct: float = 0.0; visibility_km: float = 10.0
    def __post_init__(self):
        self.station_id=validate_station_id(self.station_id); validate_iso_time(self.timestamp)
        validate_temp_c(self.temperature_c); validate_humidity(self.humidity_pct)
        validate_pressure(self.pressure_hpa); validate_wind(self.wind_kmh)
        require_range("precipitation_mm",self.precipitation_mm,0,2000)
        require_range("wind_direction_deg",self.wind_direction_deg,0,360)
        require_range("cloud_cover_pct",self.cloud_cover_pct,0,100)
    def to_dict(self): return asdict(self)
    @classmethod
    def from_dict(cls,d): return cls(**d)
@dataclass
class ForecastPoint:
    day_offset: int; temperature_c: float; low_c: float; high_c: float
    precipitation_probability: float = 0.0; condition: str = "clear"
    def to_dict(self): return asdict(self)
@dataclass
class Alert:
    level: str; kind: str; message: str; station_id: str = ""
    def to_dict(self): return asdict(self)
    @property
    def severity(self): return {"info":1,"watch":2,"warning":3,"emergency":4}.get(self.level,0)
