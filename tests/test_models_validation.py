import unittest
from weather_platform import Station, Observation
from weather_platform.errors import ValidationError
from weather_platform.config import Config
class T(unittest.TestCase):
 def test_station_ok(self): self.assertEqual(Station("cai","Cairo",30,31).station_id,"CAI")
 def test_bad_lat(self):
  with self.assertRaises(ValidationError): Station("X","x",91,0)
 def test_bad_lon(self):
  with self.assertRaises(ValidationError): Station("X","x",0,181)
 def test_obs_ok(self): self.assertEqual(Observation("CAI","2026-01-01T00:00:00",20).temperature_c,20)
 def test_bad_humidity(self):
  with self.assertRaises(ValidationError): Observation("CAI","2026-01-01T00:00:00",20,101)
 def test_bad_time(self):
  with self.assertRaises(ValidationError): Observation("CAI","not-a-date",20)
 def test_bad_pressure(self):
  with self.assertRaises(ValidationError): Observation("CAI","2026-01-01T00:00:00",20,50,500)
 def test_roundtrip(self):
  s=Station("CAI","Cairo",30,31,74,"EG"); self.assertEqual(Station.from_dict(s.to_dict()),s)
 def test_config_ok(self): self.assertTrue(Config().validate())
 def test_config_bad(self):
  with self.assertRaises(ValueError): Config(default_unit="X").validate()
if __name__=="__main__": unittest.main()
