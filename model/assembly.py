"""Assembly class representing a hierarchical collection of parts."""

from typing import Dict, List, Any, Optional
from .part import Part


class Assembly:
    """Represents an assembly of parts in a SysML model.
    
    An assembly is a hierarchical grouping of parts that can contain sub-assemblies.
    """
    
    def __init__(self, name: str, assembly_type: str, 
                 properties: Dict[str, Any] | None = None) -> None:
        """Initialize an Assembly.
        
        Args:
            name: The name of the assembly
            assembly_type: The type/classification of the assembly
            properties: Optional dictionary of key-value properties
        """
        self.name = name
        self.assembly_type = assembly_type
        self.properties = properties or {}
        self.parts: Dict[str, Part] = {}
        self.sub_assemblies: Dict[str, "Assembly"] = {}
    
    def add_part(self, part: Part) -> None:
        """Add a part to this assembly.
        
        Args:
            part: The Part object to add
        """
        self.parts[part.name] = part
    
    def remove_part(self, part_name: str) -> bool:
        """Remove a part from this assembly.
        
        Args:
            part_name: The name of the part to remove
            
        Returns:
            True if part was removed, False if not found
        """
        if part_name in self.parts:
            del self.parts[part_name]
            return True
        return False
    
    def add_sub_assembly(self, assembly: "Assembly") -> None:
        """Add a sub-assembly to this assembly.
        
        Args:
            assembly: The Assembly object to add as a sub-assembly
        """
        self.sub_assemblies[assembly.name] = assembly
    
    def remove_sub_assembly(self, assembly_name: str) -> bool:
        """Remove a sub-assembly from this assembly.
        
        Args:
            assembly_name: The name of the sub-assembly to remove
            
        Returns:
            True if sub-assembly was removed, False if not found
        """
        if assembly_name in self.sub_assemblies:
            del self.sub_assemblies[assembly_name]
            return True
        return False
    
    def get_part(self, part_name: str) -> Optional[Part]:
        """Get a part by name from this assembly.
        
        Args:
            part_name: The name of the part to retrieve
            
        Returns:
            The Part object or None if not found
        """
        return self.parts.get(part_name)
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert the assembly to a dictionary representation.
        
        Returns:
            Dictionary containing all assembly data
        """
        return {
            "name": self.name,
            "type": self.assembly_type,
            "properties": self.properties,
            "parts": {name: part.to_dict() for name, part in self.parts.items()},
            "sub_assemblies": {name: asm.to_dict() for name, asm in self.sub_assemblies.items()},
        }
    
    def __repr__(self) -> str:
        return f"Assembly(name={self.name}, type={self.assembly_type}, parts={len(self.parts)})"
