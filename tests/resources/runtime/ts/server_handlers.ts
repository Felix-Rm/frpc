import { Alternative, EnumType, StructType, BuiltinBool, BuiltinBytes, BuiltinF32, BuiltinF64, BuiltinI8, BuiltinI16, BuiltinI32, BuiltinI64, BuiltinString, BuiltinU8, BuiltinU16, BuiltinU32, BuiltinU64 } from "./server_types.js";
import { AlternativeType, BytesType, ListType, MapType, StringType } from "./server_config.js";
import { InboundApi } from "./server_inbound_api.js";

class ServerBuiltins extends InboundApi.Builtins {
  lastU16 = 0;
  empty(): void {}
  setBool(value: BuiltinBool): void {  }
  setBoolReply(value: BuiltinBool): void {  }
  getBool(): BuiltinBool { return true; }
  echoBool(value: BuiltinBool): BuiltinBool { return value; }
  setBytes(value: BuiltinBytes): void {  }
  setBytesReply(value: BuiltinBytes): void {  }
  getBytes(): BuiltinBytes { return new BytesType(new Uint8Array([1, 2, 3])); }
  echoBytes(value: BuiltinBytes): BuiltinBytes { return value; }
  setF32(value: BuiltinF32): void {  }
  setF32Reply(value: BuiltinF32): void {  }
  getF32(): BuiltinF32 { return 1.5; }
  echoF32(value: BuiltinF32): BuiltinF32 { return value; }
  setF64(value: BuiltinF64): void {  }
  setF64Reply(value: BuiltinF64): void {  }
  getF64(): BuiltinF64 { return 2.5; }
  echoF64(value: BuiltinF64): BuiltinF64 { return value; }
  setI16(value: BuiltinI16): void {  }
  setI16Reply(value: BuiltinI16): void {  }
  getI16(): BuiltinI16 { return -16; }
  echoI16(value: BuiltinI16): BuiltinI16 { return value; }
  setI32(value: BuiltinI32): void {  }
  setI32Reply(value: BuiltinI32): void {  }
  getI32(): BuiltinI32 { return -32; }
  echoI32(value: BuiltinI32): BuiltinI32 { return value; }
  setI64(value: BuiltinI64): void {  }
  setI64Reply(value: BuiltinI64): void {  }
  getI64(): BuiltinI64 { return -64n; }
  echoI64(value: BuiltinI64): BuiltinI64 { return value; }
  setI8(value: BuiltinI8): void {  }
  setI8Reply(value: BuiltinI8): void {  }
  getI8(): BuiltinI8 { return -8; }
  echoI8(value: BuiltinI8): BuiltinI8 { return value; }
  setString(value: BuiltinString): void {  }
  setStringReply(value: BuiltinString): void {  }
  getString(): BuiltinString { return new StringType("hello"); }
  echoString(value: BuiltinString): BuiltinString { return value; }
  setU16(value: BuiltinU16): void { this.lastU16 = value; }
  setU16Reply(value: BuiltinU16): void { this.lastU16 = value; }
  getU16(): BuiltinU16 { return 42; }
  echoU16(value: BuiltinU16): BuiltinU16 { return value; }
  setU32(value: BuiltinU32): void {  }
  setU32Reply(value: BuiltinU32): void {  }
  getU32(): BuiltinU32 { return 32; }
  echoU32(value: BuiltinU32): BuiltinU32 { return value; }
  setU64(value: BuiltinU64): void {  }
  setU64Reply(value: BuiltinU64): void {  }
  getU64(): BuiltinU64 { return 64n; }
  echoU64(value: BuiltinU64): BuiltinU64 { return value; }
  setU8(value: BuiltinU8): void {  }
  setU8Reply(value: BuiltinU8): void {  }
  getU8(): BuiltinU8 { return 8; }
  echoU8(value: BuiltinU8): BuiltinU8 { return value; }
}

class ServerUser extends InboundApi.UserDefined {
  setStruct(_value: StructType): void {}
  setStructReply(_value: StructType): void {}
  getStruct(): StructType { return new StructType(new StringType("tok"), 99n); }
  echoStruct(value: StructType): StructType { return value; }
  setEnum(_value: EnumType): void {}
  setEnumReply(_value: EnumType): void {}
  getEnum(): EnumType { return EnumType.Alpha; }
  echoEnum(value: EnumType): EnumType { return value; }
  setAlternative(_value: Alternative): void {}
  setAlternativeReply(_value: Alternative): void {}
  getAlternative(): Alternative { return new AlternativeType(0, new StructType(new StringType("tok"), 99n)); }
  echoAlternative(value: Alternative): Alternative { return value; }
  setList(_value: ListType<BuiltinString>): void {}
  setListReply(_value: ListType<BuiltinString>): void {}
  getList(): ListType<BuiltinString> { return new ListType([new StringType("a"), new StringType("b")]); }
  echoList(value: ListType<BuiltinString>): ListType<BuiltinString> { return value; }
  setListStruct(_value: ListType<StructType>): void {}
  setListStructReply(_value: ListType<StructType>): void {}
  getListStruct(): ListType<StructType> { return new ListType([new StructType(new StringType("t"), 3n)]); }
  echoListStruct(value: ListType<StructType>): ListType<StructType> { return value; }
  setMap(_value: MapType<BuiltinString, BuiltinI32>): void {}
  setMapReply(_value: MapType<BuiltinString, BuiltinI32>): void {}
  getMap(): MapType<BuiltinString, BuiltinI32> {
    const value = new MapType<BuiltinString, BuiltinI32>();
    value.insert(new StringType("k"), 7);
    return value;
  }
  echoMap(value: MapType<BuiltinString, BuiltinI32>): MapType<BuiltinString, BuiltinI32> { return value; }
  setMapListEnum(_value: MapType<BuiltinString, ListType<EnumType>>): void {}
  setMapListEnumReply(_value: MapType<BuiltinString, ListType<EnumType>>): void {}
  getMapListEnum(): MapType<BuiltinString, ListType<EnumType>> {
    const value = new MapType<BuiltinString, ListType<EnumType>>();
    value.insert(new StringType("s"), new ListType([EnumType.Alpha, EnumType.Beta]));
    return value;
  }
  echoMapListEnum(value: MapType<BuiltinString, ListType<EnumType>>): MapType<BuiltinString, ListType<EnumType>> { return value; }
}

export class ServerHandlers extends InboundApi {
  readonly builtins: ServerBuiltins;
  readonly userDefined: ServerUser;

  constructor() {
    super();
    this.builtins = new ServerBuiltins();
    this.userDefined = new ServerUser();
  }
}
