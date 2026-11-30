/**
 * "Export errors": the whole log as one text file, digitva-errors-<date>.txt, packed into
 * digitva-errors-<date>.tar.gz in the app's private cache, handed to the share sheet (email, WhatsApp) and
 * deleted afterwards. The app sends nothing itself. Only the newest EXPORT_MAX_ENTRIES go in, so building the
 * file (rows, text, bytes and archive, all in memory at once) stays small on low-end phones; the header says so.
 */
export const EXPORT_MAX_ENTRIES = 10_000;

import { buildErrorExport } from "./errorLog";
import { allErrors, errorCount } from "./errorLogDb";
import { removeFile } from "./mediaFiles";
import { cacheFile, shareAndDelete, sweepExportLeftovers } from "./standalone/shareFile";
import { tarGzOneFile } from "./tarGz";

/** Resolves the number of entries shared, 0 when the log is empty (nothing is shared then). */
export async function exportErrors(now = new Date()): Promise<number> {
  const entries = await allErrors(EXPORT_MAX_ENTRIES);
  if (entries.length === 0) return 0;
  const total = entries.length < EXPORT_MAX_ENTRIES ? entries.length : await errorCount();
  // A file has no message-length limit: the entry cap above bounds it.
  const { name, text, shown } = buildErrorExport(entries, now, Number.POSITIVE_INFINITY, total);
  sweepExportLeftovers(); // an earlier export cut short by a crash
  const file = cacheFile(name.replace(/\.txt$/, ".tar.gz"));
  // The file must not outlive a failed create, write or share.
  try {
    file.create({ overwrite: true });
    file.write(tarGzOneFile(name, text, Math.floor(now.getTime() / 1000)));
    await shareAndDelete(file, "application/gzip");
  } finally {
    removeFile(file.uri);
  }
  return shown;
}
