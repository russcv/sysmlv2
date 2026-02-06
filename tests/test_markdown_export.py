"""Test the Markdown exporter functionality."""

import os
import sys

# Add parent directory to path to import modules
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from input_handler import RequirementInputHandler
from model import Part, Requirement
from sysml_parser import MarkdownExporter


def test_markdown_export():
    """Test exporting a model to Markdown format."""
    
    # Create handler and populate with test data
    handler = RequirementInputHandler()
    
    # Add some parts
    part1 = Part("ControlUnit", "Component", {
        "voltage": "12V",
        "current_limit": "10A",
        "protocol": "CAN Bus"
    })
    part2 = Part("TemperatureSensor", "Sensor", {
        "range": "-40 to 120°C",
        "accuracy": "±2°C",
        "output": "0-5V"
    })
    part3 = Part("CoolingSystem", "Assembly", {
        "capacity": "500 CFM",
        "power": "120W"
    })
    
    handler.add_part(part1)
    handler.add_part(part2)
    handler.add_part(part3)
    
    # Add some requirements using create_requirement
    req1 = handler.create_requirement("REQ-001", "Temperature Monitoring", 
                      "The system must monitor ambient temperature continuously",
                      connected_part_names=["TemperatureSensor"])
    req1.properties = {"priority": "High", "category": "Safety"}
    
    req2 = handler.create_requirement("REQ-002", "Control System Interface",
                      "The system must provide a CAN Bus interface for external control",
                      connected_part_names=["ControlUnit"])
    req2.properties = {"priority": "High", "category": "Interface"}
    
    req3 = handler.create_requirement("REQ-003", "Thermal Management",
                      "The system must maintain temperature below 80°C",
                      connected_part_names=["CoolingSystem"])
    req3.properties = {"priority": "Critical", "category": "Thermal"}
    
    req4 = handler.create_requirement("REQ-004", "System Reliability",
                      "The system must operate for 10,000 hours without maintenance")
    req4.properties = {"priority": "Medium", "category": "Reliability"}
    
    # Test 1: Generate Markdown to string
    print("=" * 70)
    print("TEST 1: Generate Markdown to String")
    print("=" * 70)
    
    md_exporter = MarkdownExporter(project_name="Vehicle Thermal Control System")
    markdown_content = md_exporter.generate_markdown(handler, include_overview=True)
    
    print("\nGenerated Markdown:\n")
    print(markdown_content)
    
    # Test 2: Export to file
    print("\n" + "=" * 70)
    print("TEST 2: Export to File")
    print("=" * 70)
    
    output_file = "test_markdown_export.md"
    md_exporter.export_to_markdown(handler, output_file)
    
    if os.path.exists(os.path.join("output", output_file)):
        print(f"\n✓ Successfully exported to 'output/{output_file}'")
        with open(os.path.join("output", output_file), "r") as f:
            file_content = f.read()
        print(f"✓ File size: {len(file_content)} bytes")
    else:
        print(f"\n❌ Failed to create file at 'output/{output_file}'")
    
    # Test 3: Verify content structure
    print("\n" + "=" * 70)
    print("TEST 3: Verify Content Structure")
    print("=" * 70)
    
    checks = [
        ("Project Title", "# Vehicle Thermal Control System" in markdown_content),
        ("Requirements Count", "**Total Requirements:** 4" in markdown_content),
        ("Parts Count", "**Total Parts:** 3" in markdown_content),
        ("Parts Section Header", "## Parts & Components" in markdown_content),
        ("Requirements Section Header", "## Requirements" in markdown_content),
        ("Traceability Matrix", "## Traceability Matrix" in markdown_content),
        ("REQ-001 Present", "REQ-001" in markdown_content),
        ("Part TemperatureSensor Present", "TemperatureSensor" in markdown_content),
        ("Satisfied Requirement Symbol", "✓" in markdown_content),
        ("Unsatisfied Requirement Warning", "⚠️" in markdown_content),
    ]
    
    for check_name, check_result in checks:
        status = "✓" if check_result else "❌"
        print(f"{status} {check_name}")
    
    passed = sum(1 for _, result in checks if result)
    print(f"\n{passed}/{len(checks)} structure checks passed")
    
    print("\n" + "=" * 70)
    print("Markdown Export Test Complete!")
    print("=" * 70)


if __name__ == "__main__":
    test_markdown_export()
