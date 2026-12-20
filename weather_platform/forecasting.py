from .timeseries import linear_trend, exponential_smoothing
from .models import ForecastPoint
from .errors import ForecastError
def _check(xs,days):
    if len(xs)<2: raise ForecastError("need at least 2 values")
    if not 1<=days<=30: raise ForecastError("days 1..30")
def linear_forecast(xs,days):
    _check(xs,days); slope,intercept=linear_trend(xs); n=len(xs)
    return [intercept+slope*(n+i) for i in range(days)]
def exp_forecast(xs,days,alpha=0.3):
    _check(xs,days); level=exponential_smoothing(xs,alpha)[-1]
    trend=(xs[-1]-xs[0])/max(1,len(xs)-1)*0.5
    return [level+trend*(i+1) for i in range(days)]
def seasonal_naive(xs,days,period=7):
    _check(xs,days)
    if len(xs)<period: return [xs[-1]]*days
    return [xs[-period+(i%period)] for i in range(days)]
def persistence(xs,days): _check(xs,days); return [xs[-1]]*days
def ensemble_forecast(xs,days,weights=None):
    w=weights or {"linear":0.4,"exp":0.3,"seasonal":0.3}
    parts={"linear":linear_forecast(xs,days),"exp":exp_forecast(xs,days),"seasonal":seasonal_naive(xs,days)}
    return [sum(w[k]*parts[k][i] for k in w) for i in range(days)]
def condition_for(temp,precip_prob):
    if precip_prob>=0.6: return "rain" if temp>1 else "snow"
    if precip_prob>=0.3: return "showers"
    return "hot" if temp>=32 else "clear" if temp>=10 else "cold"
def make_forecast(xs,days=7,precip=None):
    temps=ensemble_forecast(xs,days); out=[]
    for i,t in enumerate(temps):
        p=(precip[i] if precip and i<len(precip) else 0.1)
        spread=2.0+0.3*i
        out.append(ForecastPoint(i+1,round(t,2),round(t-spread,2),round(t+spread,2),p,condition_for(t,p)))
    return out
def verify(actual,predicted):
    from .statistics import mae,rmse,bias
    return {"mae":mae(actual,predicted),"rmse":rmse(actual,predicted),"bias":bias(actual,predicted),"n":len(actual)}
