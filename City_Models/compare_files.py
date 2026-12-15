#!/usr/bin/env python3
"""
Script to compare newly generated location files with their backups.
Analyzes what changed during the master template generation process.
"""

import json
from pathlib import Path
from typing import Dict, Any, List, Tuple


def load_json_file(file_path: Path) -> Dict[Any, Any]:
    """Load a JSON file and return its content."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        print(f"Error loading {file_path}: {e}")
        return {}


def deep_compare(obj1: Any, obj2: Any, path: str = "") -> List[str]:
    """
    Deep compare two objects and return list of differences.
    
    Args:
        obj1: First object (new)
        obj2: Second object (backup)
        path: Current path in the object hierarchy
        
    Returns:
        List of difference descriptions
    """
    differences = []
    
    if type(obj1) != type(obj2):
        differences.append(f"{path}: Type changed from {type(obj2).__name__} to {type(obj1).__name__}")
        return differences
    
    if isinstance(obj1, dict):
        # Check for removed keys
        for key in obj2:
            if key not in obj1:
                differences.append(f"{path}.{key}: Removed")
        
        # Check for added keys  
        for key in obj1:
            if key not in obj2:
                differences.append(f"{path}.{key}: Added")
        
        # Check for changed values
        for key in obj1:
            if key in obj2:
                new_path = f"{path}.{key}" if path else key
                differences.extend(deep_compare(obj1[key], obj2[key], new_path))
                
    elif isinstance(obj1, list):
        if len(obj1) != len(obj2):
            differences.append(f"{path}: List length changed from {len(obj2)} to {len(obj1)}")
        else:
            for i, (item1, item2) in enumerate(zip(obj1, obj2)):
                differences.extend(deep_compare(item1, item2, f"{path}[{i}]"))
                
    else:
        if obj1 != obj2:
            # Special handling for numeric precision differences
            if isinstance(obj1, (int, float)) and isinstance(obj2, (int, float)):
                if abs(obj1 - obj2) < 1e-10:
                    differences.append(f"{path}: Precision changed from {obj2} to {obj1} (effectively same)")
                else:
                    differences.append(f"{path}: Value changed from {obj2} to {obj1}")
            else:
                differences.append(f"{path}: Value changed from {obj2} to {obj1}")
    
    return differences


def extract_polygon_coordinates(data: Dict) -> List[List[float]]:
    """
    Extract polygon coordinates from JSON data.
    
    Args:
        data: JSON data dictionary
        
    Returns:
        List of coordinate pairs, or empty list if not found
    """
    try:
        if 'areaPolygon' in data:
            if data['areaPolygon']['type'] == 'Polygon':
                return data['areaPolygon']['coordinates'][0]  # First ring
            elif data['areaPolygon']['type'] == 'Circle':
                # For circle format, return empty list for comparison
                return []
        return []
    except Exception:
        return []


def compare_polygon_coordinates(new_coords: List[List[float]], backup_coords: List[List[float]]) -> List[str]:
    """
    Compare polygon coordinate arrays and analyze differences.
    
    Args:
        new_coords: Generated polygon coordinates
        backup_coords: Original polygon coordinates
        
    Returns:
        List of difference descriptions
    """
    differences = []
    
    if not new_coords:
        differences.append("New file: No polygon coordinates found (might be Circle format)")
        return differences
    
    if not backup_coords:
        differences.append("Backup file: No polygon coordinates found")
        return differences
    
    # Compare number of coordinates
    if len(new_coords) != len(backup_coords):
        differences.append(f"Coordinate count: {len(backup_coords)} -> {len(new_coords)}")
    
    # Calculate coordinate differences
    coord_diffs = []
    min_length = min(len(new_coords), len(backup_coords))
    
    for i in range(min_length):
        if len(new_coords[i]) >= 2 and len(backup_coords[i]) >= 2:
            lon_diff = abs(new_coords[i][0] - backup_coords[i][0])
            lat_diff = abs(new_coords[i][1] - backup_coords[i][1])
            total_diff = (lon_diff**2 + lat_diff**2)**0.5
            coord_diffs.append(total_diff)
    
    if coord_diffs:
        max_diff = max(coord_diffs)
        avg_diff = sum(coord_diffs) / len(coord_diffs)
        differences.append(f"Max coordinate difference: {max_diff:.8f} degrees")
        differences.append(f"Avg coordinate difference: {avg_diff:.8f} degrees")
        
        # Convert to approximate meters (rough estimate)
        max_meters = max_diff * 111320  # 1 degree ≈ 111.32 km
        avg_meters = avg_diff * 111320
        differences.append(f"Max difference: ~{max_meters:.1f} meters")
        differences.append(f"Avg difference: ~{avg_meters:.1f} meters")
    
    return differences


def compare_location_files(locations_dir: Path, backup_dir: Path) -> Dict[str, List[str]]:
    """
    Compare polygon coordinates in location files with their backups.
    
    Args:
        locations_dir: Directory with new location files
        backup_dir: Directory with backup files
        
    Returns:
        Dictionary mapping filenames to their coordinate differences
    """
    comparison_results = {}
    
    for new_file in locations_dir.glob('*.json'):
        backup_file = backup_dir / new_file.name
        
        if not backup_file.exists():
            comparison_results[new_file.name] = [f"Reference file not found"]
            continue
            
        # Load both files
        new_data = load_json_file(new_file)
        backup_data = load_json_file(backup_file)
        
        if not new_data or not backup_data:
            comparison_results[new_file.name] = [f"Error loading one or both files"]
            continue
        
        # Extract and compare polygon coordinates
        new_coords = extract_polygon_coordinates(new_data)
        backup_coords = extract_polygon_coordinates(backup_data)
        
        differences = compare_polygon_coordinates(new_coords, backup_coords)
        comparison_results[new_file.name] = differences
    
    return comparison_results


def analyze_common_changes(all_differences: Dict[str, List[str]]) -> Dict[str, int]:
    """Analyze which changes are common across files."""
    change_patterns = {}
    
    for filename, differences in all_differences.items():
        for diff in differences:
            # Extract the change pattern (remove specific values)
            if ": Value changed from" in diff:
                pattern = diff.split(": Value changed from")[0] + ": Value changed"
            elif ": Precision changed from" in diff:
                pattern = diff.split(": Precision changed from")[0] + ": Precision changed"
            else:
                pattern = diff
            
            change_patterns[pattern] = change_patterns.get(pattern, 0) + 1
    
    return change_patterns


def main():
    """Main comparison function for polygon coordinates."""
    script_dir = Path(__file__).parent
    locations_dir = script_dir / 'Locations'
    backup_dir = script_dir / 'Reference_Locations'
    
    print("Comparing Polygon Coordinates: Generated vs Original")
    print("=" * 55)
    
    if not backup_dir.exists():
        print(f"Error: Reference directory not found at {backup_dir}")
        return
    
    # Compare all files
    comparison_results = compare_location_files(locations_dir, backup_dir)
    
    # Analyze results
    total_files = len(comparison_results)
    files_with_good_coords = 0
    
    print(f"Files compared: {total_files}")
    print()
    
    # Show detailed results for each file
    all_max_diffs = []
    all_avg_diffs = []
    
    for filename, differences in sorted(comparison_results.items()):
        print(f"{filename}:")
        if not differences:
            print("  ✓ Identical coordinates")
            files_with_good_coords += 1
        else:
            has_coord_analysis = False
            for diff in differences:
                print(f"    {diff}")
                if "Max coordinate difference:" in diff:
                    max_diff = float(diff.split(": ")[1].split(" ")[0])
                    all_max_diffs.append(max_diff)
                    has_coord_analysis = True
                elif "Avg coordinate difference:" in diff:
                    avg_diff = float(diff.split(": ")[1].split(" ")[0])
                    all_avg_diffs.append(avg_diff)
            
            if has_coord_analysis:
                files_with_good_coords += 1
        print()
    
    # Overall analysis
    print("Overall Analysis:")
    print("-" * 20)
    
    if all_max_diffs:
        overall_max = max(all_max_diffs)
        overall_avg_max = sum(all_max_diffs) / len(all_max_diffs)
        overall_avg_avg = sum(all_avg_diffs) / len(all_avg_diffs)
        
        print(f"Worst coordinate difference: {overall_max:.8f} degrees (~{overall_max * 111320:.1f}m)")
        print(f"Average max difference: {overall_avg_max:.8f} degrees (~{overall_avg_max * 111320:.1f}m)")
        print(f"Average avg difference: {overall_avg_avg:.8f} degrees (~{overall_avg_avg * 111320:.1f}m)")
    
    # Assessment
    print("\nAssessment:")
    print("-" * 15)
    
    if files_with_good_coords == total_files:
        if all_max_diffs and max(all_max_diffs) < 0.001:  # Less than ~111 meters
            print("✅ Excellent - generated coordinates very close to originals")
            print("   Differences are within acceptable tolerance for hexagon approximation")
        elif all_max_diffs and max(all_max_diffs) < 0.01:  # Less than ~1.1 km
            print("✅ Good - generated coordinates reasonably close to originals")
            print("   Minor differences expected due to hexagon vs original polygon shape")
        else:
            print("⚠️  Generated coordinates differ significantly from originals")
            print("   May need to review hexagon generation algorithm")
    else:
        print(f"⚠️  {total_files - files_with_good_coords} files have coordinate extraction issues")


if __name__ == "__main__":
    main()