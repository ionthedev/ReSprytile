# Blender 5.0 Migration Guide

## Overview

This document describes the changes made to ReSprytile to support Blender 5.0, which removed the deprecated `bgl` module.

## Changes Made

### 1. Removed `bgl` Module Import

The `bgl` module has been completely removed from all files:
- `spryTile_OS_Apple.py`
- `spryTile_OS_EverythingElse.py`
- `sprytile_utils.py`

### 2. Migrated to `gpu.state` API

All OpenGL state management has been migrated from `bgl` functions to the modern `gpu.state` API:

#### State Management
- `bgl.glEnable(bgl.GL_BLEND)` → `gpu.state.blend_set('ALPHA')`
- `bgl.glDisable(bgl.GL_BLEND)` → `gpu.state.blend_set('NONE')`
- `bgl.glDisable(bgl.GL_DEPTH_TEST)` → `gpu.state.depth_test_set("NONE")`
- `bgl.glLineWidth(n)` → `gpu.state.line_width_set(n)`

#### Framebuffer Operations
- `bgl.glClearColor()` and `bgl.glClear()` → `gpu.state.active_framebuffer_get().clear(color=...)`

#### Texture Management
Instead of using:
```python
bgl.glActiveTexture(bgl.GL_TEXTURE0)
bgl.glBindTexture(bgl.GL_TEXTURE_2D, img.bindcode)
bgl.glTexParameteri(bgl.GL_TEXTURE_2D, bgl.GL_TEXTURE_MAG_FILTER, bgl.GL_NEAREST)
```

We now use:
```python
texture = gpu.texture.from_image(img)
```

The GPU module handles texture state automatically.

#### Buffer Operations
- `bgl.Buffer()` usage has been removed entirely
- Texture and OpenGL state is now managed through the `gpu` module

### 3. Fixed `blf.size()` API Usage

Updated `blf.size()` calls to use the correct API:
- Old: `blf.size(font_id, font_size, 72)` (third parameter was unused/deprecated)
- New: `blf.size(font_id, font_size)`

### 4. Updated Minimum Blender Version

Updated `bl_info` in `__init__.py`:
- Old: `"blender": (4, 1, 0)`
- New: `"blender": (5, 0, 0)`

## Compatibility Notes

- **Blender 5.0+**: Fully supported with this version
- **Blender 4.x and earlier**: Use previous releases of ReSprytile

## Technical Details

### Why These Changes Were Necessary

Blender 5.0 removed the `bgl` module as part of a long-term deprecation plan. The `bgl` module provided direct access to OpenGL functions, but this approach had several issues:

1. **Platform compatibility**: Direct OpenGL access doesn't work well across different graphics APIs
2. **Maintenance burden**: Required keeping up with OpenGL API changes
3. **Modern graphics**: Doesn't support modern rendering approaches like Vulkan, Metal, etc.

The `gpu` module provides a higher-level, platform-independent API that Blender can optimize and maintain more easily.

### Testing

While there's no automated test infrastructure in the repository, the changes should be tested by:

1. Installing the addon in Blender 5.0
2. Creating a new mesh in Edit mode
3. Using the Sprytile Build, Paint, and Fill tools
4. Verifying the tile palette displays correctly
5. Testing tile selection and UV mapping functionality
6. Checking that all drawing operations work correctly

## Related Resources

- [Blender 5.0 Release Notes](https://wiki.blender.org/wiki/Reference/Release_Notes/5.0)
- [GPU Module Documentation](https://docs.blender.org/api/current/gpu.html)
- [Blender Python API Changes](https://wiki.blender.org/wiki/Reference/Release_Notes/5.0/Python_API)
