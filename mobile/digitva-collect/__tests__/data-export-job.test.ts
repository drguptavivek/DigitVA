import { ApiError } from "../src/api";
import { runDmExport, type DmExportJob } from "../src/data/api";

const job = (status: DmExportJob["status"], extra: Partial<DmExportJob> = {}): DmExportJob =>
  ({ job_id: "j1", kind: "data", status, status_url: "/api/v1/data-management/export-jobs/j1", ...extra });

function setup(replies: unknown[]) {
  const calls: { path: string; method?: string }[] = [];
  const queue = [...replies];
  const request = jest.fn(async (path: string, init?: { method?: string }) => {
    calls.push({ path, method: init?.method });
    const next = queue.shift();
    if (next instanceof Error) throw next;
    return next;
  });
  const navigate = jest.fn();
  const waits: number[] = [];
  const wait = async (ms: number) => { waits.push(ms); };
  return { calls, request, navigate, wait, waits };
}

describe("runDmExport", () => {
  it("posts the kind with the filters, polls pending to done, then navigates to the download", async () => {
    const t = setup([job("pending"), job("running"), job("done", { download_url: "/dl/j1" })]);
    const outcome = await runDmExport(t.request, "data", { search: "a" }, { navigate: t.navigate, wait: t.wait });
    expect(outcome).toEqual({ state: "done" });
    expect(t.calls[0]).toEqual({ path: "/api/v1/data-management/submissions/export-jobs?kind=data&search=a", method: "POST" });
    expect(t.calls[1].path).toBe("/api/v1/data-management/export-jobs/j1");
    expect(t.waits).toEqual([1000, 1000]);
    expect(t.navigate).toHaveBeenCalledWith("/dl/j1");
  });

  it("navigates at once on a cache hit", async () => {
    const t = setup([job("done", { download_url: "/dl/j1" })]);
    await runDmExport(t.request, "data", {}, { navigate: t.navigate, wait: t.wait });
    expect(t.calls).toHaveLength(1);
    expect(t.navigate).toHaveBeenCalledWith("/dl/j1");
  });

  it("reports a failed job and does not navigate", async () => {
    const t = setup([job("pending"), job("failed", { error: "boom" })]);
    expect(await runDmExport(t.request, "data", {}, { navigate: t.navigate, wait: t.wait })).toEqual({ state: "failed", error: "boom", errorCode: undefined });
    expect(t.navigate).not.toHaveBeenCalled();
  });

  it("passes a refused download's code on instead of navigating to it", async () => {
    const t = setup([job("pending"), job("failed", { error_code: "expired", error: "This export has expired." })]);
    expect(await runDmExport(t.request, "data", {}, { navigate: t.navigate, wait: t.wait }))
      .toEqual({ state: "failed", error: "This export has expired.", errorCode: "expired" });
    expect(t.navigate).not.toHaveBeenCalled();
  });

  it("falls back to the direct link when the start route is missing", async () => {
    const t = setup([new ApiError(404, undefined)]);
    await runDmExport(t.request, "smartva_results", { search: "a" }, { navigate: t.navigate, wait: t.wait });
    expect(t.navigate).toHaveBeenCalledWith("/api/v1/data-management/submissions/export-smartva-results.csv?search=a");
  });

  it("rethrows other start errors", async () => {
    const t = setup([new ApiError(429, undefined)]);
    await expect(runDmExport(t.request, "data", {}, { navigate: t.navigate, wait: t.wait })).rejects.toBeInstanceOf(ApiError);
  });

  it("gives up after maxMs and stops when cancelled", async () => {
    const timeout = setup([job("pending"), job("pending"), job("pending")]);
    expect(await runDmExport(timeout.request, "data", {}, { navigate: timeout.navigate, wait: timeout.wait, maxMs: 2000 })).toEqual({ state: "timeout" });
    const gone = setup([job("pending")]);
    expect(await runDmExport(gone.request, "data", {}, { navigate: gone.navigate, wait: gone.wait, isCancelled: () => true })).toEqual({ state: "cancelled" });
    expect(gone.calls).toHaveLength(1);
  });
});
