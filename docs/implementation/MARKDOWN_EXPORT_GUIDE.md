# SysML to Markdown Export Guide

## Overview

The **MarkdownExporter** module enables you to export SysML v2 models to human-friendly Markdown files that are ideal for engineering teams. The exported Markdown documents provide clear, organized presentations of system components, requirements, and their traceability relationships.

## Features

- **Human-Friendly Format**: Clean, readable Markdown output suitable for engineers, architects, and stakeholders
- **Comprehensive Documentation**: Includes overview, parts listing, requirements, and traceability matrix
- **Requirement Traceability**: Visual matrix showing which parts satisfy which requirements
- **Coverage Metrics**: Automatic calculation of requirement satisfaction coverage
- **Property Display**: Full display of component and requirement properties
- **Status Indicators**: Visual indicators for satisfied/unsatisfied requirements
- **Generated Metadata**: Automatic timestamps and statistics

## Quick Start

### Basic Usage

```python
from input_handler import RequirementInputHandler
from sysml_parser import MarkdownExporter
from model import Part

# Create handler and populate with data
handler = RequirementInputHandler()

# Add parts
part = Part("Sensor", "Component", {"voltage": "12V"})
handler.add_part(part)

# Add requirements
req = handler.create_requirement(
    "REQ-001",
    "Temperature Monitoring",
    "System must monitor temperature",
    connected_part_names=["Sensor"]
)

# Export to Markdown
exporter = MarkdownExporter(project_name="My System")
exporter.export_to_markdown(handler, "output.md")
```

### Command Line Usage

The main CLI now includes option `7` to export to Markdown:

```bash
python main.py

# In the CLI, select option 7: "Export to .md file (Markdown)"
# Follow the prompts to specify project name and filename
```

## Output Structure

The generated Markdown file contains these sections:

### 1. Header & Metadata
- Project title (H1)
- Generation timestamp
- Summary statistics (total requirements and parts)

### 2. Overview Section
- Project description
- Model statistics (component count, requirement count)
- Requirements coverage percentage

### 3. Parts & Components Section
Each component includes:
- Component name (H3)
- Type classification
- Properties (key-value pairs)
- List of satisfied requirements
- Status indicators

**Example:**
```markdown
### ControlUnit

**Type:** `Component`

**Properties:**

- **voltage:** 12V
- **current_limit:** 10A

**Satisfies Requirements:**

- REQ-002
```

### 4. Requirements Section
Each requirement includes:
- Requirement ID and name (H3)
- Description
- Properties and metadata
- List of satisfying parts
- Status indicator (✓ or ⚠️)

**Example:**
```markdown
### [REQ-001] Temperature Monitoring

**Description:** The system must monitor ambient temperature continuously

**Satisfied By:**

- `TemperatureSensor`
```

### 5. Traceability Matrix
A table showing the relationships between requirements and parts:

| Requirement | ControlUnit | CoolingSystem | TemperatureSensor |
|---|---|---|---|
| **REQ-001** |  |  | ✓ |
| **REQ-002** | ✓ |  |  |
| **REQ-003** |  | ✓ |  |
| **REQ-004** |  |  |  |

**Legend:**
- ✓ = Satisfied
- (empty) = Not satisfied

## API Reference

### MarkdownExporter Class

#### Constructor

```python
MarkdownExporter(project_name: str = "SysML Project", output_dir: str = "output")
```

**Parameters:**
- `project_name` (str): Title for the generated documentation
- `output_dir` (str): Directory where .md files will be saved (default: "output")

#### Methods

##### export_to_markdown()

```python
export_to_markdown(handler: RequirementInputHandler, filepath: str, 
                   include_overview: bool = True) -> None
```

Exports the model to a Markdown file.

**Parameters:**
- `handler` (RequirementInputHandler): The model data handler
- `filepath` (str): Output file path (with or without .md extension)
- `include_overview` (bool): Include overview section (default: True)

**Example:**
```python
exporter.export_to_markdown(handler, "system_model.md")
```

##### generate_markdown()

```python
generate_markdown(handler: RequirementInputHandler, 
                  include_overview: bool = True) -> str
```

Generates Markdown content as a string without writing to file.

**Returns:** String containing formatted Markdown

**Example:**
```python
markdown_content = exporter.generate_markdown(handler)
print(markdown_content)
```

##### export_to_markdown_string()

```python
export_to_markdown_string(handler: RequirementInputHandler,
                          include_overview: bool = True) -> str
```

Convenience method (alias for `generate_markdown()`).

## Examples

### Example 1: Basic Export

```python
from input_handler import RequirementInputHandler
from sysml_parser import MarkdownExporter
from model import Part

handler = RequirementInputHandler()

# Add components
motor = Part("Motor", "Actuator", {"power": "5kW", "voltage": "48V"})
controller = Part("Controller", "Computing", {"processor": "ARM"})
handler.add_part(motor)
handler.add_part(controller)

# Add requirements
handler.create_requirement(
    "REQ-001", "Motor Control", "System shall control motor speed",
    connected_part_names=["Motor", "Controller"]
)

# Export
exporter = MarkdownExporter(project_name="Drive System")
exporter.export_to_markdown(handler, "drive_system.md")
```

