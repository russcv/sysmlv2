"""Input handler for collecting user requirements and creating model connections."""

from typing import Dict, List, Tuple
from model.requirement import Requirement
from model.part import Part


class RequirementInputHandler:
    """Handles user input for creating requirements and connecting them to parts."""
    
    def __init__(self) -> None:
        """Initialize the input handler."""
        self.requirements: Dict[str, Requirement] = {}
        self.parts: Dict[str, Part] = {}
    
    def collect_requirement_input(self) -> Tuple[str, str, str, List[str]]:
        """Collect requirement input from the user interactively.
        
        Returns:
            Tuple of (requirement_id, requirement_name, requirement_description, connected_part_names)
        """
        print("\n" + "="*60)
        print("CREATE NEW REQUIREMENT")
        print("="*60)
        
        # Get requirement ID
        while True:
            requirement_id = input("\nEnter requirement ID (e.g., REQ-001): ").strip()
            if not requirement_id:
                print("  ❌ Requirement ID cannot be empty")
                continue
            if requirement_id in self.requirements:
                print(f"  ❌ Requirement ID '{requirement_id}' already exists")
                continue
            break
        
        # Get requirement name
        while True:
            requirement_name = input("Enter requirement name: ").strip()
            if not requirement_name:
                print("  ❌ Requirement name cannot be empty")
                continue
            break
        
        # Get requirement description
        print("\nEnter requirement description (press Enter twice to finish):")
        lines = []
        empty_count = 0
        while empty_count < 1:
            line = input().strip()
            if not line:
                empty_count += 1
            else:
                empty_count = 0
                lines.append(line)
        requirement_description = " ".join(lines)
        
        # Get part connections
        connected_parts = self._collect_part_connections()
        
        return requirement_id, requirement_name, requirement_description, connected_parts
    
    def _collect_part_connections(self) -> List[str]:
        """Collect connections between requirement and parts.
        
        Returns:
            List of part names this requirement is connected to
        """
        connected_parts: List[str] = []
        
        if not self.parts:
            print("\n  ℹ️  No parts available to connect. You can add connections later.")
            return connected_parts
        
        print("\n" + "-"*60)
        print("CONNECT TO PARTS")
        print("-"*60)
        print("\nAvailable parts:")
        for i, part_name in enumerate(self.parts.keys(), 1):
            part = self.parts[part_name]
            print(f"  {i}. {part_name} ({part.part_type})")
        
        print("\nEnter part numbers to connect (space-separated, or press Enter to skip):")
        while True:
            user_input = input("Part numbers: ").strip()
            
            if not user_input:
                break
            
            try:
                indices = [int(x.strip()) for x in user_input.split()]
                part_names = list(self.parts.keys())
                
                valid = True
                for idx in indices:
                    if idx < 1 or idx > len(part_names):
                        print(f"  ❌ Invalid part number: {idx}")
                        valid = False
                        break
                
                if not valid:
                    continue
                
                connected_parts = [part_names[idx - 1] for idx in indices]
                print(f"  ✓ Connected to: {', '.join(connected_parts)}")
                break
            
            except ValueError:
                print("  ❌ Invalid input. Enter numbers separated by spaces.")
        
        return connected_parts
    
    def create_requirement(self, requirement_id: str, name: str, 
                          description: str, connected_part_names: List[str] | None = None) -> Requirement:
        """Create a requirement and store it.
        
        Args:
            requirement_id: Unique identifier for the requirement
            name: Name of the requirement
            description: Description of the requirement
            connected_part_names: List of part names to connect to this requirement
            
        Returns:
            The created Requirement object
        """
        if requirement_id in self.requirements:
            raise ValueError(f"Requirement ID '{requirement_id}' already exists")
        
        requirement = Requirement(requirement_id, name, description)
        
        # Connect to parts
        if connected_part_names:
            for part_name in connected_part_names:
                if part_name in self.parts:
                    requirement.add_satisfying_part(part_name)
                    self.parts[part_name].add_requirement(requirement_id)
                else:
                    print(f"  ⚠️  Warning: Part '{part_name}' not found, skipping connection")
        
        self.requirements[requirement_id] = requirement
        return requirement
    
    def add_part(self, part: Part) -> None:
        """Register a part that can be connected to requirements.
        
        Args:
            part: The Part object to register
        """
        if part.name in self.parts:
            print(f"  ⚠️  Part '{part.name}' already registered, overwriting")
        self.parts[part.name] = part
    
    def list_requirements(self) -> None:
        """Display all requirements and their connections."""
        if not self.requirements:
            print("\n  ℹ️  No requirements created yet")
            return
        
        print("\n" + "="*60)
        print("REQUIREMENTS")
        print("="*60)
        for req_id, req in self.requirements.items():
            print(f"\n[{req_id}] {req.name}")
            print(f"  Description: {req.description}")
            if req.satisfied_by_parts:
                print(f"  Satisfied by: {', '.join(req.satisfied_by_parts)}")
            else:
                print("  Satisfied by: (none)")
    
    def list_parts(self) -> None:
        """Display all parts and their satisfied requirements."""
        if not self.parts:
            print("\n  ℹ️  No parts registered yet")
            return
        
        print("\n" + "="*60)
        print("PARTS")
        print("="*60)
        for part_name, part in self.parts.items():
            print(f"\n[{part_name}] ({part.part_type})")
            print(f"  Properties: {part.properties if part.properties else 'None'}")
            if part.satisfied_requirements:
                print(f"  Satisfies: {', '.join(part.satisfied_requirements)}")
            else:
                print("  Satisfies: (none)")
