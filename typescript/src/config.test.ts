import assert from "node:assert/strict";
import test from "node:test";

import { ensureApiKeyConfigured } from "./config.js";

test("rejects a missing or blank API key", () => {
  assert.throws(() => ensureApiKeyConfigured("  "), /OPENAI_API_KEY/);
});

test("accepts a configured API key without returning it", () => {
  assert.equal(ensureApiKeyConfigured("test-only-not-a-real-key"), undefined);
});
