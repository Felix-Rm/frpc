import { AlternativeType, alternativeIndex, alternativeValue, makeAlternative, makeErrorApiNotBound, makeErrorBufferBusy, makeResult, MessageBufferType, NativeAsyncType, ResultSourceType, resultToNativeAsync } from "./client_config.js";
import { Codec as ClientCodec } from "./client_codec.js";
import { EnumType, StructType as ClientStruct } from "./client_types.js";
import { Connector as ClientConnector } from "./client_connector.js";
import { ClientHandlers } from "./client_handlers.js";
import { OutboundApi as ClientOutbound } from "./client_outbound_api.js";
import { makeResult as make_server_result, MessageBufferType as server_message_buffer_type, NativeAsyncType as server_native_async_type, ResultSourceType as server_result_source_type, resultToNativeAsync as server_result_to_native_async } from "./server_config.js";
import { Codec as ServerCodec } from "./server_codec.js";
import { Connector as ServerConnector } from "./server_connector.js";
import { ServerHandlers } from "./server_handlers.js";
import { OutboundApi as ServerOutbound } from "./server_outbound_api.js";

let fails = 0;

function sameText(value: string | null | undefined, text: string): boolean {
  return value === text;
}

function listTexts(value: string[]): string[] {
  return value;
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

function clientWrite(span: MessageBufferType.ConstViewType): NativeAsyncType<number> {
  const parts = makeResult<number>();
  for (let i = 0; i < span.size(); ++i) serverInbox.push(span.get(i));
  clientWriteWait.pending = true;
  clientWriteWait.size = span.size();
  clientWriteWait.source = parts.source;
  return resultToNativeAsync(parts.sink);
}

function serverWrite(span: server_message_buffer_type.ConstViewType): server_native_async_type<number> {
  const parts = make_server_result<number>();
  for (let i = 0; i < span.size(); ++i) clientInbox.push(span.get(i));
  serverWriteWait.pending = true;
  serverWriteWait.size = span.size();
  serverWriteWait.source = parts.source;
  return server_result_to_native_async(parts.sink);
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

async function complete<T>(sink: NativeAsyncType<T> | server_native_async_type<T>): Promise<T | undefined> {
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

async function completeBoth<A, B>(left: NativeAsyncType<A>, right: server_native_async_type<B>): Promise<[A | undefined, B | undefined]> {
  let leftSettled = false;
  let rightSettled = false;
  let leftValue: A | undefined;
  let rightValue: B | undefined;
  let leftError: unknown;
  let rightError: unknown;
  let leftFailed = false;
  let rightFailed = false;
  void Promise.resolve(left).then(
    (result) => {
      leftSettled = true;
      leftValue = result;
    },
    (err) => {
      leftSettled = true;
      leftFailed = true;
      leftError = err;
    },
  );
  void Promise.resolve(right).then(
    (result) => {
      rightSettled = true;
      rightValue = result;
    },
    (err) => {
      rightSettled = true;
      rightFailed = true;
      rightError = err;
    },
  );
  for (let i = 0; i < 10000 && !(leftSettled && rightSettled); ++i) {
    resumeTransport();
    await Promise.resolve();
  }
  for (let i = 0; i < 32; ++i) {
    resumeTransport();
    await Promise.resolve();
  }
  if (!leftSettled || !rightSettled) throw new Error("call did not complete");
  if (leftFailed) throw leftError;
  if (rightFailed) throw rightError;
  return [leftValue, rightValue];
}

async function expectError(sink: NativeAsyncType<unknown> | server_native_async_type<unknown>, expect: number, msg: string): Promise<void> {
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
  check(sameText(await complete(clientCalls.builtins.echoString("wire")), "wire"), "echoString");

  const structValue = (await complete(clientCalls.userDefined.getStruct())) as ClientStruct | undefined;
  check(structValue !== undefined && sameText(structValue.text, "tok") && structValue.number === 99n, "getStruct");

  const echoed = (await complete(clientCalls.userDefined.echoStruct(new ClientStruct("echo", 4n)))) as ClientStruct | undefined;
  check(echoed !== undefined && sameText(echoed.text, "echo") && echoed.number === 4n, "echoStruct");

  const alternative = (await complete(clientCalls.userDefined.getAlternative())) as AlternativeType | undefined;
  check(alternative !== undefined && alternativeIndex(alternative) === 0 && alternativeValue(alternative, 0) instanceof ClientStruct, "getAlternative");

  const echoedAlt = (await complete(clientCalls.userDefined.echoAlternative(makeAlternative(1, "alt")))) as AlternativeType | undefined;
  check(echoedAlt !== undefined && alternativeIndex(echoedAlt) === 1 && sameText(alternativeValue(echoedAlt, 1) as string, "alt"), "echoAlternative");

  const gotList = (await complete(clientCalls.userDefined.getList())) as string[] | undefined;
  check(gotList !== undefined && gotList.length === 2 && JSON.stringify(listTexts(gotList)) === JSON.stringify(["a", "b"]), "getList");

  const echoedList = (await complete(clientCalls.userDefined.echoList(["x", "y"]))) as string[] | undefined;
  check(echoedList !== undefined && echoedList.length === 2 && JSON.stringify(listTexts(echoedList)) === JSON.stringify(["x", "y"]), "echoList");

  const gotBytes = (await complete(clientCalls.builtins.getBytes())) as Uint8Array | undefined;
  check(gotBytes !== undefined && gotBytes.length === 3 && gotBytes[0] === 1 && gotBytes[1] === 2 && gotBytes[2] === 3, "getBytes");

  const echoedBytes = (await complete(clientCalls.builtins.echoBytes(new Uint8Array([9, 8])))) as Uint8Array | undefined;
  check(echoedBytes !== undefined && echoedBytes.length === 2 && echoedBytes[0] === 9 && echoedBytes[1] === 8, "echoBytes");

  check((await complete(clientCalls.userDefined.getEnum())) === EnumType.Alpha, "getEnum");
  check((await complete(clientCalls.userDefined.echoEnum(EnumType.Beta))) === EnumType.Beta, "echoEnum");

  const mapped = (await complete(clientCalls.userDefined.getMap())) as Map<string, number> | undefined;
  check(mapped !== undefined && mapped.size === 1 && mapped.get("k") === 7, "getMap");

  const payload = new Map<string, number>([["m", 4]]);
  const echoedMap = (await complete(clientCalls.userDefined.echoMap(payload))) as Map<string, number> | undefined;
  check(echoedMap !== undefined && echoedMap.size === 1 && echoedMap.get("m") === 4, "echoMap");

  const gotSet = (await complete(clientCalls.userDefined.getSet())) as Set<string> | undefined;
  check(gotSet !== undefined && gotSet.size === 2 && gotSet.has("a") && gotSet.has("b"), "getSet");

  const echoedSet = (await complete(clientCalls.userDefined.echoSet(new Set(["x", "y"])))) as Set<string> | undefined;
  check(echoedSet !== undefined && echoedSet.size === 2 && echoedSet.has("x") && echoedSet.has("y"), "echoSet");

  const structs = (await complete(clientCalls.userDefined.getListStruct())) as ClientStruct[] | undefined;
  check(structs !== undefined && structs.length === 1 && sameText(structs[0].text, "t") && structs[0].number === 3n, "getListStruct");

  check((await complete(serverCalls.builtins.getU16())) === 7, "server getU16");
  await complete(serverCalls.builtins.empty());
  check(true, "server empty");

  const concurrent = await completeBoth(clientCalls.builtins.getU16(), serverCalls.builtins.getU16());
  check(concurrent[0] === 42 && concurrent[1] === 7, "concurrent getU16");

  if (fails !== 0) {
    throw new Error(`${fails} failures`);
  }
}

await main();
