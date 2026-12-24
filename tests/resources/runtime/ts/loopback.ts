import { AlternativeType, BytesType, makeErrorApiNotBound, makeErrorBufferBusy, makeResult, MapType, MessageBufferType, ResultSinkType, ResultSourceType, StringType, ListType } from "./client_config.js";
import { Codec as ClientCodec } from "./client_codec.js";
import { EnumType, StructType as ClientStruct } from "./client_types.js";
import { Connector as ClientConnector } from "./client_connector.js";
import { ClientHandlers } from "./client_handlers.js";
import { OutboundApi as ClientOutbound } from "./client_outbound_api.js";
import { makeResult as make_server_result, MessageBufferType as server_message_buffer_type, ResultSinkType as server_result_sink_type, ResultSourceType as server_result_source_type } from "./server_config.js";
import { Codec as ServerCodec } from "./server_codec.js";
import { Connector as ServerConnector } from "./server_connector.js";
import { ServerHandlers } from "./server_handlers.js";
import { OutboundApi as ServerOutbound } from "./server_outbound_api.js";

let fails = 0;

function sameText(value: StringType | null, text: string): boolean {
  if (value === null) return false;
  const raw = new TextEncoder().encode(text);
  if (value.size() !== raw.length) return false;
  const data = value.data();
  for (let i = 0; i < raw.length; ++i) {
    if (data[i] !== raw[i]) return false;
  }
  return true;
}

function listTexts(value: { size(): number; [Symbol.iterator](): Iterator<StringType> }): number[][] {
  const out: number[][] = [];
  for (const item of value) out.push(Array.from(item.data()));
  return out;
}
let clientConn: ClientConnector | null = null;
let serverConn: ServerConnector | null = null;
const clientInbox: number[] = [];
const serverInbox: number[] = [];

type WriteWait = {
  pending: boolean;
  size: number;
  source: ResultSourceType<number> | server_result_source_type<number> | null;
};

const clientWriteWait: WriteWait = { pending: false, size: 0, source: null };
const serverWriteWait: WriteWait = { pending: false, size: 0, source: null };

function check(ok: boolean, msg: string): void {
  if (!ok) {
    console.error(`FAIL ${msg}`);
    fails += 1;
  }
}

function pushClientInbox(): void {
  if (clientConn === null || clientInbox.length === 0) return;
  const incoming = new MessageBufferType();
  incoming.resize(clientInbox.length);
  const view = incoming.view(0, clientInbox.length);
  for (let i = 0; i < clientInbox.length; ++i) view.set(i, clientInbox[i]);
  const n = clientConn.receiveData(incoming.const_view(0, incoming.size()));
  if (n !== 0) clientInbox.splice(0, n);
}

function pushServerInbox(): void {
  if (serverConn === null || serverInbox.length === 0) return;
  const incoming = new server_message_buffer_type();
  incoming.resize(serverInbox.length);
  const view = incoming.view(0, serverInbox.length);
  for (let i = 0; i < serverInbox.length; ++i) view.set(i, serverInbox[i]);
  const n = serverConn.receiveData(incoming.const_view(0, incoming.size()));
  if (n !== 0) serverInbox.splice(0, n);
}

function clientWrite(span: MessageBufferType.ConstViewType): ResultSinkType<number> {
  const parts = makeResult<number>();
  for (let i = 0; i < span.size(); ++i) serverInbox.push(span.get(i));
  clientWriteWait.pending = true;
  clientWriteWait.size = span.size();
  clientWriteWait.source = parts.source;
  return parts.sink;
}

function serverWrite(span: server_message_buffer_type.ConstViewType): server_result_sink_type<number> {
  const parts = make_server_result<number>();
  for (let i = 0; i < span.size(); ++i) clientInbox.push(span.get(i));
  serverWriteWait.pending = true;
  serverWriteWait.size = span.size();
  serverWriteWait.source = parts.source;
  return parts.sink;
}

function resumeTransport(): void {
  if (clientWriteWait.pending && clientWriteWait.source !== null) {
    clientWriteWait.pending = false;
    clientWriteWait.source.setValue(clientWriteWait.size);
    pushServerInbox();
  }
  if (serverWriteWait.pending && serverWriteWait.source !== null) {
    serverWriteWait.pending = false;
    serverWriteWait.source.setValue(serverWriteWait.size);
    pushClientInbox();
  }
  pushClientInbox();
  pushServerInbox();
}

function drive(done: { v: boolean }): boolean {
  for (let i = 0; i < 10000 && !done.v; ++i) resumeTransport();
  for (let i = 0; i < 32; ++i) resumeTransport();
  return done.v;
}

