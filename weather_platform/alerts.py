from .models import Alert
from .config import Config
def evaluate(temp_c,wind_kmh=0,rain_mm=0,humidity=50,config=None,station_id=""):
    c=config or Config(); out=[]
    if temp_c>=c.alert_heat_c+5: out.append(Alert("emergency","heat",f"Extreme heat {temp_c}C",station_id))
    elif temp_c>=c.alert_heat_c: out.append(Alert("warning","heat",f"Heat warning {temp_c}C",station_id))
    if temp_c<=c.alert_cold_c: out.append(Alert("warning","cold",f"Cold warning {temp_c}C",station_id))
    if wind_kmh>=120: out.append(Alert("emergency","wind",f"Hurricane-force wind {wind_kmh} km/h",station_id))
    elif wind_kmh>=c.alert_wind_kmh: out.append(Alert("warning","wind",f"High wind {wind_kmh} km/h",station_id))
    if rain_mm>=100: out.append(Alert("emergency","flood",f"Extreme rainfall {rain_mm} mm",station_id))
    elif rain_mm>=c.alert_rain_mm: out.append(Alert("warning","rain",f"Heavy rain {rain_mm} mm",station_id))
    if humidity>=95 and temp_c>=30: out.append(Alert("watch","humidity","Oppressive humidity",station_id))
    return sorted(out,key=lambda a:-a.severity)
def highest_level(alerts): return max(alerts,key=lambda a:a.severity).level if alerts else "none"
