# Version 1.5 integration source snapshot

Native contains all 5 C files and 297 headers.
APWorld contains 96 Python modules, 13 JSON catalogues,
documentation and the default YAML. Config includes both configuration files.
All 417 Working_Copy source files are included. Only the main YAML release
version and the embedded template identity hash differ for packaging.

Build contains the translation unit, exports and feature settings for the
included native DLL. Use Python 3.10+ and Zig 0.15.2 on Windows. First copy
this snapshot into an editable workspace; write build outputs outside it:

```powershell
python "Code source/Build/build.py" --output D:/LID-build --native --zig C:/tools/zig/zig.exe
```

Without --native, the helper packages only the APWorld. It does not install or
launch anything. Keep the supplied dinput8.dll proxy. The helper rebuilds the
main integration DLL; proxy.c is included for reference. Build paths and PE
metadata may produce different whole-file hashes.

Documentation/MAINTENANCE_MISE_A_JOUR_JEU.txt is the detailed technical reference
for future game updates. It is in French; installation and release notes are
in English. It describes the pinned build and is not an automatic updater.

No compiler or Archipelago core is bundled. These are integration sources,
not the original LET IT DIE source code. Do not edit or build into Version
Stable or this archived release folder. No user save or recovery tool is bundled.
