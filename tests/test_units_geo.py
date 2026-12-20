import unittest
from weather_platform.units import *
from weather_platform.geo import *
class T(unittest.TestCase):
 def test_c_f(self): self.assertEqual(c_to_f(100),212)
 def test_f_c(self): self.assertEqual(f_to_c(32),0)
 def test_k(self): self.assertAlmostEqual(c_to_k(0),273.15)
 def test_convert(self): self.assertAlmostEqual(convert_temp(212,"F","C"),100)
 def test_convert_same(self): self.assertEqual(convert_temp(5,"C","C"),5)
 def test_convert_bad(self):
  with self.assertRaises(ValueError): convert_temp(1,"X","C")
 def test_wind_units(self): self.assertAlmostEqual(ms_to_kmh(10),36)
 def test_mph(self): self.assertAlmostEqual(kmh_to_mph(100),62.137,places=2)
 def test_pressure(self): self.assertAlmostEqual(hpa_to_inhg(1013.25),29.92,places=1)
 def test_mm(self): self.assertEqual(mm_to_inch(25.4),1)
 def test_haversine_zero(self): self.assertEqual(haversine_km(30,31,30,31),0)
 def test_haversine_cairo_alex(self): self.assertTrue(170<haversine_km(30.04,31.24,31.20,29.92)<200)
 def test_bearing_north(self): self.assertAlmostEqual(bearing_deg(0,0,1,0),0,places=5)
 def test_compass(self): self.assertEqual(compass(90),"E"); self.assertEqual(compass(0),"N")
if __name__=="__main__": unittest.main()
