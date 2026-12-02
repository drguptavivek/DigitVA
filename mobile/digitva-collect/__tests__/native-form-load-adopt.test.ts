import { createWhoVa2022Instrument } from "@drguptavivek/who-2022-va";

// Loader-level check of digitva-xokm: a native resume of a pinless draft whose form cannot be recovered moves to
// the current form (`adopted`), like web, and never rewrites the stored envelope on open.

const mockCurrent = { instrument: { id: "WHO_2022_VA", version: "current-v1", sections: [{ name: "interviewer" }] }, provenance: "served", pin: null };
const mockResolveNew = jest.fn(async () => mockCurrent);
const mockCreateBeforeQuestionnaire = jest.fn(async () => true);

jest.mock("../src/auth", () => ({ authedRawRequest: jest.fn(), trainingProjectFor: jest.fn(() => "training") }));
jest.mock("../src/cases", () => ({
  getCase: jest.fn(), getRegistration: jest.fn(), joinResidence: jest.fn(), prefillFromRegistration: jest.fn(),
  resolveDraftHost: jest.fn(async () => ({ projectId: "P1", siteId: "S1", binding: { projectId: "P1" } })),
}));
jest.mock("../src/deathWorkflow", () => ({ canStartDeathInterview: jest.fn() }));
jest.mock("../src/drafts", () => ({
  getDraftRow: jest.fn(), getMeta: jest.fn(), setMeta: jest.fn(async () => undefined),
  createDraftStore: jest.fn(() => ({ createBeforeQuestionnaire: mockCreateBeforeQuestionnaire })),
}));
jest.mock("../src/draftSync", () => ({ reconcileCaseDraft: jest.fn() }));
jest.mock("../src/formDefinitionCache", () => ({
  createNativeDefinitionCache: jest.fn(() => ({ initialize: jest.fn(async () => undefined), get: jest.fn(), put: jest.fn() })),
}));
jest.mock("../src/formDefinitionRuntime", () => ({
  ...jest.requireActual("../src/formDefinitionRuntime"),
  resolveNewInterviewDefinition: (...args: unknown[]) => (mockResolveNew as (...a: unknown[]) => unknown)(...args),
}));
jest.mock("../src/i18n", () => ({
  isLocaleCode: jest.fn(() => true), questionnaireDefault: jest.fn(() => "en"), t: jest.fn((key: string) => key),
}));
jest.mock("../src/interviewerRecall", () => ({ RECALL_META_KEY: "recall" }));
jest.mock("../src/offlineProfile", () => ({
  getOfflineProfile: jest.fn(async () => null), profileInterviewerAnswers: jest.fn(() => ({})),
  standaloneProfileMissing: jest.fn(), standalonePrefill: jest.fn(),
}));
jest.mock("../src/offlineProfileForm", () => ({ standaloneProfileMissingText: jest.fn() }));
jest.mock("../src/smartva/options", () => ({
  isSmartVaOptionsSnapshot: jest.fn(), projectSmartVaSnapshot: jest.fn(), standaloneSmartVaSnapshot: jest.fn(),
}));
jest.mock("../src/standalone/config", () => ({ STANDALONE_DEFAULT_EXTENSIONS: [] }));
jest.mock("../src/standalone/project", () => ({
  STANDALONE_SITE_ID: "standalone", standaloneDefinition: jest.fn(), standaloneDraftMismatch: jest.fn(),
  standaloneProject: jest.fn(), standaloneProjectId: jest.fn(),
}));
jest.mock("../src/training", () => ({ scopeFor: jest.fn(() => "scope") }));
jest.mock("../src/sync", () => ({
  canUseBundledFallbackForProject: jest.fn(async () => false),
  draftSyncDefaults: jest.fn(),
  fetchCaseDetail: jest.fn(),
  getCachedReferenceData: jest.fn(),
  markProjectDefinitionServed: jest.fn(),
  startsDirectly: jest.fn(() => false),
  targetsFrom: jest.fn(() => []),
}));

