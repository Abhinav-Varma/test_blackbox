# src/_internal/rules/__init__.py
# Import all rule modules so they auto-register with registry on import
from ..engine.registry import register_rule
# note: modules import register_rule themselves; this file exists to be explicit.
