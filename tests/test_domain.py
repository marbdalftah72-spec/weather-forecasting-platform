import unittest
from weather_platform.alerts import evaluate, highest_level
from weather_platform.air_quality import aqi_pm25, aqi_category, aqi_report
from weather_platform.wind import beaufort, wind_chill_c, heat_index_c, dew_point_c, feels_like_c
from weather_platform.solar import daylight_hours, season, uv_category, sunrise_sunset
from weather_platform.precipitation import classify_rate, drought_index, snow_ratio
from weather_platform.climatology import anomaly, degree_days, monthly_normals, classify_anomaly
class T(unittest.TestCase):
 def test_heat_alert(self): self.assertTrue(any(a.kind=="heat" for a in evaluate(42)))
 def test_no_alert(self): self.assertEqual(evaluate(20,10,0),[])
 def test_wind_emergency(self): self.assertEqual(highest_level(evaluate(20,130)),"emergency")
 def test_flood(self): self.assertTrue(any(a.kind=="flood" for a in evaluate(20,0,120)))
 def test_aqi_good(self): self.assertLessEqual(aqi_pm25(6),50)
 def test_aqi_category(self): self.assertEqual(aqi_category(40),"Good")
 def test_aqi_report(self): self.assertIn("aqi",aqi_report(35.4))
 def test_beaufort(self): self.assertEqual(beaufort(0)[1],"Calm")
 def test_wind_chill(self): self.assertLess(wind_chill_c(0,30),0)
 def test_heat_index(self): self.assertGreater(heat_index_c(35,70),35)
 def test_dew(self): self.assertAlmostEqual(dew_point_c(20,100),20,places=1)
 def test_feels(self): self.assertLess(feels_like_c(0,50,30),0)
 def test_daylight_equator(self): self.assertAlmostEqual(daylight_hours(0,80),12,delta=0.5)
 def test_season_north(self): self.assertEqual(season(30,7),"summer")
 def test_season_south(self): self.assertEqual(season(-30,7),"winter")
 def test_uv(self): self.assertEqual(uv_category(9),"Very high")
 def test_precip_class(self): self.assertEqual(classify_rate(10),"heavy")
 def test_drought(self): self.assertEqual(drought_index(10,100)["status"],"drought")
 def test_snow_ratio(self): self.assertEqual(snow_ratio(-5),15)
 def test_anomaly(self): self.assertEqual(anomaly(25,20),5)
 def test_degree_days(self): self.assertEqual(degree_days(28)["cooling"],10)
 def test_normals(self): self.assertEqual(monthly_normals([(1,10),(1,20)])[1],15)
 def test_classify_anomaly(self): self.assertIn("warmer",classify_anomaly(1.5))
if __name__=="__main__": unittest.main()
