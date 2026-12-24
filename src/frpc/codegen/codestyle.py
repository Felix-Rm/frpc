from frpc.config import IdentStyle


def _parts(name: str) -> list[str]:
    cleaned = name.replace("-", "_")
    parts = [p for p in cleaned.split("_") if p]
    if parts:
        return [p.lower() for p in parts]
    return [name.lower()] if name else []


def format_ident(name: str, style: IdentStyle) -> str:
    parts = _parts(name)
    if not parts:
        return name
    match style:
        case IdentStyle.SNAKE:
            return "_".join(parts)
        case IdentStyle.CAMEL:
            return parts[0] + "".join(p[:1].upper() + p[1:] for p in parts[1:])
        case IdentStyle.PASCAL:
            return "".join(p[:1].upper() + p[1:] for p in parts)
        case IdentStyle.M_SNAKE:
            return "m_" + "_".join(parts)
