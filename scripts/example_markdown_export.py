#!/usr/bin/env python3
"""Example script demonstrating SysML to Markdown export functionality."""

import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from input_handler import RequirementInputHandler
from model import Part
from sysml_parser import MarkdownExporter


def example_vehicle_cooling_system():
    """Example: Export a vehicle cooling system model to Markdown."""
    
    print("\n" + "="*70)
    print("SYSML TO MARKDOWN EXPORT EXAMPLE")
    print("Vehicle Thermal Control System")
    print("="*70 + "\n")
    
    # Initialize handler
    handler = RequirementInputHandler()
    
    # Define parts (components)
    print("Creating system components...")
    
    # Thermostat
    thermostat = Part("Thermostat", "Control Component", {
        "setpoint": "78°C",
        "hysteresis": "±3°C",
        "response_time": "5 seconds",
        "accuracy": "±1°C"
    })
    
    # Temperature Sensor
    temp_sensor = Part("TemperatureSensor", "Sensor", {
        "type": "Thermistor NTC",
        "range": "-40 to 120°C",
        "accuracy": "±2°C",
        "output_signal": "0-5V"
    })
    
    # Cooling Fan
    cooling_fan = Part("CoolingFan", "Actuator", {
        "power": "12VDC",
        "max_airflow": "850 CFM",
        "noise_level": "65dB",
        "lifespan": "50,000 hours"
    })
    
    # ECU (Engine Control Unit)
    ecu = Part("ECU", "Computing Module", {
        "processor": "ARM Cortex-M4",
        "memory": "256KB Flash, 64KB RAM",
        "interfaces": "CAN, LIN, SPI",
        "power_supply": "12VDC, 500mA"
    })
    
    # System Assembly
    cooling_assembly = Part("CoolingAssembly", "Assembly", {
        "cooling_capacity": "5000W",
        "operating_temperature": "-20 to 120°C",
        "design_standard": "ISO 9001",
        "reliability": "MTBF > 10,000 hours"
    })
    
    handler.add_part(thermostat)
    handler.add_part(temp_sensor)
    handler.add_part(cooling_fan)
    handler.add_part(ecu)
    handler.add_part(cooling_assembly)
    
    print("✓ Created 5 components")
    
    # Define requirements
    print("\nCreating system requirements...")
    
    # Functional requirements
    req1 = handler.create_requirement(
        "REQ-001",
        "Temperature Monitoring",
        "The system shall continuously monitor the ambient temperature using sensors",
        connected_part_names=["TemperatureSensor"]
    )
    req1.properties = {"priority": "Critical", "category": "Functional", "status": "Implemented"}
    
    req2 = handler.create_requirement(
        "REQ-002",
        "Thermal Regulation",
        "The system shall maintain temperature within ±3°C of the setpoint",
        connected_part_names=["Thermostat", "CoolingAssembly"]
    )
    req2.properties = {"priority": "Critical", "category": "Functional", "status": "Implemented"}
    
    req3 = handler.create_requirement(
        "REQ-003",
        "Adaptive Cooling Control",
        "The ECU shall control the cooling fan speed based on temperature feedback",
        connected_part_names=["ECU", "CoolingFan"]
    )
    req3.properties = {"priority": "High", "category": "Functional", "status": "Implemented"}
    
    # Performance requirements
    req4 = handler.create_requirement(
        "REQ-004",
        "Response Time Performance",
        "System shall respond to temperature changes within 5 seconds",
        connected_part_names=["Thermostat"]
    )
    req4.properties = {"priority": "High", "category": "Performance", "status": "Implemented"}
    
    req5 = handler.create_requirement(
        "REQ-005",
        "Power Efficiency",
        "System shall consume less than 500mA at 12VDC during normal operation",
        connected_part_names=["ECU"]
    )
    req5.properties = {"priority": "Medium", "category": "Performance", "status": "Implemented"}
    
    # Reliability requirements
    req6 = handler.create_requirement(
        "REQ-006",
        "System Reliability",
        "System shall operate continuously for 10,000 hours without maintenance",
        connected_part_names=["CoolingAssembly"]
    )
    req6.properties = {"priority": "High", "category": "Reliability", "status": "Implemented"}
    
    # Safety/Interface requirements
    req7 = handler.create_requirement(
        "REQ-007",
        "Vehicle Integration",
        "System shall communicate with vehicle CAN bus for diagnostic and control",
        connected_part_names=["ECU"]
    )
    req7.properties = {"priority": "High", "category": "Interface", "status": "Implemented"}
    
    # Open requirement (not yet satisfied)
    req8 = handler.create_requirement(
        "REQ-008",
        "Advanced Predictive Cooling",
        "System shall predict ambient temperature changes 30 minutes in advance"
    )
    req8.properties = {"priority": "Low", "category": "Future", "status": "Not Started"}
    
    print("✓ Created 8 requirements")
    
    # Export to Markdown
    print("\nGenerating Markdown export...")
    
    md_exporter = MarkdownExporter(
        project_name="Vehicle Thermal Control System - Model v1.0"
    )
    
    # Export to file
    output_filename = "vehicle_thermal_system.md"
    md_exporter.export_to_markdown(handler, output_filename)
    
    print(f"✓ Model exported to 'output/{output_filename}'")
    
    # Display summary
    print("\n" + "="*70)
    print("EXPORT SUMMARY")
    print("="*70)
    print(f"Components:  {len(handler.parts)}")
    print(f"Requirements: {len(handler.requirements)}")
    
    satisfied = sum(1 for req in handler.requirements.values() if req.satisfied_by_parts)
    coverage = (satisfied / len(handler.requirements) * 100) if handler.requirements else 0
    print(f"Coverage:    {coverage:.1f}% ({satisfied}/{len(handler.requirements)} requirements satisfied)")
    
    # Optional: Display in browser or text viewer
    markdown_content = md_exporter.generate_markdown(handler)
    
    print("\n" + "="*70)
    print("MARKDOWN OUTPUT (First 100 lines)")
    print("="*70)
    lines = markdown_content.split('\n')
    for line in lines[:100]:
        print(line)
    
    if len(lines) > 100:
        print(f"\n... ({len(lines) - 100} more lines)")
    
    print("\n" + "="*70)
    print("✓ Example Complete!")
    print("="*70)
    print(f"\nFull Markdown file saved to: output/{output_filename}")
    print("Open this file in any Markdown viewer for formatted display.")


if __name__ == "__main__":
    example_vehicle_cooling_system()
