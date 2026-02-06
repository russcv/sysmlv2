#!/usr/bin/env python3
"""Integration test - Complete workflow: Create model → Export to .sysml."""

import os
from input_handler import RequirementInputHandler
from model import Part, Assembly
from sysml_parser import SysMLExporter


def test_complete_workflow() -> None:
    """Test the complete workflow: create model, then export."""
    print("\n" + "="*70)
    print("COMPLETE WORKFLOW TEST: Input → Model → Export")
    print("="*70 + "\n")
    
    # ========================================================================
    # STEP 1: CREATE MODEL PROGRAMMATICALLY
    # ========================================================================
    print("STEP 1: Creating Model")
    print("-"*70)
    
    handler = RequirementInputHandler()
    
    # Create parts
    print("Creating parts...")
    engine = Part("Engine", "Component", {
        "displacement": "3.0L",
        "fuel_type": "Gasoline",
        "max_rpm": "6000"
    })
    transmission = Part("Transmission", "Component", {
        "type_name": "Automatic",
        "gears": "6"
    })
    chassis = Part("Chassis", "Assembly", {
        "material": "Steel",
        "weight": "500kg"
    })
    
    handler.add_part(engine)
    handler.add_part(transmission)
    handler.add_part(chassis)
    print(f"✓ Created {len(handler.parts)} parts\n")
    
    # Create requirements
    print("Creating requirements...")
    req1 = handler.create_requirement(
        "REQ-PERF-001",
        "High Performance",
        "Engine must deliver maximum power of 250 HP at 5500 RPM",
        ["Engine"]
    )
    
    req2 = handler.create_requirement(
        "REQ-TRANS-001",
        "Smooth Transmission",
        "Transmission must provide smooth gear shifts without jerking",
        ["Transmission"]
    )
    
    req3 = handler.create_requirement(
        "REQ-STRUCT-001",
        "Structural Integrity",
        "Chassis must support all vehicle components safely",
        ["Chassis"]
    )
    
    req4 = handler.create_requirement(
        "REQ-COMPAT-001",
        "Component Compatibility",
        "All components must work together as an integrated vehicle",
        ["Engine", "Transmission", "Chassis"]
    )
    
    req5 = handler.create_requirement(
        "REQ-SAFETY-001",
        "Safety Standards",
        "Vehicle must meet all international safety regulations",
        ["Chassis", "Engine"]
    )
    
    print(f"✓ Created {len(handler.requirements)} requirements\n")
    
    # ========================================================================
    # STEP 2: DISPLAY MODEL
    # ========================================================================
    print("STEP 2: Displaying Model")
    print("-"*70 + "\n")
    
    handler.list_parts()
    handler.list_requirements()
    
    # ========================================================================
    # STEP 3: EXPORT TO .sysml
    # ========================================================================
    print("\n" + "-"*70)
    print("STEP 3: Exporting to .sysml Format")
    print("-"*70 + "\n")
    
    exporter = SysMLExporter(project_name="VehicleSystem", output_dir="project")
    
    # Show string output first
    sysml_content = exporter.export_to_string(handler)
    print("Generated .sysml content:")
    print("\n" + sysml_content + "\n")
    
    # Export to file
    output_file = "vehicle_system.sysml"
    exporter.export_handler_to_sysml(handler, output_file)
    print(f"✓ Exported to 'project/{output_file}'")
    
    # ========================================================================
    # STEP 4: VERIFY FILE
    # ========================================================================
    print("\n" + "-"*70)
    print("STEP 4: Verifying Exported File")
    print("-"*70 + "\n")
    
    try:
        with open(os.path.join("project", output_file), "r") as f:
            content = f.read()
        
        lines = content.split("\n")
        print(f"✓ File exists: 'project/{output_file}'")
        print(f"✓ File size: {len(content)} bytes")
        print(f"✓ File lines: {len(lines)}")
        
        # Verify content structure
        print("\n✓ File structure verification:")
        print(f"  - Contains 'package VehicleSystem': {('package VehicleSystem' in content)}")
        print(f"  - Contains 'part' definitions: {('part Engine' in content)}")
        print(f"  - Contains 'requirement' definitions: {('requirement REQ-PERF-001' in content)}")
        print(f"  - Contains 'relationships' section: {('relationships {' in content)}")
        print(f"  - Contains many-to-one mapping: {('satisfied_by' in content)}")
        
        # Count elements
        part_count = content.count("part ")
        req_count = content.count("requirement ")
        print(f"\n✓ File contains:")
        print(f"  - {part_count} part definitions")
        print(f"  - {req_count} requirement definitions")
    
    except FileNotFoundError:
        print(f"❌ File '{output_file}' not found!")
    
    # ========================================================================
    # SUMMARY
    # ========================================================================
    print("\n" + "="*70)
    print("WORKFLOW COMPLETE ✓")
    print("="*70)
    print(f"""
Summary:
  Input:  {len(handler.parts)} parts + {len(handler.requirements)} requirements
  Model:  Bidirectional many-to-one relationships
  Output: '{output_file}'
  
Next steps:
  1. Parse the .sysml file back into a model (create SysMLParser)
  2. Export the model to Markdown (create MarkdownExporter)
  3. Build web UI or other tools on top
""")


if __name__ == "__main__":
    test_complete_workflow()
