#!/usr/bin/env python3
"""
Script to generate location-specific JSON files from a master template.
Only the areaPolygon center and radius are changed for each location.
"""

import json
import csv
import math
from pathlib import Path
from typing import Dict, List, Union
import urllib.request
import io
import argparse


# Earth's mean radius in km (WGS-84)
EARTH_RADIUS_KM = 6378.137
# Degrees per km of latitude
DEGREES_PER_KM = 1.0 / (math.pi / 180.0 * EARTH_RADIUS_KM)


def generate_hexagon_coordinates(center_lon: float, center_lat: float, radius_km: float, rotation_degrees: float = 60.0) -> List[List[float]]:
    """
    Generate hexagon coordinates from center, radius, and rotation angle.
    
    Args:
        center_lon: Center longitude
        center_lat: Center latitude  
        radius_km: Radius in kilometers
        rotation_degrees: Starting angle in degrees (default 60)
        
    Returns:
        List of [lon, lat] coordinate pairs forming a hexagon
    """
    # Convert radius from km to latitude degrees
    radius_lat_degrees = radius_km * DEGREES_PER_KM
    
    coordinates = []
    
    # Convert rotation to radians
    start_angle = math.radians(rotation_degrees)
    
    # For longitude, we need to account for latitude scaling
    # At higher latitudes, longitude lines are closer together
    lon_scaling = math.cos(math.radians(center_lat))
    
    # Generate 6 vertices around the center (plus closing vertex)
    for i in range(7):  # 0 to 6, where 6 = 0 (closing the polygon)
        if i == 6:
            # Close the polygon by repeating the first vertex
            angle = start_angle
        else:
            angle = start_angle + i * math.pi / 3  # 60 degrees between vertices
        
        vertex_lon = center_lon + (radius_lat_degrees / lon_scaling) * math.cos(angle)
        vertex_lat = center_lat + radius_lat_degrees * math.sin(angle)
        
        coordinates.append([vertex_lon, vertex_lat])
    
    return coordinates


