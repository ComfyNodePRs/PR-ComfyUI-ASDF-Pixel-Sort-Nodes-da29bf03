"""
ComfyUI ASDF Pixel Sort Nodes Package

This package provides ComfyUI integration for Kim Asendorf's ASDFPixelSort algorithm.
Includes both basic and advanced pixel sorting nodes with full parameter control.

Author: ComfyUI Integration Team
Based on: ASDFPixelSort by Kim Asendorf (2010)
License: MIT
"""

from .pixel_sort_node import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

# Package metadata
__version__ = "1.0.0"
__author__ = "ComfyUI Integration Team"
__description__ = "ComfyUI nodes for ASDFPixelSort algorithm"
__url__ = "https://github.com/your-repo/ComfyUI-ASDF-PixelSort-Package"

# Export node mappings for ComfyUI
__all__ = ["NODE_CLASS_MAPPINGS", "NODE_DISPLAY_NAME_MAPPINGS"]

# Print package info on import
print(f"🎨 ComfyUI ASDF Pixel Sort Nodes v{__version__} loaded")
print("   Available nodes: Pixel Sort (ASDF), Pixel Sort Advanced (ASDF)")
print("   Category: image/effects")
