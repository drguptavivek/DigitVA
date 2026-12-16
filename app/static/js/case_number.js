// Case numbers on the web dashboards (docs/policy/case-numbers.md); the server
// twin is app/services/case_number_lookup.py (case_label, search_text).
(function () {
  function unpadded(label) {
    const at = label.lastIndexOf('-');
    const digits = label.slice(at + 1);
    return at > 0 && /^[0-9]+$/.test(digits) ? `${label.slice(0, at)}-${Number(digits)}` : label;
  }

  // "POD001-000697", "/2" from the second interview, " [K4821-003]" for a
  // phone alias; the masked id while the case has no number.
  window.caseLabel = function (row) {
    if (!row || !row.case_number) return row ? row.va_uniqueid_masked || '' : '';
    const seq = row.interview_seq > 1 ? `/${row.interview_seq}` : '';
    return `${row.case_number}${seq}${row.phone_alias ? ` [${row.phone_alias}]` : ''}`;
  };

  // The words a table search matches the row on: the label, the number without
  // padding, "/1" for a first interview, the alias without padding, the masked id.
  window.caseSearchText = function (row) {
    if (!row) return '';
    const words = [row.va_uniqueid_masked];
    if (row.case_number) {
      words.push(row.case_number, `${row.case_number}/${row.interview_seq || 1}`, unpadded(row.case_number));
    }
    if (row.phone_alias) words.push(row.phone_alias, unpadded(row.phone_alias));
    return words.filter(Boolean).join(' ');
  };
})();
