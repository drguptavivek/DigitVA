import * as Crypto from "expo-crypto";
import { createWhoVa2022Instrument, type WhoVaDraft } from "@drguptavivek/who-2022-va";

jest.mock("expo-crypto", () => {
  const { createHash } = require("node:crypto");
  return {
    CryptoDigestAlgorithm: { SHA256: "SHA-256" },
    CryptoEncoding: { HEX: "hex" },
    digestStringAsync: async (_algorithm: string, value: string) =>
      createHash("sha256").update(value, "utf8").digest("hex"),
  };
});

import { verifyAndCompileDefinition, type DefinitionIdentity, type VerifiedFormDefinition } from "../src/formDefinitions";
import { FormDefinitionHistoryError } from "../src/formDefinitionHistory";
import {
  PinnedDefinitionError,
  readDefinitionPin,
  resolveNewInterviewDefinition,
  resolveSavedEnvelopeDefinition,
  withDefinitionPin,
  type DefinitionCache,
} from "../src/formDefinitionRuntime";
import type { RawApiResponse } from "../src/api";

const projectId = "Project / One";
const accountId = "account-1";
const version = "20261005-a1b2c3d4e5";
const baseInstrument = createWhoVa2022Instrument(["narration_language"]);

async function verified(extensions: readonly string[] = ["geography"]): Promise<VerifiedFormDefinition> {
  const rawJson = JSON.stringify({
    ...baseInstrument,
    version,
    engineVersion: 1,
    extensions: [...extensions],
  });
  const sha256 = await Crypto.digestStringAsync(Crypto.CryptoDigestAlgorithm.SHA256, rawJson, { encoding: Crypto.CryptoEncoding.HEX });
  const identity: DefinitionIdentity = {
    accountId,
    projectId,
    instrumentCode: "WHO_2022_VA",
    composedVersion: version,
    sha256,
  };
  return verifyAndCompileDefinition({ rawJson, identity, responseSha256: sha256, etag: '"current"' });
}

function response(value: VerifiedFormDefinition): RawApiResponse {
  return {
    status: 200,
    body: value.rawJson,
    headers: { etag: value.etag, definitionSha256: value.identity.sha256, contentEncoding: null },
  };
}

function cache(): DefinitionCache & { get: jest.Mock; put: jest.Mock } {
  return { get: jest.fn().mockResolvedValue(undefined), put: jest.fn().mockResolvedValue(undefined) };
}

function newInput(value: VerifiedFormDefinition, request: (path: string) => Promise<RawApiResponse>) {
  return {
    accountId,
    projectId,
    options: {
      instrumentVersion: version,
      definitionSha256: value.identity.sha256,
      extensions: ["geography"],
    },
    request: jest.fn(request),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledOriginal: { instrument: baseInstrument, instrumentVersion: "2026081401", extensions: [] },
    canUseBundledFallback: jest.fn().mockResolvedValue(false),
    onServedDefinition: jest.fn().mockResolvedValue(undefined),
  };
}

it("parses only complete pins and preserves answers and device times when applying one", () => {
  const envelope = {
    id: "draft-1",
    instrumentVersion: version,
    data: { answer: "kept" },
    startedAt: "2026-10-05T10:00:00+05:30",
    definitionSha256: "a".repeat(64),
    definitionExtensions: ["social_autopsy", "geography"],
  } as unknown as WhoVaDraft;
  expect(readDefinitionPin(envelope)).toEqual({
    instrumentVersion: version,
    definitionSha256: "a".repeat(64),
    definitionExtensions: ["geography", "social_autopsy"],
  });
  expect(readDefinitionPin({ instrumentVersion: version, data: {} })).toBeNull();
  expect(() => readDefinitionPin({ instrumentVersion: version, definitionSha256: "a".repeat(64) })).toThrow(
    PinnedDefinitionError,
  );
  const pinned = withDefinitionPin(envelope, readDefinitionPin(envelope));
  const hostPinned = pinned as WhoVaDraft & { startedAt?: string; definitionExtensions?: readonly string[] };
  expect(hostPinned.data).toEqual({ answer: "kept" });
  expect(hostPinned.startedAt).toBe("2026-10-05T10:00:00+05:30");
  expect(hostPinned.definitionExtensions).toEqual(["geography", "social_autopsy"]);
});

