/**
 * A one-file .tar.gz (POSIX ustar): what "Export errors" shares. Pure JS (fflate), so it bundles for native and web.
 */
import { gzipSync, strToU8 } from "fflate";

const BLOCK = 512;

/** Write `value` as NUL-terminated ASCII into `header` at `offset`, at most `length` bytes. */
function put(header: Uint8Array, offset: number, length: number, value: string): void {
  for (let i = 0; i < value.length && i < length; i += 1) header[offset + i] = value.charCodeAt(i) & 0x7f;
}

/** An octal number zero-padded to `length - 1` digits plus the NUL, as ustar numeric fields are. */
const octal = (value: number, length: number) => value.toString(8).padStart(length - 1, "0");

/**
 * The tar archive bytes for one regular file: a 512-byte ustar header, the data padded to 512, two zero blocks.
 * `name` must be ASCII and at most 100 bytes; `text` is stored as UTF-8. `mtime` is in seconds.
 */
export function tarOneFile(name: string, text: string, mtime: number): Uint8Array {
  if (name.length > 100 || !/^[\x20-\x7e]+$/.test(name)) throw new Error("tar_name_invalid");
  const data = strToU8(text);
  const padded = Math.ceil(data.length / BLOCK) * BLOCK;
  const out = new Uint8Array(BLOCK + padded + 2 * BLOCK);
  const header = out.subarray(0, BLOCK);
  put(header, 0, 100, name);
  put(header, 100, 8, octal(0o644, 8));
  put(header, 108, 8, octal(0, 8)); // uid
  put(header, 116, 8, octal(0, 8)); // gid
  put(header, 124, 12, octal(data.length, 12));
  put(header, 136, 12, octal(Math.max(0, Math.floor(mtime)), 12));
  header[156] = 0x30; // typeflag "0": regular file
  put(header, 257, 6, "ustar"); // magic, NUL-terminated
  put(header, 263, 2, "00"); // version
  // The checksum is the byte sum with its own field read as eight spaces; stored as six digits, NUL, space.
  header.fill(0x20, 148, 156);
  const sum = header.reduce((total, byte) => total + byte, 0);
  put(header, 148, 8, `${sum.toString(8).padStart(6, "0")}\0 `);
  out.set(data, BLOCK);
  return out;
}

/** gzip(tar(one file)). */
export const tarGzOneFile = (name: string, text: string, mtime: number): Uint8Array =>
  gzipSync(tarOneFile(name, text, mtime), { mtime: mtime * 1000 });
