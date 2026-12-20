# US EPA PM2.5 breakpoints: (lo,hi,aqi_lo,aqi_hi)
PM25=[(0,12.0,0,50),(12.1,35.4,51,100),(35.5,55.4,101,150),(55.5,150.4,151,200),(150.5,250.4,201,300),(250.5,500.4,301,500)]
def aqi_pm25(c):
    if c<0: raise ValueError("concentration")
    for lo,hi,alo,ahi in PM25:
        if lo<=c<=hi: return round((ahi-alo)/(hi-lo)*(c-lo)+alo)
    return 500
def aqi_category(aqi):
    for lim,name in [(50,"Good"),(100,"Moderate"),(150,"Unhealthy for sensitive groups"),(200,"Unhealthy"),(300,"Very unhealthy"),(10**9,"Hazardous")]:
        if aqi<=lim: return name
def aqi_report(pm25):
    a=aqi_pm25(pm25); return {"pm25":pm25,"aqi":a,"category":aqi_category(a)}
