import test from "node:test";
import assert from "node:assert/strict";
import { getJson } from "../src/api.js";

test("JSON을 돌려준다", async () => {
  const f = async () => ({ ok: true, json: async () => ({ a: 1 }) });
  assert.deepEqual(await getJson("/x", f), { a: 1 });
});