import { loadProjectDraft, type FormLoadContext } from "../src/interview/nativeFormLoad";

const draftId = "11111111-1111-4111-8111-111111111111";
const config = { projectId: "P1", locale: "en", enabledExtensions: [] as string[], instrumentCode: "WHO_2022_VA" };

function setup(envelope: Record<string, unknown>) {
  const stored = JSON.stringify(envelope);
  const db = { getFirstAsync: jest.fn(async () => ({ envelope: stored })), runAsync: jest.fn(), execAsync: jest.fn() };
  const drafts = jest.requireMock("../src/drafts");
  drafts.getDraftRow.mockResolvedValue({
    id: draftId, project_id: "P1", site_id: "S1", org_unit_id: null, completed: 0, updated_at: "2026-11-30T09:27:00.000Z",
    death_id: null, unique_id: null, client_death_id: null, server_draft_id: null, base_updated_at: null,
    draft_sync_dirty: 0, draft_sync_blocked: 0,
  });
  drafts.getMeta.mockImplementation(async (_db: unknown, key: string) => (key === `draft-config:${draftId}` ? config : undefined));
  jest.requireMock("../src/sync").getCachedReferenceData.mockResolvedValue({
    bootstrap: { user: { user_id: "u1", name: "Interviewer" } },
    projects: [{
      project: {
        project_id: "P1",
        form_options: {
          instrument_version: "current-v1", definition_sha256: "a".repeat(64), enabled_extensions: [],
          narration_languages: [{ code: "hindi", label: "Hindi" }], available_locales: ["en"], default_locale: "en",
        },
      },
      units: [],
    }],
  });
  const setLoaded = jest.fn();
  const context = {
    db, account: { user_id: "u1" }, draftId, params: { projectId: "P1", siteId: "S1", draftId }, lockVersion: 1,
    router: { back: jest.fn(), replace: jest.fn() }, setLoaded, setLocale: jest.fn(), setTrainingDraft: jest.fn(),
    isCurrent: () => true, block: jest.fn(),
  } as unknown as FormLoadContext;
  return { db, context, setLoaded, stored };
}

beforeEach(() => mockResolveNew.mockClear());

it("adopts the current form for a pinless draft whose version does not match the bundle, leaving the envelope alone", async () => {
  const { db, context, setLoaded, stored } = setup({
    instrumentId: "WHO_2022_VA", instrumentVersion: "old-v0", data: { Id10007: "kept" },
  });
  await loadProjectDraft(context);
  expect(mockResolveNew).toHaveBeenCalledTimes(1);
  expect(setLoaded).toHaveBeenCalledWith(expect.objectContaining({ adopted: true, definition: mockCurrent }));
  // Opening never rewrites the stored draft: no write to the drafts table, the row reads back unchanged.
  expect(db.runAsync).not.toHaveBeenCalled();
  expect((await db.getFirstAsync()).envelope).toBe(stored);
});

it("resumes a pinless draft that matches the bundle on the bundle, not adopted", async () => {
  const { context, setLoaded } = setup({
    instrumentId: "WHO_2022_VA", instrumentVersion: createWhoVa2022Instrument([]).version, data: { Id10007: "kept" },
  });
  await loadProjectDraft(context);
  expect(mockResolveNew).not.toHaveBeenCalled();
  expect(setLoaded).toHaveBeenCalledTimes(1);
  const loaded = setLoaded.mock.calls[0][0];
  expect(loaded.definition).toMatchObject({ provenance: "bundled-original", pin: null });
  expect(loaded.adopted).toBeFalsy();
});

