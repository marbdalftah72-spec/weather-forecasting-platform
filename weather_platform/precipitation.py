def classify_rate(mm_per_hour):
    if mm_per_hour<=0: return "none"
    if mm_per_hour<2.5: return "light"
    if mm_per_hour<7.6: return "moderate"
    if mm_per_hour<50: return "heavy"
    return "violent"
def accumulation(rates_mm_per_hour,hours_each=1): return sum(rates_mm_per_hour)*hours_each
def drought_index(rain_mm,normal_mm):
    if normal_mm<=0: raise ValueError("normal")
    pct=rain_mm/normal_mm*100
    return {"percent_of_normal":pct,"status":"drought" if pct<70 else "near normal" if pct<=130 else "wet"}
def snow_ratio(temp_c): return 20 if temp_c<=-10 else 15 if temp_c<=-5 else 10 if temp_c<=0 else 5 if temp_c<=2 else 0
def rain_to_snow_cm(rain_mm,temp_c): return rain_mm*snow_ratio(temp_c)/10
