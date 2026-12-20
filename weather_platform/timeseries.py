from .statistics import mean
def moving_average(xs,window):
    if window<1: raise ValueError("window")
    return [mean(xs[i-window+1:i+1]) for i in range(window-1,len(xs))]
def exponential_smoothing(xs,alpha=0.3):
    if not 0<alpha<=1: raise ValueError("alpha")
    out=[]; s=xs[0]
    for x in xs: s=alpha*x+(1-alpha)*s; out.append(s)
    return out
def differences(xs): return [xs[i]-xs[i-1] for i in range(1,len(xs))]
def linear_trend(xs):
    n=len(xs); mx=(n-1)/2; my=mean(xs)
    den=sum((i-mx)**2 for i in range(n)); slope=sum((i-mx)*(xs[i]-my) for i in range(n))/den if den else 0.0
    return slope, my-slope*mx
def resample_daily(obs):
    from collections import defaultdict
    g=defaultdict(list)
    for o in obs: g[o.timestamp[:10]].append(o.temperature_c)
    return {d:mean(v) for d,v in sorted(g.items())}
def fill_gaps(xs):
    out=list(xs)
    for i,v in enumerate(out):
        if v is None:
            prev=next((out[j] for j in range(i-1,-1,-1) if out[j] is not None),None)
            nxt=next((out[j] for j in range(i+1,len(out)) if out[j] is not None),None)
            out[i]=mean([x for x in (prev,nxt) if x is not None]) if (prev is not None or nxt is not None) else 0.0
    return out
