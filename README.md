# Weather Forecasting Platform

A runnable dependency-free (Python standard library only) weather
forecasting platform: station registry, observation ingestion and quality
control, unit conversion, geospatial helpers, time-series statistics,
multiple forecasting models with ensembling and verification, severe-weather
alerts, air-quality index, precipitation and wind analysis, solar geometry,
climatology normals/anomalies, JSON/CSV persistence, text/Markdown reporting
with ASCII charts, a programmatic API-like interface, and a CLI.

## Quick start
```bash
python3 -m weather_platform.cli demo
python3 -m weather_platform.cli forecast --temps 20,21,22,23,24 --days 3
python3 -m weather_platform.cli convert --value 100 --from F --to C
python3 -m weather_platform.cli aqi --pm25 35.4
python3 -m weather_platform.cli alerts --temp 42 --wind 90 --rain 60
python3 -m unittest discover -s tests -v
```

## Python API
```python
from weather_platform import WeatherAPI, Station, Observation
api = WeatherAPI()
api.add_station(Station("CAI", "Cairo Intl", 30.12, 31.41, 74))
api.ingest(Observation("CAI", "2026-12-20T12:00:00", 24.0, 40, 1015, 12, 0))
print(api.forecast("CAI", days=3))
print(api.report("CAI"))
```

## Subsystems (20 modules)
models, units, validation, geo, statistics, timeseries, forecasting,
alerts, air_quality, precipitation, wind, solar, climatology, quality,
storage, reporting, config, errors, api, cli.

## Docs
See `docs/` — architecture, API reference, CLI reference, forecasting
methods, and data model.

## License
MIT — see LICENSE.


## 📸 Project Snapshot

![Weather Forecasting Platform project cover](https://capsule-render.vercel.app/api?type=waving&color=0:0f2027,50:203a43,100:2c5364&height=160&section=header&text=Weather%20Forecasting&fontSize=38&fontColor=ffffff&animation=fadeIn)

![Weather Forecasting Platform repository card](https://github-readme-stats.vercel.app/api/pin/?username=marbdalftah72-spec&repo=weather-forecasting-platform&theme=tokyonight&hide_border=true)

[🌐 Portfolio](https://marbdalftah72-spec.github.io/portfolio/) · [🐙 GitHub Profile](https://github.com/marbdalftah72-spec)
