# DO NOT EDIT - frpc generated file

from dataclasses import dataclass
from enum import IntEnum

from .server_config import BoolType, BytesType, F32Type, F64Type, I16Type, I32Type, I64Type, I8Type, StringType, U16Type, U32Type, U64Type, U8Type, AlternativeType

type BuiltinBool = BoolType
type BuiltinBytes = BytesType
type BuiltinF32 = F32Type
type BuiltinF64 = F64Type
type BuiltinI16 = I16Type
type BuiltinI32 = I32Type
type BuiltinI64 = I64Type
type BuiltinI8 = I8Type
type BuiltinString = StringType
type BuiltinU16 = U16Type
type BuiltinU32 = U32Type
type BuiltinU64 = U64Type
type BuiltinU8 = U8Type

@dataclass
class StructType:
    text: BuiltinString
    number: BuiltinI64

type Alternative = AlternativeType

class EnumType(IntEnum):
    Alpha = 0x2b
    Beta = 0xa7
    Gamma = 0x6a

