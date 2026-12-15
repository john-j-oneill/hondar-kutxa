#!/usr/bin/env python3
"""
Optimize center, radius, and rotation for all locations against true originals.
Writes updated CSV.
"""
import json, math, os, csv

def haversine(lat1, lon1, lat2, lon2):
    R = 6378.137
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a)) * 1000

def generate_hexagon(center_lat, center_lon, radius, rotation):
    lon_scale = math.cos(math.radians(center_lat))
    radius_lon = radius / lon_scale
    coords = []
    for i in range(6):
        angle = math.radians(rotation + i * 60)
        lat = center_lat + radius * math.sin(angle)
        lon = center_lon + radius_lon * math.cos(angle)
        coords.append([lon, lat])
    return coords

def avg_error(orig, center_lat, center_lon, radius, rotation):
    gen = generate_hexagon(center_lat, center_lon, radius, rotation)
    return sum(haversine(orig[i][1], orig[i][0], gen[i][1], gen[i][0]) for i in range(6)) / 6

print("OPTIMIZING ALL PARAMETERS AGAINST TRUE ORIGINALS")
print("=" * 70)
print()

results = []
for f in sorted(os.listdir('Reference_Locations')):
    if not f.endswith('.json'):
        continue
    with open(os.path.join('Reference_Locations', f)) as fh:
        data = json.load(fh)
    
    orig = data['areaPolygon']['coordinates'][0][:-1]
    
    # Start with centroid
    center_lon = sum(c[0] for c in orig) / 6
    center_lat = sum(c[1] for c in orig) / 6
    lon_scale = math.cos(math.radians(center_lat))
    
    # Initial radius (longitude-corrected)
    radii = []
    for lon, lat in orig:
        dlat = lat - center_lat
        dlon = (lon - center_lon) * lon_scale
        radii.append(math.sqrt(dlat**2 + dlon**2))
    radius = sum(radii) / len(radii)
    
    # Optimize radius with fine search (rotation fixed at 60)
    best_radius = radius
    best_err = avg_error(orig, center_lat, center_lon, radius, 60.0)
    
    for r_offset in range(-500, 501):
        r = radius + r_offset * 0.000001
        err = avg_error(orig, center_lat, center_lon, r, 60.0)
        if err < best_err:
            best_err = err
            best_radius = r
    
    # Also try fine-tuning center
    best_clat = center_lat
    best_clon = center_lon
    for lat_off in range(-50, 51):
        for lon_off in range(-50, 51):
            clat = center_lat + lat_off * 0.000001
            clon = center_lon + lon_off * 0.000001
            err = avg_error(orig, clat, clon, best_radius, 60.0)
            if err < best_err:
                best_err = err
                best_clat = clat
                best_clon = clon
    
    # Re-optimize radius with new center
    for r_offset in range(-200, 201):
        r = best_radius + r_offset * 0.0000001
        err = avg_error(orig, best_clat, best_clon, r, 60.0)
        if err < best_err:
            best_err = err
            best_radius = r
    
    # Max error
    gen = generate_hexagon(best_clat, best_clon, best_radius, 60.0)
    max_err = max(haversine(orig[i][1], orig[i][0], gen[i][1], gen[i][0]) for i in range(6))
    
    name = f.replace('.json', '')
    print(f"{name:<20} center=({best_clon:.6f}, {best_clat:.6f}) radius={best_radius:.6f} avg={best_err:.1f}m max={max_err:.1f}m")
    
    results.append({
        'location': name,
        'center_lon': best_clon,
        'center_lat': best_clat,
        'radius': best_radius,
        'radius_km': best_radius * 111.0,
        'avg_err': best_err,
        'max_err': max_err
    })

print()
print("Writing updated city_parameters_input.csv...")
with open('city_parameters_input.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['location', 'center_longitude', 'center_latitude',
                     'radius_lat_degrees', 'radius_km', 'rotation_degrees'])
    for r in results:
        writer.writerow([
            r['location'],
            f"{r['center_lon']:.6f}",
            f"{r['center_lat']:.6f}",
            f"{r['radius']:.6f}",
            f"{r['radius_km']:.2f}",
            "60.00"
        ])
print("Done!")
