import { EnumType, StructType } from "./server_types.js";
import { makeAlternative } from "./server_config.js";
import { InboundApi, InboundApiNative } from "./server_inbound_api.js";


class ServerBuiltins extends InboundApi.BuiltinsNative {
  constructor() {
    super();
    this.lastU16 = 0;
  }
  async empty() {}
  async setBool(_value) {}
  async setBoolReply(_value) {}
  async getBool() { return true; }
  async echoBool(value) { return value; }
  async setBytes(_value) {}
  async setBytesReply(_value) {}
  async getBytes() { return new Uint8Array([1, 2, 3]); }
  async echoBytes(value) { return value; }
  async setF32(_value) {}
  async setF32Reply(_value) {}
  async getF32() { return 1.5; }
  async echoF32(value) { return value; }
  async setF64(_value) {}
  async setF64Reply(_value) {}
  async getF64() { return 2.5; }
  async echoF64(value) { return value; }
  async setI16(_value) {}
  async setI16Reply(_value) {}
  async getI16() { return -16; }
  async echoI16(value) { return value; }
  async setI32(_value) {}
  async setI32Reply(_value) {}
  async getI32() { return -32; }
  async echoI32(value) { return value; }
  async setI64(_value) {}
  async setI64Reply(_value) {}
  async getI64() { return -64n; }
  async echoI64(value) { return value; }
  async setI8(_value) {}
  async setI8Reply(_value) {}
  async getI8() { return -8; }
  async echoI8(value) { return value; }
  async setString(_value) {}
  async setStringReply(_value) {}
  async getString() { return "hello"; }
  async echoString(value) { return value; }
  async setU16(value) { this.lastU16 = value; }
  async setU16Reply(value) { this.lastU16 = value; }
  async getU16() { return 42; }
  async echoU16(value) { return value; }
  async setU32(_value) {}
  async setU32Reply(_value) {}
  async getU32() { return 32; }
  async echoU32(value) { return value; }
  async setU64(_value) {}
  async setU64Reply(_value) {}
  async getU64() { return 64n; }
  async echoU64(value) { return value; }
  async setU8(_value) {}
  async setU8Reply(_value) {}
  async getU8() { return 8; }
  async echoU8(value) { return value; }
}

class ServerUser extends InboundApi.UserDefinedNative {
  async setStruct(_value) {}
  async setStructReply(_value) {}
  async getStruct() { return new StructType("tok", 99n); }
  async echoStruct(value) { return value; }
  async setEnum(_value) {}
  async setEnumReply(_value) {}
  async getEnum() { return EnumType.Alpha; }
  async echoEnum(value) { return value; }
  async setAlternative(_value) {}
  async setAlternativeReply(_value) {}
  async getAlternative() { return makeAlternative(0, new StructType("tok", 99n)); }
  async echoAlternative(value) { return value; }
  async setList(_value) {}
  async setListReply(_value) {}
  async getList() { return ["a", "b"]; }
  async echoList(value) { return value; }
  async setListStruct(_value) {}
  async setListStructReply(_value) {}
  async getListStruct() { return [new StructType("t", 3n)]; }
  async echoListStruct(value) { return value; }
  async setMap(_value) {}
  async setMapReply(_value) {}
  async getMap() { return new Map([["k", 7]]); }
  async echoMap(value) { return value; }
  async setMapListEnum(_value) {}
  async setMapListEnumReply(_value) {}
  async getMapListEnum() { return new Map([["s", [EnumType.Alpha, EnumType.Beta]]]); }
  async echoMapListEnum(value) { return value; }
  async setSet(_value) {}
  async setSetReply(_value) {}
  async getSet() { return new Set(["a", "b"]); }
  async echoSet(value) { return value; }
}

export class ServerHandlers extends InboundApiNative {
  constructor() {
    super();
    this.builtins = new ServerBuiltins();
    this.userDefined = new ServerUser();
  }
}
