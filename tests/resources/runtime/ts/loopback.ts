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

function sameText(value: StringType | null | undefined, text: string): boolean {
  if (value === null || value === undefined) return false;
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

async function complete<T>(sink: ResultSinkType<T> | server_result_sink_type<T>): Promise<T | undefined> {
  let settled = false;
  let value: T | undefined;
  let error: unknown;
  let failed = false;
  void Promise.resolve(sink).then(
    (result) => {
      settled = true;
      value = result;
    },
    (err) => {
      settled = true;
      failed = true;
      error = err;
    },
  );
  for (let i = 0; i < 10000 && !settled; ++i) {
    resumeTransport();
    await Promise.resolve();
  }
  for (let i = 0; i < 32; ++i) {
    resumeTransport();
    await Promise.resolve();
  }
  if (!settled) throw new Error("call did not complete");
  if (failed) throw error;
  return value;
}

async function expectError(sink: ResultSinkType<unknown> | server_result_sink_type<unknown>, expect: number, msg: string): Promise<void> {
  try {
    await complete(sink);
  } catch (err) {
    check(err === expect, msg);
    return;
  }
  check(false, msg);
}

async function main(): Promise<void> {
  const unbound = new ClientOutbound();
  await expectError(unbound.builtins.empty(), makeErrorApiNotBound(), "api_not_bound");

  const clientCalls = new ClientOutbound();
  const clientIn = new ClientHandlers();
  clientConn = new ClientConnector(clientWrite, clientCalls, clientIn, new ClientCodec());

  const serverCalls = new ServerOutbound();
  const serverIn = new ServerHandlers();
  serverConn = new ServerConnector(serverWrite, serverCalls, serverIn, new ServerCodec());

  const first = clientCalls.builtins.empty();
  const second = clientCalls.builtins.getU16();
  await expectError(second, makeErrorBufferBusy(), "buffer_busy");
  await complete(first);
  check(true, "empty");

  check((await complete(clientCalls.builtins.getU16())) === 42, "getU16");

  await complete(clientCalls.builtins.setU16(77));
  check(serverIn.builtins.lastU16 === 77, "setU16");

  await complete(clientCalls.builtins.setU16Reply(55));
  check(serverIn.builtins.lastU16 === 55, "setU16Reply");

  check((await complete(clientCalls.builtins.echoU16(9))) === 9, "echoU16");

  check(sameText(await complete(clientCalls.builtins.getString()), "hello"), "getString");
  check(sameText(await complete(clientCalls.builtins.echoString(new StringType("wire"))), "wire"), "echoString");

  const structValue = (await complete(clientCalls.userDefined.getStruct())) as ClientStruct | undefined;
  check(structValue !== undefined && sameText(structValue.text, "tok") && structValue.number === 99n, "getStruct");

  const echoed = (await complete(clientCalls.userDefined.echoStruct(new ClientStruct(new StringType("echo"), 4n)))) as ClientStruct | undefined;
  check(echoed !== undefined && sameText(echoed.text, "echo") && echoed.number === 4n, "echoStruct");

  const alternative = (await complete(clientCalls.userDefined.getAlternative())) as { index(): number; value(i: number): unknown } | undefined;
  check(alternative !== undefined && alternative.index() === 0 && alternative.value(0) instanceof ClientStruct, "getAlternative");

  const echoedAlt = (await complete(clientCalls.userDefined.echoAlternative(new AlternativeType(1, new StringType("alt"))))) as { index(): number; value(i: number): StringType } | undefined;
  check(echoedAlt !== undefined && echoedAlt.index() === 1 && sameText(echoedAlt.value(1), "alt"), "echoAlternative");

  const gotList = (await complete(clientCalls.userDefined.getList())) as { size(): number; [Symbol.iterator](): Iterator<StringType> } | undefined;
  check(gotList !== undefined && gotList.size() === 2 && JSON.stringify(listTexts(gotList)) === JSON.stringify([[97], [98]]), "getList");

  const echoedList = (await complete(clientCalls.userDefined.echoList(new ListType([new StringType("x"), new StringType("y")])))) as ListType<StringType> | undefined;
  check(echoedList !== undefined && echoedList.size() === 2 && JSON.stringify(listTexts(echoedList)) === JSON.stringify([[120], [121]]), "echoList");

  const gotBytes = (await complete(clientCalls.builtins.getBytes())) as BytesType | undefined;
  check(gotBytes !== undefined && gotBytes.size() === 3 && gotBytes.data()[0] === 1 && gotBytes.data()[1] === 2 && gotBytes.data()[2] === 3, "getBytes");

  const echoedBytes = (await complete(clientCalls.builtins.echoBytes(new BytesType(new Uint8Array([9, 8]))))) as BytesType | undefined;
  check(echoedBytes !== undefined && echoedBytes.size() === 2 && echoedBytes.data()[0] === 9 && echoedBytes.data()[1] === 8, "echoBytes");

  check((await complete(clientCalls.userDefined.getEnum())) === EnumType.Alpha, "getEnum");
  check((await complete(clientCalls.userDefined.echoEnum(EnumType.Beta))) === EnumType.Beta, "echoEnum");

  const mapped = (await complete(clientCalls.userDefined.getMap())) as MapType<StringType, number> | undefined;
  check(mapped !== undefined && mapped.size() === 1 && sameText(mapped.begin().key(), "k") && mapped.begin().value() === 7, "getMap");

  const payload = new MapType<StringType, number>();
  payload.insert(new StringType("m"), 4);
  const echoedMap = (await complete(clientCalls.userDefined.echoMap(payload))) as MapType<StringType, number> | undefined;
  check(echoedMap !== undefined && echoedMap.size() === 1 && sameText(echoedMap.begin().key(), "m") && echoedMap.begin().value() === 4, "echoMap");

  const structs = (await complete(clientCalls.userDefined.getListStruct())) as ListType<ClientStruct> | undefined;
  check(structs !== undefined && structs.size() === 1 && sameText(structs.begin().value().text, "t") && structs.begin().value().number === 3n, "getListStruct");

  check((await complete(serverCalls.builtins.getU16())) === 7, "server getU16");
  await complete(serverCalls.builtins.empty());
  check(true, "server empty");

  if (fails !== 0) {
    throw new Error(`${fails} failures`);
  }
}

await main();
