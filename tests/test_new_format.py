#!/usr/bin/env python3
"""Test script to generate cooling system in new SysML v2 format."""

from input_handler import RequirementInputHandler
from model import Part, Requirement
from sysml_parser import SysMLExporter


def test_new_sysml_format() -> None:
    """Test generating SysML v2 format with part definitions and system usage."""
    
    # Create handler and model
    handler = RequirementInputHandler()
    
    # Create part definitions with properties
    pump = Part("Pump", "Component", {
        "capacity": None,
        "voltage": None
    })
    motor = Part("Motor", "Component", {
        "power": None,
        "rpm": None
    })
    reservoir = Part("Reservoir", "Component", {
        "volume": None
    })
    
    handler.add_part(pump)
    handler.add_part(motor)
    handler.add_part(reservoir)
    
    # Create requirement definitions
    req1 = handler.create_requirement(
        "REQ_001",
        "Circulation",
        "Provide cooling fluid circulation through the system"
    )
    req2 = handler.create_requirement(
        "REQ_002",
        "Pressure Control",
        "Maintain system pressure between 20-30 PSI"
    )
    req3 = handler.create_requirement(
        "REQ_003",
        "Drive System",
        "Provide motor power for fluid circulation"
    )
    
    # Connect parts to requirements (satisfy relationships)
    pump.add_requirement("REQ_001")
    pump.add_requirement("REQ_002")
    motor.add_requirement("REQ_003")
    reservoir.add_requirement("REQ_001")
    
    # Also set up reverse mapping (already done by create_requirement,
    # but here we manually set them since we created the requirements separately)
    req1.add_satisfying_part("Pump")
    req1.add_satisfying_part("Reservoir")
    req2.add_satisfying_part("Pump")
    req3.add_satisfying_part("Motor")
    
    # Now set actual property values for the instances
    pump.properties = {"capacity": "50L", "voltage": "12V"}
    motor.properties = {"power": "100W", "rpm": "3000"}
    reservoir.properties = {"volume": "100L"}
    
    # Export to string and print
    exporter = SysMLExporter("CoolingSystem")
    output = exporter.export_to_string(handler)
    
    print("\nGenerated SysML v2 Format:")
    print("="*70)
    print(output)
    print("="*70)
    
    # Also export to file
    exporter.export_handler_to_sysml(handler, "project/test_cooling_system.sysml")
    print("\n✓ Exported to: project/test_cooling_system.sysml")


if __name__ == "__main__":
    test_new_sysml_format()
