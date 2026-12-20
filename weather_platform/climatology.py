from .statistics import mean, stdev
def monthly_normals(records):
    # records: iterable of (month, temp)
    from collections import defaultdict
    g=defaultdict(list)
    for m,t in records: g[m].append(t)
    return {m:mean(v) for m,v in sorted(g.items())}
def anomaly(value,normal): return value-normal
def z_score(value,normal,sd): return (value-normal)/sd if sd else 0.0
def classify_anomaly(z):
    return "much warmer than normal" if z>=2 else "warmer than normal" if z>=1 else "near normal" if z>-1 else "colder than normal" if z>-2 else "much colder than normal"
def degree_days(temp_c,base=18.0):
    return {"heating":max(0,base-temp_c),"cooling":max(0,temp_c-base)}
def growing_degree_days(tmin,tmax,base=10.0): return max(0,(tmin+tmax)/2-base)
