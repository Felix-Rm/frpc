import { Alternative, EnumType, StructType, BuiltinBool, BuiltinBytes, BuiltinF32, BuiltinF64, BuiltinI8, BuiltinI16, BuiltinI32, BuiltinI64, BuiltinString, BuiltinU8, BuiltinU16, BuiltinU32, BuiltinU64 } from "./server_types.js";
import { makeAlternative } from "./server_config.js";
import { InboundApi, InboundApiNative } from "./server_inbound_api.js";


class ServerBuiltins extends InboundApi.BuiltinsNative {
  lastU16 = 0;
  async empty() {}
  async setBool(_value: BuiltinBool) {}
  async setBoolReply(_value: BuiltinBool) {}
  async getBool() { return true; }
  async echoBool(value: BuiltinBool) { return value; }
  async setBytes(_value: BuiltinBytes) {}
  async setBytesReply(_value: BuiltinBytes) {}
  async getBytes() { return new Uint8Array([1, 2, 3]); }
  async echoBytes(value: BuiltinBytes) { return value; }
  async setF32(_value: BuiltinF32) {}
  async setF32Reply(_value: BuiltinF32) {}
  async getF32() { return 1.5; }
  async echoF32(value: BuiltinF32) { return value; }
  async setF64(_value: BuiltinF64) {}
  async setF64Reply(_value: BuiltinF64) {}
  async getF64() { return 2.5; }
  async echoF64(value: BuiltinF64) { return value; }
  async setI16(_value: BuiltinI16) {}
  async setI16Reply(_value: BuiltinI16) {}
  async getI16() { return -16; }
  async echoI16(value: BuiltinI16) { return value; }
  async setI32(_value: BuiltinI32) {}
  async setI32Reply(_value: BuiltinI32) {}
  async getI32() { return -32; }
  async echoI32(value: BuiltinI32) { return value; }
  async setI64(_value: BuiltinI64) {}
  async setI64Reply(_value: BuiltinI64) {}
  async getI64() { return -64n; }
  async echoI64(value: BuiltinI64) { return value; }
  async setI8(_value: BuiltinI8) {}
  async setI8Reply(_value: BuiltinI8) {}
  async getI8() { return -8; }
  async echoI8(value: BuiltinI8) { return value; }
  async setString(_value: BuiltinString) {}
  async setStringReply(_value: BuiltinString) {}
  async getString() { return "hello"; }
  async echoString(value: BuiltinString) { return value; }
  async setU16(value: BuiltinU16) { this.lastU16 = value; }
  async setU16Reply(value: BuiltinU16) { this.lastU16 = value; }
  async getU16() { return 42; }
  async echoU16(value: BuiltinU16) { return value; }
  async setU32(_value: BuiltinU32) {}
  async setU32Reply(_value: BuiltinU32) {}
  async getU32() { return 32; }
  async echoU32(value: BuiltinU32) { return value; }
  async setU64(_value: BuiltinU64) {}
  async setU64Reply(_value: BuiltinU64) {}
  async getU64() { return 64n; }
  async echoU64(value: BuiltinU64) { return value; }
  async setU8(_value: BuiltinU8) {}
  async setU8Reply(_value: BuiltinU8) {}
  async getU8() { return 8; }
  async echoU8(value: BuiltinU8) { return value; }
}

class ServerUser extends InboundApi.UserDefinedNative {
  async setStruct(_value: StructType) {}
  async setStructReply(_value: StructType) {}
  async getStruct() { return new StructType("tok", 99n); }
  async echoStruct(value: StructType) { return value; }
  async setEnum(_value: EnumType) {}
  async setEnumReply(_value: EnumType) {}
  async getEnum() { return EnumType.Alpha; }
  async echoEnum(value: EnumType) { return value; }
  async setAlternative(_value: Alternative) {}
  async setAlternativeReply(_value: Alternative) {}
  async getAlternative() { return makeAlternative(0, new StructType("tok", 99n)); }
  async echoAlternative(value: Alternative) { return value; }
  async setList(_value: BuiltinString[]) {}
  async setListReply(_value: BuiltinString[]) {}
  async getList() { return ["a", "b"]; }
  async echoList(value: BuiltinString[]) { return value; }
  async setListStruct(_value: StructType[]) {}
  async setListStructReply(_value: StructType[]) {}
  async getListStruct() { return [new StructType("t", 3n)]; }
  async echoListStruct(value: StructType[]) { return value; }
  async setMap(_value: Map<BuiltinString, BuiltinI32>) {}
  async setMapReply(_value: Map<BuiltinString, BuiltinI32>) {}
  async getMap() {
    const value = new Map<BuiltinString, BuiltinI32>();
    value.set("k", 7);
    return value;
  }
  async echoMap(value: Map<BuiltinString, BuiltinI32>) { return value; }
  async setMapListEnum(_value: Map<BuiltinString, Array<EnumType>>) {}
  async setMapListEnumReply(_value: Map<BuiltinString, Array<EnumType>>) {}
  async getMapListEnum() {
    const value = new Map<BuiltinString, Array<EnumType>>();
    value.set("s", [EnumType.Alpha, EnumType.Beta]);
    return value;
  }
  async echoMapListEnum(value: Map<BuiltinString, Array<EnumType>>) { return value; }
  async setSet(_value: Set<BuiltinString>) {}
  async setSetReply(_value: Set<BuiltinString>) {}
  async getSet() { return new Set(["a", "b"]); }
  async echoSet(value: Set<BuiltinString>) { return value; }
}

export class ServerHandlers extends InboundApiNative {
  readonly builtins: ServerBuiltins;
  readonly userDefined: ServerUser;

  constructor() {
    super();
    this.builtins = new ServerBuiltins();
    this.userDefined = new ServerUser();
  }
}
