import math
BEAUFORT=[(1,"Calm"),(5,"Light air"),(11,"Light breeze"),(19,"Gentle breeze"),(28,"Moderate breeze"),(38,"Fresh breeze"),(49,"Strong breeze"),(61,"Near gale"),(74,"Gale"),(88,"Strong gale"),(102,"Storm"),(117,"Violent storm"),(10**9,"Hurricane")]
def beaufort(kmh):
    for i,(lim,name) in enumerate(BEAUFORT):
        if kmh<lim: return i,name
def wind_chill_c(temp_c,wind_kmh):
    if temp_c>10 or wind_kmh<4.8: return temp_c
    v=wind_kmh**0.16; return 13.12+0.6215*temp_c-11.37*v+0.3965*temp_c*v
def heat_index_c(temp_c,humidity):
    if temp_c<27: return temp_c
    t=temp_c*9/5+32; r=humidity
    hi=-42.379+2.04901523*t+10.14333127*r-0.22475541*t*r-0.00683783*t*t-0.05481717*r*r+0.00122874*t*t*r+0.00085282*t*r*r-0.00000199*t*t*r*r
    return (hi-32)*5/9
def dew_point_c(temp_c,humidity):
    if not 0<humidity<=100: raise ValueError("humidity")
    a,b=17.27,237.7; alpha=(a*temp_c)/(b+temp_c)+math.log(humidity/100)
    return b*alpha/(a-alpha)
def feels_like_c(temp_c,humidity,wind_kmh):
    return wind_chill_c(temp_c,wind_kmh) if temp_c<=10 else heat_index_c(temp_c,humidity)
def gust_factor(mean_kmh,gust_kmh): return gust_kmh/mean_kmh if mean_kmh else 0.0
