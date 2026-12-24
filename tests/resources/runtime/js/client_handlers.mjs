import { EnumType, StructType } from "./client_types.js";
import { AlternativeType, BytesType, ListType, MapType, StringType } from "./client_config.js";
import { InboundApi } from "./client_inbound_api.js";

class ClientBuiltins extends InboundApi.Builtins {
  empty() {}
  setBool(_value) {  }
  setBoolReply(_value) {  }
  getBool() { return true; }
  echoBool(value) { return value; }
  setBytes(_value) {  }
  setBytesReply(_value) {  }
  getBytes() { return new BytesType(new Uint8Array([1, 2, 3])); }
  echoBytes(value) { return value; }
  setF32(_value) {  }
  setF32Reply(_value) {  }
  getF32() { return 1.5; }
  echoF32(value) { return value; }
  setF64(_value) {  }
  setF64Reply(_value) {  }
  getF64() { return 2.5; }
  echoF64(value) { return value; }
  setI16(_value) {  }
  setI16Reply(_value) {  }
  getI16() { return -16; }
  echoI16(value) { return value; }
  setI32(_value) {  }
  setI32Reply(_value) {  }
  getI32() { return -32; }
  echoI32(value) { return value; }
  setI64(_value) {  }
  setI64Reply(_value) {  }
  getI64() { return -64n; }
  echoI64(value) { return value; }
  setI8(_value) {  }
  setI8Reply(_value) {  }
  getI8() { return -8; }
  echoI8(value) { return value; }
  setString(_value) {  }
  setStringReply(_value) {  }
  getString() { return new StringType("client"); }
  echoString(value) { return value; }
  setU16(_value) {  }
  setU16Reply(_value) {  }
  getU16() { return 7; }
  echoU16(value) { return value; }
  setU32(_value) {  }
  setU32Reply(_value) {  }
  getU32() { return 32; }
  echoU32(value) { return value; }
  setU64(_value) {  }
  setU64Reply(_value) {  }
  getU64() { return 64n; }
  echoU64(value) { return value; }
  setU8(_value) {  }
  setU8Reply(_value) {  }
  getU8() { return 8; }
  echoU8(value) { return value; }
}

class ClientUser extends InboundApi.UserDefined {
  setStruct(_value) {}
  setStructReply(_value) {}
  getStruct() { return new StructType(new StringType("client"), 1n); }
  echoStruct(value) { return value; }
  setEnum(_value) {}
  setEnumReply(_value) {}
  getEnum() { return EnumType.Alpha; }
  echoEnum(value) { return value; }
  setAlternative(_value) {}
  setAlternativeReply(_value) {}
  getAlternative() { return new AlternativeType(0, new StructType(new StringType("client"), 1n)); }
  echoAlternative(value) { return value; }
  setList(_value) {}
  setListReply(_value) {}
  getList() { return new ListType([new StringType("c")]); }
  echoList(value) { return value; }
  setListStruct(_value) {}
  setListStructReply(_value) {}
  getListStruct() { return new ListType([new StructType(new StringType("c"), 1n)]); }
  echoListStruct(value) { return value; }
  setMap(_value) {}
  setMapReply(_value) {}
  getMap() {
    const value = new MapType();
    value.insert(new StringType("c"), 1);
    return value;
  }
  echoMap(value) { return value; }
  setMapListEnum(_value) {}
  setMapListEnumReply(_value) {}
  getMapListEnum() {
    const value = new MapType();
    value.insert(new StringType("c"), new ListType([EnumType.Alpha]));
    return value;
  }
  echoMapListEnum(value) { return value; }
}

export class ClientHandlers extends InboundApi {
  constructor() {
    super();
    this.builtins = new ClientBuiltins();
    this.userDefined = new ClientUser();
  }
}
