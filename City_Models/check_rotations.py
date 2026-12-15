#!/usr/bin/env python3
"""Check optimal rotation for each location against true original backups"""
import json, math, os

def haversine(lat1, lon1, lat2, lon2):
    R = 6378.137
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat, dlon = lat2 - lat1, lon2 - lon1
    a = math.sin(dlat/2)**2 + math.cos(lat1)*math.cos(lat2)*math.sin(dlon/2)**2
    return R * 2 * math.asin(math.sqrt(a)) * 1000  # meters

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

def find_best_rotation(orig, center_lat, center_lon, radius):
    best_rot, best_err = 0, float('inf')
    # Coarse 0.1 degree
    for t in range(3600):
        rot = t / 10.0
        gen = generate_hexagon(center_lat, center_lon, radius, rot)
        err = sum(haversine(orig[i][1], orig[i][0], gen[i][1], gen[i][0]) for i in range(6)) / 6
        if err < best_err:
            best_err = err
            best_rot = rot
    # Fine 0.01 degree
    for h in range(int((best_rot - 1) * 100), int((best_rot + 1) * 100) + 1):
        rot = h / 100.0
        if 0 <= rot < 360:
            gen = generate_hexagon(center_lat, center_lon, radius, rot)
            err = sum(haversine(orig[i][1], orig[i][0], gen[i][1], gen[i][0]) for i in range(6)) / 6
            if err < best_err:
                best_err = err
                best_rot = rot
    return best_rot, best_err

print("ROTATION CHECK AGAINST TRUE ORIGINALS")
print("=" * 70)
print()

# Also check regularity
print(f"{'Location':<20} {'Optimal Rot':>10} {'Avg Err':>10} {'52.8 Err':>10} {'Regularity':>12}")
print("-" * 65)

for f in sorted(os.listdir('Reference_Locations')):
    if not f.endswith('.json'):
        continue
    with open(os.path.join('Reference_Locations', f)) as fh:
        data = json.load(fh)
    
    orig = data['areaPolygon']['coordinates'][0][:-1]
    center_lon = sum(c[0] for c in orig) / 6
    center_lat = sum(c[1] for c in orig) / 6
    lon_scale = math.cos(math.radians(center_lat))
    
    # Longitude-corrected radius
    radii = []
    for lon, lat in orig:
        dlat = lat - center_lat
        dlon = (lon - center_lon) * lon_scale
        radii.append(math.sqrt(dlat**2 + dlon**2))
    radius = sum(radii) / len(radii)
    dist_var = (max(radii) - min(radii)) / radius * 100
    
    # Find optimal rotation
    best_rot, best_err = find_best_rotation(orig, center_lat, center_lon, radius)
    
    # Test 52.8
    gen_528 = generate_hexagon(center_lat, center_lon, radius, 52.8)
    err_528 = sum(haversine(orig[i][1], orig[i][0], gen_528[i][1], gen_528[i][0]) for i in range(6)) / 6
    
    name = f.replace('.json', '')
    print(f"{name:<20} {best_rot:>9.2f}° {best_err:>9.1f}m {err_528:>9.1f}m {dist_var:>10.2f}%")

print()
print("If 'Optimal Rot' differs from 52.8 and '52.8 Err' is much larger,")
print("the rotation should be updated.")
