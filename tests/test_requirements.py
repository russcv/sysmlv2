#!/usr/bin/env python3
"""Simple test script to demonstrate the requirement input handler."""

from input_handler import RequirementInputHandler
from model import Part


def test_requirement_input_handler() -> None:
    """Test the RequirementInputHandler with sample data."""
    print("\n" + "="*60)
    print("SysML v2 Model Creator - Test")
    print("="*60 + "\n")
    
    handler = RequirementInputHandler()
    
    # Create some parts
    print("Creating parts...")
    pump = Part("Pump", "Component", {"capacity": "50L", "voltage": "12V"})
    motor = Part("Motor", "Component", {"power": "100W", "rpm": "3000"})
    reservoir = Part("Reservoir", "Assembly", {"volume": "100L"})
    
    handler.add_part(pump)
    handler.add_part(motor)
    handler.add_part(reservoir)
    print("✓ Parts created: Pump, Motor, Reservoir\n")
    
    # Create requirements
    print("Creating requirements...")
    req1 = handler.create_requirement(
        "REQ-001",
        "Cooling System",
        "Provide cooling fluid circulation through the system",
        ["Pump", "Reservoir"]
    )
    print(f"✓ {req1}")
    
    req2 = handler.create_requirement(
        "REQ-002",
        "Pressure Control",
        "Maintain system pressure between 20-30 PSI",
        ["Pump"]
    )
    print(f"✓ {req2}")
    
    req3 = handler.create_requirement(
        "REQ-003",
        "Drive System",
        "Provide motor power for fluid circulation",
        ["Motor"]
    )
    print(f"✓ {req3}")
    
    req4 = handler.create_requirement(
        "REQ-004",
        "Thermal Storage",
        "Store cooling fluid at optimal temperature",
        ["Reservoir"]
    )
    print(f"✓ {req4}\n")
    
    # Display all requirements
    handler.list_requirements()
    
    # Display all parts
    handler.list_parts()
    
    # Test requirement-to-part mapping
    print("\n" + "="*60)
    print("REQUIREMENT-TO-PART MAPPING")
    print("="*60)
    for req_id, req in handler.requirements.items():
        print(f"\n[{req_id}] {req.name}")
        print(f"  └─ Satisfied by: {req.satisfied_by_parts}")
    
    # Test part-to-requirement mapping
    print("\n" + "="*60)
    print("PART-TO-REQUIREMENT MAPPING")
    print("="*60)
    for part_name, part in handler.parts.items():
        print(f"\n[{part_name}] ({part.part_type})")
        print(f"  └─ Satisfies: {part.satisfied_requirements}")
    
    print("\n" + "="*60)
    print("✓ Test completed successfully!")
    print("="*60 + "\n")


if __name__ == "__main__":
    test_requirement_input_handler()