{
  const unbound = new ClientOutbound();
  let unboundErr = false;
  unbound.builtins.empty().onError((err) => {
    unboundErr = err === makeErrorApiNotBound();
  });
  check(unboundErr, "api_not_bound");
}

const clientCalls = new ClientOutbound();
const clientIn = new ClientHandlers();
clientConn = new ClientConnector(clientWrite, clientCalls, clientIn, new ClientCodec());

const serverCalls = new ServerOutbound();
const serverIn = new ServerHandlers();
serverConn = new ServerConnector(serverWrite, serverCalls, serverIn, new ServerCodec());

{
  const first = clientCalls.builtins.empty();
  const second = clientCalls.builtins.getU16();
  let busy = false;
  second.onError((err) => {
    busy = err === makeErrorBufferBusy();
  });
  check(busy, "buffer_busy");
  const done = { v: false };
  first.onResult(() => {
    done.v = true;
  });
  first.onError((err) => console.error(`empty error ${err}`));
  check(drive(done), "empty drive");
  check(done.v, "empty");
}

{
  let value: number | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.getU16();
  result.onResult((v) => {
    value = v ?? null;
    done.v = v === 42;
  });
  check(drive(done), "getU16 drive");
  check(value === 42, "getU16");
}

{
  const done = { v: false };
  const result = clientCalls.builtins.setU16(77);
  result.onResult(() => {
    done.v = true;
  });
  check(drive(done), "setU16 drive");
  check(done.v && serverIn.builtins.lastU16 === 77, "setU16");
}

{
  const done = { v: false };
  const result = clientCalls.builtins.setU16Reply(55);
  result.onResult(() => {
    done.v = true;
  });
  check(drive(done), "setU16Reply drive");
  check(done.v && serverIn.builtins.lastU16 === 55, "setU16Reply");
}

{
  let value: number | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.echoU16(9);
  result.onResult((v) => {
    value = v ?? null;
    done.v = v === 9;
  });
  check(drive(done), "echoU16 drive");
  check(value === 9, "echoU16");
}

{
  let value: StringType | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.getString();
  result.onResult((v) => {
    value = v ?? null;
    done.v = sameText(value, "hello");
  });
  check(drive(done), "getString drive");
  check(sameText(value, "hello"), "getString");
}

{
  let value: StringType | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.echoString(new StringType("wire"));
  result.onResult((v) => {
    value = v ?? null;
    done.v = sameText(value, "wire");
  });
  check(drive(done), "echoString drive");
  check(sameText(value, "wire"), "echoString");
}

{
  let value: ClientStruct | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getStruct();
  result.onResult((v) => {
    value = (v as ClientStruct) ?? null;
    done.v = value !== null && sameText(value.text, "tok") && value.number === 99n;
  });
  check(drive(done), "getStruct drive");
  check(value !== null && sameText(value.text, "tok") && value.number === 99n, "getStruct");
}

{
  let value: ClientStruct | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.echoStruct(new ClientStruct(new StringType("echo"), 4n));
  result.onResult((v) => {
    value = (v as ClientStruct) ?? null;
    done.v = value !== null && sameText(value.text, "echo") && value.number === 4n;
  });
  check(drive(done), "echoStruct drive");
  check(value !== null && sameText(value.text, "echo") && value.number === 4n, "echoStruct");
}

{
  let value: unknown = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getAlternative();
  result.onResult((v) => {
    value = v ?? null;
    done.v = value !== null && (value as { index(): number; value(i: number): unknown }).index() === 0 && (value as { value(i: number): unknown }).value(0) instanceof ClientStruct;
  });
  check(drive(done), "getAlternative drive");
  check(value !== null && (value as { index(): number; value(i: number): unknown }).index() === 0 && (value as { value(i: number): unknown }).value(0) instanceof ClientStruct, "getAlternative");
}

{
  let value: unknown = null;
  const done = { v: false };
  const result = clientCalls.userDefined.echoAlternative(new AlternativeType(1, new StringType("alt")));
  result.onResult((v) => {
    value = v ?? null;
    done.v = value !== null && (value as { index(): number; value(i: number): unknown }).index() === 1 && sameText((value as { value(i: number): StringType }).value(1), "alt");
  });
  check(drive(done), "echoAlternative drive");
  check(value !== null && (value as { index(): number }).index() === 1 && sameText((value as { value(i: number): StringType }).value(1), "alt"), "echoAlternative");
}

