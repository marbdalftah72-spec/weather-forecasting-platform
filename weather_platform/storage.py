import json, csv, pathlib
from .models import Station, Observation
from .errors import StorageError
class Store:
    def __init__(self): self.stations={}; self.observations=[]
    def add_station(self,s): self.stations[s.station_id]=s; return s
    def add_observation(self,o):
        if o.station_id not in self.stations: raise StorageError(f"unknown station {o.station_id}")
        self.observations.append(o); return o
    def observations_for(self,sid): return [o for o in self.observations if o.station_id==sid.upper()]
    def save_json(self,path):
        data={"stations":[s.to_dict() for s in self.stations.values()],"observations":[o.to_dict() for o in self.observations]}
        pathlib.Path(path).write_text(json.dumps(data,indent=2)); return str(path)
    @classmethod
    def load_json(cls,path):
        data=json.loads(pathlib.Path(path).read_text()); st=cls()
        for s in data.get("stations",[]): st.add_station(Station.from_dict(s))
        for o in data.get("observations",[]): st.add_observation(Observation.from_dict(o))
        return st
    def export_csv(self,path):
        rows=[o.to_dict() for o in self.observations]
        with open(path,"w",newline="") as f:
            if rows:
                w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
        return str(path)
    def import_csv(self,path):
        with open(path,newline="") as f:
            for row in csv.DictReader(f):
                for k in ("temperature_c","humidity_pct","pressure_hpa","wind_kmh","precipitation_mm","wind_direction_deg","cloud_cover_pct","visibility_km"):
                    if k in row and row[k]!="": row[k]=float(row[k])
                self.add_observation(Observation(**{k:v for k,v in row.items() if v!=""}))
        return len(self.observations)