it("downloads, verifies, caches and pins the exact current project slice", async () => {
  const value = await verified();
  const input = newInput(value, async () => response(value));
  const result = await resolveNewInterviewDefinition(input);
  expect(input.request).toHaveBeenCalledWith(
    `/api/v1/instruments/WHO_2022_VA/definition?project_id=${encodeURIComponent(projectId)}`,
    {},
  );
  expect(input.cache.put).toHaveBeenCalledWith(value);
  expect(input.onServedDefinition).toHaveBeenCalledTimes(1);
  expect(result).toMatchObject({
    provenance: "served",
    pin: { instrumentVersion: version, definitionSha256: value.identity.sha256, definitionExtensions: ["geography"] },
  });
  expect(result.instrument.questions.find((question) => question.name === "narr_language")?.choices?.map((choice) => choice.value)).toEqual(["hindi"]);
});

it("uses the bundle only before the first verified service on transient failure or missing current metadata", async () => {
  const value = await verified();
  const input = newInput(value, async () => { throw new TypeError("offline"); });
  input.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition(input)).resolves.toMatchObject({ provenance: "bundled-original", pin: null });

  const missing = newInput(value, async () => response(value));
  missing.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition({
    ...missing,
    options: { instrumentVersion: null, definitionSha256: null, extensions: [] },
  })).resolves.toMatchObject({ provenance: "bundled-original", pin: null });

  const partial = newInput(value, async () => response(value));
  partial.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition({
    ...partial,
    options: { instrumentVersion: version, definitionSha256: null, extensions: [] },
  })).rejects.toMatchObject({ code: "invalid_identity" });
  expect(partial.canUseBundledFallback).not.toHaveBeenCalled();

  const unavailable = newInput(value, async () => ({ status: 503, body: null, headers: response(value).headers }));
  unavailable.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition(unavailable)).resolves.toMatchObject({ provenance: "bundled-original" });

  const aborted = newInput(value, async () => { throw Object.assign(new Error("aborted"), { name: "AbortError" }); });
  aborted.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition(aborted)).resolves.toMatchObject({ provenance: "bundled-original" });

  input.canUseBundledFallback.mockResolvedValue(false);
  await expect(resolveNewInterviewDefinition(input)).rejects.toMatchObject({ code: "current_definition_unavailable" });
});

it.each([404, 408, 429, 500, 401, 403])("does not use the bundle for HTTP %i", async (status) => {
  const value = await verified();
  const input = newInput(value, async () => ({ status, body: null, headers: response(value).headers }));
  input.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition(input)).rejects.toBeInstanceOf(Error);
  expect(input.canUseBundledFallback).not.toHaveBeenCalled();
});

it("never hides a corrupt current definition or uses the bundle for a saved pinned definition", async () => {
  const value = await verified();
  const input = newInput(value, async () => ({ ...response(value), headers: { ...response(value).headers, definitionSha256: "f".repeat(64) } }));
  input.canUseBundledFallback.mockResolvedValue(true);
  await expect(resolveNewInterviewDefinition(input)).rejects.toMatchObject({ code: "definition_hash_mismatch" });

  const tagged = await verified(["social_autopsy"]);
  const pin = {
    instrumentVersion: version,
    definitionSha256: tagged.identity.sha256,
    definitionExtensions: ["social_autopsy"],
  };
  const request = jest.fn(async (path: string) => {
    expect(path).toContain(`version=${encodeURIComponent(version)}&extensions=social_autopsy`);
    return response(tagged);
  });
  const saved = await resolveSavedEnvelopeDefinition({
    accountId,
    projectId,
    envelope: { instrumentId: "WHO_2022_VA", ...pin, data: { answer: "kept" } },
    request: jest.fn(request),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
  });
  expect(saved).toMatchObject({ provenance: "served", pin });

  const offline = jest.fn().mockRejectedValue(new FormDefinitionHistoryError("invalid_definition"));
  await expect(resolveSavedEnvelopeDefinition({
    accountId, projectId,
    envelope: { instrumentId: "WHO_2022_VA", ...pin, data: { answer: "kept" } },
    request: offline,
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
  })).rejects.toBeInstanceOf(FormDefinitionHistoryError);
});

it("requests only tag extensions for a pin that also lists untagged markers, and keeps the full pin", async () => {
  const value = await verified([]);
  const pin = {
    instrumentVersion: version,
    definitionSha256: value.identity.sha256,
    definitionExtensions: ["digitva_core", "doris_support_whova_2022", "geography", "intake_screen"],
  };
  const request = jest.fn(async (path: string) => {
    expect(path).toContain(`version=${encodeURIComponent(version)}&extensions=`);
    expect(path).not.toMatch(/digitva_core|intake_screen|geography|doris_support/);
    return response(value);
  });
  const saved = await resolveSavedEnvelopeDefinition({
    accountId, projectId,
    envelope: { instrumentId: "WHO_2022_VA", ...pin, data: {} },
    request: jest.fn(request), cache: cache(), narrationLanguageCodes: ["hindi"], bundledLegacyDefinitions: [],
  });
  expect(request).toHaveBeenCalledTimes(1);
  expect(saved.pin?.definitionExtensions).toEqual(pin.definitionExtensions);
});

