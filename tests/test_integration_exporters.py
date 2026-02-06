#!/usr/bin/env python3
"""Integration test for both SysML and Markdown exporters."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from sysml_parser import MarkdownExporter, SysMLExporter
from input_handler import RequirementInputHandler
from model import Part

print('Testing Markdown Export Integration...')
print('=' * 60)

# Create test model
handler = RequirementInputHandler()
handler.add_part(Part('Pump', 'Actuator', {'power': '5kW'}))
handler.create_requirement('REQ-001', 'Flow Control', 'Must control flow', ['Pump'])

# Test export
md_exporter = MarkdownExporter('Test System')
sysml_exporter = SysMLExporter('TestSystem')

# Generate markdown
md_output = md_exporter.generate_markdown(handler)
print(f'✓ Generated Markdown: {len(md_output)} characters')

# Generate SysML
sysml_output = sysml_exporter.export_to_string(handler)
print(f'✓ Generated SysML: {len(sysml_output)} characters')

# Verify both export methods
md_exporter.export_to_markdown(handler, 'integration_test.md')
sysml_exporter.export_handler_to_sysml(handler, 'integration_test.sysml')

md_exists = os.path.exists('output/integration_test.md')
sysml_exists = os.path.exists('project/integration_test.sysml')

print(f'✓ Markdown file created: {md_exists}')
print(f'✓ SysML file created: {sysml_exists}')

print('=' * 60)
if md_exists and sysml_exists:
    print('✓ Integration test PASSED')
    sys.exit(0)
else:
    print('✗ Integration test FAILED')
    sys.exit(1)
