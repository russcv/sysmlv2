# SysML v2 Exporter - Export Models to .sysml Files

## Overview

The `SysMLExporter` class converts your in-memory model (requirements, parts, assemblies) to `.sysml` v2 file format. This allows you to:
- Save models for later retrieval
- Share models with other tools and team members
- Version control your SysML models in Git
- Use as input for future parser/processor tools

## Usage

### Basic Export to File

```python
from input_handler import RequirementInputHandler
from sysml_parser import SysMLExporter

# Your model (created through CLI or programmatically)
handler = RequirementInputHandler()
# ... create parts and requirements ...

# Create exporter with project name
exporter = SysMLExporter(project_name="MyProject")

# Export to file
exporter.export_handler_to_sysml(handler, "my_model.sysml")
```

### Export to String

```python
# Get SysML v2 content as a string (no file written)
sysml_content = exporter.export_to_string(handler)
print(sysml_content)
```

### Through Interactive CLI

```bash
source env/bin/activate
python3 main.py

# In the menu:
# 1. Create parts and requirements
# 6. Export to .sysml file
#    - Enter project name
#    - Enter output filename
#    - (Optionally view exported content)
```

## Generated .sysml v2 Format

The exporter generates SysML v2 files with the following structure:

```
package ProjectName {

  // Parts and Components
  part PartName {
    type: ComponentType;
    properties {
      key: "value";
      ...
    }
    satisfies {
      REQ-ID1;
      REQ-ID2;
    }
  }
  
  // More parts...
  
  // Requirements
  requirement REQ-001 "Requirement Name" {
    doc: "Description of the requirement";
    properties {
      key: "value";
      ...
    }
    satisfied_by {
      PartName1;
      PartName2;
    }
  }
  
  // More requirements...
  
  // Requirement-to-Part Mappings
  relationships {
    REQ-001 satisfied_by [PartName1, PartName2];
    REQ-002 satisfied_by [PartName1];
    ...
  }
}
```

## Example Output

For a cooling system model:

```sysml
package CoolingSystem {

  // Parts and Components
  part Pump {
    type: Component;
    properties {
      capacity: "50L";
      voltage: "12V";
    }
    satisfies {
      REQ-001;
      REQ-002;
    }
  }
  
  part Motor {
    type: Component;
    properties {
      power: "100W";
      rpm: "3000";
    }
    satisfies {
      REQ-003;
    }
  }

  // Requirements
  requirement REQ-001 "Cooling System" {
    doc: "Provide cooling fluid circulation through the system";
    satisfied_by {
      Pump;
      Reservoir;
    }
  }
  
  requirement REQ-002 "Pressure Control" {
    doc: "Maintain system pressure between 20-30 PSI";
    satisfied_by {
      Pump;
    }
  }

  // Requirement-to-Part Mappings
  relationships {
    REQ-001 satisfied_by [Pump, Reservoir];
    REQ-002 satisfied_by [Pump];
    REQ-003 satisfied_by [Motor];
    REQ-004 satisfied_by [Reservoir];
  }
}
```

## SysMLExporter Class

### Constructor

```python
exporter = SysMLExporter(project_name: str = "SysMLProject")
```

- `project_name`: The name of the package in the `.sysml` file

### Methods

#### `export_handler_to_sysml(handler, filepath)`

Exports the model from a `RequirementInputHandler` to a `.sysml` file.

**Parameters:**
- `handler` (RequirementInputHandler): Model with parts and requirements
- `filepath` (str): Path where the `.sysml` file will be written

**Example:**
```python
exporter.export_handler_to_sysml(handler, "cooling_system.sysml")
```

#### `export_to_string(handler)`

Exports the model as a formatted string without writing to file.

**Parameters:**
- `handler` (RequirementInputHandler): Model with parts and requirements

**Returns:** str - SysML v2 formatted content

**Example:**
```python
content = exporter.export_to_string(handler)
print(content)
```

## Format Details

### Parts Section
- Each part includes:
  - Name and type
  - Optional properties (key-value pairs)
  - List of satisfied requirements (many-to-one relationship)

### Requirements Section
- Each requirement includes:
  - ID and name
  - Description (in `doc` field)
  - Optional properties
  - List of satisfying parts (many-to-one: multiple parts can satisfy one requirement)

### Relationships Section
- Summary of many-to-one mappings in easy-to-read format
- Shows which parts satisfy each requirement

## Escaping and Special Characters

- Double quotes in property values are automatically escaped: `"` → `\"`
- Property keys and values are wrapped in quotes for safety
- Names without special characters don't require escaping

## File I/O

- Files are written as UTF-8 text
- Created in the current working directory (unless absolute path specified)
- Existing files with the same name will be overwritten

## Testing

Run the exporter test:

```bash
source env/bin/activate
python3 -c "from test_sysml_exporter import test_sysml_exporter; test_sysml_exporter()"
```

This generates:
- Console output showing the SysML v2 format
- Creates `test_cooling_system.sysml` file
- Verifies file contents

## Next Steps: Parser

To complete the round-trip workflow, implement `SysMLParser`:
- Read `.sysml` v2 files
- Parse syntax and structure
- Rebuild model objects
- Validate against specification

This would enable: `parse("model.sysml")` → edit → `export("model.sysml")`