it("uses an unpinned legacy bundle only for its saved version and saved extensions", async () => {
  const legacy = [{ instrumentVersion: version, extensions: [], instrument: baseInstrument }];
  const input = {
    accountId,
    projectId,
    envelope: { instrumentId: "WHO_2022_VA", instrumentVersion: version, data: { answer: "kept" } },
    request: jest.fn(),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: legacy,
    legacyDefinitionExtensions: [],
  };
  await expect(resolveSavedEnvelopeDefinition(input)).resolves.toMatchObject({ provenance: "bundled-original", pin: null });
  await expect(resolveSavedEnvelopeDefinition({ ...input, envelope: { ...input.envelope, instrumentVersion: "unknown-old" } })).rejects.toMatchObject({
    code: "unknown_saved_definition",
  });
  expect(input.request).not.toHaveBeenCalled();
});

it("resumes a pinless draft on the bundled fallback when its saved instrumentVersion matches", async () => {
  const input = {
    accountId,
    projectId,
    envelope: { instrumentId: "WHO_2022_VA", instrumentVersion: baseInstrument.version, data: { answer: "kept" } },
    request: jest.fn(),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
    bundledOriginal: { instrument: baseInstrument, instrumentVersion: baseInstrument.version, extensions: [] },
  };
  const result = await resolveSavedEnvelopeDefinition(input);
  expect(result).toMatchObject({ provenance: "bundled-original", pin: null });
  expect(result.instrument.version).toBe(baseInstrument.version);
  expect(input.request).not.toHaveBeenCalled();
  expect(input.cache.get).not.toHaveBeenCalled();
});

it("still rejects a pinless draft whose saved instrumentVersion is not the bundled one", async () => {
  const input = {
    accountId,
    projectId,
    envelope: { instrumentId: "WHO_2022_VA", instrumentVersion: "unknown-old", data: { answer: "kept" } },
    request: jest.fn(),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
    bundledOriginal: { instrument: baseInstrument, instrumentVersion: baseInstrument.version, extensions: [] },
  };
  expect(baseInstrument.version).not.toBe("unknown-old");
  await expect(resolveSavedEnvelopeDefinition(input)).rejects.toMatchObject({ code: "unknown_saved_definition" });
  await expect(resolveSavedEnvelopeDefinition({ ...input, bundledOriginal: undefined, envelope: { ...input.envelope, instrumentVersion: baseInstrument.version } })).rejects.toMatchObject({
    code: "unknown_saved_definition",
  });
  // A pinless draft records no extensions, so an extension-bearing bundle would relabel it.
  await expect(resolveSavedEnvelopeDefinition({
    ...input,
    envelope: { ...input.envelope, instrumentVersion: baseInstrument.version },
    bundledOriginal: { ...input.bundledOriginal, extensions: ["geography"] },
  })).rejects.toMatchObject({ code: "unknown_saved_definition" });
  expect(input.request).not.toHaveBeenCalled();
});

it("adopts the current definition for a pinless draft the bundle cannot resume, and only then", async () => {
  const current = await verified(["geography"]);
  const adopted = { instrument: baseInstrument, provenance: "served" as const, pin: readDefinitionPin({
    instrumentVersion: version, definitionSha256: current.identity.sha256, definitionExtensions: ["geography"],
  }) };
  const adoptCurrentDefinition = jest.fn().mockResolvedValue(adopted);
  // The staging case: an earlier build saved the bundle's version from an extension-bearing bundle, no pin.
  const input = {
    accountId,
    projectId,
    envelope: { instrumentId: "va_who_2022", instrumentVersion: "2026081401", data: { Id10007: "kept", gone_question: "kept" } },
    request: jest.fn(),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
    bundledOriginal: { instrument: baseInstrument, instrumentVersion: "2026081401", extensions: ["geography"] },
    adoptCurrentDefinition,
  };
  await expect(resolveSavedEnvelopeDefinition(input)).resolves.toBe(adopted);
  await expect(resolveSavedEnvelopeDefinition({ ...input, envelope: { ...input.envelope, instrumentVersion: "2025010101" } })).resolves.toBe(adopted);
  expect(adoptCurrentDefinition).toHaveBeenCalledTimes(2);
  // The envelope is never rewritten here; the draft store keeps its answers.
  expect(input.envelope.data).toEqual({ Id10007: "kept", gone_question: "kept" });

  adoptCurrentDefinition.mockClear();
  // A bundle that resumes the draft exactly still wins.
  await expect(resolveSavedEnvelopeDefinition({ ...input, bundledOriginal: { ...input.bundledOriginal, extensions: [] } }))
    .resolves.toMatchObject({ provenance: "bundled-original", pin: null });
  // An unsupported instrument or a missing version is never moved to this form.
  await expect(resolveSavedEnvelopeDefinition({ ...input, envelope: { ...input.envelope, instrumentId: "OTHER_VA" } }))
    .rejects.toMatchObject({ code: "unknown_saved_definition" });
  await expect(resolveSavedEnvelopeDefinition({ ...input, envelope: { ...input.envelope, instrumentVersion: " " } }))
    .rejects.toMatchObject({ code: "unknown_saved_definition" });
  expect(adoptCurrentDefinition).not.toHaveBeenCalled();
  expect(input.request).not.toHaveBeenCalled();
});

