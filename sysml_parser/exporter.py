"""SysML v2 file exporter - generates .sysml files from models."""

import os
from typing import Dict, List, Any, Optional
from model import Part, Requirement, Assembly
from input_handler import RequirementInputHandler


class SysMLExporter:
    """Exports model data to SysML v2 file format."""
    
    def __init__(self, project_name: str = "SysMLProject", 
                 output_dir: str = "project") -> None:
        """Initialize the exporter.
        
        Args:
            project_name: Name of the project/package for the SysML file
            output_dir: Directory where .sysml files will be saved (default: "project")
        """
        self.project_name = project_name
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def export_handler_to_sysml(self, handler: RequirementInputHandler, 
                                filepath: str) -> None:
        """Export the current state of a RequirementInputHandler to a .sysml file.
        
        Args:
            handler: The RequirementInputHandler instance with model data
            filepath: Path where the .sysml file will be written
        """
        lines: List[str] = []
        
        # Package header
        lines.append(f"package {self.project_name} {{")
        lines.append("")
        
        # Export part definitions (reusable types)
        if handler.parts:
            lines.append("    // Definitions (Reusable Types)")
            for part_name, part in handler.parts.items():
                lines.extend(self._export_part_definition(part, indent=4))
            lines.append("")
        
        # Export requirement definitions
        if handler.requirements:
            lines.append("    // Requirements Definitions")
            for req_id, requirement in handler.requirements.items():
                lines.extend(self._export_requirement_definition(requirement, indent=4))
            lines.append("")
        
        # Export system usage with instances
        lines.append("    // System Usage and Satisfaction")
        lines.extend(self._export_system_usage(handler, indent=4))
        lines.append("")
        
        # Package footer
        lines.append("}")
        
        # Ensure output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # If filepath doesn't include directory, save to output_dir
        if not os.path.dirname(filepath):
            filepath = os.path.join(self.output_dir, filepath)
        
        # Write to file
        content = "\n".join(lines)
        with open(filepath, "w") as f:
            f.write(content)
    
    def _export_part_definition(self, part: Part, indent: int = 0) -> List[str]:
        """Generate SysML part definition (reusable type).
        
        Args:
            part: The Part object to export as a definition
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the part definition
        """
        lines: List[str] = []
        ind = " " * indent
        
        lines.append(f"{ind}part def {part.name} {{")
        
        # Export properties as attributes (without values)
        if part.properties:
            for key in part.properties.keys():
                lines.append(f"{ind}    attribute {key};")
        
        lines.append(f"{ind}}}")
        lines.append("")
        return lines
    
    def _export_requirement_definition(self, requirement: Requirement, indent: int = 0) -> List[str]:
        """Generate SysML requirement definition.
        
        Args:
            requirement: The Requirement object to export as a definition
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the requirement definition
        """
        lines: List[str] = []
        ind = " " * indent
        
        lines.append(f"{ind}requirement def {requirement.requirement_id} {{")
        lines.append(f'{ind}    doc /* {requirement.description} */')
        lines.append(f"{ind}}}")
        lines.append("")
        return lines
    
    def _export_system_usage(self, handler: RequirementInputHandler, indent: int = 0) -> List[str]:
        """Generate system usage with part instances and satisfactions.
        
        Args:
            handler: The RequirementInputHandler with model data
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the system usage
        """
        lines: List[str] = []
        ind = " " * indent
        
        # Create a system part that contains all parts - use camelCase
        # Convert package name (PascalCase) to camelCase for system instance
        system_name = self.project_name[0].lower() + self.project_name[1:] if len(self.project_name) > 0 else "system"
        lines.append(f"{ind}part {system_name} {{")
        
        # Export part instances
        for part_name, part in handler.parts.items():
            lines.append(f"{ind}    part {part_name.lower()} : {part.name} {{")
            
            # Export satisfy statements for requirements
            if part.satisfied_requirements:
                for req_id in part.satisfied_requirements:
                    lines.append(f"{ind}        satisfy {req_id};")
            
            # Export property values (skip None values)
            if part.properties:
                for key, value in part.properties.items():
                    if value is not None:  # Skip None values
                        lines.append(f'{ind}        attribute {key} = "{value}";')
            
            lines.append(f"{ind}    }}")
        
        lines.append(f"{ind}}}")
        return lines
    
    def _export_part(self, part: Part, indent: int = 0) -> List[str]:
        """Generate SysML definition for a part.
        
        Args:
            part: The Part object to export
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the part definition
        """
        lines: List[str] = []
        ind = " " * indent
        
        lines.append(f"{ind}part {part.name} {{")
        lines.append(f"{ind}  type: {part.part_type};")
        
        # Export properties
        if part.properties:
            lines.append(f"{ind}  properties {{")
            for key, value in part.properties.items():
                # Escape quotes in values
                value_str = str(value).replace('"', '\\"')
                lines.append(f'{ind}    {key}: "{value_str}";')
            lines.append(f"{ind}  }}")
        
        # Export satisfied requirements
        if part.satisfied_requirements:
            lines.append(f"{ind}  satisfies {{")
            for req_id in part.satisfied_requirements:
                lines.append(f'{ind}    {req_id};')
            lines.append(f"{ind}  }}")
        
        lines.append(f"{ind}}}")
        return lines
    
    def _export_requirement(self, requirement: Requirement, indent: int = 0) -> List[str]:
        """Generate SysML definition for a requirement.
        
        Args:
            requirement: The Requirement object to export
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the requirement definition
        """
        lines: List[str] = []
        ind = " " * indent
        
        # Escape quotes in name and description
        name = requirement.name.replace('"', '\\"')
        desc = requirement.description.replace('"', '\\"')
        
        lines.append(f'{ind}requirement {requirement.requirement_id} "{name}" {{')
        lines.append(f'{ind}  doc: "{desc}";')
        
        # Export properties
        if requirement.properties:
            lines.append(f"{ind}  properties {{")
            for key, value in requirement.properties.items():
                value_str = str(value).replace('"', '\\"')
                lines.append(f'{ind}    {key}: "{value_str}";')
            lines.append(f"{ind}  }}")
        
        # Export satisfied-by relationships
        if requirement.satisfied_by_parts:
            lines.append(f"{ind}  satisfied_by {{")
            for part_name in requirement.satisfied_by_parts:
                lines.append(f'{ind}    {part_name};')
            lines.append(f"{ind}  }}")
        
        lines.append(f"{ind}}}")
        return lines
    
    def _export_relationships(self, handler: RequirementInputHandler, 
                             indent: int = 0) -> List[str]:
        """Generate relationship definitions showing requirement-to-part mappings.
        
        Args:
            handler: The RequirementInputHandler with model data
            indent: Number of spaces for indentation
            
        Returns:
            List of lines representing the relationships
        """
        lines: List[str] = []
        ind = " " * indent
        
        lines.append(f"{ind}relationships {{")
        
        # Output many-to-one mappings: requirement -> parts
        for req_id, requirement in handler.requirements.items():
            if requirement.satisfied_by_parts:
                parts_str = ", ".join(requirement.satisfied_by_parts)
                lines.append(f'{ind}  {req_id} satisfied_by [{parts_str}];')
        
        lines.append(f"{ind}}}")
        return lines
    
    def export_to_string(self, handler: RequirementInputHandler) -> str:
        """Export model to SysML v2 format as a string.
        
        Args:
            handler: The RequirementInputHandler instance with model data
            
        Returns:
            SysML v2 formatted string
        """
        lines: List[str] = []
        
        # Package header
        lines.append(f"package {self.project_name} {{")
        lines.append("")
        
        # Export part definitions (reusable types)
        if handler.parts:
            lines.append("    // Definitions (Reusable Types)")
            for part_name, part in handler.parts.items():
                lines.extend(self._export_part_definition(part, indent=4))
        
        # Export requirement definitions
        if handler.requirements:
            lines.append("    // Requirements Definitions")
            for req_id, requirement in handler.requirements.items():
                lines.extend(self._export_requirement_definition(requirement, indent=4))
            lines.append("")
        
        # Export system usage with instances
        lines.append("    // System Usage and Satisfaction")
        lines.extend(self._export_system_usage(handler, indent=4))
        lines.append("")
        
        # Package footer
        lines.append("}")
        
        return "\n".join(lines)
