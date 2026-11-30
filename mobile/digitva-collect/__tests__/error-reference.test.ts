import { ApiError, loggableCode, maskApiPath, requestJson } from "../src/api";
import { describeError } from "../src/errorLog";
import { AccountStoreCollisionError, AlreadyEnrolledError, NotInSlotError } from "../src/authErrors";
import en from "../src/strings/en.json";
import hi from "../src/strings/hi.json";
import { errorReference, errorText } from "../src/ui";

describe("maskApiPath", () => {
  it("drops query and masks id-like segments", () => {
    expect(maskApiPath("/api/v1/cases/123/detail?token=abc")).toBe("/api/v1/cases/:id/detail");
    expect(maskApiPath("/api/v1/drafts/3f2b8c1e-4d5a-4b6c-8d7e-9f0a1b2c3d4e/submit")).toBe("/api/v1/drafts/:id/submit");
    expect(maskApiPath("/api/v1/x/deadbeef01")).toBe("/api/v1/x/:id");
    expect(maskApiPath("/api/v1/me/access")).toBe("/api/v1/me/access");
  });

  it("masks every segment with a digit or over 24 characters, keeping the API version and fixed words", () => {
    // va_sid (an ODK instance id, its ":" escaped), a site id, a short digit-bearing code, a long opaque word.
    expect(maskApiPath(`/api/v1/intake/submissions/${encodeURIComponent("uuid:ab-12")}/revisions`)).toBe("/api/v1/intake/submissions/:id/revisions");
    expect(maskApiPath("/api/v1/sites/UNSW01KA0101/people")).toBe("/api/v1/sites/:id/people");
    expect(maskApiPath("/api/v1/codes/a1")).toBe("/api/v1/codes/:id");
    expect(maskApiPath("/api/v1/x/abcdefghijklmnopqrstuvwxyz")).toBe("/api/v1/x/:id");
    // Device, note and coder ids are UUIDs.
    expect(maskApiPath("/api/v1/me/devices/3f2b8c1e-4d5a-4b6c-8d7e-9f0a1b2c3d4e/revoke")).toBe("/api/v1/me/devices/:id/revoke");
    // Fixed words up to 24 characters, the longest the app calls, stay readable.
    expect(maskApiPath("/api/v1/dm/project-site-submissions")).toBe("/api/v1/dm/project-site-submissions");
    expect(maskApiPath("/api/v1/intake/submissions/:id/cancel-revision-request")).toBe("/api/v1/intake/submissions/:id/cancel-revision-request");
  });
});

describe("loggableCode", () => {
  it("keeps a short machine code and masks anything that could be free text", () => {
    expect(loggableCode("draft_conflict")).toBe("draft_conflict");
    expect(loggableCode("v1.bad-gateway")).toBe("v1.bad-gateway");
    expect(loggableCode("Ramesh Kumar is not allowed")).toBe("code?");
    expect(loggableCode("x".repeat(41))).toBe("code?");
    expect(describeError(new ApiError(400, "name: Ramesh", undefined, undefined, undefined, "/api/v1/x", "POST"))).toBe("HTTP 400 code? POST /api/v1/x");
  });
});

describe("errorText sign-in refusals", () => {
  it("names a project with collection switched off, and an unknown 403 stays generic", () => {
    expect(errorText(new ApiError(403, "project_intake_off"))).toBe(en.errProjectIntakeOff);
    expect(errorText(new ApiError(403, "no_interviewer_grant"))).toBe(en.errNoGrant);
    expect(errorText(new ApiError(403, "email_unverified"))).toBe(en.errAccountNotActivated);
    expect(errorText(new ApiError(403, "some_future_code"))).toContain(en.errGeneric);
    expect(hi.errProjectIntakeOff).toBeTruthy();
  });
});