it("refuses a pinless revision the bundle cannot resume, since a revision passes no adoptCurrentDefinition", async () => {
  // Same mismatch as the adopting draft above; callers pass adoptCurrentDefinition: undefined for a revision.
  await expect(resolveSavedEnvelopeDefinition({
    accountId,
    projectId,
    envelope: { instrumentId: "va_who_2022", instrumentVersion: "2025010101", data: { Id10007: "kept" } },
    request: jest.fn(),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
    bundledOriginal: { instrument: baseInstrument, instrumentVersion: "2026081401", extensions: ["geography"] },
    adoptCurrentDefinition: undefined,
  })).rejects.toMatchObject({ code: "unknown_saved_definition" });
});

it("does not adopt the current definition for a pinned draft whose exact form is unavailable", async () => {
  const value = await verified(["geography"]);
  const adoptCurrentDefinition = jest.fn();
  await expect(resolveSavedEnvelopeDefinition({
    accountId,
    projectId,
    envelope: {
      instrumentId: "WHO_2022_VA",
      instrumentVersion: version,
      definitionSha256: value.identity.sha256,
      definitionExtensions: ["geography"],
      data: {},
    },
    request: jest.fn().mockResolvedValue({ status: 404, body: null, headers: { etag: null, definitionSha256: null, contentEncoding: null } }),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
    adoptCurrentDefinition,
  })).rejects.toBeInstanceOf(FormDefinitionHistoryError);
  expect(adoptCurrentDefinition).not.toHaveBeenCalled();
});

it("accepts va_who_2022 instrumentId and matches tag-filtered extensions from form-options", async () => {
  const value = await verified(["abha", "death_summary", "medical_records", "social_autopsy"]);
  const input = {
    ...newInput(value, async () => response(value)),
    options: {
      instrumentVersion: version,
      definitionSha256: value.identity.sha256,
      extensions: [
        "digitva_core",
        "doris_support_whova_2022",
        "intake_screen",
        "geography",
        "abha",
        "death_summary",
        "medical_records",
        "social_autopsy",
      ],
    },
  };
  const resolvedNew = await resolveNewInterviewDefinition(input);
  expect(resolvedNew).toMatchObject({
    provenance: "served",
    pin: {
      instrumentVersion: version,
      definitionSha256: value.identity.sha256,
      definitionExtensions: ["abha", "death_summary", "medical_records", "social_autopsy"],
    },
  });

  const saved = await resolveSavedEnvelopeDefinition({
    accountId,
    projectId,
    envelope: {
      instrumentId: "va_who_2022",
      instrumentVersion: version,
      definitionSha256: value.identity.sha256,
      definitionExtensions: ["abha", "death_summary", "medical_records", "social_autopsy"],
      data: {},
    },
    request: jest.fn(async () => response(value)),
    cache: cache(),
    narrationLanguageCodes: ["hindi"],
    bundledLegacyDefinitions: [],
  });
  expect(saved).toMatchObject({ provenance: "served" });
});

it("offers the project's narration languages on Interview language on the served and bundled paths (digitva-te2a)", async () => {
  const value = await verified();
  const languages = [{ code: "english", label: "English" }, { code: "hindi", label: "Hindi" }];
  const served = await resolveNewInterviewDefinition({ ...newInput(value, async () => response(value)), interviewLanguages: languages });
  const choices = (instrument: { questions: Array<{ name: string; choices?: Array<{ value: string }> }> }) =>
    instrument.questions.find((question) => question.name === "language")?.choices?.map((choice) => choice.value);
  expect(choices(served.instrument)).toEqual(["en", "hindi"]);
  const bundled = await resolveNewInterviewDefinition({
    ...newInput(value, async () => { throw new TypeError("offline"); }),
    canUseBundledFallback: jest.fn().mockResolvedValue(true),
    interviewLanguages: languages,
  });
  expect(bundled.provenance).toBe("bundled-original");
  expect(choices(bundled.instrument)).toEqual(["en", "hindi"]);
});
