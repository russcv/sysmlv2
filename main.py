#!/usr/bin/env python3
"""Main CLI for SysML v2 Model Creator."""

from typing import Optional
import argparse

from input_handler import RequirementInputHandler
from model import Part, Requirement
from sysml_parser import SysMLExporter, MarkdownExporter, load_sysml


def main(load_path: Optional[str] = None) -> None:
    """Main entry point for the SysML v2 Model Creator CLI.

    Args:
        load_path: Optional path to a .sysml file to preload into the handler
    """
    if load_path:
        try:
            handler = load_sysml(load_path)
            print(f"\n✓ Loaded model from '{load_path}' — {len(handler.parts)} parts, {len(handler.requirements)} requirements")
        except Exception as e:
            print(f"\n❌ Failed to load '{load_path}': {e}")
            handler = RequirementInputHandler()
    else:
        handler = RequirementInputHandler()
    exporter = SysMLExporter(project_name="SysMLModel")
    md_exporter = MarkdownExporter(project_name="SysMLModel")
    
    print("\n" + "="*60)
    print("SysML v2 Model Creator")
    print("="*60)
    
    while True:
        print("\n" + "-"*60)
        print("MAIN MENU")
        print("-"*60)
        print("1. Create requirement (with part connections)")
        print("2. Create part")
        print("3. List all requirements")
        print("4. List all parts")
        print("5. Connect requirement to part")
        print("6. Export to .sysml file")
        print("7. Export to .md file (Markdown)")
        print("8. Load .sysml file")
        print("9. Exit")
        print("-"*60)
        
        choice = input("Select an option (1-9): ").strip()
        
        if choice == "1":
            try:
                req_id, req_name, req_desc, connected_parts = handler.collect_requirement_input()
                req = handler.create_requirement(req_id, req_name, req_desc, connected_parts)
                print(f"\n✓ Requirement '{req_id}' created successfully!")
            except ValueError as e:
                print(f"\n❌ Error: {e}")
            except KeyboardInterrupt:
                print("\n  (Cancelled)")
        
        elif choice == "2":
            try:
                part_name = input("\nEnter part name: ").strip()
                if not part_name:
                    print("❌ Part name cannot be empty")
                    continue
                
                part_type = input("Enter part type (e.g., 'Component', 'Assembly'): ").strip()
                if not part_type:
                    print("❌ Part type cannot be empty")
                    continue
                
                # Optional properties
                properties_input = input("Enter properties as key=value pairs (comma-separated, or press Enter to skip): ").strip()
                properties = {}
                if properties_input:
                    try:
                        for pair in properties_input.split(","):
                            key, value = pair.split("=")
                            properties[key.strip()] = value.strip()
                    except ValueError:
                        print("❌ Invalid properties format. Use key=value,key=value")
                        continue
                
                part = Part(part_name, part_type, properties)
                handler.add_part(part)
                print(f"\n✓ Part '{part_name}' created successfully!")
            
            except KeyboardInterrupt:
                print("\n  (Cancelled)")
        
        elif choice == "3":
            handler.list_requirements()
        
        elif choice == "4":
            handler.list_parts()
        
        elif choice == "5":
            if not handler.requirements:
                print("\n❌ No requirements available")
                continue
            if not handler.parts:
                print("\n❌ No parts available")
                continue
            
            print("\nAvailable requirements:")
            for i, req_id in enumerate(handler.requirements.keys(), 1):
                req = handler.requirements[req_id]
                print(f"  {i}. [{req_id}] {req.name}")
            
            req_idx = input("Select requirement number: ").strip()
            try:
                req_idx = int(req_idx) - 1
                req_ids = list(handler.requirements.keys())
                if req_idx < 0 or req_idx >= len(req_ids):
                    print("❌ Invalid selection")
                    continue
                selected_req_id = req_ids[req_idx]
            except ValueError:
                print("❌ Invalid input")
                continue
            
            print("\nAvailable parts:")
            for i, part_name in enumerate(handler.parts.keys(), 1):
                part = handler.parts[part_name]
                print(f"  {i}. {part_name} ({part.part_type})")
            
            part_idx = input("Select part number: ").strip()
            try:
                part_idx = int(part_idx) - 1
                part_names = list(handler.parts.keys())
                if part_idx < 0 or part_idx >= len(part_names):
                    print("❌ Invalid selection")
                    continue
                selected_part_name = part_names[part_idx]
            except ValueError:
                print("❌ Invalid input")
                continue
            
            req = handler.requirements[selected_req_id]
            part = handler.parts[selected_part_name]
            
            if selected_part_name not in req.satisfied_by_parts:
                req.add_satisfying_part(selected_part_name)
                part.add_requirement(selected_req_id)
                print(f"\n✓ Connected requirement [{selected_req_id}] to part [{selected_part_name}]")
            else:
                print(f"\n⚠️  Requirement already connected to part")
        
        elif choice == "6":
            try:
                project_name = input("\nEnter project name (for SysML package): ").strip()
                if not project_name:
                    project_name = "SysMLModel"
                
                filename = input("Enter output filename (without .sysml): ").strip()
                if not filename:
                    filename = project_name.replace(" ", "_")
                
                filepath = f"{filename}.sysml"
                
                exporter = SysMLExporter(project_name=project_name, output_dir="project")
                exporter.export_handler_to_sysml(handler, filepath)
                print(f"\n✓ Model exported to 'project/{filepath}'")
                
                # Optionally display the content
                show_content = input("Display exported content? (y/n): ").strip().lower()
                if show_content == 'y':
                    content = exporter.export_to_string(handler)
                    print("\n" + "="*60)
                    print("EXPORTED .sysml CONTENT")
                    print("="*60)
                    print(content)
                    print("="*60)
            
            except IOError as e:
                print(f"\n❌ Error writing file: {e}")
            except Exception as e:
                print(f"\n❌ Error: {e}")
        
        elif choice == "7":
            try:
                project_name = input("\nEnter project name (for Markdown title): ").strip()
                if not project_name:
                    project_name = "SysML Project"
                
                filename = input("Enter output filename (without .md): ").strip()
                if not filename:
                    filename = project_name.replace(" ", "_")
                
                filepath = f"{filename}.md"
                
                md_exporter = MarkdownExporter(project_name=project_name, output_dir="output")
                md_exporter.export_to_markdown(handler, filepath)
                print(f"\n✓ Model exported to 'output/{filepath}'")
                
                # Optionally display the content
                show_content = input("Display exported content? (y/n): ").strip().lower()
                if show_content == 'y':
                    content = md_exporter.generate_markdown(handler)
                    print("\n" + "="*60)
                    print("EXPORTED MARKDOWN CONTENT")
                    print("="*60)
                    print(content)
                    print("="*60)
            
            except IOError as e:
                print(f"\n❌ Error writing file: {e}")
            except Exception as e:
                print(f"\n❌ Error: {e}")
        
        elif choice == "8":
            # Interactive load
            fp = input("\nEnter path to .sysml file to load: ").strip()
            if not fp:
                print("\n⚠️  No file provided")
                continue
            try:
                handler = load_sysml(fp)
                print(f"\n✓ Loaded model from '{fp}' — {len(handler.parts)} parts, {len(handler.requirements)} requirements")
            except Exception as e:
                print(f"\n❌ Failed to load '{fp}': {e}")
            continue

        elif choice == "9":
            print("\nGoodbye!")
            break
        
        else:
            print("❌ Invalid choice. Please select 1-8")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nInterrupted by user. Exiting...")
