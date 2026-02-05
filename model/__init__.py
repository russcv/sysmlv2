"""SysML v2 Model - Core data structures for parts, requirements, and assemblies."""

from .part import Part
from .requirement import Requirement
from .assembly import Assembly

__all__ = ["Part", "Requirement", "Assembly"]
