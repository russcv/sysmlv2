# SysML v2 Model Creator - AI Coding Agent Instructions

## Project Overview

This is a Python-based **SysML v2 model creator** that:
- Parses `.sysml` v2 files to create models of projects/products
- Accepts new requirements and connects them to parts/assemblies
- Exports models to human-friendly Markdown files for engineering teams
- Built from scratch—no external SysML libraries

## Architecture & Data Flow

### Input → Processing → Output Pipeline
1. **Input**: `.sysml` v2 format files (user-defined or generated)
2. **Processing**: Python parser interprets SysML v2 syntax and structure
3. **Output**: Markdown files for human consumption

### Key Components (to be created)
- **Parser Module**: Reads and validates `.sysml` v2 files
- **Model Creator/Updater**: Manages model state and requirement-to-part connections
- **Markdown Generator**: Transforms model data into readable `.md` output
- **Data Structure**: Represents assemblies, parts, requirements, and relationships

## Data Model & Relationships

### Core Entities
- **Part**: A component or assembly with a name and type
- **Requirement**: A constraint or specification with a name and description
- **Assembly**: A hierarchical grouping of parts (tree structure)

### Requirement-to-Part Mapping
- **Many-to-One**: Multiple requirements can map to a single part
- Relationships are explicit and typed (not free association)
- Track which part satisfies which requirements
- Each model component tracks: name, type, properties, parent/child relationships

## `.sysml` File Format

The `.sysml` v2 format is the input specification language. Reference `docs/Language.pdf` and `docs/Transformation.pdf` for the complete SysML v2 specification. The parser must:
- Validate `.sysml` syntax against specification
- Build an object graph representing parts, requirements, and assemblies
- Support hierarchical structures (nested parts/assemblies)
- Handle typed relationships between entities

## Markdown Output Structure

The exported `.md` files follow this structure:
```
# [Project/Product Name]

## Overview
[Project description]

## Parts & Assemblies
### [Assembly Name]
- **Type**: assembly type
- **Contains**: [list of parts]

#### [Part Name]
- **Type**: part type
- **Properties**: [key-value pairs]
- **Satisfies Requirements**: [list of requirement IDs]

## Requirements
### [Requirement ID]: [Requirement Name]
- **Description**: [requirement description]
- **Satisfied by**: [part name]
- **Properties**: [additional metadata]

## Relationships
[Visual or textual representation of requirement-to-part mappings]
```

## Development Patterns & Conventions

### Python Structure
- Modular structure: `sysml_parser/`, `model/`, `output/`, `tests/`
- Follow PEP 8 naming conventions (snake_case for functions/modules)
- Type hints recommended for clarity in model transformations
- Use descriptive class names: `SysMLParser`, `Part`, `Requirement`, `Assembly`, `MarkdownExporter`

### Virtual Environment
- Activate with: `source env/bin/activate`
- Use `requirements.txt` for Python dependencies (minimal—build from scratch)
- Run tests within the virtual environment

### Common Workflows
1. **Parsing**: Read `.sysml` → validate syntax → build object graph
2. **Model Updates**: Modify existing assembly, add/remove parts or requirements
3. **Export**: Traverse model → format sections → generate `.md` with proper headers

## Testing Strategy
- Unit tests for parser (valid/invalid SysML syntax)
- Integration tests for round-trip: parse → modify → export
- Example `.sysml` models in `tests/fixtures/` with expected `.md` outputs
- Test error handling: malformed input, missing fields, invalid relationships

## Guidance for AI Agents
- **Before implementing**: Clarify SysML v2 features with user if needed; consult `docs/Language.pdf`
- **When creating parsers**: Build incrementally—start with basic syntax, then add relationship handling
- **When generating code**: Ensure classes preserve hierarchical relationships and many-to-one mappings
- **Error handling**: Provide clear messages for malformed `.sysml` input (line numbers, specific field errors)
- **Testing first**: Write tests for new `.sysml` features before implementing parser code

## External References
- `docs/Language.pdf` — SysML v2 language specification
- `docs/Transformation.pdf` — SysML v2 transformation rules
- [AGENTS.md](../AGENTS.md) — Project purpose and technology stack

