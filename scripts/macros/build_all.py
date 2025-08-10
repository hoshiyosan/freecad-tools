"""
Discover FreeCAD macros in {macros} folder and
symlink them in global {macros}/All folder
that can be symlinked in FreeCAD.
"""
import os
import pathlib

MACRO_EXTENSION = ".FCMacro"
MACROS_DIR = os.getenv("MACROS_DIR", "Macros")
ALL_FOLDER = os.path.join(MACROS_DIR, "All")


def empty_all_folder():
    """Remove all symlinks/files in all folder"""
    for filename in os.listdir(ALL_FOLDER):
        filepath = os.path.join(ALL_FOLDER, filename)
        print("removing", filepath)
        os.remove(filepath)


def list_macros():
    output = []
    for path, _, filenames in os.walk(MACROS_DIR):
        for filename in filenames:
            if filename.endswith(MACRO_EXTENSION):
                output.append((path, filename))
    return output


def create_relative_symlink(src: str, dst: str):
    src_path = pathlib.Path(os.path.abspath(src))
    dst_path = pathlib.Path(os.path.abspath(dst))
    common_ancestor = pathlib.Path(os.path.commonprefix([src_path, dst_path]))

    count = 0
    for path in dst_path.parents:
        if path == common_ancestor:
            break
        count += 1
    
    rel_path = os.path.join("/".join([".."]*count), src_path.relative_to(common_ancestor))
    os.symlink(rel_path, dst)


def main():
    empty_all_folder()

    for macro_folder, macro_filename in list_macros():
        folder_name = os.path.split(macro_folder)[1]
        macro_src = os.path.join(macro_folder, macro_filename)
        macro_dst = os.path.join(ALL_FOLDER, folder_name + "_" + macro_filename)
        create_relative_symlink(macro_src, macro_dst)


if __name__ == "__main__":
    main()
