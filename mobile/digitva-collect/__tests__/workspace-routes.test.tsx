import React from "react";
import { act, create, type ReactTestRenderer } from "react-test-renderer";

import type { ClientBootstrap } from "../src/client/api";

let mockRouteParams: Record<string, string> = {};
let mockAppBootstrap: ClientBootstrap;
let mockLoadedSession: { authenticated: boolean; bootstrap?: ClientBootstrap };
const mockRouter = { push: jest.fn(), replace: jest.fn(), setParams: jest.fn() };
const mockReload = jest.fn(async () => undefined);

function bootstrap(userId: string, roles: string[], isAdmin = false): ClientBootstrap {
  return {
    user: { user_id: userId, name: "Worker" },
    csrf: { header: "X-CSRFToken", token: "csrf" },
    access: { user: { user_id: userId, name: "Worker" }, roles, is_admin: isAdmin,
      demo_coding: { available: isAdmin, project_ids: ["P1"] }, projects: [] },
    capabilities: { intake: false, registerDeath: false, registeredDeaths: false, coding: roles.includes("coder"), reviewing: roles.includes("reviewer"), supervision: roles.includes("interview_supervisor") || roles.includes("data_manager") },
    links: { login: "/login", logout: "/logout", intakeCases: "/api/v1/intake/cases", intakeDrafts: "/api/v1/intake/drafts" },
  } as ClientBootstrap;
}

jest.mock("expo-router", () => ({
  useLocalSearchParams: () => mockRouteParams,
  useRouter: () => mockRouter,
  usePathname: () => "/coding",
}));
jest.mock("../src/AppState", () => ({ useAppState: () => ({ bootstrap: mockAppBootstrap, reload: mockReload }) }));
jest.mock("../src/client/session", () => ({ loadBrowserSession: () => Promise.resolve(mockLoadedSession) }));
jest.mock("../src/i18n", () => ({ t: (key: string) => key }));
jest.mock("../src/ui", () => {
  const ReactActual = jest.requireActual("react") as typeof React;
  return {
    Button: ({ label, onPress }: { label: string; onPress?: () => void }) => ReactActual.createElement("button", { label, onPress }),
    useUiStyles: () => ({ error: {}, muted: {}, text: {}, headline: {}, card: {} }),
  };
});
jest.mock("../src/web/common", () => {
  const ReactActual = jest.requireActual("react") as typeof React;
  return {
    LoginLanding: () => ReactActual.createElement("login-landing"),
    WebShell: ({ children }: { children: React.ReactNode }) => ReactActual.createElement("web-shell", null, children),
    browserErrorText: () => "session-error",
  };
});
jest.mock("../src/workspace/QueueScreen", () => {
  const ReactActual = jest.requireActual("react") as typeof React;
  return { QueueScreen: ({ mode, onViewChange, api, onOpen, Shell, accessProjects }: Record<string, unknown>) => ReactActual.createElement("queue-screen", { mode, onViewChange, api, onOpen, Shell, accessProjects }) };
});
jest.mock("../src/workspace/CaseWorkspaceScreen", () => {
  const ReactActual = jest.requireActual("react") as typeof React;
  return { CaseWorkspaceScreen: ({ identity, onExit }: { identity: { vaSid: string; mode: string }; onExit: () => void }) => ReactActual.createElement("case-workspace", { ...identity, onExit }) };
});
jest.mock("../src/workspace/doris/DorisPanel", () => ({ DorisPanel: () => null }));
const mockTransport = jest.fn(async (_path: string, _init?: unknown) => ({}));
jest.mock("../src/workspace/transport.web", () => ({ createWebWorkspaceTransport: () => mockTransport }));

import WorkspaceScreen, { CodingScreen, ReviewingScreen, TrainingCodingScreen, TrainingReviewScreen } from "../src/web/WorkspaceScreen";

async function render(element: React.ReactElement) {
  let renderer!: ReactTestRenderer;
  await act(async () => {
    renderer = create(element);
    await Promise.resolve();
    await Promise.resolve();
  });
  return renderer;
}

