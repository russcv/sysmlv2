"""Requirement class representing a requirement in the SysML model."""

from typing import Dict, Any


class Requirement:
    """Represents a requirement in a SysML model.
    
    A requirement has an ID, name, description, and is satisfied by one or more parts.
    """
    
    def __init__(self, requirement_id: str, name: str, description: str, 
                 properties: Dict[str, Any] | None = None) -> None:
        """Initialize a Requirement.
        
        Args:
            requirement_id: Unique identifier for the requirement
            name: The name/title of the requirement
            description: Detailed description of the requirement
            properties: Optional dictionary of key-value properties
        """
        self.requirement_id = requirement_id
        self.name = name
        self.description = description
        self.properties = properties or {}
        self.satisfied_by_parts: list[str] = []
    
    def add_satisfying_part(self, part_name: str) -> None:
        """Mark this requirement as satisfied by a part.
        
        Args:
            part_name: The name of the part that satisfies this requirement
        """
        if part_name not in self.satisfied_by_parts:
            self.satisfied_by_parts.append(part_name)
    
    def remove_satisfying_part(self, part_name: str) -> None:
        """Remove a part from satisfying this requirement.
        
        Args:
            part_name: The name of the part to remove
        """
        if part_name in self.satisfied_by_parts:
            self.satisfied_by_parts.remove(part_name)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert the requirement to a dictionary representation.
        
        Returns:
            Dictionary containing all requirement data
        """
        return {
            "id": self.requirement_id,
            "name": self.name,
            "description": self.description,
            "properties": self.properties,
            "satisfied_by_parts": self.satisfied_by_parts,
        }
    
    def __repr__(self) -> str:
        return f"Requirement(id={self.requirement_id}, name={self.name})"
