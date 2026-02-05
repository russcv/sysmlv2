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
        
        # Export parts
        if handler.parts:
            lines.append("  // Parts and Components")
            for part_name, part in handler.parts.items():
                lines.extend(self._export_part(part, indent=2))
            lines.append("")
        
        # Export requirements
        if handler.requirements:
            lines.append("  // Requirements")
            for req_id, requirement in handler.requirements.items():
                lines.extend(self._export_requirement(requirement, indent=2))
            lines.append("")
        
        # Export relationships
        if handler.requirements or handler.parts:
            lines.append("  // Requirement-to-Part Mappings")
            lines.extend(self._export_relationships(handler, indent=2))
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
        
        # Export parts
        if handler.parts:
            lines.append("  // Parts and Components")
            for part_name, part in handler.parts.items():
                lines.extend(self._export_part(part, indent=2))
            lines.append("")
        
        # Export requirements
        if handler.requirements:
            lines.append("  // Requirements")
            for req_id, requirement in handler.requirements.items():
                lines.extend(self._export_requirement(requirement, indent=2))
            lines.append("")
        
        # Export relationships
        if handler.requirements or handler.parts:
            lines.append("  // Requirement-to-Part Mappings")
            lines.extend(self._export_relationships(handler, indent=2))
            lines.append("")
        
        # Package footer
        lines.append("}")
        
        return "\n".join(lines)