def load_master_template(template_path: Path) -> Dict:
    """
    Load the master template JSON file.
    
    Args:
        template_path: Path to the master template file
        
    Returns:
        Dictionary containing the master template
    """
    try:
        with open(template_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        raise Exception(f"Error loading master template: {e}")


def load_location_data(csv_source: Union[Path, str], verbose: bool = False) -> List[Dict]:
    """
    Load location center and radius data from a CSV file or a CSV URL.

    Args:
        csv_source: Path to the CSV file or an HTTP/HTTPS URL that returns CSV (e.g. Google Sheets export URL)

    Returns:
        List of dictionaries with location data
    """
    locations = []

    def try_get(row, keys):
        for k in keys:
            v = row.get(k)
            if v is not None and str(v).strip() != '':
                return v
        return None

    def to_float(val):
        if val is None:
            return None
        try:
            return float(val)
        except Exception:
            try:
                s = str(val).strip().strip('[]')
                return float(s.split(',')[0])
            except Exception:
                return None

    def parse_area_coords(s):
        if not s:
            return None
        try:
            obj = json.loads(s)
            if isinstance(obj, list) and len(obj) > 0:
                return obj[0]
        except Exception:
            try:
                s2 = s.replace("'", '"')
                obj = json.loads(s2)
                if isinstance(obj, list) and len(obj) > 0:
                    return obj[0]
            except Exception:
                return None
        return None

    try:
        # Determine whether csv_source is a URL or a local file
        if isinstance(csv_source, str) and csv_source.startswith(('http://', 'https://')):
            with urllib.request.urlopen(csv_source) as resp:
                text = resp.read().decode('utf-8')
            f = io.StringIO(text)
        else:
            f = open(Path(csv_source), 'r', encoding='utf-8')

        with f:
            reader = csv.DictReader(f)
            for rownum, row in enumerate(reader, start=1):
                if not row or all((v is None or str(v).strip() == '') for v in row.values()):
                    continue

                name = try_get(row, ['location', 'Location', 'name', 'Name'])
                if not name:
                    if verbose:
                        print(f"Skipping row {rownum}: missing 'location' column")
                    continue

                lon = to_float(try_get(row, ['center_longitude', 'lon', 'longitude', 'lng']))
                lat = to_float(try_get(row, ['center_latitude', 'lat', 'latitude']))

                ring = None
                if lon is None or lat is None:
                    area_coords_raw = try_get(row, ['areaPolygon.coordinates', 'areaPolygon.center', 'areaPolygon'])
                    ring = parse_area_coords(area_coords_raw) if area_coords_raw else None
                    if ring:
                        xs = [p[0] for p in ring]
                        ys = [p[1] for p in ring]
                        lon = sum(xs) / len(xs)
                        lat = sum(ys) / len(ys)

                if lon is None or lat is None:
                    if verbose:
                        print(f"Skipping {name}: could not determine center (row {rownum})")
                    continue

                radius = to_float(try_get(row, ['radius_km', 'radius', 'areaPolygon.radius']))
                if (radius is None or radius == 0) and ring:
                    def hav_km(lat1, lon1, lat2, lon2):
                        R = EARTH_RADIUS_KM
                        lat1r, lon1r, lat2r, lon2r = map(math.radians, [lat1, lon1, lat2, lon2])
                        dlat = lat2r - lat1r
                        dlon = lon2r - lon1r
                        a = math.sin(dlat/2)**2 + math.cos(lat1r)*math.cos(lat2r)*math.sin(dlon/2)**2
                        return 2*R*math.asin(min(1, math.sqrt(a)))

                    dsum = 0.0
                    for p in ring:
                        dsum += hav_km(lat, lon, p[1], p[0])
                    radius = (dsum / len(ring))

                if radius is None:
                    if verbose:
                        print(f"Skipping {name}: could not determine radius (row {rownum})")
                    continue

                locations.append({
                    'name': str(name),
                    'center': [float(lon), float(lat)],
                    'radius': float(radius),
                    'rotation': 60.0
                })
                if verbose:
                    print(f"Parsed row {rownum}: {name} -> center=({float(lon):.6f},{float(lat):.6f}), radius_km={float(radius):.6f}")

    except Exception as e:
        raise Exception(f"Error loading location data: {e}")

    return locations


def create_location_file(template: Dict, location: Dict, output_path: Path) -> bool:
    """
    Create a location-specific JSON file from the template.
    
    Args:
        template: Master template dictionary
        location: Location data dictionary
        output_path: Path where to save the location file
        
    Returns:
        True if successful, False otherwise
    """
    try:
        # Deep copy the template to avoid modifying the original
        location_data = json.loads(json.dumps(template))
        
        # Generate hexagon coordinates from center, radius, and rotation
        hexagon_coords = generate_hexagon_coordinates(
            location['center'][0], 
            location['center'][1], 
            location['radius'],
            location['rotation']
        )
        
        # Update the areaPolygon with generated coordinates
        location_data['areaPolygon']['type'] = 'Polygon'
        location_data['areaPolygon']['coordinates'] = [hexagon_coords]  # Polygon needs array of rings
        
        # Write the location file (compact format to match existing files)
        with open(output_path, 'w', encoding='utf-8') as f:
            json.dump(location_data, f, separators=(',', ':'))
        
        print(f"Created {output_path.name}: center={location['center']}, radius={location['radius']:.6f}, rotation={location['rotation']:.1f}° -> {len(hexagon_coords)} vertices")
        return True
        
    except Exception as e:
        print(f"Error creating {output_path.name}: {e}")
        return False


def backup_existing_files(locations_dir: Path) -> bool:
    """
    Create backup of existing location files.
    
    Args:
        locations_dir: Path to the locations directory
        
    Returns:
        True if backup successful, False otherwise
    """
    try:
        backup_dir = locations_dir.parent / 'Locations_Backup'
        backup_dir.mkdir(exist_ok=True)
        
        backup_count = 0
        for json_file in locations_dir.glob('*.json'):
            backup_file = backup_dir / json_file.name
            backup_file.write_bytes(json_file.read_bytes())
            backup_count += 1
        
        if backup_count > 0:
            print(f"Backed up {backup_count} existing files to {backup_dir}")
        
        return True
        
    except Exception as e:
        print(f"Warning: Could not create backup: {e}")
        return False


def generate_locations(template_path: Path, csv_path: Path, locations_dir: Path, create_backup: bool = True, verbose: bool = False) -> int:
    """
    Generate all location JSON files from template and CSV data.
    
    Args:
        template_path: Path to master template JSON
        csv_path: Path to CSV with location data
        locations_dir: Directory to create location files
        create_backup: Whether to backup existing files (no longer used, kept for API compatibility)
        
    Returns:
        Number of files created successfully
    """
    # Load master template
    print("Loading master template...")
    template = load_master_template(template_path)
    
    # Load location data
    if verbose:
        print("Loading location data from CSV...")
    locations = load_location_data(csv_path, verbose=verbose)
    print(f"Found {len(locations)} locations to generate")
    
    # Ensure locations directory exists
    locations_dir.mkdir(exist_ok=True)
    
    # Generate each location file
    success_count = 0
    print(f"\nGenerating location files in {locations_dir}...")
    print("-" * 50)
    
    for location in locations:
        output_path = locations_dir / f"{location['name']}.json"
        if create_location_file(template, location, output_path):
            success_count += 1
    
    return success_count


def main():
    """Main function to run the location file generation."""
    parser = argparse.ArgumentParser(description='Generate location JSONs from a template and CSV or Google Sheets CSV URL')
    parser.add_argument('--data', '-d', default='city_parameters_input.csv', help='Path to CSV file or URL to CSV (Google Sheets export URL)')
    parser.add_argument('--template', '-t', default='master_template.json', help='Path to master template JSON')
    parser.add_argument('--out', '-o', default='Locations', help='Output directory for generated JSON files')
    parser.add_argument('--verbose', '-v', action='store_true', help='Enable verbose logging while loading CSV')
    args = parser.parse_args()

    # Set up paths
    script_dir = Path(__file__).parent
    template_path = script_dir / args.template
    csv_source = args.data
    locations_dir = script_dir / args.out

    print("City Model Location File Generator")
    print("=" * 50)
    print(f"Template: {template_path}")
    print(f"Data source: {csv_source}")
    print(f"Output directory: {locations_dir}")
    print()

    # Verify input files exist
    if not template_path.exists():
        print(f"Error: Master template not found at {template_path}")
        return

    # CSV source may be a URL; only check existence for local paths
    if not (isinstance(csv_source, str) and csv_source.startswith(('http://', 'https://'))):
        if not Path(csv_source).exists():
            print(f"Error: CSV data file not found at {csv_source}")
            return

    try:
        success_count = generate_locations(template_path, csv_source, locations_dir, verbose=args.verbose)

        print("-" * 50)
        print(f"Generation complete: {success_count} location files created successfully")

        if success_count > 0:
            print("\nAll location files now use identical settings except for:")
            print("• areaPolygon.coordinates - generated from unique center/radius data")
            print("• CSV maintains center/radius format for easy editing")
            print("• JSON files use full polygon coordinates for map generation")

    except Exception as e:
        print(f"Error during generation: {e}")