"""Part class representing a component in the SysML model."""

from typing import List, Dict, Any


class Part:
    """Represents a part or component in a SysML model.
    
    A part has a name, type, properties, and can satisfy multiple requirements.
    """
    
    def __init__(self, name: str, part_type: str, properties: Dict[str, Any] | None = None) -> None:
        """Initialize a Part.
        
        Args:
            name: The name of the part
            part_type: The type/classification of the part
            properties: Optional dictionary of key-value properties
        """
        self.name = name
        self.part_type = part_type
        self.properties = properties or {}
        self.satisfied_requirements: List[str] = []
    
    def add_requirement(self, requirement_id: str) -> None:
        """Add a requirement that this part satisfies.
        
        Args:
            requirement_id: The ID of the requirement
        """
        if requirement_id not in self.satisfied_requirements:
            self.satisfied_requirements.append(requirement_id)
    
    def remove_requirement(self, requirement_id: str) -> None:
        """Remove a requirement from this part.
        
        Args:
            requirement_id: The ID of the requirement to remove
        """
        if requirement_id in self.satisfied_requirements:
            self.satisfied_requirements.remove(requirement_id)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert the part to a dictionary representation.
        
        Returns:
            Dictionary containing all part data
        """
        return {
            "name": self.name,
            "type": self.part_type,
            "properties": self.properties,
            "satisfied_requirements": self.satisfied_requirements,
        }
    
    def __repr__(self) -> str:
        return f"Part(name={self.name}, type={self.part_type})"
