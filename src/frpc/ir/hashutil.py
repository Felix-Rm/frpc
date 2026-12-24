FNV_OFFSET = 0xCBF29CE484222325
FNV_PRIME = 0x100000001B3
MASK64 = 0xFFFFFFFFFFFFFFFF

ENUM_TAG_WIDTHS = (8, 16, 32)


def fnv1a64(data: bytes | str) -> int:
    if isinstance(data, str):
        data = data.encode("utf-8")
    h = FNV_OFFSET
    for b in data:
        h ^= b
        h = (h * FNV_PRIME) & MASK64
    return h


def hash_name(name: str) -> int:
    return fnv1a64(name.lower())


def hash_rpc_identity(fqn: str, variant_path: str = "") -> int:
    key = fqn.lower() if not variant_path else f"{fqn.lower()}#{variant_path.lower()}"
    return fnv1a64(key)


def choose_enum_tags(variants: list[str]) -> tuple[int, list[int]]:
    """Smallest tag width in {8,16,32} with unique truncated hashes.

    Returns (width_bits, tags) aligned with variants.
    Raises ValueError if tags collide at 32 bits.
    """
    full = [hash_name(v) for v in variants]
    for width in ENUM_TAG_WIDTHS:
        mask = (1 << width) - 1
        tags = [h & mask for h in full]
        if len(set(tags)) == len(tags):
            return width, tags
    mask32 = (1 << 32) - 1
    seen: dict[int, str] = {}
    for variant, digest in zip(variants, full, strict=True):
        tag = digest & mask32
        if tag in seen:
            raise ValueError(f"hash collision between variants {seen[tag]!r} and {variant!r} at 32 bits")
        seen[tag] = variant
    raise ValueError("enum variant tag collision at 32 bits")


def format_enum_tag(tag: int, width: int) -> str:
    digits = width // 4
    return f"0x{tag:0{digits}x}"
