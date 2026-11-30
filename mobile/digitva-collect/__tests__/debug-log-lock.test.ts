/** Detailed-logging lines buffered while one interviewer's store closes never reach the next store (digitva-rbcm, R2). */
import { setDebugLoggingSince } from "../src/debugLog";
import { recordDebug } from "../src/debugLog";
import { dropBufferedDebug, recordError, setErrorWriter } from "../src/errorLog";
import { allErrors } from "../src/errorLogDb";

jest.mock("../src/interviewerDb", () => ({ firstUnlockedDb: () => undefined }));

describe("lock drops buffered debug lines", () => {
  afterEach(() => setDebugLoggingSince(undefined));

  it("keeps real errors and drops the closed interviewer's debug lines", async () => {
    setErrorWriter(async () => false); // locked: everything stays buffered
    setDebugLoggingSince(Date.now());
    recordDebug("draft save abcd1234 s1 answers=3 ok 5ms");
    recordError("HTTP 500 kept");
    const before = (await allErrors()).map((e) => e.what);
    expect(before.some((what) => what.startsWith("debug: draft save"))).toBe(true);
    dropBufferedDebug();
    const after = (await allErrors()).map((e) => e.what);
    expect(after.some((what) => what.startsWith("debug:"))).toBe(false);
    expect(after).toContain("HTTP 500 kept");
  });
});
