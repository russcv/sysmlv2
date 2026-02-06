#!/usr/bin/env python3
"""
QUICK START GUIDE - SysML v2 Model Creator
============================================

Three ways to use the system:

1. INTERACTIVE CLI (Best for learning)
2. TEST SCRIPTS (Demo functionality)
3. PROGRAMMATIC API (Integrate into your tools)
"""

print("""
╔════════════════════════════════════════════════════════════════════════════╗
║                    SysML v2 MODEL CREATOR - QUICK START                    ║
╚════════════════════════════════════════════════════════════════════════════╝

SETUP
─────────────────────────────────────────────────────────────────────────────
  $ cd /Users/russ/repos/sysmlv2
  $ source env/bin/activate


1. INTERACTIVE CLI - Create Requirements & Export
─────────────────────────────────────────────────────────────────────────────
  $ python3 main.py

  Menu options:
    1. Create requirement (with part connections)
    2. Create part
    3. List all requirements
    4. List all parts
    5. Connect requirement to part
    6. Export to .sysml file          ← NEW!
    7. Exit

  Workflow:
    1. Create a part (option 2)
    2. Create requirements (option 1)
    3. Connect parts to requirements (happens during creation or option 5)
    4. Export to .sysml file (option 6)


2. TEST SCRIPTS - See It In Action
─────────────────────────────────────────────────────────────────────────────
  
  a) Test requirements input:
     $ python3 test_requirements.py
     
     Shows: Create 3 parts + 4 requirements with many-to-one mapping

  b) Test .sysml exporter:
     $ python3 -c "from test_sysml_exporter import test_sysml_exporter; \\
                   test_sysml_exporter()"
     
     Shows: Export model to .sysml format
     Creates: test_cooling_system.sysml

  c) Test complete workflow:
     $ python3 test_complete_workflow.py
     
     Shows: Input → Model → Export pipeline
     Creates: vehicle_system.sysml


3. PROGRAMMATIC API - Use In Your Code
─────────────────────────────────────────────────────────────────────────────
  
  from input_handler import RequirementInputHandler
  from model import Part
  from sysml_parser import SysMLExporter
  
  # Create model
  handler = RequirementInputHandler()
  
  pump = Part("Pump", "Component", {"capacity": "50L"})
  handler.add_part(pump)
  
  req = handler.create_requirement(
      "REQ-001",
      "Cooling",
      "Provide cooling",
      ["Pump"]
  )
  
  # Export to .sysml
  exporter = SysMLExporter(project_name="MyProject")
  exporter.export_handler_to_sysml(handler, "model.sysml")
  
  # Or get as string
  content = exporter.export_to_string(handler)


DATA MODEL - Many-to-One Relationships
─────────────────────────────────────────────────────────────────────────────
  
  Multiple requirements can satisfy ONE part:
  
    REQ-001  ┐
    REQ-002  ├─→ Pump
    REQ-003  ┘
  
  Example from test_complete_workflow.py:
    Engine satisfies:        REQ-PERF-001, REQ-COMPAT-001, REQ-SAFETY-001
    REQ-COMPAT-001 needs:    Engine, Transmission, Chassis


GENERATED .sysml FORMAT
─────────────────────────────────────────────────────────────────────────────
  
  package ProjectName {
    // Parts section
    part PartName {
      type: ComponentType;
      properties { key: "value"; }
      satisfies { REQ-001; REQ-002; }
    }
    
    // Requirements section  
    requirement REQ-001 "Name" {
      doc: "Description";
      satisfied_by { PartName; }
    }
    
    // Relationships summary
    relationships {
      REQ-001 satisfied_by [Part1, Part2];
    }
  }


EXAMPLE FILES GENERATED
─────────────────────────────────────────────────────────────────────────────
  
  test_cooling_system.sysml  - 3 parts, 4 requirements (1.3 KB)
  vehicle_system.sysml       - 3 parts, 5 requirements (1.8 KB)
  
  View with: cat vehicle_system.sysml


PROJECT STRUCTURE
─────────────────────────────────────────────────────────────────────────────
  
  sysmlv2/
  ├── model/                        [Data structures]
  │   ├── part.py                  (Part class)
  │   ├── requirement.py           (Requirement class)
  │   └── assembly.py              (Assembly class)
  │
  ├── input_handler/               [User input]
  │   └── __init__.py              (RequirementInputHandler)
  │
  ├── sysml_parser/                [Export/Parse]
  │   ├── exporter.py              (✓ Export to .sysml)
  │   └── __init__.py
  │
  ├── main.py                      [Interactive CLI]
  ├── test_requirements.py         [Demo: Input]
  ├── test_sysml_exporter.py       [Demo: Export]
  └── test_complete_workflow.py    [Demo: Full pipeline]


DOCUMENTATION
─────────────────────────────────────────────────────────────────────────────
  
  README.md                   - Getting started (complete guide)
  API_REFERENCE.py            - Code examples (Python)
  EXPORTER_GUIDE.md           - Exporter documentation
  .github/copilot-instructions.md - AI agent guidelines


KEY FEATURES
─────────────────────────────────────────────────────────────────────────────
  
  ✓ Create parts with types and properties
  ✓ Create requirements with descriptions
  ✓ Connect requirements to parts (many-to-one)
  ✓ Export to .sysml v2 file format
  ✓ Bidirectional relationship tracking
  ✓ CLI and programmatic API
  ✓ No external dependencies (built from scratch)


NEXT STEPS (Future Phases)
─────────────────────────────────────────────────────────────────────────────
  
  Phase 3: Parser
    - Read .sysml files back into model
    - Validate syntax against specification
    - Enable round-trip: parse → edit → export
  
  Phase 4: Markdown Exporter
    - Convert model to human-friendly .md
    - Use template from copilot-instructions.md
  
  Phase 5: Web UI
    - Visual interface for model creation
    - Diagram generation
    - Team collaboration


TROUBLESHOOTING
─────────────────────────────────────────────────────────────────────────────
  
  Q: Virtual environment not activated?
  A: source env/bin/activate
  
  Q: Import errors?
  A: Make sure you're in the project root: /Users/russ/repos/sysmlv2
  
  Q: Can't find exported .sysml file?
  A: Check current directory. Files are created in current working directory.
     Use absolute paths if needed: exporter.export_handler_to_sysml(h, "/path/to/file.sysml")


═════════════════════════════════════════════════════════════════════════════

Ready to start? Pick your approach:

  • Learning/Demo:      python3 test_complete_workflow.py
  • Interactive mode:   python3 main.py
  • Custom code:        See API_REFERENCE.py for examples

═════════════════════════════════════════════════════════════════════════════
""")
