from weather_platform import WeatherAPI, Station, Observation
api=WeatherAPI(); api.add_station(Station("CAI","Cairo Intl",30.12,31.41,74,"EG"))
for i,t in enumerate([22,23,24,25,26]): api.ingest(Observation("CAI",f"2026-12-{16+i}T12:00:00",t))
print(api.report("CAI"))
