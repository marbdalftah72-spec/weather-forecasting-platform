from .errors import ValidationError
def require_range(name,v,lo,hi):
    if v is None or not (lo<=v<=hi): raise ValidationError(f"{name} {v} outside [{lo},{hi}]")
    return v
def validate_lat(v): return require_range("latitude",v,-90,90)
def validate_lon(v): return require_range("longitude",v,-180,180)
def validate_humidity(v): return require_range("humidity",v,0,100)
def validate_pressure(v): return require_range("pressure_hpa",v,870,1085)
def validate_temp_c(v): return require_range("temperature_c",v,-90,60)
def validate_wind(v): return require_range("wind_kmh",v,0,400)
def validate_station_id(s):
    if not s or not str(s).strip() or len(str(s))>16: raise ValidationError("station_id")
    return str(s).strip().upper()
def validate_iso_time(s):
    from datetime import datetime
    try: return datetime.fromisoformat(str(s).replace("Z","+00:00"))
    except Exception as e: raise ValidationError(f"bad timestamp {s}") from e
