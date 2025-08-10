# FreeCAD tools

Set of macros and tools that can be used to simplify working with [FreeCAD](https://www.freecad.org/) for 3D modeling.

## Use macros

Locate your FreeCAD macro folder. When working on Linux with AppImage it is in `~/.local/share/FreeCAD/Macro/`.

Make sure it is empty or rename it to keep its content:

```
mv ~/.local/share/FreeCAD/Macro/ ~/.local/share/FreeCAD/Macro.old/
```

Replace it by a symlink to `Macros/All` folder of this repo:

```bash
ln -s $PWD/Macros/All ~/.local/share/FreeCAD/Macro
```

When adding or deleting macros, you can rebuild All index using command

```
make macros-build-all
```
