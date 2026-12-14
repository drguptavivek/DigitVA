import { navEntries } from "../src/web/navTabs";

type Fixture = { roles?: string[]; is_admin?: boolean; mentor?: { member?: boolean; admin_of?: string[] }; caps?: Record<string, boolean> };

const boot = ({ roles = [], is_admin = false, mentor, caps = {} }: Fixture) => ({
  access: { roles, is_admin, ...(mentor ? { account: { mentor } } : {}) },
  capabilities: { intake: false, registerDeath: false, registeredDeaths: false, supervision: false, ...caps },
}) as unknown as Parameters<typeof navEntries>[0];

/** Every destination of the new menu, the death list and form counted as one screen (it switches views in place). */
const reachable = (fixture: Fixture) => {
  const { primary, more } = navEntries(boot(fixture));
  return new Set([...primary, ...more].map((entry) => entry.route ?? entry.serverPath ?? entry.href));
};

/**
 * What each role reached before the owner's menu, written out by hand from the old sidebar (common.tsx), the old
 * header tabs (roleScreens) and the home screen's Admin console. Every user also had Organization,
 * Settings and Sign out. Statistics is listed for the oversight roles only (policy area-dashboard.md): interviewers,
 * coders, reviewers and death reporters follow their own work in their screens.
 */
const BEFORE: Array<[string, Fixture, string[]]> = [
  ["coder", { roles: ["coder"] }, ["/coding"]],
  ["coding tester", { roles: ["coding_tester"] }, ["/coding"]],
  ["reviewer", { roles: ["reviewer"] }, ["/reviewing"]],
  ["interviewer", { roles: ["interviewer"], caps: { intake: true } }, ["/collection"]],
  ["death reporter (register only)", { roles: ["death_reporter"], caps: { registerDeath: true } }, ["/death-registration"]],
  ["death reporter (my list only)", { roles: ["death_reporter"], caps: { registeredDeaths: true } }, ["/death-registration"]],
  ["interview supervisor", { roles: ["interview_supervisor"], caps: { supervision: true } }, ["/death-registration", "/statistics"]],
  ["data manager", { roles: ["data_manager"], caps: { supervision: true } }, ["/death-registration", "/statistics", "/users", "/mentor-view"]],
  ["mentor member", { mentor: { member: true } }, ["/mentoring", "/mentor-view"]],
  ["mentor institute admin", { mentor: { admin_of: ["I1"] } }, ["/mentoring", "/mentor-view"]],
  ["mentoring capability", { caps: { mentoring: true } }, ["/mentoring", "/mentor-view"]],
  ["platform admin", { is_admin: true }, ["/admin/", "/admin/translator-workbench", "/withdrawn-cases", "/users", "/statistics", "/mentor-view"]],
  ["admin role", { roles: ["admin"] }, ["/admin/", "/admin/translator-workbench", "/withdrawn-cases", "/users", "/statistics", "/mentor-view"]],
  ["project PI", { roles: ["project_pi"] }, ["/users", "/statistics"]],
  ["no role", {}, []],
];

test.each(BEFORE)("%s keeps every destination it had", (_name, fixture, had) => {
  const now = reachable(fixture);
  for (const route of [...had, "/organization", "/settings", "/"]) expect(now).toContain(route);
});

test.each(BEFORE)("%s gains nothing beyond its roles but Home", (_name, fixture, had) => {
  expect([...reachable(fixture)].sort()).toEqual([...had, "/organization", "/settings", "/"].sort());
});

test("Statistics shows for the oversight roles and admin, not for people who follow their own work", () => {
  for (const role of ["data_manager", "site_pi", "project_pi", "interview_supervisor", "collaborator", "collaborator_pii", "admin"]) {
    expect(reachable({ roles: [role] })).toContain("/statistics");
  }
  for (const role of ["coder", "coding_tester", "reviewer", "interviewer", "death_reporter"]) {
    expect(reachable({ roles: [role] })).not.toContain("/statistics");
  }
  expect(reachable({ roles: ["coder", "site_pi"] })).toContain("/statistics");
  expect(reachable({ is_admin: true })).toContain("/statistics");
  expect(reachable({})).not.toContain("/statistics");
  expect(reachable({ mentor: { member: true } })).not.toContain("/statistics");
  // Data management is reached from Home (its block and quick action), not from the menu; Settings is still there.
  for (const role of ["data_manager", "collaborator", "collaborator_pii", "admin", "coder"]) {
    expect(reachable({ roles: [role] })).toContain("/settings");
    expect(reachable({ roles: [role] })).not.toContain("/data");
    expect(reachable({ roles: [role] })).not.toContain("/vaindex");
  }
});

