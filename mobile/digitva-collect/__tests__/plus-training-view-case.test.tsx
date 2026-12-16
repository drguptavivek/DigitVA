/** digitva-vif1l: on Collect Plus, View case from the training My coded cases opens the case read-only. */
import React from "react";
import { act, create } from "react-test-renderer";

let mockParams: Record<string, string> = {};
jest.mock("expo-router", () => ({
  Redirect: () => null,
  useLocalSearchParams: () => mockParams,
  useRouter: () => ({ push: jest.fn(), replace: jest.fn(), dismissTo: jest.fn(), dismissAll: jest.fn(), canDismiss: () => false }),
  useFocusEffect: () => undefined,
}));
jest.mock("../src/AppState", () => ({
  useAppState: () => ({ accounts: [{ user_id: "trainee-1", training_coding_access: true, server: "https://va.example" }] }),
}));
jest.mock("../src/appVariant", () => ({ isPlusVariant: () => true }));
jest.mock("../src/codingCapabilities", () => ({ canUseOfflineCoding: () => false }));
jest.mock("../src/interviewerDb", () => ({ isUnlocked: () => true, openInterviewerDb: jest.fn() }));
jest.mock("../src/auth", () => ({ loadActiveSlot: jest.fn(), loadDevice: jest.fn(), accessSummaryForDisplay: jest.fn(async () => null) }));
jest.mock("../src/icd11DorisPreference", () => ({
  isIcd11DorisEnabled: async () => true,
  useIcd11DorisPreference: () => ({ ready: true, answered: true, enabled: true }),
}));
jest.mock("../src/codingHistoryCache.native", () => ({ createNativeCodingHistoryCache: jest.fn() }));
jest.mock("../src/workspace/media/AttachmentMedia.native", () => ({ AttachmentMedia: () => null }));
jest.mock("../src/workspace/doris/DorisPanel", () => ({ DorisPanel: () => null }));
jest.mock("../src/workspace/QueueScreen", () => ({ QueueScreen: () => null }));
jest.mock("../src/workspace/transport.native", () => ({ createNativeWorkspaceTransport: () => jest.fn() }));
jest.mock("../src/workspace/CaseWorkspaceScreen", () => {
  const ReactActual = jest.requireActual("react") as typeof React;
  return { CaseWorkspaceScreen: ({ identity }: { identity: { vaSid: string; mode: string } }) => ReactActual.createElement("case-workspace", identity) };
});

import { PlusTrainingCoding } from "../src/nativeRoutes/plusWorkspace";

async function openedMode(params: Record<string, string>) {
  mockParams = { userId: "trainee-1", ...params };
  let tree!: ReturnType<typeof create>;
  await act(async () => { tree = create(<PlusTrainingCoding />); });
  const found = tree.root.findAllByType("case-workspace" as never).map((node) => node.props.mode);
  await act(async () => tree.unmount());
  return found;
}

describe("Plus training case route", () => {
  it("opens a view request read-only and a coding request in coding", async () => {
    expect(await openedMode({ vaSid: "sid-1", mode: "view" })).toEqual(["view"]);
    expect(await openedMode({ vaSid: "sid-1", mode: "coding" })).toEqual(["coding"]);
    expect(await openedMode({ vaSid: "sid-1" })).toEqual(["coding"]);
  });
});
