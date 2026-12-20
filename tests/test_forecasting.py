import unittest
from weather_platform.forecasting import *
from weather_platform.errors import ForecastError
class T(unittest.TestCase):
 def test_linear(self): self.assertAlmostEqual(linear_forecast([10,12,14],1)[0],16)
 def test_persistence(self): self.assertEqual(persistence([5,6],3),[6,6,6])
 def test_seasonal(self): self.assertEqual(seasonal_naive([1,2,3,4,5,6,7],2),[1,2])
 def test_exp_len(self): self.assertEqual(len(exp_forecast([1,2,3],4)),4)
 def test_ensemble_len(self): self.assertEqual(len(ensemble_forecast([20,21,22,23],5)),5)
 def test_make(self):
  f=make_forecast([20,21,22,23,24],3); self.assertEqual(len(f),3); self.assertLess(f[0].low_c,f[0].high_c)
 def test_condition_rain(self): self.assertEqual(condition_for(20,0.9),"rain")
 def test_condition_snow(self): self.assertEqual(condition_for(0,0.9),"snow")
 def test_verify(self): self.assertEqual(verify([10],[12])["mae"],2)
 def test_too_few(self):
  with self.assertRaises(ForecastError): linear_forecast([1],3)
 def test_bad_days(self):
  with self.assertRaises(ForecastError): linear_forecast([1,2],0)
if __name__=="__main__": unittest.main()
