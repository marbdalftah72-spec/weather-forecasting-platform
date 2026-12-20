from .storage import Store
from .forecasting import make_forecast
from .alerts import evaluate
from .reporting import station_report, summary_dict
from .errors import NotFoundError
from .geo import nearest_station
from .statistics import summarize
class WeatherAPI:
    '''API-like in-process interface (no network, stdlib only).'''
    def __init__(self,store=None,config=None):
        self.store=store or Store(); self.config=config
    def add_station(self,station): return self.store.add_station(station)
    def list_stations(self): return list(self.store.stations.values())
    def get_station(self,sid):
        try: return self.store.stations[sid.upper()]
        except KeyError: raise NotFoundError(sid)
    def ingest(self,obs): return self.store.add_observation(obs)
    def ingest_many(self,obs_list):
        for o in obs_list: self.ingest(o)
        return len(obs_list)
    def observations(self,sid): self.get_station(sid); return self.store.observations_for(sid)
    def latest(self,sid):
        obs=self.observations(sid); return obs[-1] if obs else None
    def forecast(self,sid,days=7):
        temps=[o.temperature_c for o in self.observations(sid)]
        return make_forecast(temps,days)
    def alerts(self,sid):
        o=self.latest(sid)
        return evaluate(o.temperature_c,o.wind_kmh,o.precipitation_mm,o.humidity_pct,self.config,sid) if o else []
    def stats(self,sid): return summarize([o.temperature_c for o in self.observations(sid)])
    def report(self,sid):
        return station_report(self.get_station(sid),self.observations(sid),self.forecast(sid),self.alerts(sid))
    def summary(self,sid): return summary_dict(self.get_station(sid),self.observations(sid))
    def nearest(self,lat,lon): return nearest_station(lat,lon,self.list_stations())
    def health(self): return {"status":"ok","stations":len(self.store.stations),"observations":len(self.store.observations)}
