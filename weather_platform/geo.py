import math
def haversine_km(lat1,lon1,lat2,lon2):
    R=6371.0088; p1,p2=math.radians(lat1),math.radians(lat2)
    dp=math.radians(lat2-lat1); dl=math.radians(lon2-lon1)
    a=math.sin(dp/2)**2+math.cos(p1)*math.cos(p2)*math.sin(dl/2)**2
    return 2*R*math.asin(math.sqrt(a))
def bearing_deg(lat1,lon1,lat2,lon2):
    p1,p2=math.radians(lat1),math.radians(lat2); dl=math.radians(lon2-lon1)
    y=math.sin(dl)*math.cos(p2); x=math.cos(p1)*math.sin(p2)-math.sin(p1)*math.cos(p2)*math.cos(dl)
    return (math.degrees(math.atan2(y,x))+360)%360
def compass(deg):
    dirs=["N","NE","E","SE","S","SW","W","NW"]; return dirs[int(((deg%360)+22.5)//45)%8]
def nearest_station(lat,lon,stations):
    if not stations: return None
    return min(stations,key=lambda s: haversine_km(lat,lon,s.latitude,s.longitude))
def stations_within(lat,lon,stations,radius_km):
    return [s for s in stations if haversine_km(lat,lon,s.latitude,s.longitude)<=radius_km]
def midpoint(lat1,lon1,lat2,lon2): return ((lat1+lat2)/2,(lon1+lon2)/2)
