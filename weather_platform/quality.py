def qc_observation(obs,prev=None):
    flags=[]
    if obs.humidity_pct>100 or obs.humidity_pct<0: flags.append("humidity_range")
    if obs.wind_kmh>0 and obs.visibility_km<0.1: flags.append("low_visibility_wind")
    if obs.precipitation_mm>0 and obs.cloud_cover_pct==0: flags.append("rain_no_cloud")
    if prev and abs(obs.temperature_c-prev.temperature_c)>15: flags.append("temp_jump")
    if prev and abs(obs.pressure_hpa-prev.pressure_hpa)>20: flags.append("pressure_jump")
    return flags
def qc_series(observations):
    out=[]
    for i,o in enumerate(observations):
        f=qc_observation(o,observations[i-1] if i else None)
        if f: out.append({"index":i,"timestamp":o.timestamp,"flags":f})
    return out
def completeness(observations,expected):
    return len(observations)/expected if expected else 0.0
def spike_detect(xs,threshold=10):
    return [i for i in range(1,len(xs)) if abs(xs[i]-xs[i-1])>threshold]
