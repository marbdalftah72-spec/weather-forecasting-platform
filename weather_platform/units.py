def c_to_f(c): return c*9/5+32
def f_to_c(f): return (f-32)*5/9
def c_to_k(c): return c+273.15
def k_to_c(k): return k-273.15
def convert_temp(v, src, dst):
    src,dst=src.upper(),dst.upper()
    if src==dst: return float(v)
    c = v if src=="C" else f_to_c(v) if src=="F" else k_to_c(v) if src=="K" else (_ for _ in ()).throw(ValueError(src))
    return c if dst=="C" else c_to_f(c) if dst=="F" else c_to_k(c) if dst=="K" else (_ for _ in ()).throw(ValueError(dst))
def kmh_to_ms(v): return v/3.6
def ms_to_kmh(v): return v*3.6
def kmh_to_mph(v): return v*0.621371192
def mph_to_kmh(v): return v/0.621371192
def knots_to_kmh(v): return v*1.852
def kmh_to_knots(v): return v/1.852
def hpa_to_inhg(v): return v*0.029529983
def inhg_to_hpa(v): return v/0.029529983
def mm_to_inch(v): return v/25.4
def inch_to_mm(v): return v*25.4
def meters_to_feet(v): return v*3.28084
