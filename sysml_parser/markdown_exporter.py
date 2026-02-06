"""Markdown exporter - generates human-friendly .md files from SysML models."""

import os
from typing import Dict, List, Any, Optional
from datetime import datetime
from model import Part, Requirement, Assembly
from input_handler import RequirementInputHandler


class MarkdownExporter:
    """Exports SysML model data to human-friendly Markdown format for engineers."""
    
    def __init__(self, project_name: str = "SysML Project", 
                 output_dir: str = "output") -> None:
        """Initialize the markdown exporter.
        
        Args:
            project_name: Name of the project
            output_dir: Directory where .md files will be saved (default: "output")
        """
        self.project_name = project_name
        self.output_dir = output_dir
        
        # Create output directory if it doesn't exist
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
    
    def export_to_markdown(self, handler: RequirementInputHandler, 
                          filepath: str, include_overview: bool = True) -> None:
        """Export the model to a Markdown file.
        
        Args:
            handler: The RequirementInputHandler instance with model data
            filepath: Path where the .md file will be written
            include_overview: Whether to include an overview section (default: True)
        """
        content = self.generate_markdown(handler, include_overview)
        
        # Ensure output directory exists
        if not os.path.exists(self.output_dir):
            os.makedirs(self.output_dir)
        
        # If filepath doesn't include directory, save to output_dir
        if not os.path.dirname(filepath):
            filepath = os.path.join(self.output_dir, filepath)
        
        # Ensure .md extension
        if not filepath.endswith('.md'):
            filepath += '.md'
        
        # Write to file
        with open(filepath, "w") as f:
            f.write(content)
    
    def generate_markdown(self, handler: RequirementInputHandler, 
                         include_overview: bool = True) -> str:
        """Generate Markdown content from the model.
        
        Args:
            handler: The RequirementInputHandler instance with model data
            include_overview: Whether to include an overview section
            
        Returns:
            Markdown formatted string
        """
        lines: List[str] = []
        
        # Header
        lines.append(f"# {self.project_name}")
        lines.append("")
        
        # Metadata
        lines.append(f"**Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        lines.append("")
        lines.append(f"**Total Requirements:** {len(handler.requirements)}")
        lines.append(f"**Total Parts:** {len(handler.parts)}")
        lines.append("")
        lines.append("---")
        lines.append("")
        
        # Overview section
        if include_overview:
            lines.extend(self._generate_overview(handler))
            lines.append("")
            lines.append("---")
            lines.append("")
        
        # Parts and Assemblies section
        if handler.parts:
            lines.extend(self._generate_parts_section(handler))
            lines.append("")
            lines.append("---")
            lines.append("")
        
        # Requirements section
        if handler.requirements:
            lines.extend(self._generate_requirements_section(handler))
            lines.append("")
            lines.append("---")
            lines.append("")
        
        # Traceability Matrix section
        if handler.requirements and handler.parts:
            lines.extend(self._generate_traceability_matrix(handler))
            lines.append("")
        
        return "\n".join(lines)
    
    def _generate_overview(self, handler: RequirementInputHandler) -> List[str]:
        """Generate the overview section.
        
        Args:
            handler: The RequirementInputHandler with model data
            
        Returns:
            List of markdown lines for the overview
        """
        lines: List[str] = []
        
        lines.append("## Overview")
        lines.append("")
        lines.append(f"This document describes the SysML model for **{self.project_name}**.")
        lines.append("")
        
        lines.append("### Model Statistics")
        lines.append("")
        lines.append(f"- **Components/Parts:** {len(handler.parts)}")
        lines.append(f"- **Requirements:** {len(handler.requirements)}")
        
        # Calculate coverage
        covered_reqs = sum(1 for req in handler.requirements.values() 
                          if req.satisfied_by_parts)
        coverage_pct = (covered_reqs / len(handler.requirements) * 100) if handler.requirements else 0
        lines.append(f"- **Requirements Coverage:** {coverage_pct:.1f}% ({covered_reqs}/{len(handler.requirements)})")
        
        lines.append("")
        
        return lines
    
    def _generate_parts_section(self, handler: RequirementInputHandler) -> List[str]:
        """Generate the Parts section.
        
        Args:
            handler: The RequirementInputHandler with model data
            
        Returns:
            List of markdown lines for the parts section
        """
        lines: List[str] = []
        
        lines.append("## Parts & Components")
        lines.append("")
        
        for part_name, part in sorted(handler.parts.items()):
            lines.extend(self._generate_part_entry(part))
            lines.append("")
        
        return lines
    
    def _generate_part_entry(self, part: Part) -> List[str]:
        """Generate a single part entry in Markdown.
        
        Args:
            part: The Part object to document
            
        Returns:
            List of markdown lines for this part
        """
        lines: List[str] = []
        
        lines.append(f"### {part.name}")
        lines.append("")
        
        lines.append(f"**Type:** `{part.part_type}`")
        lines.append("")
        
        # Properties
        if part.properties:
            lines.append("**Properties:**")
            lines.append("")
            for key, value in part.properties.items():
                lines.append(f"- **{key}:** {value}")
            lines.append("")
        
        # Satisfied requirements
        if part.satisfied_requirements:
            lines.append("**Satisfies Requirements:**")
            lines.append("")
            for req_id in sorted(part.satisfied_requirements):
                lines.append(f"- {req_id}")
            lines.append("")
        else:
            lines.append("*No requirements currently satisfied.*")
            lines.append("")
        
        return lines
    
    def _generate_requirements_section(self, handler: RequirementInputHandler) -> List[str]:
        """Generate the Requirements section.
        
        Args:
            handler: The RequirementInputHandler with model data
            
        Returns:
            List of markdown lines for the requirements section
        """
        lines: List[str] = []
        
        lines.append("## Requirements")
        lines.append("")
        
        for req_id, requirement in sorted(handler.requirements.items()):
            lines.extend(self._generate_requirement_entry(requirement))
            lines.append("")
        
        return lines
    
    def _generate_requirement_entry(self, requirement: Requirement) -> List[str]:
        """Generate a single requirement entry in Markdown.
        
        Args:
            requirement: The Requirement object to document
            
        Returns:
            List of markdown lines for this requirement
        """
        lines: List[str] = []
        
        lines.append(f"### [{requirement.requirement_id}] {requirement.name}")
        lines.append("")
        
        # Description
        lines.append(f"**Description:** {requirement.description}")
        lines.append("")
        
        # Properties
        if requirement.properties:
            lines.append("**Properties:**")
            lines.append("")
            for key, value in requirement.properties.items():
                lines.append(f"- **{key}:** {value}")
            lines.append("")
        
        # Satisfied by parts
        if requirement.satisfied_by_parts:
            lines.append("**Satisfied By:**")
            lines.append("")
            for part_name in sorted(requirement.satisfied_by_parts):
                lines.append(f"- `{part_name}`")
            lines.append("")
        else:
            lines.append("⚠️ **Status:** Not yet satisfied by any part")
            lines.append("")
        
        return lines
    
    def _generate_traceability_matrix(self, handler: RequirementInputHandler) -> List[str]:
        """Generate a traceability matrix showing requirement-to-part mappings.
        
        Args:
            handler: The RequirementInputHandler with model data
            
        Returns:
            List of markdown lines for the traceability matrix
        """
        lines: List[str] = []
        
        lines.append("## Traceability Matrix")
        lines.append("")
        lines.append("This matrix shows which parts satisfy which requirements.")
        lines.append("")
        
        # Create sorted lists
        sorted_reqs = sorted(handler.requirements.keys())
        sorted_parts = sorted(handler.parts.keys())
        
        # Header row
        header = "| Requirement | " + " | ".join(sorted_parts) + " |"
        lines.append(header)
        
        # Separator row
        separator = "|---|" + "|".join(["---" for _ in sorted_parts]) + "|"
        lines.append(separator)
        
        # Data rows
        for req_id in sorted_reqs:
            requirement = handler.requirements[req_id]
            row_parts = [f"**{req_id}**"]
            
            for part_name in sorted_parts:
                if part_name in requirement.satisfied_by_parts:
                    row_parts.append("✓")
                else:
                    row_parts.append("")
            
            row = "| " + " | ".join(row_parts) + " |"
            lines.append(row)
        
        lines.append("")
        lines.append("**Legend:**")
        lines.append("- ✓ = Requirement is satisfied by this part")
        lines.append("- (empty) = Requirement is not satisfied by this part")
        lines.append("")
        
        return lines
    
    def export_to_markdown_string(self, handler: RequirementInputHandler,
                                  include_overview: bool = True) -> str:
        """Export model to Markdown format as a string (convenience method).
        
        Args:
            handler: The RequirementInputHandler instance with model data
            include_overview: Whether to include an overview section
            
        Returns:
            Markdown formatted string
        """
        return self.generate_markdown(handler, include_overview)
