import unittest
from weather_platform.statistics import *
from weather_platform.timeseries import *
class T(unittest.TestCase):
 def test_mean(self): self.assertEqual(mean([1,2,3]),2)
 def test_median_even(self): self.assertEqual(median([1,2,3,4]),2.5)
 def test_stdev(self): self.assertAlmostEqual(stdev([2,4,4,4,5,5,7,9]),2)
 def test_percentile(self): self.assertEqual(percentile([0,100],50),50)
 def test_summarize(self): self.assertEqual(summarize([1,2,3])["count"],3)
 def test_correlation(self): self.assertAlmostEqual(correlation([1,2,3],[2,4,6]),1)
 def test_mae_rmse(self): self.assertEqual(mae([1,2],[1,4]),1); self.assertTrue(rmse([1],[3])==2)
 def test_moving(self): self.assertEqual(moving_average([1,2,3,4],2),[1.5,2.5,3.5])
 def test_exp_smooth(self): self.assertEqual(len(exponential_smoothing([1,2,3])),3)
 def test_trend(self): self.assertAlmostEqual(linear_trend([1,2,3])[0],1)
 def test_fill(self): self.assertEqual(fill_gaps([1,None,3]),[1,2,3])
 def test_diffs(self): self.assertEqual(differences([1,3,6]),[2,3])
if __name__=="__main__": unittest.main()
