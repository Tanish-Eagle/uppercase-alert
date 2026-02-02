# -*- coding: UTF-8 -*-
import os
from os.path import join
from SCons.Script import Environment, Default, Glob

# --- Setup Environment ---
env = Environment(tools=['default'])

# --- Project info (load from buildVars.py dynamically) ---
try:
    import buildVars
    info = buildVars.addon_info
    addon_name = info.get("addon_name", "Uppercase_Alert").replace(" ", "_")
    addon_version = info.get("addon_version", "1.0")
    addon_author = info.get("addon_author", "Unknown Author")
    addon_url = info.get("addon_url", "https://example.com")
    addon_summary = info.get("addon_summary", "")
    addon_description = info.get("addon_description", "")
    addon_updateChannel = info.get("addon_updateChannel", "stable")
    print(f"[INFO] Loaded metadata from buildVars.py")
except Exception as e:
    print(f"[WARN] Could not read buildVars.py, using defaults: {e}")
    addon_name = "Uppercase_Alert"
    addon_version = "1.0"
    addon_author = "Unknown Author"
    addon_url = "https://example.com"
    addon_summary = "Alerts when typing uppercase letters"
    addon_description = "A simple NVDA add-on that alerts users when Caps Lock is active."
    addon_updateChannel = "stable"

# --- Define package output ---
output_dir = "E:/"
addon_package = join(output_dir, f"{addon_name}-{addon_version}.nvda-addon")

print("\n--- NVDA Add-on Build Debug Info ---")
project_dir = os.getcwd()
print(f"Project directory: {project_dir}")
print(f"Output directory: {output_dir}")
print(f"Add-on file: {addon_package}")

# --- Manifest template info ---
template_file = join(project_dir, "manifest.ini.tpl")
manifest_target = join(project_dir, "manifest.ini")
print(f"Template file: {template_file}")
print(f"Manifest target: {manifest_target}")

# --- Step 1: Generate manifest.ini from template ---
def build_manifest(target, source, env):
    print(f"[INFO] Generating manifest: {target[0]} from {source[0]}")
    try:
        with open(str(source[0]), "r", encoding="utf-8") as tpl, open(str(target[0]), "w", encoding="utf-8") as out:
            # Fill every manifest variable dynamically
            substitutions = {
                "addon_name": addon_name.replace("_", " "),
                "addon_version": addon_version,
                "addon_author": addon_author,
                "addon_url": addon_url,
                "addon_summary": addon_summary,
                "addon_description": addon_description,
                "addon_updateChannel": addon_updateChannel,
            }
            data = tpl.read() % substitutions
            out.write(data)
        print(f"[SUCCESS] Manifest generated at {target[0]}")
    except Exception as e:
        print(f"[ERROR] Failed to generate manifest: {e}")
        raise
    return 0

manifest = env.Command(manifest_target, template_file, build_manifest)

# --- Step 2: Prepare source files ---
sources = [
    manifest_target,
    "__init__.py",
]

# Add all Python files inside globalPlugins
plugin_files = Glob("globalPlugins/*.py")
sources += plugin_files

# Add all sound files inside sounds directory

sound_files = Glob("sounds/*")
sources += sound_files
print("\nChecking source files and directories:")
for src in sources:
    print(f"  {src} -> {'FOUND' if os.path.exists(str(src)) else 'MISSING'} ({os.path.abspath(str(src))})")

print("\nPreparing to build add-on package...")

# --- Step 3: Define NVDAAddon builder (zip everything) ---
def build_nvda_addon(target, source, env):
    import zipfile
    addon_path = str(target[0])
    with zipfile.ZipFile(addon_path, 'w', zipfile.ZIP_DEFLATED) as zf:
        for s in source:
            s = str(s)
            if os.path.isfile(s):
                zf.write(s, os.path.relpath(s, os.getcwd()))
    print(f"✅ Add-on package built successfully: {addon_path}")
    return 0

# Register builder
env.Append(BUILDERS={'NVDAAddon': env.Builder(action=build_nvda_addon)})

# --- Step 4: Build package (depends on manifest) ---
addon = env.NVDAAddon(target=addon_package, source=sources)
env.Depends(addon, manifest)

# Default target
Default(addon)
