from dataclasses import dataclass

from frpc.codegen.codestyle import format_ident
from frpc.config import CodeStyle

CONNECTOR_API_GLUE_FUNCTIONS: frozenset[str] = frozenset({"on_package", "attach", "flush_replies"})


@dataclass(frozen=True, slots=True)
class Names:
    style: CodeStyle

    def builtin_alias(self, prim: str) -> str:
        return format_ident(f"builtin_{prim}", self.style.types)

    def named_type(self, name: str) -> str:
        return format_ident(name, self.style.types)

    def enum_variant(self, name: str) -> str:
        return format_ident(name, self.style.enums)

    def field(self, name: str) -> str:
        return format_ident(name, self.style.functions)

    def class_name(self, name: str) -> str:
        return format_ident(name, self.style.classes)

    def config_type(self, name: str) -> str:
        return format_ident(name, self.style.types)

    def config_class(self, name: str) -> str:
        return format_ident(name, self.style.classes)

    def config_fn(self, name: str) -> str:
        return format_ident(name, self.style.functions)

    def connector_fn(self, name: str, prefix: str | None = None) -> str:
        if prefix and name in CONNECTOR_API_GLUE_FUNCTIONS:
            return format_ident(f"{prefix}_{name}", self.style.functions)
        return format_ident(name, self.style.functions)

    def connector_mem(self, name: str) -> str:
        return format_ident(name, self.style.members)

    def private_fn(self, prefix: str, name: str) -> str:
        return "_" + format_ident(f"{prefix}_{name}", self.style.functions)
