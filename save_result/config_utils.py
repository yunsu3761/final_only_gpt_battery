#!/usr/bin/env python
"""
Utility functions to load configuration from YAML files
"""
import yaml
from pathlib import Path
import os

def load_config(config_file=None):
    """Load configuration from YAML file"""
    if config_file is None:
        # Default to example_electrical_steel.yaml
        base_dir = Path(__file__).parent
        config_file = base_dir / 'configs' / 'example_battery.yaml'
    
    config_file = Path(config_file)
    if not config_file.exists():
        raise FileNotFoundError(f"Config file not found: {config_file}")
    
    with open(config_file, 'r', encoding='utf-8') as f:
        config = yaml.safe_load(f)
    
    return config

def get_dimensions(config_file=None):
    """Get dimension definitions from config file"""
    config = load_config(config_file)
    return config.get('dimensions', {})

def get_dimension_names_korean():
    """Get Korean dimension names mapping"""
    return {
        'cathode_material': '양극재',
        'anode_material': '음극재',
        'solid_electrolyte': '고체전해질',
        'recycling': '리싸이클링',
        'lithium': '리튬'
    }

def get_dimension_names_english():
    """Get English dimension names mapping (for backward compatibility)"""
    dimensions = get_dimensions()
    return {dim: dim.replace('_', ' ').title() for dim in dimensions.keys()}