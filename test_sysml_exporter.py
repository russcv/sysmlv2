#!/usr/bin/env python3
"""Test script for SysML v2 exporter."""

import os
from input_handler import RequirementInputHandler
from model import Part
from sysml_parser import SysMLExporter


def test_sysml_exporter() -> None:
    """Test the SysMLExporter with sample data."""
    print("\n" + "="*60)
    print("SysML v2 Exporter - Test")
    print("="*60 + "\n")
    
    handler = RequirementInputHandler()
    
    # Create sample parts
    print("Creating sample parts...")
    pump = Part("Pump", "Component", {"capacity": "50L", "voltage": "12V"})
    motor = Part("Motor", "Component", {"power": "100W", "rpm": "3000"})
    reservoir = Part("Reservoir", "Assembly", {"volume": "100L"})
    
    handler.add_part(pump)
    handler.add_part(motor)
    handler.add_part(reservoir)
    print("✓ Parts created\n")
    
    # Create sample requirements
    print("Creating sample requirements...")
    req1 = handler.create_requirement(
        "REQ-001",
        "Cooling System",
        "Provide cooling fluid circulation through the system",
        ["Pump", "Reservoir"]
    )
    
    req2 = handler.create_requirement(
        "REQ-002",
        "Pressure Control",
        "Maintain system pressure between 20-30 PSI",
        ["Pump"]
    )
    
    req3 = handler.create_requirement(
        "REQ-003",
        "Drive System",
        "Provide motor power for fluid circulation",
        ["Motor"]
    )
    
    req4 = handler.create_requirement(
        "REQ-004",
        "Thermal Storage",
        "Store cooling fluid at optimal temperature",
        ["Reservoir"]
    )
    print("✓ Requirements created\n")
    
    # Export to string first (doesn't write to file)
    print("="*60)
    print("EXPORTING TO SysML v2 FORMAT")
    print("="*60)
    
    exporter = SysMLExporter(project_name="CoolingSystem", output_dir="project")
    sysml_content = exporter.export_to_string(handler)
    
    print("\n" + sysml_content)
    
    # Export to file
    print("\n" + "="*60)
    output_file = "test_cooling_system.sysml"
    exporter.export_handler_to_sysml(handler, output_file)
    print(f"✓ Exported to 'project/{output_file}'")
    print("="*60)
    
    # Verify file was created
    try:
        with open(os.path.join("project", output_file), "r") as f:
            content = f.read()
        print(f"\n✓ File verified: {len(content)} bytes written")
        print(f"\nFile contents:")
        print("-"*60)
        print(content)
        print("-"*60)
    except FileNotFoundError:
        print(f"\n❌ File '{output_file}' not found!")


if __name__ == "__main__":
    test_sysml_exporter()