test("order: the owner's primary items, then More in the owner's order", () => {
  const all = boot({
    roles: ["coder", "reviewer", "data_manager", "interview_supervisor"],
    is_admin: true,
    mentor: { member: true },
    caps: { intake: true, registerDeath: true, registeredDeaths: true, supervision: true },
  });
  const { primary, more } = navEntries(all);
  expect(primary.map((entry) => entry.labelKey)).toEqual(["home", "navDeaths", "navVaInterview", "navVaCode", "navVaReview", "navStatistics"]);
  expect(more.map((entry) => entry.labelKey)).toEqual(["navOrg", "navUsers", "navSettings", "navMentoring", "navMentorView", "navWithdrawnCases", "navTranslations", "homeAdminConsole"]);
});

test("Deaths opens the deaths list for a user who interviews or reports deaths", () => {
  const deaths = (caps: Record<string, boolean>) => navEntries(boot({ caps })).primary.find((entry) => entry.key === "/death-registration");
  expect(deaths({ registerDeath: true, registeredDeaths: true })?.params).toEqual({ view: "mine" });
  expect(deaths({ registeredDeaths: true })?.params).toEqual({ view: "mine" });
  expect(deaths({ registerDeath: true, intake: true })?.params).toEqual({ view: "mine" });
  expect(deaths({ registerDeath: true })?.params).toBeUndefined();
  expect(deaths({})).toBeUndefined();
  // Supervision lives in the Deaths tab: no More entry, and a supervisor with no deaths of their own opens the preset.
  const supervisor = (caps: Record<string, boolean>) => navEntries(boot({ roles: ["interview_supervisor"], caps: { supervision: true, ...caps } })).primary.find((entry) => entry.key === "/death-registration");
  expect(supervisor({})?.params).toEqual({ view: "mine", preset: "supervision" });
  expect(supervisor({ intake: true })?.params).toEqual({ view: "mine" });
  const { more } = navEntries(boot({ roles: ["interview_supervisor"], caps: { supervision: true } }));
  expect(more.map((entry) => entry.route)).not.toContain("/supervision");
});

test("Translations shows under More for a translator or an administrator, once, and never for others", () => {
  const withLocales = (fixture: Fixture, locales: string[]) => {
    const value = boot(fixture) as unknown as { access: Record<string, unknown> };
    value.access.translator_locales = locales;
    return navEntries(value as unknown as Parameters<typeof navEntries>[0]).more;
  };
  const translator = withLocales({}, ["ta"]).find((entry) => entry.key === "/admin/translator-workbench");
  expect(translator).toMatchObject({ labelKey: "navTranslations", serverPath: "/admin/translator-workbench" });
  expect(withLocales({}, []).some((entry) => entry.key === "/admin/translator-workbench" || entry.key === "/admin/")).toBe(false);
  expect(reachable({ roles: ["coder"] })).not.toContain("/admin/");
  expect(reachable({ roles: ["coder"] })).not.toContain("/admin/translator-workbench");
  // An administrator sees Translations, then the one Admin console entry, with or without translator grants.
  for (const locales of [["ta"], []]) {
    const keys = withLocales({ is_admin: true }, locales).map((entry) => entry.key);
    expect(keys.filter((key) => key === "/admin/translator-workbench")).toHaveLength(1);
    expect(keys.filter((key) => key === "/admin/")).toHaveLength(1);
    expect(keys.indexOf("/admin/translator-workbench")).toBeLessThan(keys.indexOf("/admin/"));
  }
});
