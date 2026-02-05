#!/usr/bin/env python3
"""
Quick Reference - SysML v2 Model Creator API

This file documents the public API for working with the model and input handler.
"""

# ============================================================================
# CORE MODEL CLASSES
# ============================================================================

from model import Part, Requirement, Assembly
from input_handler import RequirementInputHandler

# Part: A component or assembly
# ────────────────────────────────────────────────────────────────────────
pump = Part(
    name="Pump",
    part_type="Component",
    properties={"capacity": "50L", "voltage": "12V"}
)

# Methods on Part:
pump.add_requirement("REQ-001")              # Track that this part satisfies REQ-001
pump.remove_requirement("REQ-001")           # Remove the requirement
pump.to_dict()                               # Get dictionary representation

# Requirement: A constraint or specification
# ────────────────────────────────────────────────────────────────────────
req = Requirement(
    requirement_id="REQ-001",
    name="Cooling System",
    description="Provide cooling fluid circulation",
    properties={"priority": "high", "status": "active"}
)

# Methods on Requirement:
req.add_satisfying_part("Pump")              # Mark that Pump satisfies this requirement
req.remove_satisfying_part("Pump")           # Remove the satisfaction
req.to_dict()                                # Get dictionary representation

# Assembly: A hierarchical grouping of parts
# ────────────────────────────────────────────────────────────────────────
assembly = Assembly(
    name="CoolingSubsystem",
    assembly_type="Assembly",
    properties={"level": 1}
)

# Methods on Assembly:
assembly.add_part(pump)                      # Add a part to the assembly
assembly.add_sub_assembly(sub_assembly)      # Add a sub-assembly
assembly.get_part("Pump")                    # Retrieve a part by name
assembly.remove_part("Pump")                 # Remove a part
assembly.remove_sub_assembly("SubName")      # Remove a sub-assembly
assembly.to_dict()                           # Get dictionary representation

# ============================================================================
# INPUT HANDLER - COLLECTING USER INPUT
# ============================================================================

handler = RequirementInputHandler()

# Register parts that can be connected to requirements:
handler.add_part(pump)
handler.add_part(motor)

# Create requirements and connect to parts:
req = handler.create_requirement(
    requirement_id="REQ-001",
    name="Cooling System",
    description="Provide cooling fluid circulation",
    connected_part_names=["Pump", "Reservoir"]  # Many-to-one: multiple parts satisfy requirement
)

# Display all requirements and their connections:
handler.list_requirements()

# Display all parts and which requirements they satisfy:
handler.list_parts()

# For interactive input collection (CLI):
# req_id, req_name, req_desc, connected_parts = handler.collect_requirement_input()
# req = handler.create_requirement(req_id, req_name, req_desc, connected_parts)

# ============================================================================
# RELATIONSHIP MODEL - MANY-TO-ONE MAPPING
# ============================================================================

# Key principle: Multiple requirements → One part (many-to-one)
#
# Requirement side:
#   req.satisfied_by_parts = ["Pump", "Reservoir"]  # This requirement is satisfied by two parts
#
# Part side:
#   pump.satisfied_requirements = ["REQ-001", "REQ-002"]  # Pump satisfies two requirements
#
# They track each other bidirectionally!

# ============================================================================
# DATA FLOW IN THE HANDLER
# ============================================================================

# 1. Create a part
#    Part("Pump", "Component") → handler.add_part(part)
#
# 2. Create a requirement with connections
#    handler.create_requirement("REQ-001", "name", "desc", ["Pump"])
#    → Automatically calls:
#      • req.add_satisfying_part("Pump")
#      • pump.add_requirement("REQ-001")
#
# 3. Query relationships
#    req.satisfied_by_parts → ["Pump"]
#    pump.satisfied_requirements → ["REQ-001"]

# ============================================================================
# SYSML EXPORTER - Export model to .sysml v2 files
# ============================================================================

from sysml_parser import SysMLExporter

# Create exporter with project name
exporter = SysMLExporter(project_name="CoolingSystem")

# Export handler to .sysml file
exporter.export_handler_to_sysml(handler, "cooling_system.sysml")

# Export to string (no file written)
sysml_content = exporter.export_to_string(handler)

# The generated .sysml file contains:
#   - Part definitions with types and properties
#   - Requirement definitions with descriptions
#   - Many-to-one satisfaction relationships
#   - Summary relationship mappings

# Example output:
# package CoolingSystem {
#   part Pump {
#     type: Component;
#     properties { capacity: "50L"; }
#     satisfies { REQ-001; REQ-002; }
#   }
#   requirement REQ-001 "Cooling System" {
#     doc: "...";
#     satisfied_by { Pump; Reservoir; }
#   }
#   relationships {
#     REQ-001 satisfied_by [Pump, Reservoir];
#   }
# }

# ============================================================================
# NEXT STEPS - PLACEHOLDER MODULES
# ============================================================================

# sysml_parser/ - Parse .sysml v2 files (INCOMPLETE)
#   from sysml_parser import SysMLParser
#   parser = SysMLParser()
#   model = parser.parse("project.sysml")
#
#   Note: SysMLExporter is complete. Parser is next.

# output/ - Generate Markdown from model (NOT STARTED)
#   from output import MarkdownExporter
#   exporter = MarkdownExporter(model)
#   exporter.export_to_file("project.md")

# tests/ - Unit and integration tests (NOT STARTED)
#   pytest tests/
