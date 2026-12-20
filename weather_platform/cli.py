import argparse, json, sys
from .units import convert_temp
from .forecasting import make_forecast, ensemble_forecast
from .alerts import evaluate
from .air_quality import aqi_report
from .wind import beaufort, feels_like_c
from .solar import daylight_hours, sunrise_sunset
from .api import WeatherAPI
from .models import Station, Observation
def demo():
    api=WeatherAPI(); api.add_station(Station("CAI","Cairo Intl",30.12,31.41,74,"EG"))
    for i,t in enumerate([22,23,24,23,25,26,27]):
        api.ingest(Observation("CAI",f"2026-12-{14+i:02d}T12:00:00",t,40,1015,12,0))
    print(api.report("CAI")); print(json.dumps(api.health())); return 0
def main(argv=None):
    p=argparse.ArgumentParser(prog="weather-platform"); sub=p.add_subparsers(dest="cmd",required=True)
    sub.add_parser("demo")
    f=sub.add_parser("forecast"); f.add_argument("--temps",required=True); f.add_argument("--days",type=int,default=3)
    c=sub.add_parser("convert"); c.add_argument("--value",type=float,required=True); c.add_argument("--from",dest="src",default="C"); c.add_argument("--to",dest="dst",default="F")
    a=sub.add_parser("aqi"); a.add_argument("--pm25",type=float,required=True)
    al=sub.add_parser("alerts"); al.add_argument("--temp",type=float,required=True); al.add_argument("--wind",type=float,default=0); al.add_argument("--rain",type=float,default=0)
    wnd=sub.add_parser("wind"); wnd.add_argument("--kmh",type=float,required=True); wnd.add_argument("--temp",type=float,default=20); wnd.add_argument("--humidity",type=float,default=50)
    s=sub.add_parser("solar"); s.add_argument("--lat",type=float,required=True); s.add_argument("--day",type=int,default=172)
    args=p.parse_args(argv)
    if args.cmd=="demo": return demo()
    if args.cmd=="forecast":
        temps=[float(x) for x in args.temps.split(",")]
        print(json.dumps([x.to_dict() for x in make_forecast(temps,args.days)],indent=2))
    elif args.cmd=="convert": print(convert_temp(args.value,args.src,args.dst))
    elif args.cmd=="aqi": print(json.dumps(aqi_report(args.pm25)))
    elif args.cmd=="alerts": print(json.dumps([x.to_dict() for x in evaluate(args.temp,args.wind,args.rain)],indent=2))
    elif args.cmd=="wind": print(json.dumps({"beaufort":beaufort(args.kmh),"feels_like_c":round(feels_like_c(args.temp,args.humidity,args.kmh),2)}))
    elif args.cmd=="solar": print(json.dumps({"daylight_hours":round(daylight_hours(args.lat,args.day),2),"sunrise_sunset":sunrise_sunset(args.lat,args.day)}))
    return 0
if __name__=="__main__": sys.exit(main())
