def ascii_chart(values,width=40):
    if not values: return "(no data)"
    lo,hi=min(values),max(values); span=(hi-lo) or 1; lines=[]
    for v in values:
        n=int((v-lo)/span*width); lines.append(f"{v:7.2f} |"+"#"*n)
    return "\n".join(lines)
def station_report(station,observations,forecast,alerts):
    temps=[o.temperature_c for o in observations]
    lines=[f"# Weather report — {station.name} ({station.station_id})",
           f"Location: {station.latitude}, {station.longitude}  Elevation: {station.elevation_m} m",
           f"Observations: {len(observations)}"]
    if temps: lines.append(f"Temperature min/mean/max: {min(temps):.1f} / {sum(temps)/len(temps):.1f} / {max(temps):.1f} C")
    lines.append("\n## Forecast")
    for f in forecast: lines.append(f"- Day +{f.day_offset}: {f.temperature_c} C ({f.low_c}..{f.high_c}) {f.condition}, precip {f.precipitation_probability:.0%}")
    lines.append("\n## Alerts")
    lines += [f"- [{a.level}] {a.kind}: {a.message}" for a in alerts] or ["- none"]
    if temps: lines += ["\n## Temperature chart","```",ascii_chart(temps),"```"]
    return "\n".join(lines)
def summary_dict(station,observations):
    temps=[o.temperature_c for o in observations]
    return {"station":station.station_id,"count":len(observations),
            "temp_mean":sum(temps)/len(temps) if temps else None,
            "rain_total_mm":sum(o.precipitation_mm for o in observations)}
