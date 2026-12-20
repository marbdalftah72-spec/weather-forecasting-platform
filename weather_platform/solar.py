import math
def solar_declination_deg(day_of_year):
    if not 1<=day_of_year<=366: raise ValueError("day")
    return -23.44*math.cos(math.radians(360/365*(day_of_year+10)))
def daylight_hours(lat,day_of_year):
    decl=math.radians(solar_declination_deg(day_of_year)); phi=math.radians(lat)
    cos_h=-math.tan(phi)*math.tan(decl)
    if cos_h<=-1: return 24.0
    if cos_h>=1: return 0.0
    return 2*math.degrees(math.acos(cos_h))/15
def sunrise_sunset(lat,day_of_year):
    h=daylight_hours(lat,day_of_year)/2; return (12-h,12+h)
def uv_category(uv):
    return "Low" if uv<3 else "Moderate" if uv<6 else "High" if uv<8 else "Very high" if uv<11 else "Extreme"
def season(lat,month):
    north={12:"winter",1:"winter",2:"winter",3:"spring",4:"spring",5:"spring",6:"summer",7:"summer",8:"summer",9:"autumn",10:"autumn",11:"autumn"}[month]
    if lat>=0: return north
    return {"winter":"summer","summer":"winter","spring":"autumn","autumn":"spring"}[north]
