from pathlib import Path


def relative_python_import(source: Path, target: Path) -> str:
    source_dir = source.parent.resolve()
    target_dir = target.parent.resolve()
    source_parts = source_dir.parts
    target_parts = target_dir.parts
    shared = 0
    while shared < len(source_parts) and shared < len(target_parts) and (source_parts[shared] == target_parts[shared]):
        shared += 1
    ups = len(source_parts) - shared
    downs = target_parts[shared:]
    prefix = "." * (ups + 1)
    if downs:
        return f"{prefix}{'.'.join(downs)}.{target.stem}"
    return f"{prefix}{target.stem}"
