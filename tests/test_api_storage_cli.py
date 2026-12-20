import unittest, tempfile, pathlib, io, contextlib, json
from weather_platform import WeatherAPI, Station, Observation
from weather_platform.storage import Store
from weather_platform.quality import qc_series, spike_detect, completeness
from weather_platform.reporting import ascii_chart
from weather_platform.cli import main
from weather_platform.errors import NotFoundError
def make_api():
 api=WeatherAPI(); api.add_station(Station("CAI","Cairo",30.12,31.41,74,"EG"))
 for i,t in enumerate([22,23,24,25,26,27,28]): api.ingest(Observation("CAI",f"2026-12-{14+i}T12:00:00",t))
 return api
class T(unittest.TestCase):
 def test_health(self): self.assertEqual(make_api().health()["stations"],1)
 def test_forecast(self): self.assertEqual(len(make_api().forecast("CAI",3)),3)
 def test_report(self): self.assertIn("Cairo",make_api().report("CAI"))
 def test_stats(self): self.assertEqual(make_api().stats("CAI")["count"],7)
 def test_latest(self): self.assertEqual(make_api().latest("CAI").temperature_c,28)
 def test_nearest(self): self.assertEqual(make_api().nearest(30,31).station_id,"CAI")
 def test_not_found(self):
  with self.assertRaises(NotFoundError): make_api().get_station("XXX")
 def test_summary(self): self.assertEqual(make_api().summary("CAI")["count"],7)
 def test_json_roundtrip(self):
  api=make_api()
  with tempfile.TemporaryDirectory() as d:
   p=str(pathlib.Path(d)/"x.json"); api.store.save_json(p)
   self.assertEqual(len(Store.load_json(p).observations),7)
 def test_csv(self):
  api=make_api()
  with tempfile.TemporaryDirectory() as d:
   p=str(pathlib.Path(d)/"x.csv"); api.store.export_csv(p)
   st=Store(); st.add_station(Station("CAI","Cairo",30,31)); st.import_csv(p)
   self.assertEqual(len(st.observations),7)
 def test_qc(self): self.assertEqual(spike_detect([1,20]),[1]); self.assertEqual(completeness([1,2],4),0.5)
 def test_chart(self): self.assertIn("#",ascii_chart([1,5,10]))
 def test_cli_demo(self):
  buf=io.StringIO()
  with contextlib.redirect_stdout(buf): self.assertEqual(main(["demo"]),0)
  self.assertIn("Cairo",buf.getvalue())
 def test_cli_convert(self):
  buf=io.StringIO()
  with contextlib.redirect_stdout(buf): main(["convert","--value","100","--from","C","--to","F"])
  self.assertIn("212",buf.getvalue())
 def test_cli_forecast(self):
  buf=io.StringIO()
  with contextlib.redirect_stdout(buf): main(["forecast","--temps","20,21,22","--days","2"])
  self.assertEqual(len(json.loads(buf.getvalue())),2)
 def test_cli_aqi(self):
  buf=io.StringIO()
  with contextlib.redirect_stdout(buf): main(["aqi","--pm25","10"])
  self.assertIn("Good",buf.getvalue())
if __name__=="__main__": unittest.main()
