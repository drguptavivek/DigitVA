// Run: node tests/js/icd_quick_picks_check.mjs (needs jsdom from mobile/digitva-collect/node_modules).
// ICD-10 final COD quick picks (digitva-2k8rz): a SmartVA code fills the field only from the case search's
// exact "CODE " row; no such row says "not selectable"; a failed search says "could not be looked up".
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { createRequire } from 'node:module';
const require = createRequire(new URL('../../mobile/digitva-collect/package.json', import.meta.url));
const { JSDOM } = require('jsdom');
const source = readFileSync(new URL('../../app/static/js/icd_quick_picks.js', import.meta.url), 'utf8');

const dom = new JSDOM(`<form>
  <div id="root" data-icd-url="/api/v1/icd10/2019-2/coding-search/VA-1"></div>
  <input type="hidden" name="cod_chosen_code" value="STALE">
  <div data-icd-quick-picks="final-select">
    <button type="button" data-icd-quick-value="A16 Respiratory tuberculosis">Use Step 1 underlying cause</button>
    <button type="button" data-icd-quick-code="I64">Use SmartVA result: I64</button>
    <span data-icd-quick-status></span>
  </div>
  <select id="final-select" data-icd-hidden="final-hidden"></select>
  <input type="hidden" id="final-hidden">
</form>`, {runScripts: 'outside-only', url: 'http://localhost'});
const w = dom.window, doc = w.document;
const selected = [], handlers = {};
w.jQuery = (node) => ({
  append(option) { selected.push(option.value); return this; },
  trigger() { return this; },
  off() { return this; },
  on(name, fn) { handlers[name] = fn; return this; },
});
let reply;
const urls = [];
w.fetch = (url) => { urls.push(url); return Promise.resolve(reply()); };
w.eval(source);

const hidden = doc.getElementById('final-hidden');
const select = doc.getElementById('final-select');
const status = doc.querySelector('[data-icd-quick-status]');
const [step1Button, smartvaButton] = doc.querySelectorAll('button');
const tick = () => new Promise((resolve) => setTimeout(resolve, 0));

// A saved Step 1 value fills directly and clears stale search telemetry.
step1Button.click();
assert.equal(hidden.value, 'A16 Respiratory tuberculosis');
assert.equal(doc.querySelector('[name="cod_chosen_code"]').value, '');
assert.equal(select.dataset.icdQuickPicked, '1');
handlers['select2:select.icdQuick']();
assert.equal(select.dataset.icdQuickPicked, undefined, 'a later search pick clears the quick-pick flag');

// Exact "CODE " row: fills with the catalogue display text, not the vocabulary row or a longer code.
reply = () => ({ok: true, json: async () => [
  {icd_code: 'I64', icd_to_display: 'stroke — I64 Stroke, not specified'},
  {icd_code: 'I64.9', icd_to_display: 'I64.9 Other'},
  {icd_code: 'I64', icd_to_display: 'I64 Stroke, not specified'},
]});
smartvaButton.click(); await tick(); await tick();
assert.match(urls.at(-1), /coding-search\/VA-1\?q=I64$/);
assert.equal(hidden.value, 'I64 Stroke, not specified');
assert.equal(status.textContent, '');

// No exact row: says not selectable and fills nothing.
hidden.value = '';
reply = () => ({ok: true, json: async () => [{icd_code: 'I64.9', icd_to_display: 'I64.9 Other'}]});
smartvaButton.click(); await tick(); await tick();
assert.equal(hidden.value, '');
assert.equal(status.textContent, 'I64 is not selectable for this case; search for a code instead.');

// A server error (500, or 403 when the allocation is lost) is a lookup failure, never "not selectable".
for (const code of [500, 403]) {
  reply = () => ({ok: false, status: code, json: async () => ({error: 'boom'})});
  smartvaButton.click(); await tick(); await tick();
  assert.equal(hidden.value, '');
  assert.equal(status.textContent, 'The code could not be looked up; search for it instead.');
}

console.log('icd_quick_picks ok');
