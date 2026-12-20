from dataclasses import dataclass, field
@dataclass
class Config:
    default_unit: str = "C"
    alert_heat_c: float = 40.0
    alert_cold_c: float = -10.0
    alert_wind_kmh: float = 75.0
    alert_rain_mm: float = 50.0
    forecast_horizon_days: int = 7
    ensemble_weights: dict = field(default_factory=lambda: {"linear":0.4,"exp":0.3,"seasonal":0.3})
    def validate(self):
        if self.default_unit not in ("C","F","K"): raise ValueError("default_unit")
        if not 1 <= self.forecast_horizon_days <= 30: raise ValueError("horizon")
        if abs(sum(self.ensemble_weights.values())-1.0) > 1e-6: raise ValueError("weights sum to 1")
        return True
