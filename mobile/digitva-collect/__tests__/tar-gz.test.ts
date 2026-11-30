/** The one-file ustar writer behind "Export errors" (src/tarGz.ts): a header any tar reads, gzip that fflate reverses. */
import { gunzipSync, strFromU8, strToU8 } from "fflate";

import { tarGzOneFile, tarOneFile } from "../src/tarGz";

const field = (header: Uint8Array, offset: number, length: number) =>
  strFromU8(header.subarray(offset, offset + length)).replace(/[\0 ]+$/, "").replace(/\0.*$/, "");

describe("tarOneFile", () => {
  it("writes a ustar header whose name, size, mode, mtime and checksum read back", () => {
    const text = "File: digitva-errors-2026-11-30.txt\nटोस्ट\n";
    const tar = tarOneFile("digitva-errors-2026-11-30.txt", text, 1_764_460_800);
    const bytes = strToU8(text);
    const header = tar.subarray(0, 512);
    expect(field(header, 0, 100)).toBe("digitva-errors-2026-11-30.txt");
    expect(parseInt(field(header, 100, 8), 8)).toBe(0o644);
    expect(parseInt(field(header, 124, 12), 8)).toBe(bytes.length); // UTF-8 bytes, not characters
    expect(parseInt(field(header, 136, 12), 8)).toBe(1_764_460_800);
    expect(String.fromCharCode(header[156])).toBe("0");
    expect(strFromU8(header.subarray(257, 263))).toBe("ustar\0");
    expect(strFromU8(header.subarray(263, 265))).toBe("00");
    const stored = parseInt(field(header, 148, 8), 8);
    const recomputed = header.reduce((sum, byte, i) => sum + (i >= 148 && i < 156 ? 0x20 : byte), 0);
    expect(stored).toBe(recomputed);
    // Data padded to a block, then two zero blocks.
    expect(tar.length).toBe(512 + 512 + 1024);
    expect(strFromU8(tar.subarray(512, 512 + bytes.length))).toBe(text);
    expect(tar.subarray(512 + bytes.length).every((byte) => byte === 0)).toBe(true);
  });

  it("refuses a name a ustar header cannot hold", () => {
    expect(() => tarOneFile("x".repeat(101), "", 0)).toThrow("tar_name_invalid");
    expect(() => tarOneFile("त्रुटि.txt", "", 0)).toThrow("tar_name_invalid");
  });
});

describe("tarGzOneFile", () => {
  it("gunzips with fflate back to the same tar", () => {
    const tar = tarOneFile("a.txt", "hello", 100);
    expect(gunzipSync(tarGzOneFile("a.txt", "hello", 100))).toEqual(tar);
  });
});
