# SysML v2 Model Creator - Getting Started

## Project Structure

```
sysmlv2/
├── model/                 # Core data models
│   ├── part.py          # Part class
│   ├── requirement.py   # Requirement class
│   └── assembly.py      # Assembly class
├── input_handler/       # User input handling
│   └── __init__.py      # RequirementInputHandler class
├── sysml_parser/        # SysML v2 export/parse
│   ├── exporter.py      # SysMLExporter - export to .sysml format
│   └── __init__.py
├── project/             # Generated .sysml model files (output folder)
│   ├── motorTest.sysml
│   ├── test_cooling_system.sysml
│   └── vehicle_system.sysml
├── output/              # (Coming soon) Markdown exporter
├── tests/               # Unit and integration tests
├── main.py              # Interactive CLI
├── test_requirements.py # Test script for Phase 1
├── test_sysml_exporter.py # Test script for Phase 2
├── test_complete_workflow.py # End-to-end test
├── requirements.txt     # Python dependencies
└── .github/
    └── copilot-instructions.md  # AI agent guidelines
```

## What's Implemented

### 1. **Core Model Classes** (`model/`)

- **`Part`**: Represents a component/assembly
  - Has: name, type, properties, list of satisfied requirements
  - Methods: add/remove requirements, to_dict()

- **`Requirement`**: Represents a requirement
  - Has: ID, name, description, properties, list of satisfying parts
  - Methods: add/remove satisfying parts, to_dict()

- **`Assembly`**: Hierarchical container of parts
  - Has: name, type, properties, parts dict, sub-assemblies dict
  - Methods: add/remove parts, add/remove sub-assemblies, get_part(), to_dict()

### 2. **Input Handler** (`input_handler/`)

**`RequirementInputHandler`** class handles:
- Creating requirements interactively with user input
- Creating parts programmatically
- Connecting requirements to parts (many-to-one relationships)
- Listing requirements and parts with their relationships
- Bidirectional tracking: requirements know which parts satisfy them, parts know which requirements they satisfy

**Key methods:**
```python
handler = RequirementInputHandler()
handler.add_part(part)                    # Register a part
req = handler.create_requirement(         # Create and store requirement
    req_id, name, description, 
    connected_part_names
)
handler.list_requirements()               # Display all requirements
handler.list_parts()                      # Display all parts
```

## Usage

### Test Script (Recommended for quick demo)

```bash
source env/bin/activate
python3 test_requirements.py
```

This demonstrates:
- Creating 3 parts (Pump, Motor, Reservoir) with properties
- Creating 4 requirements with many-to-one connections
- Bidirectional requirement-to-part mapping
- Pretty-printed output

### Interactive CLI

```bash
source env/bin/activate
python3 main.py
```

Options:
1. Create requirement (interactively, with part connections)
2. Create part (with optional properties)
3. List all requirements
4. List all parts
5. Connect requirement to part (manual connection)
6. Exit

### Programmatic Usage

```python
from input_handler import RequirementInputHandler
from model import Part

handler = RequirementInputHandler()

# Add parts
pump = Part("Pump", "Component", {"capacity": "50L"})
handler.add_part(pump)

# Create requirement connected to part
req = handler.create_requirement(
    "REQ-001",
    "Cooling System",
    "Provide cooling fluid circulation",
    ["Pump"]  # connects to Pump part
)

# Display results
handler.list_requirements()
handler.list_parts()
```

## Data Flow

```
User Input
    ↓
RequirementInputHandler
    ├─→ Requirement(id, name, description) ← connected to →  Part(name, type)
    └─→ Bidirectional relationship tracking
            ↓
Model stored in memory (requirements dict + parts dict)
    ↓
(Next: Parse .sysml files, Export to .md)
```

## Example Output

```
[REQ-001] Cooling System
  Description: Provide cooling fluid circulation through the system
  Satisfied by: Pump, Reservoir

[Pump] (Component)
  Properties: {'capacity': '50L', 'voltage': '12V'}
  Satisfies: REQ-001, REQ-002
```

## Next Steps

1. **Parser Module** (`sysml_parser/`): Read and parse `.sysml` v2 files into model objects
2. **Markdown Exporter** (`output/`): Convert model to the `.md` structure defined in copilot-instructions.md
3. **Unit Tests** (`tests/`): Test each component individually
4. **Integration Tests**: Test round-trip: parse → modify → export

## Type Hints & Python Version

- Uses Python 3.10+ type hints (e.g., `Dict[str, Any] | None` instead of `Optional[...]`)
- Run with Python 3.10 or later: `python3 --version`

## Dependencies

Currently no external dependencies—built from scratch with only Python stdlib.

See `requirements.txt` for optional future dependencies (pytest, pyyaml, etc.)