it.each([
  { label: "direct start", route: {}, binding: {} },
  { label: "cached registered case offline", route: { deathId: "case" }, binding: { deathId: "case" } },
  { label: "pending local death registration", route: { clientDeathId: "registration" }, binding: { clientDeathId: "registration" } },
])("creates an empty draft before opening consent for $label", async ({ route, binding }) => {
  const { context, setLoaded } = setup({});
  context.params = { ...context.params, ...route };
  const drafts = jest.requireMock("../src/drafts");
  drafts.getDraftRow.mockResolvedValue(null);
  drafts.getMeta.mockResolvedValue(undefined);
  const reference = jest.requireMock("../src/sync");
  reference.startsDirectly.mockReturnValue(true);
  reference.targetsFrom.mockReturnValue([{ siteId: "S1" }]);
  reference.fetchCaseDetail.mockRejectedValue(new TypeError("Network request failed"));
  const cases = jest.requireMock("../src/cases");
  cases.getCase.mockResolvedValue({ death_id: "case", project_id: "P1", state: "registered", prefill: { answers: { Id10007: "covered" } } });
  cases.getRegistration.mockResolvedValue({ client_death_id: "registration", project_id: "P1", state: "pending", fields: {} });
  cases.prefillFromRegistration.mockReturnValue({ answers: { Id10007: "covered" } });
  cases.resolveDraftHost.mockResolvedValue({ projectId: "P1", siteId: "S1", binding: { projectId: "P1", ...binding } });
  jest.requireMock("../src/deathWorkflow").canStartDeathInterview.mockImplementation((state: string) => state === "registered");
  mockCreateBeforeQuestionnaire.mockClear();

  await loadProjectDraft(context);

  expect(drafts.createDraftStore).toHaveBeenLastCalledWith(context.db, expect.objectContaining({
    binding: expect.objectContaining({ projectId: "P1", ...binding }),
  }));
  expect(mockCreateBeforeQuestionnaire).toHaveBeenCalledTimes(1);
  expect(mockCreateBeforeQuestionnaire).toHaveBeenCalledWith(expect.objectContaining({ id: draftId, data: {} }));
  expect(setLoaded).toHaveBeenCalledWith(expect.objectContaining({ hasStartedSection: false }));
  expect(mockCreateBeforeQuestionnaire.mock.invocationCallOrder[0]).toBeLessThan(setLoaded.mock.invocationCallOrder[0]);
});

it.each([
  { label: "a registered death", clientDeathId: null },
  { label: "an acknowledged offline registration", clientDeathId: "registration" },
])("reopens an untouched interview for $label and restores the case prefill", async ({ clientDeathId }) => {
  const { context, setLoaded } = setup({
    instrumentId: "WHO_2022_VA", instrumentVersion: createWhoVa2022Instrument([]).version,
    beforeQuestionnaire: true, currentSection: "interviewer", data: {},
  });
  context.params = { userId: "u1", projectId: "P1", draftId };
  const drafts = jest.requireMock("../src/drafts");
  const row = await drafts.getDraftRow();
  drafts.getDraftRow.mockResolvedValue({ ...row, death_id: "case", client_death_id: clientDeathId });
  const prefill = { answers: { Id10007: "covered" } };
  const cases = jest.requireMock("../src/cases");
  cases.getCase.mockResolvedValue({ death_id: "case", project_id: "P1", state: "registered", prefill });
  cases.getRegistration.mockResolvedValue(undefined);
  cases.resolveDraftHost.mockResolvedValue({ projectId: "P1", siteId: "S1", binding: { projectId: "P1", deathId: "case", clientDeathId } });
  jest.requireMock("../src/deathWorkflow").canStartDeathInterview.mockImplementation((state: string) => state === "registered");
  mockCreateBeforeQuestionnaire.mockClear();

  await loadProjectDraft(context);

  expect(cases.getCase).toHaveBeenCalledWith(context.db, "case");
  expect(context.router.back).not.toHaveBeenCalled();
  expect(setLoaded).toHaveBeenCalledWith(expect.objectContaining({ hasStartedSection: false, prefill }));
  expect(mockCreateBeforeQuestionnaire).not.toHaveBeenCalled();
});
