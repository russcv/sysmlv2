"""Simple SysML v2 loader to populate RequirementInputHandler from a .sysml file.

This parser supports the subset of .sysml produced by the project's exporter:
- `package ... {` header (ignored)
- `part def <Name> { attribute key; }` definitions
- `requirement def <ID> { doc /* ... */ }` simple defs
- `requirement <ID> "Name" { doc: "..."; properties { ... } satisfied_by { part; } }`
- system usage: `part <instance> : <Type> { satisfy <REQ>; attribute key = "value"; }`

The goal is pragmatic: create `Part` and `Requirement` model objects and
connect them in a `RequirementInputHandler` so the CLI can manipulate the model.
"""

from __future__ import annotations

import re
from typing import List
from input_handler import RequirementInputHandler
from model.part import Part
from model.requirement import Requirement


def _unquote(s: str) -> str:
    if s.startswith('"') and s.endswith('"'):
        return s[1:-1]
    return s


def load_sysml(filepath: str) -> RequirementInputHandler:
    """Load a .sysml file and return a populated RequirementInputHandler.

    Args:
        filepath: Path to the .sysml file

    Returns:
        RequirementInputHandler with parts and requirements loaded
    """
    handler = RequirementInputHandler()

    with open(filepath, "r", encoding="utf-8") as f:
        lines = f.readlines()

    i = 0
    n = len(lines)

    while i < n:
        raw = lines[i].strip()
        # skip empty lines and single-line comments
        if not raw or raw.startswith("//"):
            i += 1
            continue

        # requirement def <ID> { ... doc /* ... */ }
        m = re.match(r"requirement\s+def\s+(\S+)\s*\{", raw)
        if m:
            req_id = m.group(1)
            desc = ""
            j = i + 1
            while j < n:
                l = lines[j]
                if "/*" in l:
                    # capture comment block (single or multi-line)
                    start = l.find("/*") + 2
                    if "*/" in l:
                        end = l.find("*/")
                        desc = l[start:end].strip()
                        j += 1
                        break
                    parts = [l[start:].rstrip()]
                    j += 1
                    while j < n and "*/" not in lines[j]:
                        parts.append(lines[j].strip())
                        j += 1
                    if j < n:
                        end_line = lines[j]
                        end_idx = end_line.find("*/")
                        parts.append(end_line[:end_idx].strip())
                        desc = " ".join(p for p in parts if p)
                        j += 1
                        break
                if "}" in l:
                    break
                j += 1

            req = Requirement(req_id, req_id, desc)
            handler.requirements[req_id] = req
            i = j + 1
            continue

        # requirement <ID> "Name" { ... }
        m = re.match(r'requirement\s+(\S+)\s+"([^"]*)"\s*\{', raw)
        if m:
            req_id = m.group(1)
            name = m.group(2)
            desc = ""
            props = {}
            satisfied: List[str] = []
            j = i + 1
            while j < n:
                l = lines[j].strip()
                if l.startswith("doc"):
                    md = re.match(r'doc\s*:\s*"([^"]*)";', l)
                    if md:
                        desc = md.group(1)
                elif l.startswith("properties"):
                    j += 1
                    while j < n and "}" not in lines[j]:
                        p_line = lines[j].strip()
                        mp = re.match(r'(\w+)\s*:\s*"([^"]*)";', p_line)
                        if mp:
                            props[mp.group(1)] = mp.group(2)
                        j += 1
                elif l.startswith("satisfied_by"):
                    j += 1
                    while j < n and "}" not in lines[j]:
                        item = lines[j].strip().rstrip(";")
                        if item:
                            satisfied.append(item)
                        j += 1
                elif l.startswith("}"):
                    break
                j += 1

            req = Requirement(req_id, name, desc, props)
            req.satisfied_by_parts = satisfied
            handler.requirements[req_id] = req
            # ensure parts exist and link them
            for p in satisfied:
                if p not in handler.parts:
                    handler.parts[p] = Part(p, p)
                handler.parts[p].add_requirement(req_id)

            i = j + 1
            continue

        # part def <Name> { attribute key; }
        m = re.match(r'part\s+def\s+(\S+)\s*\{', raw)
        if m:
            name = m.group(1)
            props_keys: List[str] = []
            j = i + 1
            while j < n:
                l = lines[j].strip().rstrip(';')
                ma = re.match(r'attribute\s+(\w+)', l)
                if ma:
                    props_keys.append(ma.group(1))
                if l.startswith("}"):
                    break
                j += 1

            if name not in handler.parts:
                handler.parts[name] = Part(name, name, {k: None for k in props_keys})
            else:
                for k in props_keys:
                    handler.parts[name].properties.setdefault(k, None)

            i = j + 1
            continue

        # part <instance> : <Type> { ... }
        m = re.match(r'part\s+(\S+)\s*:\s*(\S+)\s*\{', raw)
        if m:
            instance = m.group(1)
            ptype = m.group(2)
            part = handler.parts.get(ptype) or Part(ptype, ptype)
            j = i + 1
            while j < n:
                l = lines[j].strip()
                if not l:
                    j += 1
                    continue
                # satisfy <REQ>;
                ms = re.match(r'satisfy\s+(\S+)\s*;', l)
                if ms:
                    reqid = ms.group(1)
                    part.add_requirement(reqid)
                    if reqid not in handler.requirements:
                        handler.requirements[reqid] = Requirement(reqid, reqid, "")
                    handler.requirements[reqid].add_satisfying_part(part.name)
                    j += 1
                    continue

                # attribute key = "value";
                ma = re.match(r'attribute\s+(\w+)\s*=\s*"(.*)"\s*;', l)
                if ma:
                    key = ma.group(1)
                    val = _unquote(ma.group(2))
                    part.properties[key] = val
                    j += 1
                    continue

                if l.startswith("}"):
                    break

                j += 1

            handler.parts[part.name] = part
            i = j + 1
            continue

        i += 1

    return handler


__all__ = ["load_sysml"]
