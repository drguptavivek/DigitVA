// Quick-pick buttons for ICD-10 final COD fields (docs/policy/final-cod-quick-picks.md, digitva-2k8rz).
// UI only: a click fills the Select2 field and its hidden input as a search pick would; the save path checks it.
(function () {
  if (window.IcdQuickPicks) return;
  window.IcdQuickPicks = true;

  function fill(select, value) {
    var hidden = document.getElementById(select.dataset.icdHidden) || document.querySelector('input[name="' + select.dataset.icdHidden + '"]');
    window.jQuery(select).append(new Option(value, value, true, true)).trigger('change');
    if (hidden) hidden.value = value;
    // Not a search pick: drop any earlier search's choice telemetry so it is not joined to this value.
    var form = select.closest('form');
    if (form) form.querySelectorAll('[name="cod_search_id"],[name="cod_chosen_code"],[name="cod_chosen_rank"]').forEach(function (input) { input.value = ''; });
    // Pages that resolve telemetry at submit (the reviewer final) check this flag; a later search pick clears it.
    select.dataset.icdQuickPicked = '1';
    window.jQuery(select).off('select2:select.icdQuick').on('select2:select.icdQuick', function () { delete select.dataset.icdQuickPicked; });
  }

  // The case search's row for exactly `code` ("CODE title"), or null: a vocabulary row prefixes its search term.
  function exactMatch(items, code) {
    var wanted = String(code).toUpperCase() + ' ';
    return (Array.isArray(items) ? items : []).find(function (item) { return String(item.icd_to_display || '').toUpperCase().indexOf(wanted) === 0; }) || null;
  }

  document.addEventListener('click', function (event) {
    var button = event.target.closest('[data-icd-quick-value],[data-icd-quick-code]');
    var box = button && button.closest('[data-icd-quick-picks]');
    if (!box) return;
    var select = document.getElementById(box.dataset.icdQuickPicks);
    var status = box.querySelector('[data-icd-quick-status]');
    if (!select || !window.jQuery) return;
    if (status) status.textContent = '';
    if (button.dataset.icdQuickValue) { fill(select, button.dataset.icdQuickValue); return; }
    // A bare code: take the case's own search result for exactly that code, so age/sex allowability applies.
    var code = button.dataset.icdQuickCode;
    var root = document.querySelector('[data-icd-url]');
    if (!root) return;
    var url = root.dataset.icdUrl + (root.dataset.icdUrl.indexOf('?') === -1 ? '?' : '&') + 'q=' + encodeURIComponent(code);
    fetch(url, {credentials: 'same-origin', headers: {Accept: 'application/json'}}).then(function (response) {
      // A refused or failed search (a 403 included) is a lookup failure, not "not selectable".
      if (!response.ok) throw new Error('ICD search failed (' + response.status + ')');
      return response.json();
    }).then(function (items) {
      var match = exactMatch(items, code);
      if (match) fill(select, match.icd_to_display);
      else if (status) status.textContent = code + ' is not selectable for this case; search for a code instead.';
    }, function () {
      if (status) status.textContent = 'The code could not be looked up; search for it instead.';
    });
  });
}());