describe("browser workspace routes", () => {
  beforeEach(() => {
    jest.clearAllMocks();
    mockRouteParams = {};
    mockAppBootstrap = bootstrap("current-user", []);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
  });

  test("allows server-authorized read-only viewing for a reporter without coder roles", async () => {
    mockRouteParams = { mode: "view", vaSid: "authorized-sid" };
    const renderer = await render(<WorkspaceScreen />);
    const view = renderer.root.findByType("case-workspace" as never);
    expect(view.props).toMatchObject({ mode: "view", vaSid: "authorized-sid" });
    expect(renderer.root.findAllByType("queue-screen" as never)).toHaveLength(0);
    await act(async () => { renderer.unmount(); });
  });

  test("drops queue params that a case URL inherited", async () => {
    mockAppBootstrap = bootstrap("current-user", ["coder"]);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    mockRouteParams = { vaSid: "sid-1", mode: "coding", project: "SADEMO", tab: "history", offset: "50" };
    const renderer = await render(<WorkspaceScreen />);
    expect(mockRouter.replace).toHaveBeenCalledWith({ pathname: "/workspace", params: { vaSid: "sid-1", mode: "coding" } });
    await act(async () => { renderer.unmount(); });
  });

  test("the queue gets the access summary's projects for its Site and unit filter", async () => {
    mockAppBootstrap = bootstrap("current-user", ["coder"]);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    mockRouteParams = {};
    const renderer = await render(<WorkspaceScreen forcedMode="coding" />);
    expect(renderer.root.findByType("queue-screen" as never).props.accessProjects).toBe(mockAppBootstrap.access!.projects);
    await act(async () => { renderer.unmount(); });
  });

  test("writes queue params only while the URL names a queue, never onto a case URL", async () => {
    mockAppBootstrap = bootstrap("current-user", ["coder"]);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    const renderer = await render(<CodingScreen />);
    const report = renderer.root.findByType("queue-screen" as never).props.onViewChange;
    const view = { projectId: "SADEMO", showHistory: true, offset: 0 };
    Object.defineProperty(window, "location", { configurable: true, value: { search: "" } });
    report(view);
    expect(mockRouter.setParams).toHaveBeenCalledWith({ project: "SADEMO", tab: "history", offset: undefined });
    mockRouter.setParams.mockClear();
    Object.defineProperty(window, "location", { configurable: true, value: { search: "?vaSid=sid-1&mode=coding" } });
    report(view); // a late report from the queue that was just left
    expect(mockRouter.setParams).not.toHaveBeenCalled();
    await act(async () => { renderer.unmount(); });
  });

  test("a project change pushes a history entry; the first settle, even off a stale project, replaces", async () => {
    mockAppBootstrap = bootstrap("current-user", ["coder"]);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    const renderer = await render(<CodingScreen />);
    const report = renderer.root.findByType("queue-screen" as never).props.onViewChange;
    mockRouter.push.mockClear();
    mockRouter.setParams.mockClear();
    Object.defineProperty(window, "location", { configurable: true, value: { search: "?project=GONE" } });
    report({ showHistory: false, offset: 0 });
    expect(mockRouter.setParams).toHaveBeenCalledWith({ project: "all", tab: undefined, offset: undefined });
    expect(mockRouter.push).not.toHaveBeenCalled();
    Object.defineProperty(window, "location", { configurable: true, value: { search: "?project=all" } });
    report({ projectId: "SADEMO", showHistory: false, offset: 0 });
    expect(mockRouter.push).toHaveBeenCalledWith({ pathname: "/coding", params: { project: "SADEMO" } });
    await act(async () => { renderer.unmount(); });
  });

  test("after the queue remounts (back from a case) the first settle replaces again", async () => {
    mockAppBootstrap = bootstrap("current-user", ["coder"]);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    const renderer = await render(<CodingScreen />);
    const settleQueue = (search: string, view: object) => {
      Object.defineProperty(window, "location", { configurable: true, value: { search } });
      renderer.root.findByType("queue-screen" as never).props.onViewChange(view);
    };
    settleQueue("?project=all", { projectId: "SADEMO", showHistory: false, offset: 0 });
    mockRouter.push.mockClear();
    mockRouter.setParams.mockClear();
    settleQueue("?project=all", { projectId: "OTHER", showHistory: false, offset: 0 });
    expect(mockRouter.push).toHaveBeenCalledTimes(1);

    mockRouteParams = { vaSid: "sid-1", mode: "coding" };
    await act(async () => { renderer.update(<CodingScreen />); });
    expect(renderer.root.findAllByType("queue-screen" as never)).toHaveLength(0);
    mockRouteParams = {};
    await act(async () => { renderer.update(<CodingScreen />); });

    mockRouter.push.mockClear();
    mockRouter.setParams.mockClear();
    settleQueue("?project=all", { projectId: "SADEMO", showHistory: false, offset: 0 });
    expect(mockRouter.push).not.toHaveBeenCalled();
    expect(mockRouter.setParams).toHaveBeenCalled();
    await act(async () => { renderer.unmount(); });
  });

  test("does not infer coding access from admin or demo-coding availability", async () => {
    mockAppBootstrap = bootstrap("current-user", ["admin"], true);
    mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    const renderer = await render(<CodingScreen />);
    expect(JSON.stringify(renderer.toJSON())).toContain("serverForbidden");
    expect(renderer.root.findAllByType("queue-screen" as never)).toHaveLength(0);
    await act(async () => { renderer.unmount(); });
  });

  test("does not open a route when the fresh browser session belongs to another user", async () => {
    mockRouteParams = { mode: "view", vaSid: "sensitive-sid" };
    mockLoadedSession = { authenticated: true, bootstrap: bootstrap("different-user", []) };
    const renderer = await render(<WorkspaceScreen />);
    expect(JSON.stringify(renderer.toJSON())).toContain("serverUnauthorized");
    expect(renderer.root.findAllByType("case-workspace" as never)).toHaveLength(0);
    expect(mockReload).toHaveBeenCalled();
    await act(async () => { renderer.unmount(); });
  });

  describe("the Training menu's queues", () => {
    /** A trainee: no real role, a training participation. */
    const trainee = (areas: string[], roles: string[] = []) => {
      const base = bootstrap("current-user", roles);
      mockAppBootstrap = { ...base, access: { ...base.access, training: { project_id: "TRN01", areas, pending: false, project: null } } } as ClientBootstrap;
      mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
    };
    const paths = () => mockTransport.mock.calls.map(([path]) => String(path));

    test("a trainee's coding queue asks the server for the training scope on every queue call", async () => {
      trainee(["coding"]);
      const renderer = await render(<TrainingCodingScreen />);
      const queue = renderer.root.findByType("queue-screen" as never).props;
      expect(queue.mode).toBe("coding");
      await queue.api.getCodingStats().catch(() => undefined);
      await queue.api.getCodingAvailable().catch(() => undefined);
      await queue.api.allocateCoding("sid-1").catch(() => undefined);
      expect(paths().filter((path) => /\/coding\/(stats|available|allocation)/.test(path))).toHaveLength(3);
      expect(paths().every((path) => /[?&]training=1(&|$)/.test(path))).toBe(true);
      queue.onOpen({ vaSid: "sid-1", mode: "coding" });
      expect(mockRouter.push).toHaveBeenCalledWith({ pathname: "/training/coding/case", params: { vaSid: "sid-1", mode: "coding" } });
      await act(async () => { renderer.unmount(); });
    });

    test("the normal queue never asks for it, even with training=1 in the URL, and a trainee has no normal queue", async () => {
      mockAppBootstrap = bootstrap("current-user", ["coder"]);
      mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
      mockRouteParams = { training: "1" };
      const renderer = await render(<CodingScreen />);
      const queue = renderer.root.findByType("queue-screen" as never).props;
      await queue.api.getCodingAvailable().catch(() => undefined);
      expect(paths()).toHaveLength(1);
      expect(paths()[0]).not.toContain("training");
      queue.onOpen({ vaSid: "sid-1", mode: "coding" });
      expect(mockRouter.push).toHaveBeenCalledWith({ pathname: "/workspace", params: { vaSid: "sid-1", mode: "coding" } });
      await act(async () => { renderer.unmount(); });

      trainee(["coding"]);
      const forbidden = await render(<CodingScreen />);
      expect(JSON.stringify(forbidden.toJSON())).toContain("serverForbidden");
      await act(async () => { forbidden.unmount(); });
    });

    test("a real coder without a participation gets nothing from the training route", async () => {
      mockAppBootstrap = bootstrap("current-user", ["coder", "reviewer"]);
      mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
      for (const Screen of [TrainingCodingScreen, TrainingReviewScreen]) {
        const renderer = await render(<Screen />);
        expect(JSON.stringify(renderer.toJSON())).toContain("serverForbidden");
        expect(renderer.root.findAllByType("queue-screen" as never)).toHaveLength(0);
        await act(async () => { renderer.unmount(); });
      }
      trainee(["review"]);
      const wrongArea = await render(<TrainingCodingScreen />);
      expect(JSON.stringify(wrongArea.toJSON())).toContain("serverForbidden");
      await act(async () => { wrongArea.unmount(); });
      // A view request is gated by the route's area too (digitva-vif1l).
      mockRouteParams = { vaSid: "sid-5", mode: "view" };
      const wrongAreaView = await render(<TrainingCodingScreen />);
      expect(JSON.stringify(wrongAreaView.toJSON())).toContain("serverForbidden");
      expect(wrongAreaView.root.findAllByType("case-workspace" as never)).toHaveLength(0);
      await act(async () => { wrongAreaView.unmount(); });
    });

    test("the review queue and a case opened from Training go back to the Training menu", async () => {
      trainee(["review"]);
      const queue = await render(<TrainingReviewScreen />);
      const api = queue.root.findByType("queue-screen" as never).props.api;
      await api.getReviewerAvailable().catch(() => undefined);
      await api.allocateReviewer("sid-2").catch(() => undefined);
      expect(paths().every((path) => /[?&]training=1(&|$)/.test(path))).toBe(true);
      expect(paths()).toHaveLength(2);
      await act(async () => { queue.unmount(); });

      trainee(["coding", "review"]);
      mockRouteParams = { vaSid: "sid-3", mode: "reviewing" };
      const caseView = await render(<TrainingReviewScreen />);
      caseView.root.findByType("case-workspace" as never).props.onExit();
      expect(mockRouter.replace).toHaveBeenCalledWith("/training/reviewing");
      await act(async () => { caseView.unmount(); });
      expect(ReviewingScreen).toBeDefined();
    });

    test("View case from My coded cases opens read-only on the training route and goes back to the queue (digitva-vif1l)", async () => {
      trainee(["coding"]);
      const queue = await render(<TrainingCodingScreen />);
      queue.root.findByType("queue-screen" as never).props.onOpen({ vaSid: "sid-4", mode: "view" });
      expect(mockRouter.push).toHaveBeenCalledWith({ pathname: "/training/coding/case", params: { vaSid: "sid-4", mode: "view" } });
      await act(async () => { queue.unmount(); });

      mockRouteParams = { vaSid: "sid-4", mode: "view" };
      const caseView = await render(<TrainingCodingScreen />);
      const opened = caseView.root.findByType("case-workspace" as never).props;
      expect(opened).toMatchObject({ vaSid: "sid-4", mode: "view" });
      opened.onExit();
      expect(mockRouter.replace).toHaveBeenCalledWith("/training/coding");
      expect(mockRouter.replace).not.toHaveBeenCalledWith("/workspace");
      await act(async () => { caseView.unmount(); });

      // A view without a case is still the queue.
      mockRouteParams = { mode: "view" };
      const queueAgain = await render(<TrainingCodingScreen />);
      expect(queueAgain.root.findByType("queue-screen" as never).props.mode).toBe("coding");
      await act(async () => { queueAgain.unmount(); });

      // A coding open on the same route is still forced to coding.
      mockRouteParams = { vaSid: "sid-4", mode: "coding" };
      const coding = await render(<TrainingCodingScreen />);
      expect(coding.root.findByType("case-workspace" as never).props.mode).toBe("coding");
      await act(async () => { coding.unmount(); });
    });

    test("the home sends a trainee with Start pending to /training once", async () => {
      const base = bootstrap("current-user", []);
      mockAppBootstrap = { ...base, access: { ...base.access, training: { project_id: "TRN01", areas: ["coding"], pending: true, project: null } } } as ClientBootstrap;
      mockLoadedSession = { authenticated: true, bootstrap: mockAppBootstrap };
      mockTransport.mockResolvedValue({ roles: [], blocks: {} });
      const store = new Map<string, string>();
      Object.defineProperty(globalThis, "sessionStorage", {
        configurable: true,
        value: { getItem: (key: string) => store.get(key) ?? null, setItem: (key: string, value: string) => void store.set(key, value) },
      });
      const first = await render(<WorkspaceScreen />);
      expect(mockRouter.replace).toHaveBeenCalledWith("/training");
      await act(async () => { first.unmount(); });
      mockRouter.replace.mockClear();
      const second = await render(<WorkspaceScreen />);
      expect(mockRouter.replace).not.toHaveBeenCalledWith("/training");
      await act(async () => { second.unmount(); });
      delete (globalThis as { sessionStorage?: unknown }).sessionStorage;
      mockTransport.mockResolvedValue({});
    });
  });
});
