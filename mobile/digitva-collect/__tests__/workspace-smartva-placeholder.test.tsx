/** digitva-k0fty: on the web coding page the SmartVA card shows the status and Run SmartVA until the result arrives. */
import React from "react";
import { act, create } from "react-test-renderer";
import { AppState, Platform } from "react-native";

import { CaseWorkspaceScreen } from "../src/workspace/CaseWorkspaceScreen";
import type { WorkspaceApi } from "../src/workspace/api";

jest.mock("../src/workspace/WorkspaceLayout", () => ({ WorkspaceLayout: (props: any) => props.children ?? null }));
jest.mock("../src/workspace/CategoryPanel", () => ({ CategoryPanel: () => null, CategoryValue: () => null }));
jest.mock("../src/workspace/PrivateNotePanel", () => ({ PrivateNotePanel: () => null }));
jest.mock("../src/workspace/QualityPanels", () => ({ QualityPanels: () => null }));
jest.mock("../src/web/ContextualHelp", () => ({ ContextualHelpBanner: () => null }));
jest.mock("../src/workspace/SmartvaStatusPanel", () => {
  const React = require("react");
  return { SmartvaStatusPanel: (props: any) => React.createElement("smartva-status", props) };
});
jest.mock("../src/workspace/SmartVaReference", () => {
  const React = require("react");
  return { SmartVaReference: (props: any) => React.createElement("smartva-reference", props) };
});
jest.mock("../src/ui", () => {
  const { Text, View } = require("react-native");
  const React = require("react");
  return {
    Button: () => null,
    Screen: ({ children }: any) => React.createElement(View, null, children),
    errorText: () => "error",
    useUiStyles: () => new Proxy({}, { get: () => undefined }),
    Text,
  };
});

const cod = { code: "vacodassessment", label: "COD", nav_label: "COD", render_mode: "workflow_panel" };
function payload(projectMode: string, smartva: unknown, status: string, step = "final") {
  return {
    case: { va_sid: "sid-1", instance_name: "Case", form_type_code: "VA", project_mode: projectMode, icd_classification: "icd11", workflow_state: "coding_in_progress", narrative_qa_enabled: false, social_autopsy_enabled: false },
    categories: [{ code: "a", label: "A", nav_label: "A", render_mode: "default" }, cod],
    default_category: "a", step, blocked_by: [],
    assessments: { initial: null, initial_prefill: null, final: null, not_codeable: null, reviewer_initial: null, reviewer_final: null },
    smartva, smartva_status: status, smartva_can_run: true,
    other_conditions_options: [], doris: null, narrative_qa: null, social_autopsy: null,
  };
}

const originalOs = Platform.OS;
beforeEach(() => { AppState.currentState = "active"; Object.defineProperty(Platform, "OS", { value: "web", configurable: true }); });
afterEach(() => { Object.defineProperty(Platform, "OS", { value: originalOs, configurable: true }); });

async function mount(served: () => unknown) {
  const api = {
    getWorkspace: jest.fn(async () => served()),
    getCategory: jest.fn(async (_sid: string, code: string) => ({ code, label: code, render_mode: "default", summary_items: [], subcategories: [] })),
    getNote: jest.fn(async () => ({ va_sid: "sid-1", content: null, updated_at: null })),
    getSmartvaStatus: jest.fn(async () => ({ va_sid: "sid-1", status: "running", can_run: true })),
    runSmartva: jest.fn(async () => ({ va_sid: "sid-1", status: "queued" })),
  } as unknown as WorkspaceApi;
  let tree!: ReturnType<typeof create>;
  await act(async () => {
    tree = create(<CaseWorkspaceScreen identity={{ vaSid: "sid-1", mode: "coding" }} api={api} onExit={jest.fn()} section="vacodassessment"
      renderDoris={() => null} />);
    for (let i = 0; i < 6; i += 1) await Promise.resolve();
  });
  return tree;
}

const placeholders = (tree: ReturnType<typeof create>) => tree.root.findAll((n) => (n.type as unknown) === "smartva-status" && n.props.placeholder === true);
const references = (tree: ReturnType<typeof create>) => tree.root.findAll((n) => (n.type as unknown) === "smartva-reference");

test("with no result the SmartVA card holds the status and Run SmartVA; a result replaces it", async () => {
  let served: unknown = payload("unmasked_doris", null, "not_requested");
  const tree = await mount(() => served);
  expect(placeholders(tree)).toHaveLength(1);
  expect(placeholders(tree)[0].props.lifecycle).toBeDefined(); // the screen's polling, which reloads on completion
  expect(references(tree)).toHaveLength(0);

  served = payload("unmasked_doris", { causes: [] }, "done");
  await act(async () => { await placeholders(tree)[0].props.onChanged(); for (let i = 0; i < 6; i += 1) await Promise.resolve(); });
  expect(references(tree)).toHaveLength(1);
  expect(placeholders(tree)).toHaveLength(0);
  await act(async () => tree.unmount());
});

test.each(["masked_doris", "masked_simple"])("%s keeps the blind Step 1 free of a SmartVA card", async (mode) => {
  const unmasked = await mount(() => payload(mode.replace("masked", "unmasked"), null, "not_requested", "initial"));
  expect(placeholders(unmasked)).toHaveLength(1);
  await act(async () => unmasked.unmount());
  const masked = await mount(() => payload(mode, null, "not_requested", "initial"));
  expect(placeholders(masked)).toHaveLength(0);
  await act(async () => masked.unmount());
});