{
  let value: { size(): number; [Symbol.iterator](): Iterator<StringType> } | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getList();
  result.onResult((v) => {
    value = v ?? null;
    done.v = value !== null && value.size() === 2 && JSON.stringify(listTexts(value)) === JSON.stringify([[97], [98]]);
  });
  check(drive(done), "getList drive");
  check(value !== null && value.size() === 2 && JSON.stringify(listTexts(value)) === JSON.stringify([[97], [98]]), "getList");
}

{
  let value: ListType<StringType> | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.echoList(new ListType([new StringType("x"), new StringType("y")]));
  result.onResult((v) => {
    value = (v as ListType<StringType>) ?? null;
    done.v = value !== null && value.size() === 2 && JSON.stringify(listTexts(value)) === JSON.stringify([[120], [121]]);
  });
  check(drive(done), "echoList drive");
  check(value !== null && value.size() === 2 && JSON.stringify(listTexts(value)) === JSON.stringify([[120], [121]]), "echoList");
}

{
  let value: BytesType | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.getBytes();
  result.onResult((v) => {
    value = v ?? null;
    const data = value?.data();
    done.v = value !== null && value.size() === 3 && data !== undefined && data[0] === 1 && data[1] === 2 && data[2] === 3;
  });
  check(drive(done), "getBytes drive");
  check(value !== null && value.size() === 3 && value.data()[0] === 1 && value.data()[1] === 2 && value.data()[2] === 3, "getBytes");
}

{
  let value: BytesType | null = null;
  const done = { v: false };
  const result = clientCalls.builtins.echoBytes(new BytesType(new Uint8Array([9, 8])));
  result.onResult((v) => {
    value = v ?? null;
    const data = value?.data();
    done.v = value !== null && value.size() === 2 && data !== undefined && data[0] === 9 && data[1] === 8;
  });
  check(drive(done), "echoBytes drive");
  check(value !== null && value.size() === 2 && value.data()[0] === 9 && value.data()[1] === 8, "echoBytes");
}

{
  let value: EnumType | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getEnum();
  result.onResult((v) => {
    value = v ?? null;
    done.v = value === EnumType.Alpha;
  });
  check(drive(done), "getEnum drive");
  check(value === EnumType.Alpha, "getEnum");
}

{
  let value: EnumType | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.echoEnum(EnumType.Beta);
  result.onResult((v) => {
    value = v ?? null;
    done.v = value === EnumType.Beta;
  });
  check(drive(done), "echoEnum drive");
  check(value === EnumType.Beta, "echoEnum");
}

{
  let value: MapType<StringType, number> | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getMap();
  result.onResult((v) => {
    value = v ?? null;
    if (value === null || value.size() !== 1) {
      done.v = false;
      return;
    }
    const entry = value.begin();
    done.v = sameText(entry.key(), "k") && entry.value() === 7;
  });
  check(drive(done), "getMap drive");
  check(value !== null && value.size() === 1 && sameText(value.begin().key(), "k") && value.begin().value() === 7, "getMap");
}

{
  const payload = new MapType<StringType, number>();
  payload.insert(new StringType("m"), 4);
  let value: MapType<StringType, number> | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.echoMap(payload);
  result.onResult((v) => {
    value = v ?? null;
    if (value === null || value.size() !== 1) {
      done.v = false;
      return;
    }
    const entry = value.begin();
    done.v = sameText(entry.key(), "m") && entry.value() === 4;
  });
  check(drive(done), "echoMap drive");
  check(value !== null && value.size() === 1 && sameText(value.begin().key(), "m") && value.begin().value() === 4, "echoMap");
}

{
  let value: ListType<ClientStruct> | null = null;
  const done = { v: false };
  const result = clientCalls.userDefined.getListStruct();
  result.onResult((v) => {
    value = (v as ListType<ClientStruct>) ?? null;
    if (value === null || value.size() !== 1) {
      done.v = false;
      return;
    }
    const item = value.begin().value();
    done.v = sameText(item.text, "t") && item.number === 3n;
  });
  check(drive(done), "getListStruct drive");
  check(value !== null && value.size() === 1 && sameText(value.begin().value().text, "t") && value.begin().value().number === 3n, "getListStruct");
}

{
  let value: number | null = null;
  const done = { v: false };
  const result = serverCalls.builtins.getU16();
  result.onResult((v) => {
    value = v ?? null;
    done.v = v === 7;
  });
  check(drive(done), "server getU16 drive");
  check(value === 7, "server getU16");
}

{
  const done = { v: false };
  const result = serverCalls.builtins.empty();
  result.onResult(() => {
    done.v = true;
  });
  check(drive(done), "server empty drive");
  check(done.v, "server empty");
}

if (fails !== 0) {
  throw new Error(`${fails} failures`);
}
