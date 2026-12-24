from dataclasses import dataclass
from enum import StrEnum
from pathlib import Path


class Language(StrEnum):
    CPP = "cpp"
    PYTHON = "python"
    TYPESCRIPT = "typescript"
    JAVASCRIPT = "javascript"


class IdentStyle(StrEnum):
    SNAKE = "snake_case"
    CAMEL = "camelCase"
    PASCAL = "PascalCase"
    M_SNAKE = "m_snake_case"


@dataclass(slots=True)
class CodeStyle:
    classes: IdentStyle
    functions: IdentStyle
    types: IdentStyle
    members: IdentStyle
    enums: IdentStyle


@dataclass(slots=True)
class ApiStruct:
    name: str
    fields: list[tuple[str, str]]


@dataclass(slots=True)
class ApiEnum:
    name: str
    variants: list[str]


@dataclass(slots=True)
class ApiAlternative:
    name: str
    variants: list[tuple[str, str]]


type ApiDataType = ApiStruct | ApiEnum | ApiAlternative


@dataclass(slots=True)
class ApiLeaf:
    name: str
    from_participant: str
    to_participant: str
    args: list[tuple[str, str]]
    returns: str | None
    oneway: bool
    timeout_ms: int | None


@dataclass(slots=True)
class ApiNamespace:
    name: str
    entries: list[ApiEntry]


type ApiEntry = ApiLeaf | ApiNamespace


@dataclass(slots=True)
class ApiSurface:
    version: str
    participants: set[str]
    data_types: dict[str, ApiDataType]
    api: list[ApiEntry]


@dataclass(slots=True)
class FileEntry:
    classname: str
    import_path: str
    path: Path


@dataclass(slots=True)
class UserFileEntry(FileEntry):
    user_defined: bool


DEFAULT_NAME_PREFIX = "frpc"


@dataclass(slots=True)
class EndpointConfig:
    source_path: Path
    api: Path
    self_participant: str
    remote_participant: str
    code_style: CodeStyle
    name_prefix: str


@dataclass(slots=True)
class CppEndpointConfig(EndpointConfig):
    @dataclass(slots=True)
    class FileEntry:
        classname: str
        import_path: str
        header_path: Path
        source_path: Path | None
        namespace: str
        impl_header_path: Path | None
        impl_import_path: str | None

    @dataclass(slots=True)
    class UserFileEntry:
        classname: str
        import_path: str
        header_path: Path
        source_path: Path | None
        user_defined: bool
        namespace: str
        impl_header_path: Path | None
        impl_import_path: str | None

    outbound_api: CppEndpointConfig.FileEntry
    inbound_api: CppEndpointConfig.FileEntry
    connector: CppEndpointConfig.FileEntry
    codec: CppEndpointConfig.UserFileEntry
    types: CppEndpointConfig.FileEntry
    frpc_config: CppEndpointConfig.UserFileEntry


@dataclass(slots=True)
class PythonEndpointConfig(EndpointConfig):
    outbound_api: FileEntry
    inbound_api: FileEntry
    connector: FileEntry
    codec: UserFileEntry
    types: FileEntry
    frpc_config: UserFileEntry


@dataclass(slots=True)
class TypescriptEndpointConfig(EndpointConfig):
    outbound_api: FileEntry
    inbound_api: FileEntry
    connector: FileEntry
    codec: UserFileEntry
    types: FileEntry
    frpc_config: UserFileEntry


@dataclass(slots=True)
class JavascriptEndpointConfig(EndpointConfig):
    outbound_api: FileEntry
    inbound_api: FileEntry
    connector: FileEntry
    codec: UserFileEntry
    types: FileEntry
    frpc_config: UserFileEntry
