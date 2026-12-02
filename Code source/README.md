# Version 1.4 integration source snapshot

Native contains all 5 C files and 290 headers. APWorld contains 91 Python
modules, 13 JSON catalogues, 3 documentation files and the default YAML.
Config contains the release YAML and the ancillary checks reference YAML.
The source snapshot matches Working_Copy; only the release version in the
main YAML copies and the embedded template identity hash are updated to 1.4.

Build contains the translation unit, exports and feature settings used for the
included native DLL. Use Python 3.10+ and Zig 0.15.2 on Windows. First copy this
snapshot to an editable workspace, then write outputs outside the release:

```powershell
python "Code source/Build/build.py" --output D:/LID-build --native --zig C:/tools/zig/zig.exe
```

Without --native, the helper packages only the APWorld. It does not install or
launch anything. Keep the supplied validated dinput8.dll proxy. The helper
rebuilds the main integration DLL; proxy.c is included for reference. Build
paths and PE metadata may produce different whole-file hashes.

No compiler or Archipelago core is bundled. These are integration sources,
not the original LET IT DIE source code. Do not edit or build into Version
Stable or this archived release folder.
