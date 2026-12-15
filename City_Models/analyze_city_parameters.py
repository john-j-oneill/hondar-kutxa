#!/usr/bin/env python3
"""
Script to analyze JSON files in the Locations folder and extract parameters that vary between files.
Creates a CSV file with the varying parameters across all city model files.
"""

import json
import os
import csv
from typing import Dict, Any, List, Set
from pathlib import Path


def flatten_dict(d: Dict[Any, Any], parent_key: str = '', sep: str = '.') -> Dict[str, Any]:
    """
    Flatten a nested dictionary.
    
    Args:
        d: Dictionary to flatten
        parent_key: Parent key for recursion
        sep: Separator for nested keys
    
    Returns:
        Flattened dictionary
    """
    items = []
    for k, v in d.items():
        new_key = f"{parent_key}{sep}{k}" if parent_key else k
        if isinstance(v, dict):
            items.extend(flatten_dict(v, new_key, sep=sep).items())
        elif isinstance(v, list):
            # Handle coordinate arrays specially - convert to readable format
            if len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
                # This is likely a coordinate pair [lon, lat]
                items.append((new_key, f"[{v[0]:.6f}, {v[1]:.6f}]"))
            else:
                # Convert other lists to string representation for comparison
                items.append((new_key, str(v)))
        else:
            # Format numeric values consistently
            if isinstance(v, float):
                items.append((new_key, f"{v:.6f}"))
            else:
                items.append((new_key, v))
    return dict(items)


def load_json_files(locations_dir: str) -> Dict[str, Dict[str, Any]]:
    """
    Load all JSON files from the locations directory.
    
    Args:
        locations_dir: Path to the locations directory
    
    Returns:
        Dictionary mapping filenames to their flattened content
    """
    json_files = {}
    locations_path = Path(locations_dir)
    
    for file_path in locations_path.glob('*.json'):
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                flattened = flatten_dict(data)
                json_files[file_path.stem] = flattened
                print(f"Loaded {file_path.name}")
        except Exception as e:
            print(f"Error loading {file_path.name}: {e}")
    
    return json_files


def find_varying_parameters(json_files: Dict[str, Dict[str, Any]]) -> Set[str]:
    """
    Find parameters that vary between files.
    
    Args:
        json_files: Dictionary of filename to flattened JSON data
    
    Returns:
        Set of parameter names that vary between files
    """
    if not json_files:
        return set()
    
    # Get all unique parameter names
    all_params = set()
    for file_data in json_files.values():
        all_params.update(file_data.keys())
    
    varying_params = set()
    
    for param in all_params:
        values = []
        for file_data in json_files.values():
            value = file_data.get(param, None)
            values.append(value)
        
        # Check if all values are the same
        unique_values = set(values)
        if len(unique_values) > 1:
            varying_params.add(param)
    
    return varying_params


def create_csv_report(json_files: Dict[str, Dict[str, Any]], varying_params: Set[str], output_file: str):
    """
    Create CSV report with varying parameters.
    
    Args:
        json_files: Dictionary of filename to flattened JSON data
        varying_params: Set of parameter names that vary
        output_file: Output CSV file path
    """
    if not json_files or not varying_params:
        print("No varying parameters found or no files loaded.")
        return
    
    # Sort parameters for consistent output
    sorted_params = sorted(varying_params)
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        fieldnames = ['location'] + sorted_params
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        
        writer.writeheader()
        
        for filename, file_data in sorted(json_files.items()):
            row = {'location': filename}
            for param in sorted_params:
                value = file_data.get(param, '')
                # Keep values readable - no need to truncate coordinate pairs or small numbers
                if isinstance(value, str) and len(value) > 200:
                    value = value[:197] + '...'
                row[param] = value
            writer.writerow(row)


def create_summary_report(json_files: Dict[str, Dict[str, Any]], varying_params: Set[str], output_file: str):
    """
    Create a summary report showing statistics about varying parameters.
    
    Args:
        json_files: Dictionary of filename to flattened JSON data
        varying_params: Set of parameter names that vary
        output_file: Output text file path
    """
    with open(output_file, 'w', encoding='utf-8') as f:
        f.write("City Models Parameter Analysis Summary\n")
        f.write("=" * 50 + "\n\n")
        
        f.write(f"Total files analyzed: {len(json_files)}\n")
        f.write(f"Total parameters found: {len(set().union(*(data.keys() for data in json_files.values())))}\n")
        f.write(f"Parameters that vary: {len(varying_params)}\n\n")
        
        f.write("Varying Parameters:\n")
        f.write("-" * 20 + "\n")
        for param in sorted(varying_params):
            f.write(f"• {param}\n")
            
            # Show unique values for this parameter
            unique_values = set()
            for file_data in json_files.values():
                value = file_data.get(param, None)
                if value is not None:
                    # Truncate long values for display
                    if isinstance(value, str) and len(value) > 50:
                        value = value[:47] + '...'
                    unique_values.add(str(value))
            
            f.write(f"  Unique values: {len(unique_values)}\n")
            if len(unique_values) <= 5:  # Only show values if there aren't too many
                for val in sorted(unique_values):
                    f.write(f"    - {val}\n")
            f.write("\n")


def main():
    """Main function to run the analysis."""
    # Set up paths
    script_dir = Path(__file__).parent
    locations_dir = script_dir / 'Locations'
    output_csv = script_dir / 'Logs' / 'city_parameters_comparison.csv'
    output_summary = script_dir / 'Logs' / 'city_parameters_summary.txt'
    # Ensure Logs directory exists
    (script_dir / 'Logs').mkdir(exist_ok=True)
    
    print("City Models Parameter Analysis")
    print("=" * 40)
    print(f"Analyzing JSON files in: {locations_dir}")
    
    # Load all JSON files
    json_files = load_json_files(str(locations_dir))
    
    if not json_files:
        print("No JSON files found or loaded successfully.")
        return
    
    # Find varying parameters
    print(f"\nAnalyzing {len(json_files)} files...")
    varying_params = find_varying_parameters(json_files)
    
    print(f"Found {len(varying_params)} parameters that vary between files.")
    
    # Create CSV report
    create_csv_report(json_files, varying_params, str(output_csv))
    print(f"CSV report saved to: {output_csv}")
    
    # Create summary report
    create_summary_report(json_files, varying_params, str(output_summary))
    print(f"Summary report saved to: {output_summary}")
    
    # Print some key varying parameters
    if varying_params:
        print("\nKey varying parameters found:")
        for param in sorted(list(varying_params)[:10]):  # Show first 10
            print(f"  • {param}")
        if len(varying_params) > 10:
            print(f"  ... and {len(varying_params) - 10} more")


if __name__ == "__main__":
    main()