describe("errorText maintenance and stale workspace", () => {
  it("shows the server-unavailable text for an HTML 502/503/504, not for other redirected responses", () => {
    for (const status of [502, 503, 504]) expect(errorText(new ApiError(status, "redirected_response"))).toBe(en.serverUnavailable);
    expect(errorText(new ApiError(200, "redirected_response"))).toContain(en.errGeneric);
  });
  it("tells the coder a stale workspace changed", () => {
    expect(errorText(new Error("workspace_stale"))).toBe(en.workspaceStale);
    expect(hi.workspaceStale).toBeTruthy();
  });
});

describe("errorReference", () => {
  it("describes an ApiError with code, method and masked path", () => {
    const e = new ApiError(502, "bad_gateway");
    e.path = "/api/v1/me/access";
    expect(errorReference(e)).toMatch(/^Ref: HTTP 502 bad_gateway GET \/api\/v1\/me\/access · \d\d:\d\dZ · v\S+$/);
  });
  it("labels network and unknown failures", () => {
    expect(errorReference(new TypeError("Network request failed"))).toMatch(/^Ref: network · /);
    expect(errorReference("boom")).toMatch(/^Ref: unknown · /);
  });
  it("masks quoted values and digit runs in generic errors", () => {
    const ref = errorReference(new Error('no such column "Asha Devi" row 123456'));
    expect(ref).toContain("Error no such column");
    expect(ref).not.toContain("Asha");
    expect(ref).not.toContain("123456");
  });
  it("keeps a native function name and the cause", () => {
    const ref = errorReference(new Error("Call to function 'NativeDatabase.prepareAsync' has been rejected.\n→ Caused by: Error code 5: database is locked"));
    expect(ref).toContain("'NativeDatabase.prepareAsync' has been rejected. → Caused by: Error code 5: database is locked");
  });
  it("masks quoted free text, file paths and long messages", () => {
    expect(errorReference(new Error("bad 'Asha Devi' value"))).toContain("bad '…' value");
    const path = errorReference(new Error("open file:///data/user/0/app/Asha_1.json failed; /data/user/0/x/y.db"));
    expect(path).not.toContain("Asha");
    expect(path).not.toContain("user/0");
    expect(path).toContain("file:… failed; file:…");
    const native = errorReference(new Error("read content://media/external/Asha_Devi.m4a or /storage/emulated/0/Asha.jpg or /sdcard/Asha.txt"));
    expect(native).toContain("read file:… or file:… or file:…");
    expect(native).not.toContain("Asha");
    const long = errorReference(new Error("x".repeat(500)));
    expect(long.split(" · ")[0].length).toBeLessThanOrEqual("Ref: Error ".length + 160);
  });
  it("shows a slot refusal as a normal message, without a reference", () => {
    expect(errorText(new AlreadyEnrolledError())).toBe("This phone is already enrolled there. To change it, use Settings, \"Change server / re-enrol\".");
    expect(errorText(new NotInSlotError())).toBe("The phone switched between Active and Demo meanwhile. Try again.");
  });
  it("explains an account-store collision without exposing account or server identifiers", () => {
    const error = new AccountStoreCollisionError();
    expect(errorText(error)).toContain("Your saved work was kept");
    expect(errorText(error)).not.toContain("11111111");
    expect(errorText(error)).not.toContain("https://");
  });
  it("is appended to the generic fallback only", () => {
    expect(errorText(new ApiError(500, undefined))).toContain("Ref: HTTP 500");
    expect(errorText(new ApiError(429, undefined))).not.toContain("Ref:");
  });
});

describe("requestJson route", () => {
  it("records method and masked route on an HTTP failure", async () => {
    global.fetch = jest.fn(async () => ({
      status: 502, ok: false, redirected: false, type: "basic",
      headers: new Headers({ "content-type": "application/json" }),
      json: async () => ({ code: "bad_gateway" }),
    })) as unknown as typeof fetch;
    const error = await requestJson("", "/api/v1/cases/42?q=secret", { method: "POST" }).catch((e) => e);
    expect(error).toMatchObject({ status: 502, code: "bad_gateway", method: "POST", path: "/api/v1/cases/:id" });
  });
});