### Example 2: Display Content Before Export

```python
exporter = MarkdownExporter(project_name="My System")

# Generate without saving to file
markdown_content = exporter.generate_markdown(handler)

# Display
print(markdown_content)

# Then save
with open("output/system.md", "w") as f:
    f.write(markdown_content)
```

### Example 3: Custom Configuration

```python
# Create exporter with custom output directory
exporter = MarkdownExporter(
    project_name="Advanced Thermal System v2.0",
    output_dir="documentation/models"
)

# Export with or without overview
exporter.export_to_markdown(handler, "thermal_model.md", include_overview=True)
```

## Workflow Integration

### Typical Workflow

1. **Create Model** - Use the CLI or API to create parts and requirements
2. **Connect Requirements** - Link requirements to satisfying parts
3. **Export to Markdown** - Generate human-friendly documentation
4. **Share/Review** - Distribute .md files to engineering teams
5. **Iterate** - Update model and re-export as needed

### CI/CD Integration

Export can be automated in build pipelines:

```bash
#!/bin/bash
# generate_documentation.sh

python -c "
from input_handler import RequirementInputHandler
from sysml_parser import MarkdownExporter
import json

# Load model from JSON or SysML file
with open('model.json') as f:
    data = json.load(f)

handler = RequirementInputHandler()
# Populate handler with data...

# Export to Markdown
exporter = MarkdownExporter('Project', 'docs')
exporter.export_to_markdown(handler, 'generated_model.md')
"
```

## Coverage Metrics

The exporter automatically calculates and displays requirement coverage:

```
**Requirements Coverage:** 75.0% (3/4)
```

This indicates:
- 3 out of 4 requirements are satisfied by at least one part
- 1 requirement remains unimplemented
- Coverage = (satisfied requirements / total requirements) × 100%

**Note:** A requirement is considered "satisfied" if at least one part satisfies it.

## Status Indicators

### Satisfied Requirements
Requirements that have at least one satisfying part display:
```
**Satisfied By:**

- `ComponentName`
```

### Unsatisfied Requirements
Requirements with no satisfying parts display:
```
⚠️ **Status:** Not yet satisfied by any part
```

## File Organization

Generated Markdown files are typically stored in the `output/` directory:

```
project/
├── main.py
├── output/
│   ├── vehicle_thermal_system.md
│   ├── motor_control_system.md
│   └── test_markdown_export.md
├── sysml_parser/
│   ├── exporter.py
│   └── markdown_exporter.py
└── ...
```

## Viewing the Output

Markdown files can be viewed in:
- **Text Editors**: VS Code, Sublime Text, Vim, etc.
- **Markdown Viewers**: Preview applications, browser extensions
- **GitHub/GitLab**: Automatic rendering in repositories
- **Documentation Platforms**: Confluence, Notion, ReadTheDocs, etc.
- **PDF Conversion**: Using Pandoc, Markdown converters

### Convert to PDF (using Pandoc)

```bash
pandoc vehicle_thermal_system.md -o vehicle_thermal_system.pdf
```

### Convert to HTML

```bash
pandoc vehicle_thermal_system.md -o vehicle_thermal_system.html
```

## Customization

To customize the Markdown format, extend the `MarkdownExporter` class:

```python
from sysml_parser import MarkdownExporter

class CustomMarkdownExporter(MarkdownExporter):
    def _generate_overview(self, handler):
        # Add custom overview content
        lines = super()._generate_overview(handler)
        lines.insert(0, "# Custom Header\n")
        return lines
```

## Troubleshooting

### Output Directory Not Created
**Issue:** File not saved
**Solution:** Ensure output directory exists or is created automatically:
```python
import os
os.makedirs("output", exist_ok=True)
exporter.export_to_markdown(handler, "file.md")
```

### Requirements Not Appearing in Matrix
**Issue:** Requirement not shown in traceability matrix
**Cause:** Requirement may have no parts or parts may not be connected
**Solution:** Verify connections using CLI option 5 or API

### File Encoding Issues
**Issue:** Special characters appear corrupted
**Solution:** Ensure UTF-8 encoding:
```python
# MarkdownExporter already uses UTF-8 by default
# Verify in text editor settings
```

## Performance Notes

- Export is fast even for large models (100+ requirements, 50+ parts)
- Markdown generation is a one-time operation
- No performance impact on the main CLI loop

## Related Documentation

- [API Reference](../API_REFERENCE.py)
- [SysML Format Update](../docs/implementation/SYSML_V2_FORMAT_UPDATE.md)
- [Project Organization](../docs/implementation/PROJECT_ORGANIZATION.md)
- [SysML v2 Language Specification](../docs/Language.pdf)
