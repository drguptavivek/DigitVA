// Roster person page (digitva-eyp3): one person in one project. Config comes
// from data attributes on #person-root; policy
// docs/policy/dm-user-grant-management.md, "Roster User Panel".
(function () {
  'use strict';

  // mount(root, opts): the person page mounts #person-root; the project
  // setup People grid mounts its Edit user drawer (opts.onChange after a save,
  // opts.onRemoved instead of going back to the roster).
  function mount(root, opts) {
  opts = opts || {};
  // A drawer is remounted per person: drop a slower answer for the previous one.
  var mountSeq = root._personMountSeq = (root._personMountSeq || 0) + 1;
  var projectId = root.getAttribute('data-project-id');
  var userId = root.getAttribute('data-user-id');
  var tz = root.getAttribute('data-timezone') || 'UTC';
  var rosterUrl = root.getAttribute('data-roster-url');

  function csrfHeaders() {
    return { 'Content-Type': 'application/json', 'X-CSRFToken': window._adminCsrf || '' };
  }

  // Every value goes in with textContent; the server decides what may be
  // changed (may_edit_account, may_issue_code, may_remove) and checks it again.
  function upEl(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text !== undefined && text !== null) n.textContent = String(text);
    return n;
  }
  function upBase() {
    return '/admin/api/projects/' + encodeURIComponent(projectId) + '/users-grid/' + encodeURIComponent(userId);
  }
  function upMsg(kind, text) {
    var box = root.querySelector('#person-msg');
    box.className = text ? 'alert alert-' + kind + ' py-1 px-2 mb-2' : 'd-none';
    box.textContent = text || '';
  }
  function upSend(method, path, body) {
    return fetch(upBase() + path, { method: method, headers: csrfHeaders(), body: body ? JSON.stringify(body) : undefined })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, data: d }; }, function () { return { ok: false, data: {} }; }); });
  }
  function upWhen(iso) {
    if (!iso) return '';
    try { return new Intl.DateTimeFormat(undefined, { dateStyle: 'medium', timeStyle: 'short', timeZone: tz }).format(new Date(iso)); }
    catch (e) { return new Date(iso).toLocaleString(); }
  }
  // A select-style button that opens a list of checkboxes (Bootstrap dropdown,
  // stays open while ticking); the button shows the languages ticked.
  function upLangPicker(options, selected) {
    var wrap = upEl('div', 'dropdown');
    var btn = upEl('button', 'form-select form-select-sm text-start text-truncate'); btn.type = 'button';
    btn.setAttribute('data-bs-toggle', 'dropdown'); btn.setAttribute('data-bs-auto-close', 'outside');
    btn.setAttribute('aria-expanded', 'false');
    var menu = upEl('div', 'dropdown-menu w-100 px-2 py-1');
    menu.style.maxHeight = '16rem'; menu.style.overflowY = 'auto';
    var boxes = options.map(function (o) {
      var item = upEl('label', 'dropdown-item form-check d-flex align-items-center gap-2 mb-0 px-2 rounded');
      var box = upEl('input', 'form-check-input m-0'); box.type = 'checkbox'; box.value = o.code;
      box.checked = selected.indexOf(o.code) !== -1;
      item.appendChild(box); item.appendChild(upEl('span', '', o.name));
      menu.appendChild(item);
      return { box: box, name: o.name };
    });
    function label() {
      var names = boxes.filter(function (b) { return b.box.checked; }).map(function (b) { return b.name; });
      btn.textContent = names.length ? names.join(', ') : 'Select languages…';
      btn.classList.toggle('text-muted', !names.length);
    }
    menu.addEventListener('change', label);
    label();
    wrap.appendChild(btn); wrap.appendChild(menu);
    return { el: wrap, values: function () { return boxes.filter(function (b) { return b.box.checked; }).map(function (b) { return b.box.value; }); } };
  }
  function upSection(title) {
    var sec = upEl('section', 'mb-3');
    sec.appendChild(upEl('h6', 'border-bottom pb-1', title));
    return sec;
  }
  function upField(form, label, input) {
    var wrap = upEl('label', 'form-label d-block mb-2');
    wrap.appendChild(upEl('span', 'd-block text-muted', label));
    wrap.appendChild(input);
    form.appendChild(wrap);
    return input;
  }
  function upProfile(d) {
    var u = d.user, sec = upSection('Profile');
    if (!d.may_edit_account) {
      var dl = upEl('dl', 'row mb-1');
      [['Name', u.name], ['Age', u.age === null ? '' : u.age], ['Sex', u.sex || ''],
       ['Coding languages', (u.languages || []).join(', ')], ['Email', u.email || 'Mobile-only'], ['Mobile', u.phone || 'Not recorded']]
        .forEach(function (pair) { dl.appendChild(upEl('dt', 'col-4', pair[0])); dl.appendChild(upEl('dd', 'col-8', pair[1])); });
      sec.appendChild(dl);
      sec.appendChild(upEl('div', 'text-muted', 'This account is shared with other projects, so its details are read-only here.'));
      return sec;
    }
    var form = upEl('form', '');
    var name = upField(form, 'Name', upEl('input', 'form-control form-control-sm'));
    name.maxLength = 128; name.value = u.name || '';
    var pair = upEl('div', 'row g-2');
    var ageCol = upEl('div', 'col-6'), sexCol = upEl('div', 'col-6');
    pair.appendChild(ageCol); pair.appendChild(sexCol); form.appendChild(pair);
    var age = upField(ageCol, 'Age (years)', upEl('input', 'form-control form-control-sm'));
    age.type = 'number'; age.min = 0; age.max = 130; age.value = u.age === null ? '' : u.age;
    var sex = upField(sexCol, 'Sex', upEl('select', 'form-select form-select-sm'));
    [['', '—'], ['female', 'Female'], ['male', 'Male'], ['undetermined', 'Undetermined']].forEach(function (o) {
      var opt = upEl('option', '', o[1]); opt.value = o[0]; sex.appendChild(opt);
    });
    sex.value = u.sex || '';
    var langs = upLangPicker(d.language_options || [], u.languages || []);
    upField(form, 'Coding languages (pick one or more)', langs.el);
    // Read-only: email and mobile are changed from Users, not here.
    var contacts = upEl('dl', 'row mb-2');
    [['Email', u.email || 'None (mobile-only account)'], ['Mobile', u.phone || 'Not recorded']].forEach(function (pair) {
      contacts.appendChild(upEl('dt', 'col-3 fw-normal text-muted', pair[0]));
      contacts.appendChild(upEl('dd', 'col-9 mb-1', pair[1]));
    });
    sec.appendChild(contacts);
    var save = upEl('button', 'btn btn-sm btn-primary', 'Save profile'); save.type = 'submit';
    form.appendChild(save);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      save.disabled = true;
      var body = { name: name.value, age: age.value, sex: sex.value || null,
                   languages: langs.values() };
      upSend('PATCH', '/profile', body).then(function (res) {
        save.disabled = false;
        if (!res.ok) { upMsg('danger', res.data.error || 'Could not save the profile.'); return; }
        upMsg('success', res.data.changed && res.data.changed.length ? 'Profile saved.' : 'Nothing changed.');
        upLoad();
        if (opts.onChange) opts.onChange();
      }, function () { save.disabled = false; upMsg('danger', 'Could not save the profile.'); });
    });
    sec.appendChild(form);
    return sec;
  }
  // Long lists fold away so the sections below stay in reach.
  function upFold(title, items, empty, line) {
    var sec = upEl('details', 'mb-3');
    sec.appendChild(upEl('summary', 'fw-semibold border-bottom pb-1 mb-1', title + ' (' + items.length + ')'));
    if (!items.length) { sec.appendChild(upEl('div', 'text-muted', empty)); return sec; }
    var ul = upEl('ul', 'list-unstyled mb-0');
    items.forEach(function (x) { ul.appendChild(upEl('li', 'mb-1', line(x))); });
    sec.appendChild(ul);
    return sec;
  }
  function upList(title, items, empty, line) {
    var sec = upSection(title);
    if (!items.length) { sec.appendChild(upEl('div', 'text-muted', empty)); return sec; }
    var ul = upEl('ul', 'list-unstyled mb-0');
    items.forEach(function (x) { ul.appendChild(upEl('li', 'mb-1', line(x))); });
    sec.appendChild(ul);
    return sec;
  }
  var UP_ROLE = { project_pi: 'Project PI', data_manager: 'Data Manager', site_pi: 'In-charge', coder: 'Coder',
    reviewer: 'Reviewer', coding_tester: 'Coding Tester', interviewer: 'Interviewer',
    interview_supervisor: 'Interview Supervisor', death_reporter: 'Death Reporter',
    collaborator: 'Viewer (Non-PII)', collaborator_pii: 'Viewer (PII)' };
  function upRole(r) { return UP_ROLE[r] || r; }
  function upTable(heads, rows) {
    var t = upEl('table', 'table table-sm table-bordered align-middle mb-2');
    var tr = upEl('tr', '');
    heads.forEach(function (h) { tr.appendChild(upEl('th', 'fw-semibold', h)); });
    var thead = upEl('thead', 'table-light'); thead.appendChild(tr); t.appendChild(thead);
    var tbody = upEl('tbody', '');
    rows.forEach(function (cells) {
      var r = upEl('tr', '');
      cells.forEach(function (c) {
        var td = upEl('td', '');
        if (c instanceof Node) td.appendChild(c); else td.textContent = c === null || c === undefined ? '' : String(c);
        r.appendChild(td);
      });
      tbody.appendChild(r);
    });
    t.appendChild(tbody);
    return t;
  }
  // Inline Yes / No in place of *box*'s content (not window.confirm).
  function upAskInline(box, question, onYes) {
    var saved = Array.prototype.slice.call(box.childNodes);
    var yes = upEl('button', 'btn btn-sm btn-danger py-0 px-1', 'Yes'); yes.type = 'button';
    var no = upEl('button', 'btn btn-sm btn-outline-secondary py-0 px-1', 'No'); no.type = 'button';
    box.replaceChildren(upEl('span', 'me-1', question), yes, no);
    no.addEventListener('click', function () { box.replaceChildren.apply(box, saved); });
    yes.addEventListener('click', function () { yes.disabled = no.disabled = true; onYes(); });
    yes.focus();
  }
  // Remove / Reactivate through the grid's grant toggle (opts.grantToggleBase,
  // admin or data-management route). expected_status makes a stale drawer's
  // click a refusal (409) instead of the opposite change.
  function upToggle(g, expected, done) {
    fetch(opts.grantToggleBase + encodeURIComponent(g.grant_id) + '/toggle',
          { method: 'POST', headers: csrfHeaders(), body: JSON.stringify({ expected_status: expected }) })
      .then(function (r) { return r.json().then(function (b) { return { ok: r.ok, data: b }; }, function () { return { ok: false, data: {} }; }); })
      .then(function (res) {
        upMsg(res.ok ? 'success' : 'danger', res.ok ? done : (res.data.error || 'Could not change the grant.'));
        upLoad();
        if (res.ok && opts.onChange) opts.onChange();
      }, function () { upMsg('danger', 'Could not change the grant.'); upLoad(); });
  }
  function upGrantChip(g, text) {
    var chip = upEl('span', 'badge text-bg-light border fw-normal d-inline-flex align-items-center gap-1');
    chip.appendChild(upEl('span', '', text));
    if (opts.grantToggleBase) {
      var x = upEl('button', 'btn btn-link btn-sm p-0 text-danger lh-1 text-decoration-none', '×'); x.type = 'button';
      x.title = 'Remove'; x.setAttribute('aria-label', 'Remove ' + text);
      x.addEventListener('click', function () {
        upAskInline(chip, 'Remove ' + text + '?', function () { upToggle(g, 'active', 'Grant removed.'); });
      });
      chip.appendChild(x);
    }
    return chip;
  }
  // Placement, then project-wide and unit grants, all in this project.
  function upAccess(d) {
    var sec = upSection('Placement and grants in this project');
    var places = d.placements || [];
    sec.appendChild(upEl('div', 'fw-semibold mb-1', 'Unit placement'));
    var holder = upEl('div', 'mb-2');
    if (opts.placementEditor && opts.placementEditor(holder, upLoad, d)) sec.appendChild(holder);
    else if (!places.length) sec.appendChild(upEl('div', 'text-muted mb-2', 'Not placed in a unit.'));
    else sec.appendChild(upTable(['Unit', 'Level', 'Cadre', 'Status'], places.map(function (p) {
      return [p.unit_code + ' · ' + p.unit_name, p.level_name, p.cadre_code + ' — ' + p.cadre_name, p.is_active ? 'Active' : 'Inactive'];
    })));
    var wide = (d.grants || []).filter(function (g) { return !g.unit_code; });
    var units = (d.grants || []).filter(function (g) { return g.unit_code; });
    sec.appendChild(upEl('div', 'fw-semibold mb-1', 'Project-wide roles'));
    if (!wide.length) sec.appendChild(upEl('div', 'text-muted mb-2', 'None.'));
    else {
      var chips = upEl('div', 'd-flex flex-wrap gap-1 mb-2');
      wide.forEach(function (g) {
        chips.appendChild(upGrantChip(g, upRole(g.role) + (g.site_id ? ' · site ' + g.site_id : '')));
      });
      sec.appendChild(chips);
    }
    sec.appendChild(upEl('div', 'fw-semibold mb-1', 'Unit roles'));
    if (!units.length) sec.appendChild(upEl('div', 'text-muted', 'None.'));
    else {
      // One row per unit; each role a chip carrying the cadre it was granted under.
      var byUnit = {}, order = [];
      units.forEach(function (g) {
        if (!byUnit[g.unit_code]) { byUnit[g.unit_code] = { label: g.unit_code + (g.unit_name ? ' · ' + g.unit_name : ''), grants: [] }; order.push(g.unit_code); }
        byUnit[g.unit_code].grants.push(g);
      });
      sec.appendChild(upTable(['Unit', 'Roles (cadre)'], order.map(function (code) {
        var chips = upEl('div', 'd-flex flex-wrap gap-1');
        byUnit[code].grants.forEach(function (g) {
          chips.appendChild(upGrantChip(g, upRole(g.role) + (g.cadre_code ? ' · ' + g.cadre_code : '')));
        });
        return [byUnit[code].label, chips];
      })));
    }
    // Revoked grants in this project, newest removal first; folded by default.
    var past = d.past_grants || [];
    var fold = upEl('details', 'mt-2');
    fold.appendChild(upEl('summary', 'fw-semibold', 'Past grants (' + past.length + (past.length >= 100 ? '+' : '') + ')'));
    if (!past.length) fold.appendChild(upEl('div', 'text-muted mt-1', 'No removed grants in this project.'));
    else fold.appendChild(upTable(['Role', 'Where', 'Cadre', 'Removed'].concat(opts.grantToggleBase ? [''] : []), past.map(function (g) {
      var row = [upRole(g.role),
                 g.unit_code ? g.unit_code + (g.unit_name ? ' · ' + g.unit_name : '') : (g.site_id ? 'Site ' + g.site_id : 'Project-wide'),
                 g.cadre_code || '—', g.updated_at ? upWhen(g.updated_at) : '—'];
      if (opts.grantToggleBase) {
        var cell = upEl('div', 'd-flex flex-wrap gap-1 justify-content-end small');
        var again = upEl('button', 'btn btn-sm btn-outline-success py-0 text-nowrap', 'Reactivate'); again.type = 'button';
        again.addEventListener('click', function () {
          upAskInline(cell, 'Reactivate?', function () { upToggle(g, 'deactive', 'Grant reactivated.'); });
        });
        cell.appendChild(again);
        row.push(cell);
      }
      return row;
    })));
    sec.appendChild(fold);
    return sec;
  }
  // Phones with Revoke: the Users page's per-person revoke (server decides who
  // may, and on a phone shared with people out of the viewer's scope ends only
  // this person's sessions). Inline confirm, not window.confirm.
  function upPhones(d) {
    var sec = upSection('Phones');
    if (!(d.phones || []).length) { sec.appendChild(upEl('div', 'text-muted', 'Not signed in on any phone.')); return sec; }
    sec.appendChild(upTable(['Phone', 'App', 'Last seen', ''], d.phones.map(function (p) {
      return [(p.name || 'Phone') + (p.platform ? ' · ' + p.platform : ''), p.app_version || '—',
              p.last_seen_at ? upWhen(p.last_seen_at) : '—', upPhoneActions(p)];
    })));
    return sec;
  }
  // Sign out ends only this person's sign-ins on the phone (its data stays,
  // others on it untouched; decommission_account_device). Revoke is the Users
  // page's per-person revoke: the server decides who may, and on a phone shared
  // with people out of the viewer's scope ends only this person's sessions.
  // Inline confirm, not window.confirm.
  function upPhoneActions(p) {
    var box = upEl('div', 'd-flex gap-1 justify-content-end');
    function btn(cls, text, title) { var b = upEl('button', 'btn btn-sm py-0 text-nowrap ' + cls, text); b.type = 'button'; if (title) b.title = title; return b; }
    function call(method, path, body, done, failText) {
      fetch('/api/v1/users/' + encodeURIComponent(userId) + '/devices/' + encodeURIComponent(p.device_id) + path,
            { method: method, headers: csrfHeaders(), body: body ? JSON.stringify(body) : undefined })
        .then(function (r) { return r.json().then(function (b) { return { ok: r.ok, data: b }; }, function () { return { ok: false, data: {} }; }); })
        .then(function (res) {
          if (!res.ok) { upMsg('danger', res.data.error || failText); idle(); return; }
          upMsg('success', done(res.data)); upLoad();
        }, function () { upMsg('danger', failText); idle(); });
    }
    function ask(question, choices) {
      box.className = 'd-flex flex-wrap gap-1 justify-content-end align-items-center';
      box.replaceChildren(upEl('span', 'small me-1', question));
      choices.forEach(function (c) { box.appendChild(c); });
      var no = btn('btn-link', 'Cancel'); no.addEventListener('click', idle); box.appendChild(no);
    }
    function idle() {
      var out = btn('btn-outline-secondary', 'Sign out', 'End only this person\'s sign-ins on this phone');
      var rev = btn('btn-outline-danger', 'Revoke', 'Revoke the whole phone');
      out.addEventListener('click', function () {
        var yes = btn('btn-secondary', 'Yes, sign out');
        yes.addEventListener('click', function () {
          yes.disabled = true;
          call('DELETE', '', null, function () { return 'Signed out of this phone.'; }, 'Could not sign them out of this phone.');
        });
        ask('Sign out? Unsent work stays on it.', [yes]);
      });
      rev.addEventListener('click', function () {
        var retired = btn('btn-outline-danger', 'Retired', 'Data it sent before now is still accepted');
        var lost = btn('btn-danger', 'Lost or stolen', 'Refuses everything it ever signed');
        function go(compromised) {
          retired.disabled = lost.disabled = true;
          call('POST', '/revoke', { compromised: compromised }, function (b) {
            return b.shared ? 'Signed out of this phone; others still use it.' : 'Phone revoked.';
          }, 'Could not revoke the phone.');
        }
        retired.addEventListener('click', function () { go(false); });
        lost.addEventListener('click', function () { go(true); });
        ask('Revoke the whole phone? Everyone on it is signed out.', [retired, lost]);
      });
      box.className = 'd-flex flex-nowrap gap-1 justify-content-end';
      box.replaceChildren(out, rev);
    }
    idle();
    return box;
  }
  function upActions(d) {
    var u = d.user, sec = upSection('Actions'), row = upEl('div', 'd-flex flex-wrap gap-2 align-items-center');
    if (d.may_edit_account && u.email && u.email_verified) {
      var reset = upEl('button', 'btn btn-sm btn-outline-primary', 'Reset password'); reset.type = 'button';
      reset.addEventListener('click', function () {
        reset.disabled = true;
        upSend('POST', '/password-reset').then(function (res) {
          upMsg(res.ok ? 'success' : 'danger', res.ok ? 'A reset link was sent to their email.' : (res.data.error || 'Could not send the reset link.'));
          reset.disabled = res.ok;
        }, function () { reset.disabled = false; upMsg('danger', 'Could not send the reset link.'); });
      });
      row.appendChild(reset);
    } else if (u.email && !u.email_verified) {
      var ver = upEl('button', 'btn btn-sm btn-outline-warning', 'Resend verification email'); ver.type = 'button';
      ver.addEventListener('click', function () {
        ver.disabled = true;
        upSend('POST', '/resend-verification').then(function (res) {
          upMsg(res.ok ? 'success' : 'danger', res.ok ? 'A verification link was sent to their email.' : (res.data.error || 'Could not send the verification email.'));
          ver.disabled = res.ok;
        }, function () { ver.disabled = false; upMsg('danger', 'Could not send the verification email.'); });
      });
      row.appendChild(ver);
    }
    if (d.may_issue_code) {
      var code = upEl('button', 'btn btn-sm btn-outline-primary', 'Generate code'); code.type = 'button';
      code.addEventListener('click', function () {
        code.disabled = true;
        upSend('POST', '/sign-in-code').then(function (res) {
          if (!res.ok || !res.data.sign_in_code) { code.disabled = false; upMsg('danger', res.data.error || 'Could not generate a sign-in code.'); return; }
          var shown = upEl('span', 'font-monospace fw-semibold fs-6', res.data.sign_in_code);
          code.replaceWith(shown);
          shown.insertAdjacentElement('afterend', upEl('span', 'text-muted', 'valid ' + (res.data.expires_in_minutes || 90) + ' minutes'));
        }, function () { code.disabled = false; upMsg('danger', 'Could not generate a sign-in code.'); });
      });
      row.appendChild(code);
    }
    if (d.may_remove) {
      var rm = upEl('button', 'btn btn-sm btn-outline-danger', 'Remove from this project'); rm.type = 'button';
      rm.addEventListener('click', function () {
        // Inline confirm, not window.confirm.
        rm.classList.add('d-none');
        var ask = upEl('span', 'd-inline-flex align-items-center gap-1');
        ask.appendChild(upEl('span', '', 'Remove their access, unit placement and membership in this project?'));
        var yes = upEl('button', 'btn btn-sm btn-danger py-0', 'Yes, remove'); yes.type = 'button';
        var no = upEl('button', 'btn btn-sm btn-outline-secondary py-0', 'Cancel'); no.type = 'button';
        ask.appendChild(yes); ask.appendChild(no);
        rm.insertAdjacentElement('afterend', ask);
        no.addEventListener('click', function () { ask.remove(); rm.classList.remove('d-none'); });
        yes.addEventListener('click', function () {
          yes.disabled = true;
          upSend('POST', '/remove').then(function (res) {
            ask.remove(); rm.classList.remove('d-none');
            if (!res.ok) { upMsg('danger', res.data.error || 'Could not remove this person.'); return; }
            if (opts.onRemoved) opts.onRemoved(); else window.location.href = rosterUrl;
          }, function () { ask.remove(); rm.classList.remove('d-none'); upMsg('danger', 'Could not remove this person.'); });
        });
        yes.focus();
      });
      row.appendChild(rm);
    }
    if (!row.childNodes.length) row.appendChild(upEl('span', 'text-muted', 'No actions available.'));
    sec.appendChild(row);
    return sec;
  }
  function upRender(d) {
    root.querySelector('#person-name').textContent = d.user.name || 'Person';
    var body = root.querySelector('#person-body');
    var project = d.project || {};
    body.replaceChildren(
      upEl('div', 'text-muted mb-2', 'Project ' + (project.project_id || projectId) + (project.project_name ? ' · ' + project.project_name : '')),
      upProfile(d),
      upActions(d),
      upAccess(d),
      upPhones(d),
      upFold('Activity: submissions in this project', d.activity.submissions, 'No submission activity in this project.', function (a) {
        return upWhen(a.at) + ' · ' + a.action + ' · ' + a.form_id;
      }),
      upFold('Activity: account', d.activity.events, 'No account events.', function (ev) {
        return upWhen(ev.at) + ' · ' + ev.type.replace(/_/g, ' ') + (ev.actor_name ? ' · by ' + ev.actor_name : '');
      })
    );
  }
  function upLoad() {
    fetch(upBase(), { headers: { 'Accept': 'application/json' } })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, data: d }; }); })
      .then(function (res) {
        if (root._personMountSeq !== mountSeq) return;
        if (!res.ok) { root.querySelector('#person-body').replaceChildren(upEl('div', 'text-danger', res.data.error || 'Could not load this person.')); return; }
        upRender(res.data);
      }, function () { root.querySelector('#person-body').replaceChildren(upEl('div', 'text-danger', 'Could not load this person.')); });
  }
  upLoad();
  }
  window.mountProjectPerson = mount;
  var pageRoot = document.getElementById('person-root');
  if (pageRoot) mount(pageRoot);
}());
