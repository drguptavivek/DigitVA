(function () {
  'use strict';

  /* ── Constants ── */
  const CONFIG = window.DM_DASHBOARD_CONFIG || {};
  const CSRF = CONFIG.csrfToken || '';
  const LS_KEY = 'digitva.data_manager.table_state.v2';
  const SELECTED_SID_KEY = 'digitva.data_manager.selected_sid.v1';
  const CHARTJS_SRC = CONFIG.chartJsSrc || '';
  const TOM_SELECT_SRC = CONFIG.tomSelectSrc || '';

  /* ── Column definitions (toggleable metadata) ── */
  const TOGGLEABLE_COLS = [
    { field: 'project_id',        label: 'Project' },
    { field: 'va_submission_date',label: 'Submitted' },
    { field: 'va_data_collector', label: 'Data Collector' },
    { field: 'attachment_count',  label: 'Attachments' },
    { field: 'has_smartva',       label: 'SmartVA Status' },
    { field: 'analytics_age_band',label: 'Age Group' },
    { field: 'va_deceased_gender',label: 'Gender' },
    { field: 'odk_sync_status',   label: 'ODK Sync' },
    { field: 'va_dmreview_createdat', label: 'Flagged At' },
    { field: 'va_consent',           label: 'Consent' },
  ];
  /* fields hidden by default */
  const DEFAULT_HIDDEN = new Set([
    'project_id', 'va_data_collector', 'attachment_count',
    'analytics_age_band', 'va_deceased_gender', 'odk_sync_status',
    'va_dmreview_createdat', 'va_consent'
  ]);

  /* ── Filter state ──
     odk_sync defaults to 'in_sync': submissions retired from ODK are hidden
     until asked for. See docs/policy/odk-retired-submissions.md. */
  const DEFAULT_FILTERS = Object.freeze({
    search: '',
    project: '',
    site: '',
    date_from: '',
    date_to: '',
    death_from: '',
    death_to: '',
    odk_status: '',
    smartva: '',
    age_group: '',
    gender: '',
    odk_sync: 'in_sync',
    workflow: '',
    visit_note: '',
    org_unit: '',
  });
  let currentFilters = { ...DEFAULT_FILTERS };
  let currentPage = 1;
  let currentPageSize = 25;
  let pendingInitialPageRestore = null;
  let currentSort = {
    field: 'va_submission_date',
    dir: 'desc',
  };
  let selectedSid = '';
  let pendingSelectedSidRestore = '';

  /* ── Column visibility state ── */
  let colVisibility = {};
  TOGGLEABLE_COLS.forEach(c => {
    colVisibility[c.field] = !DEFAULT_HIDDEN.has(c.field);
  });

  /* Restore any filter left blank by older saved state to its default, so
     the ODK-sync default cannot be lost by a stale localStorage entry. */
  function applyFilterDefaults() {
    Object.entries(DEFAULT_FILTERS).forEach(([key, value]) => {
      if (!currentFilters[key]) currentFilters[key] = value;
    });
  }

  /* ── Load persisted state ── */
  function loadPersistedState() {
    try {
      const raw = localStorage.getItem(LS_KEY);
      if (!raw) return;
      const saved = JSON.parse(raw);
      if (saved.filters) Object.assign(currentFilters, saved.filters);
      if (saved.colVisibility) Object.assign(colVisibility, saved.colVisibility);
      if (Number.isInteger(saved.page) && saved.page > 0) currentPage = saved.page;
      if (Number.isInteger(saved.pageSize) && saved.pageSize > 0) currentPageSize = saved.pageSize;
      if (saved.sort && typeof saved.sort.field === 'string' && typeof saved.sort.dir === 'string') {
        currentSort = {
          field: saved.sort.field,
          dir: saved.sort.dir === 'asc' ? 'asc' : 'desc',
        };
      }
      if (typeof saved.selectedSid === 'string') {
        selectedSid = saved.selectedSid.trim();
      } else if (typeof saved.selected_sid === 'string') {
        selectedSid = saved.selected_sid.trim();
      }
    } catch (_) { /* ignore */ }
    applyFilterDefaults();
  }

  function loadStateFromUrl() {
    const params = new URLSearchParams(window.location.search);
    ['search', 'project', 'site', 'date_from', 'date_to', 'death_from', 'death_to', 'odk_status', 'smartva', 'age_group', 'gender', 'odk_sync', 'workflow', 'visit_note', 'org_unit']
      .forEach(key => {
        if (params.has(key)) currentFilters[key] = params.get(key) || '';
      });
    const pageParam = Number.parseInt(params.get('page') || '', 10);
    const sizeParam = Number.parseInt(params.get('size') || '', 10);
    const sortFieldParam = (params.get('sort_field') || '').trim();
    const sortDirParam = (params.get('sort_dir') || '').trim().toLowerCase();
    const selectedSidParam = (params.get('selected_sid') || '').trim();
    if (Number.isInteger(pageParam) && pageParam > 0) currentPage = pageParam;
    if (Number.isInteger(sizeParam) && sizeParam > 0) currentPageSize = sizeParam;
    if (sortFieldParam) {
      currentSort = {
        field: sortFieldParam,
        dir: sortDirParam === 'asc' ? 'asc' : 'desc',
      };
    }
    if (selectedSidParam) {
      selectedSid = selectedSidParam;
    } else {
      try {
        const storedSid = (localStorage.getItem(SELECTED_SID_KEY) || '').trim();
        if (storedSid) selectedSid = storedSid;
      } catch (_) { /* ignore */ }
    }
    pendingInitialPageRestore = currentPage > 1 ? currentPage : null;
    pendingSelectedSidRestore = selectedSid;
    applyFilterDefaults();
  }

  function saveState() {
    try {
      localStorage.setItem(LS_KEY, JSON.stringify({
        filters: currentFilters,
        colVisibility,
        page: currentPage,
        pageSize: currentPageSize,
        sort: currentSort,
        selectedSid,
      }));
    } catch (_) { /* ignore */ }
  }

  function setSelectedSid(nextSid, options) {
    const opts = Object.assign(
      {
        redraw: true,
        persist: true,
        scheduleRestore: false,
        updateUrl: true,
      },
      options || {},
    );
    selectedSid = (nextSid || '').trim();
    if (opts.persist) {
      try {
        if (selectedSid) localStorage.setItem(SELECTED_SID_KEY, selectedSid);
        else localStorage.removeItem(SELECTED_SID_KEY);
      } catch (_) { /* ignore */ }
    }
    if (opts.scheduleRestore) {
      pendingSelectedSidRestore = selectedSid;
    }
    saveState();
    if (opts.updateUrl) updateBrowserUrl();
    if (opts.redraw && gridApi) {
      gridApi.redrawRows();
    }
  }

  function tryRestoreSelectedSid(rows) {
    if (!gridApi || !pendingSelectedSidRestore) return;
    const targetSid = pendingSelectedSidRestore;
    const hasTargetRow = (rows || []).some(row => row && row.va_sid === targetSid);
    if (!hasTargetRow) return;
    pendingSelectedSidRestore = '';
    window.setTimeout(() => {
      const rowNode = gridApi.getRowNode(targetSid);
      if (!rowNode) return;
      gridApi.ensureNodeVisible(rowNode, 'middle');
      gridApi.redrawRows();
    }, 0);
  }

  /* ── Filter-options cache ── */
  let filterOptions = { projects: [], sites: [], genders: [], org_units: [] };
  let filterOptionsPromise = null;

  /* ── Tom Select instances ── */
  let tsProjectFilter = null;
  let tsSiteFilter = null;
  let tsOrgUnitFilter = null;
  let tsSyncProject = null;
  let tsSyncSite = null;
  let tomSelectLoader = null;

  /* ── Chart instances ── */
  let chartProjectSite = null;
  let chartAgeBand = null;
  let chartSex = null;
  let chartWorkflowDist = null;
  let chartJsLoader = null;

  /* ── Workflow state display config ── */
  const WORKFLOW_STATE_CONFIG = {
    attachment_sync_pending:       { label: 'Attachment Sync Queue',    color: '#6366f1' },
    ready_for_coding:             { label: 'Ready for Coding',         color: '#3b82f6' },
    smartva_pending:              { label: 'SmartVA Queue',            color: '#0891b2' },
    screening_pending:            { label: 'Screening Pending',        color: '#64748b' },
    coding_in_progress:           { label: 'Coding In Progress',       color: '#f59e0b' },
    coder_step1_saved:            { label: 'Step 1 Saved',             color: '#fbbf24' },
    not_codeable_by_coder:        { label: 'Not Codeable (Coder)',     color: '#d97706' },
    coder_finalized:              { label: 'Coder Finalized',          color: '#10b981' },
    reviewer_eligible:            { label: 'Coded — Reviewer Eligible', color: '#059669' },
    reviewer_coding_in_progress:  { label: 'Reviewer Coding',         color: '#047857' },
    reviewer_finalized:           { label: 'Reviewer Finalized',       color: '#065f46' },
    finalized_upstream_changed:   { label: 'Upstream Changed',         color: '#9333ea' },
    sent_back_for_revision:       { label: 'Sent Back for Revision',   color: '#0d9488' },
    not_codeable_by_data_manager: { label: 'Not Codeable — DM',        color: '#ea580c' },
    consent_refused:              { label: 'Consent Refused',          color: '#dc2626' },
  };

  /* ── AG Grid instance ── */
  let gridApi = null;

  /* ── Poll handles ── */
  let syncRunsPollInterval = null;
  let upstreamChangesModal = null;
  let upstreamConfirmModal = null;

  /* ════════════════════════════════════════════════════
     UTILITY
     ════════════════════════════════════════════════════ */
  function toast(msg, type) {
    if (window.showAppToast) window.showAppToast(msg, type || 'info');
  }

  function escapeHtml(value) {
    return String(value == null ? '' : value)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function jsonFetch(url, opts) {
    const defaults = {
      headers: {
        'Accept': 'application/json',
        'X-CSRFToken': CSRF,
      }
    };
    return fetch(url, Object.assign({}, defaults, opts)).then(r => {
      if (!r.ok) return r.json().catch(() => ({})).then(body => {
        throw new Error(body.error || body.message || `HTTP ${r.status}`);
      });
      return r.json();
    });
  }

  function loadChartJs() {
    if (window.Chart) {
      return Promise.resolve(window.Chart);
    }
    if (chartJsLoader) {
      return chartJsLoader;
    }
    chartJsLoader = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = CHARTJS_SRC;
      script.async = true;
      script.onload = () => resolve(window.Chart);
      script.onerror = () => reject(new Error('Failed to load Chart.js'));
      document.head.appendChild(script);
    });
    return chartJsLoader;
  }

  function loadTomSelect() {
    if (window.TomSelect) {
      return Promise.resolve(window.TomSelect);
    }
    if (tomSelectLoader) {
      return tomSelectLoader;
    }
    tomSelectLoader = new Promise((resolve, reject) => {
      const script = document.createElement('script');
      script.src = TOM_SELECT_SRC;
      script.async = true;
      script.onload = () => resolve(window.TomSelect);
      script.onerror = () => reject(new Error('Failed to load Tom Select'));
      document.head.appendChild(script);
    });
    return tomSelectLoader;
  }

  function escapeHtml(value) {
    return String(value ?? '')
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;')
      .replace(/'/g, '&#39;');
  }

  function renderUpstreamChangedFieldsTable(payload) {
    const renderTable = (fields) => {
      const rows = fields.map((field) => {
        const contextParts = [field.field_id];
        if (field.category_code) contextParts.push(field.category_code);
        if (field.subcategory_code) contextParts.push(field.subcategory_code);

        return `
          <tr>
            <td>
              <div class="fw-semibold">${escapeHtml(field.field_label || field.field_id)}</div>
              <div class="small text-muted">${escapeHtml(contextParts.join(' · '))}</div>
            </td>
            <td class="text-break">${escapeHtml(field.previous_value_display)}</td>
            <td class="text-break">${escapeHtml(field.current_value_display)}</td>
          </tr>
        `;
      }).join('');

      return `
        <div class="table-responsive dm-upstream-changes-table">
          <table class="table table-sm align-middle mb-0">
            <thead>
              <tr>
                <th style="min-width: 240px;">Field</th>
                <th style="min-width: 220px;">Older Values</th>
                <th style="min-width: 220px;">New Values</th>
              </tr>
            </thead>
            <tbody>${rows}</tbody>
          </table>
        </div>
      `;
    };

    const substantiveFields = payload.changed_fields || [];
    const formattingOnlyFields = payload.formatting_only_changed_fields || [];
    const nonSubstantiveFields = payload.non_substantive_changed_fields || [];
    const sections = [];

    if (substantiveFields.length) {
      sections.push(`
        <div class="mb-4">
          <h6 class="fw-bold text-primary mb-3">Data Changes</h6>
          ${renderTable(substantiveFields)}
        </div>
      `);
    } else {
      sections.push('<div class="alert alert-secondary">No data changes were found for this upstream update.</div>');
    }

    if (nonSubstantiveFields.length) {
      sections.push(`
        <div>
          <h6 class="fw-bold text-secondary mb-3">Metadata Changes</h6>
          <p class="text-muted small mb-3">These are operational metadata differences rather than form-answer data changes.</p>
          ${renderTable(nonSubstantiveFields)}
        </div>
      `);
    }

    if (formattingOnlyFields.length) {
      sections.push(`
        <div class="mt-4">
          <h6 class="fw-bold text-secondary mb-3">Formatting-Only Changes</h6>
          <p class="text-muted small mb-3">These values normalize to the same business value and differ only by formatting such as whitespace or decimal rendering.</p>
          ${renderTable(formattingOnlyFields)}
        </div>
      `);
    }

    return sections.join('');
  }

  function getUpstreamChangeDetailsUrl(sid) {
    return `/api/v1/data-management/submissions/${encodeURIComponent(sid)}/upstream-change-details`;
  }

  function showUpstreamChangesModal(sid, formId) {
    const modalEl = document.getElementById('dm-upstream-changes-modal');
    const formIdEl = document.getElementById('dm-upstream-changes-modal-form-id');
    const sidEl = document.getElementById('dm-upstream-changes-modal-sid');
    const bodyEl = document.getElementById('dm-upstream-changes-modal-body');
    const actionBlockEl = document.getElementById('dm-upstream-action-block');
    const acceptBtn = document.getElementById('dm-modal-accept-upstream-btn');
    const rejectBtn = document.getElementById('dm-modal-reject-upstream-btn');
    if (!modalEl || !formIdEl || !sidEl || !bodyEl || !actionBlockEl || !acceptBtn || !rejectBtn) return;

    if (!upstreamChangesModal) {
      upstreamChangesModal = new bootstrap.Modal(modalEl);
    }

    const setActionButtonsEnabled = (enabled) => {
      actionBlockEl.classList.toggle('d-none', !enabled);
      acceptBtn.disabled = !enabled;
      rejectBtn.disabled = !enabled;
    };

    acceptBtn.dataset.sid = sid;
    rejectBtn.dataset.sid = sid;
    setActionButtonsEnabled(false);
    formIdEl.textContent = formId ? `VA Form ID: ${formId}` : '';
    sidEl.textContent = sid;
    bodyEl.innerHTML = '<div class="text-muted">Loading changed fields…</div>';
    upstreamChangesModal.show();

    jsonFetch(getUpstreamChangeDetailsUrl(sid))
      .then((payload) => {
        setActionButtonsEnabled(true);
        bodyEl.innerHTML = renderUpstreamChangedFieldsTable(payload);
      })
      .catch((err) => {
        setActionButtonsEnabled(false);
        bodyEl.innerHTML = `<div class="alert alert-danger mb-0">${escapeHtml(err.message)}</div>`;
      });
  }

  /* ════════════════════════════════════════════════════
     AG GRID CELL RENDERERS
     ════════════════════════════════════════════════════ */
  class SmartVARenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const row = params.data || {};
      if (row.workflow_state === 'consent_refused') {
        this.eGui.innerHTML = '<span class="badge bg-secondary">Ineligible</span>';
      } else if (row.has_smartva_failed) {
        this.eGui.innerHTML = '<span class="badge bg-danger">Failed</span>';
      } else if (params.value) {
        this.eGui.innerHTML = '<span class="badge bg-success">Available</span>';
      } else {
        this.eGui.innerHTML = '<span class="badge bg-secondary">Missing</span>';
      }
    }
    getGui() { return this.eGui; }
  }

  class OdkStatusRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const v = params.value;
      const row = params.data || {};
      if (v === 'hasIssues') {
        let tip = '';
        if (Array.isArray(row.va_odk_reviewcomments) && row.va_odk_reviewcomments.length) {
          tip = row.va_odk_reviewcomments.map(c => c.body || '').filter(Boolean).join(' | ');
        }
        const esc = tip.replace(/"/g, '&quot;');
        this.eGui.innerHTML = `<span class="badge bg-warning text-dark dm-has-issues-badge"${esc ? ` title="${esc}"` : ''}>Has Issues</span>`;
      } else if (v === 'approved') {
        this.eGui.innerHTML = '<span class="badge bg-info text-dark">Approved</span>';
      } else {
        this.eGui.innerHTML = '<span class="badge bg-light text-dark border">No review state</span>';
      }
    }
    getGui() { return this.eGui; }
  }

  class OdkSyncRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      this.eGui.innerHTML = params.value === 'missing_in_odk'
        ? '<span class="badge bg-danger">Missing In ODK</span>'
        : '<span class="badge bg-success">In Sync</span>';
    }
    getGui() { return this.eGui; }
  }

  class WorkflowRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const state = params.value;
      const label = (params.data && params.data.workflow_label) || state || '';
      if (params.data && params.data.revision_requested) {
        // Any open send-back or reopen, a Not codeable one included.
        this.eGui.innerHTML = `<span class="badge" style="background:#0d9488;">${label}</span>`;
        return;
      }
      if (state === 'finalized_upstream_changed') {
        // A send-back or reopen shares the state with an ODK change; the
        // server marks it (revision_requested) and labels it.
        const colour = params.data && params.data.revision_requested ? '#0d9488' : '#9333ea';
        this.eGui.innerHTML = `<span class="badge" style="background:${colour};">${label}</span>`;
        return;
      }
      let cls = 'bg-light text-dark border';
      if (state === 'not_codeable_by_data_manager') cls = 'bg-danger';
      else if (state === 'not_codeable_by_coder') cls = 'bg-warning text-dark';
      else if (state === 'attachment_sync_pending') cls = 'text-white';
      else if (state === 'ready_for_coding') cls = 'bg-primary';
      else if (state === 'smartva_pending') cls = 'bg-info text-dark';
      else if (state === 'screening_pending') cls = 'bg-secondary';
      if (state === 'attachment_sync_pending') {
        this.eGui.innerHTML = '<span class="badge" style="background:#6366f1;">'
          + `${label}</span>`;
        return;
      }
      this.eGui.innerHTML = `<span class="badge ${cls}">${label}</span>`;
    }
    getGui() { return this.eGui; }
  }

  class AttachmentsRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const v = parseInt(params.value, 10) || 0;
      this.eGui.className = 'dm-attachment-count';
      this.eGui.innerHTML = `<i class="fa-regular fa-paperclip text-muted"></i>${v}`;
    }
    getGui() { return this.eGui; }
  }

  class ActionsRenderer {
    init(params) {
      this.eGui = document.createElement('div');
      this.eGui.className = 'dm-action-cell';
      const sid = params.data ? params.data.va_sid : '';
      const state = params.data ? params.data.workflow_state : '';
      if (!sid) {
        this.eGui.innerHTML = '—';
        return;
      }
      if (CONFIG.viewOnly) {
        // Viewers open the read-only area view; no data-manager actions.
        this.eGui.innerHTML = `
          <a href="/coding/area/${encodeURIComponent(sid)}" class="btn btn-sm btn-outline-primary py-0 px-1 dm-nav-link" data-sid="${sid}">View</a>`;
      } else if (params.data.revision_requested) {
        // Send-back / reopen: there is no upstream ODK data to review, only a
        // request to cancel while the interviewer revises.
        this.eGui.innerHTML = `
          <a href="/data-management/view/${sid}" class="btn btn-sm btn-outline-primary py-0 px-1 dm-nav-link" data-sid="${sid}">View</a>
          <button class="btn btn-sm btn-outline-danger py-0 px-1 dm-cancel-revision-btn" data-sid="${sid}">Cancel request</button>`;
      } else if ((state === 'not_codeable_by_coder' || state === 'not_codeable_by_data_manager')
                 && params.data.form_source === 'web') {
        // A web or device Not codeable stays with the DM until sent back.
        this.eGui.innerHTML = `
          <a href="/data-management/view/${sid}" class="btn btn-sm btn-outline-primary py-0 px-1 dm-nav-link" data-sid="${sid}">View</a>
          <button class="btn btn-sm btn-outline-warning py-0 px-1 dm-send-back-nc-btn" data-sid="${sid}">Send back</button>`;
      } else if (state === 'finalized_upstream_changed') {
        const formId = params.data ? params.data.va_uniqueid_masked : '';
        this.eGui.innerHTML = `
          <a href="/data-management/view/${sid}" class="btn btn-sm btn-outline-primary py-0 px-1 dm-nav-link" data-sid="${sid}">View</a>
          <button class="btn btn-sm btn-outline-secondary py-0 px-1 dm-view-changes-btn" data-sid="${sid}" data-form-id="${formId || ''}">View Changes</button>`;
      } else {
        this.eGui.innerHTML = `
          <a href="/data-management/view/${sid}" class="btn btn-sm btn-outline-primary py-0 px-1 dm-nav-link" data-sid="${sid}">View</a>
          <a href="/data-management/submissions/${sid}/odk-edit" target="_blank" class="btn btn-sm btn-outline-secondary py-0 px-1 dm-nav-link" data-sid="${sid}">Edit</a>`;
      }
    }
    getGui() { return this.eGui; }
  }

  /* Visit note of a nameless consent refusal. The server sends the date only
     (redacted: true) to a viewer who may not see personal data. textContent
     only: the address and remarks are free text. */
  class VisitNoteRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const note = params.value;
      if (!note) {
        this.eGui.textContent = '—';
        return;
      }
      const date = note.date ? String(note.date).slice(0, 10) : '';
      if (note.redacted) {
        this.eGui.textContent = `${date} (address withheld)`.trim();
        return;
      }
      this.eGui.textContent = [date, note.address].filter(Boolean).join(' · ');
      if (note.remarks) this.eGui.title = note.remarks;
    }
    getGui() { return this.eGui; }
  }

  class DateRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const v = params.value;
      this.eGui.textContent = v ? String(v).slice(0, 10) : '—';
    }
    getGui() { return this.eGui; }
  }

  class DateTimeRenderer {
    init(params) {
      this.eGui = document.createElement('span');
      const v = params.value;
      this.eGui.textContent = v ? String(v).slice(0, 16).replace('T', ' ') : '—';
    }
    getGui() { return this.eGui; }
  }

  /* ════════════════════════════════════════════════════
     AG GRID SETUP
     ════════════════════════════════════════════════════ */
  function buildColumnDefs() {
    return [
      { field: 'project_id', headerName: 'Project', width: 90, hide: colVisibility.project_id === false },
      { field: 'site_id', headerName: 'Site', width: 90 },
      { field: 'va_submission_date', headerName: 'Submitted', width: 105, cellRenderer: DateRenderer, hide: colVisibility.va_submission_date === false },
      // The case number (docs/policy/case-numbers.md); the masked id until the case has one.
      { field: 'va_uniqueid_masked', headerName: 'Case number', width: 150,
        valueGetter: (params) => (params.data ? (params.data.case_label || params.data.va_uniqueid_masked) : '') },
      { field: 'va_data_collector', headerName: 'Data Collector', width: 130, hide: colVisibility.va_data_collector === false },
      { field: 'attachment_count', headerName: 'Attachments', width: 100, cellRenderer: AttachmentsRenderer, hide: colVisibility.attachment_count === false },
      { field: 'has_smartva', headerName: 'SmartVA Status', width: 120, cellRenderer: SmartVARenderer, hide: colVisibility.has_smartva === false },
      { field: 'analytics_age_band', headerName: 'Age Group', width: 100, hide: colVisibility.analytics_age_band === false },
      { field: 'va_deceased_gender', headerName: 'Gender', width: 85, hide: colVisibility.va_deceased_gender === false },
      { field: 'va_odk_reviewstate', headerName: 'ODK Status', width: 120, cellRenderer: OdkStatusRenderer },
      { field: 'odk_sync_status', headerName: 'ODK Sync', width: 110, cellRenderer: OdkSyncRenderer, hide: colVisibility.odk_sync_status === false },
      { field: 'workflow_state', headerName: 'Workflow State', width: 150, cellRenderer: WorkflowRenderer },
      { field: 'coded_on', headerName: 'Coded On', width: 135, cellRenderer: DateTimeRenderer },
      { field: 'coded_by', headerName: 'Coded By', width: 150 },
      { field: 'va_dmreview_createdat', headerName: 'Flagged At', width: 115, cellRenderer: DateTimeRenderer, hide: colVisibility.va_dmreview_createdat === false },
      { field: 'va_consent', headerName: 'Consent', width: 120, hide: colVisibility.va_consent === false },
      { field: 'visit_note', headerName: 'Visit note', width: 260, cellRenderer: VisitNoteRenderer, sortable: false },
      { field: '_actions', headerName: 'Actions', width: 220, cellRenderer: ActionsRenderer, sortable: false },
    ];
  }

  function initTable() {
    const container = document.getElementById('dm-table');
    const gridOptions = {
      theme: agGrid.themeAlpine,
      columnDefs: buildColumnDefs(),
      defaultColDef: {
        sortable: true,
        resizable: true,
        filter: false,
      },
      pagination: true,
      paginationPageSize: currentPageSize,
      paginationPageSizeSelector: [10, 25, 50, 100],
      rowModelType: 'infinite',
      cacheBlockSize: currentPageSize,
      infiniteInitialRowCount: 1,
      maxBlocksInCache: 10,
      getRowId: params => params.data && params.data.va_sid,
      rowClassRules: {
        'dm-selected-row': params => !!selectedSid && !!params.data && params.data.va_sid === selectedSid,
      },
      onGridReady: (params) => {
        if (currentSort && currentSort.field) {
          params.api.applyColumnState({
            defaultState: { sort: null },
            state: [{ colId: currentSort.field, sort: currentSort.dir }],
          });
        }
        const ds = createDataSource();
        params.api.setGridOption('datasource', ds);
        if (currentPageSize !== params.api.paginationGetPageSize()) {
          params.api.setGridOption('paginationPageSize', currentPageSize);
          params.api.setGridOption('cacheBlockSize', currentPageSize);
          params.api.setGridOption('datasource', createDataSource());
        }
      },
      onSortChanged: (params) => {
        const sorted = (params.api.getColumnState() || []).find(col => col.sort);
        if (sorted && sorted.colId) {
          currentSort = {
            field: sorted.colId,
            dir: sorted.sort === 'asc' ? 'asc' : 'desc',
          };
        } else {
          currentSort = {
            field: 'va_submission_date',
            dir: 'desc',
          };
        }
        currentPage = 1;
        saveState();
        updateBrowserUrl();
      },
      onRowClicked: (params) => {
        const sid = params && params.data ? params.data.va_sid : '';
        if (!sid) return;
        setSelectedSid(sid, { redraw: true, persist: true, scheduleRestore: false, updateUrl: true });
      },
      onPaginationChanged: (params) => {
        if (!params.api) return;
        const nextPage = params.api.paginationGetCurrentPage() + 1;
        const nextPageSize = params.api.paginationGetPageSize();
        const suppressBootstrapPaginationEvent =
          pendingInitialPageRestore &&
          pendingInitialPageRestore > 1 &&
          nextPage === 1;
        if (suppressBootstrapPaginationEvent) {
          currentPageSize = nextPageSize;
          console.log('[DM] paginationChanged suppressed during restore', {
            requestedPage: pendingInitialPageRestore,
            emittedPage: nextPage,
            size: nextPageSize,
          });
          return;
        }
        const pageChanged = nextPage !== currentPage;
        const sizeChanged = nextPageSize !== currentPageSize;
        currentPage = nextPage;
        currentPageSize = nextPageSize;
        if (pendingInitialPageRestore && nextPage === pendingInitialPageRestore) {
          pendingInitialPageRestore = null;
        }
        saveState();
        updateBrowserUrl();
        console.log('[DM] paginationChanged', {
          page: currentPage,
          size: currentPageSize,
          pageChanged,
          sizeChanged,
        });
      },
      onBodyScrollEnd: () => {
        // Lazy-init tooltips for visible rows
        document.querySelectorAll('.dm-has-issues-badge[title]').forEach(badge => {
          if (!badge._bsTooltip) {
            badge._bsTooltip = new bootstrap.Tooltip(badge, { placement: 'top', trigger: 'hover' });
          }
        });
      },
    };

    gridApi = agGrid.createGrid(container, gridOptions);

    container.addEventListener('click', e => {
      const navLink = e.target.closest('.dm-nav-link');
      if (!navLink) return;
      const sid = (navLink.dataset.sid || '').trim();
      if (!sid) return;
      setSelectedSid(sid, { redraw: false, persist: true, scheduleRestore: true, updateUrl: true });
    });

    /* Accept upstream ODK change */
    container.addEventListener('click', e => {
      const btn = e.target.closest('.dm-view-changes-btn');
      if (!btn) return;
      const sid = btn.dataset.sid;
      const formId = btn.dataset.formId || '';
      if (!sid) return;
      showUpstreamChangesModal(sid, formId);
    });

  }

  function initUpstreamChangesModalActions() {
    const acceptBtn = document.getElementById('dm-modal-accept-upstream-btn');
    const rejectBtn = document.getElementById('dm-modal-reject-upstream-btn');
    const confirmEl = document.getElementById('dm-upstream-confirm-modal');
    const confirmTitleEl = document.getElementById('dm-upstream-confirm-title');
    const confirmBodyEl = document.getElementById('dm-upstream-confirm-body');
    const confirmSubmitBtn = document.getElementById('dm-upstream-confirm-submit-btn');
    if (!acceptBtn || !rejectBtn || !confirmEl || !confirmTitleEl || !confirmBodyEl || !confirmSubmitBtn) return;

    const openConfirm = ({ sid, action, title, body, buttonClass, buttonLabel }) => {
      if (!upstreamConfirmModal) {
        upstreamConfirmModal = new bootstrap.Modal(confirmEl);
      }
      confirmTitleEl.textContent = title;
      confirmBodyEl.textContent = body;
      confirmSubmitBtn.className = `btn btn-sm ${buttonClass}`;
      confirmSubmitBtn.textContent = buttonLabel;
      confirmSubmitBtn.dataset.sid = sid;
      confirmSubmitBtn.dataset.action = action;
      upstreamConfirmModal.show();
    };

    acceptBtn.addEventListener('click', () => {
      const sid = acceptBtn.dataset.sid;
      if (!sid) return;
      openConfirm({
        sid,
        action: 'accept',
        title: 'Confirm Accept And Recode',
        body: 'This will clear the current finalized cause-of-death decision and return the submission to coding using the new ODK data.',
        buttonClass: 'btn-success',
        buttonLabel: 'Accept And Recode',
      });
    });

    rejectBtn.addEventListener('click', () => {
      const sid = rejectBtn.dataset.sid;
      if (!sid) return;
      openConfirm({
        sid,
        action: 'reject',
        title: 'Confirm Keep Current ICD Decision',
        body: 'This will adopt the latest ODK data while preserving the current finalized cause-of-death decision and keeping the submission finalized.',
        buttonClass: 'btn-outline-danger',
        buttonLabel: 'Keep Current ICD Decision',
      });
    });

    document.addEventListener('click', e => {
      const btn = e.target.closest('.dm-cancel-revision-btn');
      if (!btn || !btn.dataset.sid) return;
      openConfirm({
        sid: btn.dataset.sid,
        action: 'cancel-revision',
        title: 'Confirm Cancel Revision Request',
        body: 'This cancels the send-back or reopen. The case returns to the state it was in before, with its coding untouched.',
        buttonClass: 'btn-danger',
        buttonLabel: 'Cancel Request',
      });
    });

    // Send a Not codeable web or device case back to its interviewer: the
    // coder's (or DM's) reason and remark first, then a fixed reason code.
    const SEND_BACK_REASONS = [
      ['missing_information', 'Missing information'],
      ['inconsistent_answers', 'Inconsistent answers'],
      ['wrong_respondent_or_case', 'Wrong respondent or case'],
      ['needs_clarification', 'Needs clarification'],
    ];
    document.addEventListener('click', e => {
      const btn = e.target.closest('.dm-send-back-nc-btn');
      if (!btn || !btn.dataset.sid || !gridApi) return;
      let row = null;
      gridApi.forEachNode(node => { if (node.data && node.data.va_sid === btn.dataset.sid) row = node.data; });
      const reason = (row && (row.not_codeable_reason_label || row.not_codeable_reason)) || '—';
      const remark = (row && row.not_codeable_remark) || '—';
      openConfirm({
        sid: btn.dataset.sid,
        action: 'send-back-nc',
        title: 'Send Back For Revision',
        body: `Not codeable reason: ${reason}\nRemark: ${remark}\n\nThe interviewer is asked to correct the interview. Choose why:`,
        buttonClass: 'btn-warning',
        buttonLabel: 'Send Back',
      });
      // textContent above keeps the free-text remark inert; the picker is built as DOM.
      confirmBodyEl.style.whiteSpace = 'pre-line';
      const select = document.createElement('select');
      select.className = 'form-select form-select-sm mt-2';
      select.id = 'dm-send-back-reason';
      SEND_BACK_REASONS.forEach(([value, text]) => select.add(new Option(text, value)));
      confirmBodyEl.appendChild(select);
    });

    const ACTION_LABELS = {
      'send-back-nc': 'Send Back',
      accept: 'Accept And Recode',
      reject: 'Keep Current ICD Decision',
      'cancel-revision': 'Cancel Request',
    };

    confirmSubmitBtn.addEventListener('click', () => {
      const sid = confirmSubmitBtn.dataset.sid;
      const action = confirmSubmitBtn.dataset.action;
      if (!sid || !action) return;
      confirmSubmitBtn.disabled = true;
      confirmSubmitBtn.textContent = '…';
      const path = action === 'cancel-revision' ? 'cancel-revision-request'
        : action === 'send-back-nc' ? 'send-back-not-codeable' : `${action}-upstream-change`;
      const opts = { method: 'POST' };
      if (action === 'send-back-nc') {
        const select = document.getElementById('dm-send-back-reason');
        opts.headers = { 'Accept': 'application/json', 'Content-Type': 'application/json', 'X-CSRFToken': CSRF };
        opts.body = JSON.stringify({ reason_code: select ? select.value : '' });
      }
      jsonFetch(`/api/v1/data-management/submissions/${sid}/${path}`, opts)
        .then(() => {
          if (action === 'send-back-nc') {
            toast('Sent back to the interviewer for revision', 'success');
          } else if (action === 'accept') {
            toast('Upstream change accepted for recoding — submission moved to SmartVA pending.', 'success');
          } else if (action === 'cancel-revision') {
            toast('Revision request cancelled', 'success');
          } else {
            toast('Latest ODK data adopted — current finalized ICD decision kept.', 'success');
          }
          if (upstreamConfirmModal) upstreamConfirmModal.hide();
          if (upstreamChangesModal) upstreamChangesModal.hide();
          loadKPIs();
          if (gridApi) {
            gridApi.deselectAll();
            gridApi.purgeInfiniteCache();
          }
        })
        .catch(err => toast(`${ACTION_LABELS[action]} failed: ` + err.message, 'danger'))
        .finally(() => {
          confirmSubmitBtn.disabled = false;
          confirmSubmitBtn.textContent = ACTION_LABELS[action];
        });
    });
  }

  function createDataSource() {
    return {
      getRows: (params) => {
        const sp = document.getElementById('dm-table-spinner');
        if (sp) sp.style.display = 'flex';

        const size = params.endRow - params.startRow;
        const page = Math.floor(params.startRow / Math.max(size, 1)) + 1;
        const suppressBootstrapUrlRewrite =
          pendingInitialPageRestore &&
          pendingInitialPageRestore > 1 &&
          page === 1;
        if (!suppressBootstrapUrlRewrite) {
          currentPage = page;
        }
        currentPageSize = size;

        const url = new URL('/api/v1/data-management/submissions', window.location.origin);
        url.searchParams.set('page', page);
        url.searchParams.set('size', size);

        // Add filters
        Object.entries(currentFilters).forEach(([k, v]) => {
          if (v !== '' && v != null) url.searchParams.set(k, v);
        });

        // Add sort
        if (params.sortModel && params.sortModel.length) {
          const s = params.sortModel[0];
          url.searchParams.set('sort[0][field]', s.colId);
          url.searchParams.set('sort[0][dir]', s.sort);
          currentSort = {
            field: s.colId,
            dir: s.sort === 'asc' ? 'asc' : 'desc',
          };
        } else if (currentSort && currentSort.field) {
          url.searchParams.set('sort[0][field]', currentSort.field);
          url.searchParams.set('sort[0][dir]', currentSort.dir);
        }

        console.log('[DM] grid.getRows request', {
          startRow: params.startRow,
          endRow: params.endRow,
          computedPage: page,
          size,
          sortModel: params.sortModel,
          filters: { ...currentFilters },
          url: url.toString(),
        });

        fetch(url.toString(), {
          headers: { 'Accept': 'application/json', 'X-CSRFToken': CSRF }
        })
          .then(r => r.json())
          .then(data => {
            if (sp) sp.style.display = 'none';
            const rows = data.data || [];
            const lastRow = Number.isInteger(data.total) ? data.total : undefined;
            console.log('[DM] grid.getRows response', {
              page: data.page,
              size: data.size,
              offset: data.offset,
              returnedCount: data.returned_count,
              hasMore: data.has_more,
              total: data.total,
              lastPage: data.last_page,
              rowSids: rows.map(row => row.va_sid),
            });
            if (!suppressBootstrapUrlRewrite) {
              currentPage = data.page || page;
            }
            currentPageSize = data.size || size;
            saveState();
            if (!suppressBootstrapUrlRewrite) {
              updateBrowserUrl();
            }
            params.successCallback(rows, lastRow);
            tryRestoreSelectedSid(rows);
            if (suppressBootstrapUrlRewrite && gridApi && pendingInitialPageRestore && pendingInitialPageRestore > 1) {
              const restorePage = pendingInitialPageRestore;
              console.log('[DM] restoring page after bootstrap response', {
                requestedPage: restorePage,
                total: data.total,
                lastPage: data.last_page,
              });
              window.setTimeout(() => {
                gridApi.paginationGoToPage(restorePage - 1);
              }, 0);
            }
          })
          .catch(err => {
            if (sp) sp.style.display = 'none';
            console.error('AG Grid data load error:', err);
            params.failCallback();
          });
      }
    };
  }

  /* ════════════════════════════════════════════════════
     COLUMN VISIBILITY UI
     ════════════════════════════════════════════════════ */
  function renderColVisibilityPanel() {
    const panel = document.getElementById('dm-col-visibility-panel');
    if (!panel) return;
    panel.innerHTML = '';
    TOGGLEABLE_COLS.forEach(col => {
      const visible = colVisibility[col.field] !== false;
      const btn = document.createElement('button');
      btn.type = 'button';
      btn.className = `btn btn-sm dm-col-toggle-btn ${visible ? 'btn-primary' : 'btn-outline-secondary'}`;
      btn.textContent = col.label;
      btn.dataset.field = col.field;
      btn.addEventListener('click', () => {
        colVisibility[col.field] = !colVisibility[col.field];
        if (gridApi) {
          gridApi.setColumnsVisible([col.field], colVisibility[col.field]);
        }
        saveState();
        renderColVisibilityPanel();
      });
      panel.appendChild(btn);
    });
  }

  /* ════════════════════════════════════════════════════
     FILTER PILLS
     ════════════════════════════════════════════════════ */
  const FILTER_LABELS = {
    search: 'Search',
    project: 'Project',
    site: 'Site',
    date_from: 'Submitted from',
    date_to: 'Submitted to',
    death_from: 'Died from',
    death_to: 'Died to',
    odk_status: 'ODK Status',
    smartva: 'SmartVA Status',
    age_group: 'Age Group',
    gender: 'Gender',
    odk_sync: 'ODK Sync',
    workflow: 'Workflow',
    visit_note: 'Visit note',
    org_unit: 'Org unit',
  };

  /* Filters whose pill never shows the raw URL value (an id, or a flag). */
  const FIXED_PILL_TEXT = { visit_note: 'Only cases with a visit note' };

  /* Filter values whose pill text differs from the raw query value. */
  const FILTER_VALUE_LABELS = {
    odk_sync: {
      missing_in_odk: 'Missing in ODK',
      all: 'All (incl. missing in ODK)',
    },
  };

  function renderFilterPills() {
    const hosts = [
      {
        container: document.getElementById('dm-filter-pills-container-top'),
        pills: document.getElementById('dm-filter-pills-top'),
      },
      {
        container: document.getElementById('dm-filter-pills-container'),
        pills: document.getElementById('dm-filter-pills'),
      },
    ];

    let hasAny = false;
    const renderTemplate = [];
    Object.entries(currentFilters).forEach(([key, val]) => {
      if (!val || val === DEFAULT_FILTERS[key]) return;
      hasAny = true;
      renderTemplate.push({
        key,
        value: FIXED_PILL_TEXT[key] || (key === 'org_unit' && orgUnitLabel(val)) || (FILTER_VALUE_LABELS[key] && FILTER_VALUE_LABELS[key][val]) || val,
        label: FILTER_LABELS[key] || key,
      });
    });

    hosts.forEach(({ container, pills }) => {
      if (!container || !pills) return;
      pills.innerHTML = '';

      renderTemplate.forEach(({ key, value, label }) => {
        const pill = document.createElement('span');
        pill.className = 'dm-filter-pill';
        pill.innerHTML = `<strong>${label}:</strong>&nbsp;${escapeHtml(value)}
          <button type="button" aria-label="Remove filter" data-filter-key="${key}">&#x2715;</button>`;
        pills.appendChild(pill);
      });

      container.style.display = hasAny ? 'block' : 'none';
      pills.querySelectorAll('button[data-filter-key]').forEach(btn => {
        btn.addEventListener('click', () => {
          const key = btn.dataset.filterKey;
          currentFilters[key] = DEFAULT_FILTERS[key];
          syncInputsFromState();
          applyFilters();
        });
      });
    });
  }

  /* ════════════════════════════════════════════════════
     SYNC INPUTS → STATE → TABLE
     ════════════════════════════════════════════════════ */
  function readInputsToFilters() {
    currentFilters.search    = document.getElementById('dm-search-input').value.trim();
    currentFilters.project   = tsProjectFilter ? tsProjectFilter.getValue().join(',') : '';
    currentFilters.site      = tsSiteFilter    ? tsSiteFilter.getValue().join(',')    : '';
    currentFilters.date_from = document.getElementById('dm-date-from').value;
    currentFilters.date_to   = document.getElementById('dm-date-to').value;
    currentFilters.death_from = document.getElementById('dm-death-from').value;
    currentFilters.death_to   = document.getElementById('dm-death-to').value;
    currentFilters.odk_status= document.getElementById('dm-odk-status-filter').value;
    currentFilters.smartva   = document.getElementById('dm-smartva-filter').value;
    currentFilters.age_group = document.getElementById('dm-age-group-filter').value;
    currentFilters.gender    = document.getElementById('dm-gender-filter').value;
    currentFilters.odk_sync  = document.getElementById('dm-odk-sync-filter').value;
    currentFilters.workflow  = document.getElementById('dm-workflow-filter').value;
    if (tsOrgUnitFilter) currentFilters.org_unit = tsOrgUnitFilter.getValue() || '';
  }

  function syncInputsFromState() {
    document.getElementById('dm-search-input').value = currentFilters.search || '';
    document.getElementById('dm-date-from').value    = currentFilters.date_from || '';
    document.getElementById('dm-date-to').value      = currentFilters.date_to || '';
    document.getElementById('dm-death-from').value   = currentFilters.death_from || '';
    document.getElementById('dm-death-to').value     = currentFilters.death_to || '';
    document.getElementById('dm-odk-status-filter').value = currentFilters.odk_status || '';
    document.getElementById('dm-smartva-filter').value    = currentFilters.smartva || '';
    document.getElementById('dm-age-group-filter').value  = currentFilters.age_group || '';
    document.getElementById('dm-gender-filter').value     = currentFilters.gender || '';
    document.getElementById('dm-odk-sync-filter').value   = currentFilters.odk_sync || DEFAULT_FILTERS.odk_sync;
    document.getElementById('dm-workflow-filter').value   = currentFilters.workflow || '';

    if (tsOrgUnitFilter) {
      tsOrgUnitFilter.clear(true);
      if (currentFilters.org_unit) tsOrgUnitFilter.addItem(currentFilters.org_unit, true);
    }
    if (tsProjectFilter) {
      const vals = currentFilters.project ? currentFilters.project.split(',') : [];
      tsProjectFilter.clear(true);
      vals.forEach(v => tsProjectFilter.addItem(v, true));
    }
    if (tsSiteFilter) {
      const vals = currentFilters.site ? currentFilters.site.split(',') : [];
      tsSiteFilter.clear(true);
      vals.forEach(v => tsSiteFilter.addItem(v, true));
    }
  }

  function applyFilters() {
    readInputsToFilters();
    currentPage = 1;
    saveState();
    updateBrowserUrl();
    console.log('[DM] applyFilters', {
      filters: { ...currentFilters },
      query: buildDashboardQuery(),
    });
    renderFilterPills();
    Promise.all([
      loadKPIs(),
      loadProjectSiteChart(),
      loadCoderDailyStats(),
      loadDemographicsCharts(),
    ]).catch(() => {});
    if (gridApi) {
      gridApi.paginationGoToFirstPage();
      gridApi.purgeInfiniteCache();
    }
  }

  function clearAllFilters() {
    currentFilters = { ...DEFAULT_FILTERS };
    currentPage = 1;
    syncInputsFromState();
    saveState();
    updateBrowserUrl();
    console.log('[DM] clearAllFilters', {
      filters: { ...currentFilters },
      query: buildDashboardQuery(),
    });
    renderFilterPills();
    Promise.all([
      loadKPIs(),
      loadProjectSiteChart(),
      loadCoderDailyStats(),
      loadDemographicsCharts(),
    ]).catch(() => {});
    if (gridApi) {
      gridApi.paginationGoToFirstPage();
      gridApi.purgeInfiniteCache();
    }
  }

  function buildDashboardQuery(options) {
    const includePagination = options && options.includePagination;
    const includeSelection = options && options.includeSelection;
    const params = new URLSearchParams();
    ['search', 'project', 'site', 'date_from', 'date_to', 'death_from', 'death_to', 'odk_status', 'smartva', 'age_group', 'gender', 'odk_sync', 'workflow', 'visit_note', 'org_unit']
      .forEach(key => {
        const value = currentFilters[key];
        if (value) params.set(key, value);
      });
    if (includePagination) {
      if (currentPage > 1) params.set('page', String(currentPage));
      if (currentPageSize !== 25) params.set('size', String(currentPageSize));
    }
    if (currentSort && currentSort.field) {
      params.set('sort_field', currentSort.field);
      params.set('sort_dir', currentSort.dir);
    }
    if (includeSelection && selectedSid) {
      params.set('selected_sid', selectedSid);
    }
    const query = params.toString();
    return query ? `?${query}` : '';
  }

  function buildExportUrl(kind) {
    const exportPathByKind = {
      data: '/api/v1/data-management/submissions/export.csv',
      coded_cod_snapshot: '/api/v1/data-management/submissions/export-coded-cod-snapshot.csv',
      smartva_input: '/api/v1/data-management/submissions/export-smartva-input.csv',
      smartva_input_raw: '/api/v1/data-management/submissions/export-smartva-input.csv',
      smartva_results: '/api/v1/data-management/submissions/export-smartva-results.csv',
      smartva_likelihoods: '/api/v1/data-management/submissions/export-smartva-likelihoods.csv',
    };
    const exportPath = exportPathByKind[kind] || exportPathByKind.data;
    const url = new URL(exportPath, window.location.origin);
    if (kind === 'smartva_input_raw') url.searchParams.set('for_processing', '1');
    ['search', 'project', 'site', 'date_from', 'date_to', 'death_from', 'death_to', 'odk_status', 'smartva', 'age_group', 'gender', 'odk_sync', 'workflow', 'visit_note', 'org_unit']
      .forEach(key => {
        const value = currentFilters[key];
        if (value) url.searchParams.set(key, value);
      });
    return url.toString();
  }

  /* Start a server-side export job, poll it, then navigate to the file (a 302 to S3: never fetched).
     A server without the job route (404/405) gets the old direct link. */
  function startExportJob(btn, kind) {
    if (btn.disabled) return;
    const label = btn.textContent;
    const live = document.getElementById('dm-export-status') || (() => {
      const el = document.createElement('div');
      el.id = 'dm-export-status';
      el.className = 'visually-hidden';
      el.setAttribute('aria-live', 'polite');
      document.body.appendChild(el);
      return el;
    })();
    const finish = (message, type) => {
      btn.disabled = false;
      btn.textContent = label;
      live.textContent = message || '';
      if (message) toast(message, type);
    };
    const query = buildExportUrl(kind).split('?')[1] || '';
    const params = new URLSearchParams(query);
    params.delete('for_processing');
    params.set('kind', kind);
    btn.disabled = true;
    btn.textContent = 'Preparing export…';
    live.textContent = 'Preparing export…';
    const headers = { 'Accept': 'application/json', 'X-CSRFToken': CSRF };
    const startedAt = Date.now();
    const poll = (job, polls) => {
      if (job.status === 'done' && job.download_url) {
        finish('');
        window.location.assign(job.download_url);
        return;
      }
      if (job.status === 'failed') { finish(job.error || 'The export failed. Try again.', 'danger'); return; }
      if (Date.now() - startedAt > 600000) { finish('The export is taking too long. Try again later.', 'danger'); return; }
      setTimeout(() => {
        fetch(job.status_url, { headers, credentials: 'same-origin' })
          .then(r => r.ok ? r.json() : Promise.reject(new Error(`HTTP ${r.status}`)))
          .then(next => poll(next, polls + 1))
          .catch(() => finish('The export failed. Try again.', 'danger'));
      }, polls < 2 ? 1000 : 2000);
    };
    fetch('/api/v1/data-management/submissions/export-jobs?' + params.toString(), { method: 'POST', headers, credentials: 'same-origin' })
      .then(r => {
        if (r.status === 404 || r.status === 405) { finish(''); window.location.assign(buildExportUrl(kind)); return null; }
        return r.json().catch(() => ({})).then(body => {
          if (!r.ok) throw new Error(body.error || body.message || `HTTP ${r.status}`);
          poll(body, 0);
        });
      })
      .catch(err => finish(err.message || 'The export failed. Try again.', 'danger'));
  }

  function updateBrowserUrl() {
    const nextUrl = `${window.location.pathname}${buildDashboardQuery({
      includePagination: true,
      includeSelection: true,
    })}`;
    console.log('[DM] updateBrowserUrl', {
      nextUrl,
      filters: { ...currentFilters },
      page: currentPage,
      size: currentPageSize,
    });
    window.history.replaceState(null, '', nextUrl);
  }

  /* ════════════════════════════════════════════════════
     FILTER OPTIONS — Tom Select init
     ════════════════════════════════════════════════════ */
  function initProjectTomSelect(opts) {
    const el = document.getElementById('dm-project-filter');
    if (!el) return;
    if (tsProjectFilter) tsProjectFilter.destroy();
    tsProjectFilter = new TomSelect(el, {
      plugins: ['remove_button'],
      maxOptions: 500,
      options: opts.map(p => ({ value: p, text: p })),
      placeholder: 'All projects…',
      onChange: () => cascadeSiteFilter(),
    });
  }

  function initSiteTomSelect(siteOpts) {
    const el = document.getElementById('dm-site-filter');
    if (!el) return;
    if (tsSiteFilter) tsSiteFilter.destroy();
    tsSiteFilter = new TomSelect(el, {
      plugins: ['remove_button'],
      maxOptions: 500,
      options: siteOpts.map(s => ({ value: s.site_id, text: s.site_id, project: s.project_id })),
      placeholder: 'All sites…',
    });
  }

  /* Single-select of the units in the viewer's scope (filter-options). A
     unit id from the URL that is not offered stays as the filter value (the
     server scopes it) but shows no label. */
  function initOrgUnitTomSelect(units, truncated) {
    const el = document.getElementById('dm-org-unit-filter');
    if (!el) return;
    if (tsOrgUnitFilter) tsOrgUnitFilter.destroy();
    tsOrgUnitFilter = new TomSelect(el, {
      maxOptions: 2000,
      options: [{ value: '', text: 'All org units' }].concat(
        units.map(u => ({ value: u.org_unit_id, text: u.label }))),
      allowEmptyOption: true,
      placeholder: truncated ? 'List shortened — type to search' : 'All org units…',
    });
  }

  function orgUnitLabel(id) {
    const hit = (filterOptions.org_units || []).find(u => u.org_unit_id === id);
    return hit ? hit.label : 'Selected area';
  }

  function cascadeSiteFilter() {
    if (!tsSiteFilter) return;
    const selectedProjects = tsProjectFilter ? tsProjectFilter.getValue() : [];
    const allSites = filterOptions.sites || [];
    const filtered = selectedProjects.length
      ? allSites.filter(s => selectedProjects.includes(s.project_id))
      : allSites;

    const current = tsSiteFilter.getValue();
    tsSiteFilter.clearOptions();
    filtered.forEach(s => tsSiteFilter.addOption({ value: s.site_id, text: s.site_id, project: s.project_id }));
    tsSiteFilter.refreshOptions(false);

    /* preserve selections that are still valid */
    const validSiteIds = new Set(filtered.map(s => s.site_id));
    const stillValid = current.filter(v => validSiteIds.has(v));
    tsSiteFilter.clear(true);
    stillValid.forEach(v => tsSiteFilter.addItem(v, true));
  }

  function populateGenderFilter(genders) {
    const sel = document.getElementById('dm-gender-filter');
    if (!sel) return;
    /* keep "All" option */
    while (sel.options.length > 1) sel.remove(1);
    genders.forEach(g => {
      const opt = document.createElement('option');
      opt.value = g;
      opt.textContent = g;
      sel.appendChild(opt);
    });
  }

  function loadFilterOptions() {
    if (filterOptionsPromise) {
      return filterOptionsPromise;
    }
    filterOptionsPromise = jsonFetch('/api/v1/data-management/filter-options')
      .then(data => {
        filterOptions = data;
        populateGenderFilter(data.genders || []);
        return loadTomSelect().then(() => {
          initProjectTomSelect(data.projects || []);
          initSiteTomSelect(data.sites || []);
          initOrgUnitTomSelect(data.org_units || [], !!data.org_units_truncated);
          syncInputsFromState();
          cascadeSiteFilter();
          return data;
        });
      })
      .catch(err => {
        filterOptionsPromise = null;
        toast('Failed to load filter options: ' + err.message, 'danger');
        throw err;
      });
    return filterOptionsPromise;
  }

  /* ════════════════════════════════════════════════════
     KPI
     ════════════════════════════════════════════════════ */
  function loadKPIs() {
    return jsonFetch(`/api/v1/data-management/kpi${buildDashboardQuery()}`)
      .then(d => {
        const fmt = v => (v != null && v !== '—') ? Number(v).toLocaleString() : '—';
        document.getElementById('kpi-total').textContent           = fmt(d.total_submissions);
        document.getElementById('kpi-coded').textContent           = fmt(d.coded_submissions);
        document.getElementById('kpi-pending').textContent         = fmt(d.pending_submissions);
        document.getElementById('kpi-flagged').textContent         = fmt(d.flagged_submissions);
        document.getElementById('kpi-odk-issues').textContent      = fmt(d.odk_has_issues_submissions);
        document.getElementById('kpi-smartva-missing').textContent = fmt(d.smartva_missing_submissions);
        document.getElementById('kpi-smartva-failed').textContent  = fmt(d.smartva_failed_submissions);
        document.getElementById('kpi-revoked').textContent         = fmt(d.revoked_submissions);
        document.getElementById('kpi-consent-refused').textContent = fmt(d.not_analysable_submissions);
        const r = d.not_analysable_by_reason || {};
        document.getElementById('kpi-not-analysable-reasons').textContent =
          'Refused ' + fmt(r.refused || 0) + ' · Unavailable ' + fmt(r.respondent_unavailable || 0) +
          ' · Partial ' + fmt(r.partially_completed || 0);
        document.getElementById('kpi-smartva-pending').textContent = fmt(d.smartva_pending_submissions);
        document.getElementById('kpi-missing-in-odk').textContent  = fmt(d.missing_in_odk_submissions);
        if (typeof __dm_update_workflow_counts === 'function') {
          __dm_update_workflow_counts(d.workflow_counts || {});
        }
        return loadChartJs().then(() => {
          renderWorkflowDistChart(d.workflow_counts || {});
        });
      })
      .catch(err => toast('Failed to load KPIs: ' + err.message, 'danger'));
  }

  function renderWorkflowDistChart(counts) {
    const ctx = document.getElementById('dm-workflow-dist-chart');
    if (!ctx) return;
    const entries = Object.entries(WORKFLOW_STATE_CONFIG)
      .map(([state, cfg]) => ({ state, label: cfg.label, color: cfg.color, count: counts[state] || 0 }))
      .filter(e => e.count > 0);

    const labels = entries.map(e => `${e.label} (${e.count.toLocaleString()})`);
    const data   = entries.map(e => e.count);
    const colors = entries.map(e => e.color);

    if (chartWorkflowDist) chartWorkflowDist.destroy();
    chartWorkflowDist = new window.Chart(ctx, {
      type: 'doughnut',
      data: {
        labels,
        datasets: [{ data, backgroundColor: colors, borderWidth: 1.5 }],
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'right', labels: { font: { size: 10 }, boxWidth: 12, padding: 8 } },
          tooltip: {
            callbacks: {
              label: ctx => {
                const total = ctx.dataset.data.reduce((a, b) => a + b, 0);
                const pct = total ? ((ctx.raw / total) * 100).toFixed(1) : 0;
                return ` ${ctx.raw.toLocaleString()} (${pct}%)`;
              }
            }
          }
        },
        onClick: (event, elements) => {
          if (!elements.length) return;
          const idx = elements[0].index;
          const state = entries[idx] && entries[idx].state;
          if (!state) return;
          currentFilters.workflow = state;
          syncInputsFromState();
          applyFilters();
        },
      },
    });
  }

  /* KPI card click quick-filters */
  function kpiFilterClick(filterKey, filterValue) {
    if (filterKey === 'workflow') currentFilters.workflow = filterValue;
    else if (filterKey === 'odk_status') currentFilters.odk_status = filterValue;
    else if (filterKey === 'smartva') currentFilters.smartva = filterValue;
    else if (filterKey === 'odk_sync') currentFilters.odk_sync = filterValue;
    syncInputsFromState();
    applyFilters();
    bootstrap.Offcanvas.getOrCreateInstance(document.getElementById('dm-filter-offcanvas')).hide();
  }

  document.getElementById('kpi-coded-card').addEventListener('click',           () => kpiFilterClick('workflow', 'coded'));
  document.getElementById('kpi-pending-card').addEventListener('click',         () => kpiFilterClick('workflow', 'pending_coding'));
  document.getElementById('kpi-smartva-pending-card').addEventListener('click', () => kpiFilterClick('workflow', 'smartva_pending'));
  document.getElementById('kpi-flagged-card').addEventListener('click',         () => kpiFilterClick('workflow', 'not_codeable_by_data_manager'));
  document.getElementById('kpi-odk-issues-card').addEventListener('click',      () => kpiFilterClick('odk_status', 'hasIssues'));
  document.getElementById('kpi-smartva-missing-card').addEventListener('click', () => kpiFilterClick('smartva', 'missing'));
  document.getElementById('kpi-smartva-failed-card').addEventListener('click',  () => kpiFilterClick('smartva', 'failed'));
  document.getElementById('kpi-revoked-card').addEventListener('click',         () => kpiFilterClick('workflow', 'finalized_upstream_changed'));
  document.getElementById('kpi-consent-refused-card').addEventListener('click', () => kpiFilterClick('workflow', 'consent_refused'));
  document.getElementById('kpi-missing-in-odk-card').addEventListener('click', () => kpiFilterClick('odk_sync', 'missing_in_odk'));

  /* ════════════════════════════════════════════════════
     CHARTS
     ════════════════════════════════════════════════════ */
  const CHART_COLORS = [
    '#4e73df','#1cc88a','#36b9cc','#f6c23e','#e74a3b',
    '#858796','#5a5c69','#2e59d9','#17a673','#2c9faf',
  ];

  function loadProjectSiteChart() {
    return loadChartJs().then(() =>
      jsonFetch(`/api/v1/data-management/project-site-submissions${buildDashboardQuery()}`)
      .then(data => {
        const stats = data.stats || [];
        const labels = stats.map(s => `${s.site_id}`);
        const totals = stats.map(s => s.total_submissions || 0);
        const weekCounts = stats.map(s => s.this_week_submissions || 0);
        const todayCounts = stats.map(s => s.today_submissions || 0);

        const ctx = document.getElementById('dm-project-site-submissions-chart');
        if (!ctx) return;
        if (chartProjectSite) chartProjectSite.destroy();
        chartProjectSite = new window.Chart(ctx, {
          type: 'bar',
          data: {
            labels,
            datasets: [
              { label: 'Total',     data: totals,      backgroundColor: '#4e73df' },
              { label: 'This Week', data: weekCounts,  backgroundColor: '#1cc88a' },
              { label: 'Today',     data: todayCounts, backgroundColor: '#f6c23e' },
            ],
          },
          options: {
            indexAxis: 'y',
            responsive: true,
            maintainAspectRatio: false,
            plugins: { legend: { position: 'bottom', labels: { font: { size: 11 } } } },
            scales: { x: { ticks: { font: { size: 10 } } }, y: { ticks: { font: { size: 10 } } } },
          },
        });
      })
      .catch(err => toast('Project/site chart error: ' + err.message, 'warning'))
    );
  }

  function loadCoderDailyStats() {
    const loading = document.getElementById('dm-coder-daily-stats-loading');
    const empty = document.getElementById('dm-coder-daily-stats-empty');
    const wrap = document.getElementById('dm-coder-daily-stats-wrap');
    const head = document.getElementById('dm-coder-daily-stats-head');
    const body = document.getElementById('dm-coder-daily-stats-body');
    const meta = document.getElementById('dm-coder-daily-stats-meta');
    if (!loading || !empty || !wrap || !head || !body || !meta) {
      return Promise.resolve();
    }

    loading.style.display = 'block';
    empty.style.display = 'none';
    wrap.style.display = 'none';
    head.innerHTML = '';
    body.innerHTML = '';

    return jsonFetch(`/api/v1/data-management/coder-daily-stats${buildDashboardQuery()}`)
      .then(data => {
        const dates = data.dates || [];
        const rows = data.rows || [];
        meta.textContent = `Last ${data.window_days || dates.length || 7} days · ${data.timezone || 'Asia/Kolkata'}`;

        if (!rows.length) {
          loading.style.display = 'none';
          empty.textContent = 'No coder finalizations match the current filters.';
          empty.style.display = 'block';
          return;
        }

        head.innerHTML = [
          '<th>Coder</th>',
          ...dates.map(d => `<th class="text-end${d.is_today ? ' text-primary' : ''}">${d.label}</th>`),
          '<th class="text-end">Total</th>',
          '<th class="text-end">Cumulative</th>',
        ].join('');

        body.innerHTML = rows.map(row => {
          const dailyCells = dates.map(d => {
            const value = (row.daily && row.daily[d.iso]) || 0;
            return `<td class="text-end${d.is_today ? ' fw-semibold' : ''}">${value}</td>`;
          }).join('');
          const coderName = row.coder_name || 'Unknown';
          return `<tr>
            <td>
              <button type="button" class="btn btn-link btn-sm p-0 dm-coder-daily-name" data-coder-name="${escapeHtml(coderName)}">
                ${escapeHtml(coderName)}
              </button>
            </td>
            ${dailyCells}
            <td class="text-end fw-semibold">${row.window_total || 0}</td>
            <td class="text-end fw-semibold">${row.cumulative_total || 0}</td>
          </tr>`;
        }).join('');

        loading.style.display = 'none';
        wrap.style.display = 'block';
      })
      .catch(err => {
        loading.style.display = 'none';
        empty.textContent = `Failed to load coder statistics: ${err.message}`;
        empty.style.display = 'block';
      });
  }

  function applyCoderNameSearch(coderName) {
    if (!coderName) return;
    currentFilters.search = coderName;
    currentPage = 1;
    syncInputsFromState();
    saveState();
    updateBrowserUrl();
    renderFilterPills();
    Promise.all([
      loadKPIs(),
      loadProjectSiteChart(),
      loadCoderDailyStats(),
      loadDemographicsCharts(),
    ]).catch(() => {});
    if (gridApi) {
      gridApi.paginationGoToFirstPage();
      gridApi.purgeInfiniteCache();
    }
  }

  function loadDemographicsCharts() {
    return loadChartJs().then(() =>
      jsonFetch(`/api/v1/analytics/demographics${buildDashboardQuery()}`)
      .then(data => {
        /* Age band chart */
        const ageBands = data.age_bands || [];
        const ageCtx = document.getElementById('dm-age-band-chart');
        if (ageCtx) {
          if (chartAgeBand) chartAgeBand.destroy();
          chartAgeBand = new window.Chart(ageCtx, {
            type: 'pie',
            data: {
              labels: ageBands.map(b => b.band),
              datasets: [{
                data: ageBands.map(b => b.count),
                backgroundColor: CHART_COLORS.slice(0, ageBands.length),
              }],
            },
            options: {
              responsive: true,
              maintainAspectRatio: false,
              plugins: { legend: { position: 'bottom', labels: { font: { size: 10 }, boxWidth: 12 } } },
            },
          });
        }

        /* Sex chart */
        const sex = data.sex || [];
        const sexCtx = document.getElementById('dm-sex-chart');
        if (sexCtx) {
          if (chartSex) chartSex.destroy();
          chartSex = new window.Chart(sexCtx, {
            type: 'pie',
            data: {
              labels: sex.map(s => s.sex),
              datasets: [{
                data: sex.map(s => s.count),
                backgroundColor: ['#4e73df', '#1cc88a', '#f6c23e', '#e74a3b', '#858796'].slice(0, sex.length),
              }],
            },
            options: {
              responsive: true,
              maintainAspectRatio: false,
              plugins: { legend: { position: 'bottom', labels: { font: { size: 10 }, boxWidth: 12 } } },
            },
          });
        }
      })
      .catch(err => toast('Demographics chart error: ' + err.message, 'warning'))
    );
  }

  /* ════════════════════════════════════════════════════
     SYNC RUNS
     ════════════════════════════════════════════════════ */
  function renderSyncRunRow(run) {
    const statusBadge = run.status === 'running'
      ? '<span class="badge bg-primary">Running</span>'
      : run.status === 'completed'
        ? '<span class="badge bg-success">Done</span>'
        : '<span class="badge bg-danger">Failed</span>';
    const started = run.started_at ? String(run.started_at).slice(0, 16).replace('T', ' ') : '—';
    return `<tr>
      <td title="${run.target || ''}">${(run.target || '').slice(0, 20)}</td>
      <td>${started}</td>
      <td>${statusBadge}</td>
      <td>${run.records_added ?? '—'}</td>
      <td>${run.records_updated ?? '—'}</td>
    </tr>`;
  }

  function loadSyncRuns() {
    return jsonFetch('/api/v1/data-management/sync/runs')
      .then(data => {
        const runs = data.runs || [];
        const tbody = document.getElementById('dm-sync-runs-tbody');
        if (!tbody) return runs;
        if (!runs.length) {
          tbody.innerHTML = '<tr><td colspan="5" class="text-muted text-center small">No sync runs yet</td></tr>';
          return runs;
        }
        tbody.innerHTML = runs.map(renderSyncRunRow).join('');
        return runs;
      })
      .catch(err => {
        toast('Failed to load sync runs: ' + err.message, 'danger');
        return [];
      });
  }

  function startSyncRunsPolling() {
    if (syncRunsPollInterval) return;
    syncRunsPollInterval = setInterval(() => {
      loadSyncRuns().then(runs => {
        const anyRunning = runs.some(r => r.status === 'running');
        if (!anyRunning) {
          clearInterval(syncRunsPollInterval);
          syncRunsPollInterval = null;
        }
      });
    }, 5000);
  }

  /* ════════════════════════════════════════════════════
     SYNC MODAL — Tom Select
     ════════════════════════════════════════════════════ */
  function initSyncModalSelects() {
    const projEl = document.getElementById('dm-sync-project-select');
    const siteEl = document.getElementById('dm-sync-site-select');
    if (!projEl || !siteEl) return;

    if (tsSyncProject) tsSyncProject.destroy();
    if (tsSyncSite) tsSyncSite.destroy();

    tsSyncProject = new TomSelect(projEl, {
      plugins: ['remove_button'],
      options: (filterOptions.projects || []).map(p => ({ value: p, text: p })),
      placeholder: 'All projects…',
      onChange: () => {
        cascadeSyncSiteSelect();
        loadSyncPreview();
      },
    });

    tsSyncSite = new TomSelect(siteEl, {
      plugins: ['remove_button'],
      options: (filterOptions.sites || []).map(s => ({ value: s.site_id, text: s.site_id })),
      placeholder: 'All sites…',
      onChange: () => loadSyncPreview(),
    });
  }

  function cascadeSyncSiteSelect() {
    if (!tsSyncSite) return;
    const selected = tsSyncProject ? tsSyncProject.getValue() : [];
    const allSites = filterOptions.sites || [];
    const filtered = selected.length
      ? allSites.filter(s => selected.includes(s.project_id))
      : allSites;
    const current = tsSyncSite.getValue();
    tsSyncSite.clearOptions();
    filtered.forEach(s => tsSyncSite.addOption({ value: s.site_id, text: s.site_id }));
    tsSyncSite.refreshOptions(false);
    const valid = new Set(filtered.map(s => s.site_id));
    tsSyncSite.clear(true);
    current.filter(v => valid.has(v)).forEach(v => tsSyncSite.addItem(v, true));
  }

  function loadSyncPreview() {
    const projectIds = tsSyncProject ? tsSyncProject.getValue() : [];
    const siteIds    = tsSyncSite    ? tsSyncSite.getValue()    : [];

    const confirmBtn = document.getElementById('dm-sync-confirm-btn');
    if (confirmBtn) {
      confirmBtn.disabled = true;
      confirmBtn._formIds = [];
      confirmBtn.innerHTML = '<i class="fa-solid fa-cloud-arrow-down me-1"></i>Queue Syncs';
    }

    /* reset stats */
    ['sync-stat-total','sync-stat-new','sync-stat-updated','sync-stat-missing']
      .forEach(id => {
        const el = document.getElementById(id);
        if (el) el.textContent = '…';
      });

    const tbody = document.getElementById('dm-sync-preview-tbody');
    if (tbody) tbody.innerHTML = '<tr><td colspan="8" class="text-center small text-muted">Loading preview…</td></tr>';

    jsonFetch('/api/v1/data-management/sync/preview', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Accept': 'application/json',
        'X-CSRFToken': CSRF,
      },
      body: JSON.stringify({ project_ids: projectIds, site_ids: siteIds }),
    })
      .then(data => {
        const totals = data.totals || {};
        document.getElementById('sync-stat-total').textContent   = totals.forms ?? 0;
        document.getElementById('sync-stat-new').textContent     = totals.new_fetch_candidates ?? 0;
        document.getElementById('sync-stat-updated').textContent = totals.updated_candidates ?? 0;
        document.getElementById('sync-stat-missing').textContent = totals.missing_in_odk_flags ?? 0;

        const forms = data.forms || [];
        if (!forms.length) {
          if (tbody) tbody.innerHTML = '<tr><td colspan="8" class="text-muted text-center small">No forms matched</td></tr>';
          return;
        }
        if (tbody) {
          tbody.innerHTML = forms.map(f => `<tr>
            <td class="small">${f.form_id || ''}</td>
            <td class="small">${f.project_id || ''}</td>
            <td class="small">${f.site_id || ''}</td>
            <td class="small">${f.local_submissions ?? '—'}</td>
            <td class="small">${f.odk_submissions ?? '—'}</td>
            <td class="small">${f.new_fetch_candidates ?? '—'}</td>
            <td class="small">${f.missing_in_odk_flags ?? '—'}</td>
            <td class="small">${f.preview_status || ''}</td>
          </tr>`).join('');
        }
        if (confirmBtn) {
          const formIds = forms.map(f => f.form_id).filter(Boolean);
          confirmBtn.disabled = false;
          confirmBtn._formIds = formIds;
          confirmBtn.innerHTML = `<i class="fa-solid fa-cloud-arrow-down me-1"></i>Queue ${formIds.length} Sync${formIds.length === 1 ? '' : 's'}`;
        }
      })
      .catch(err => {
        if (tbody) tbody.innerHTML = `<tr><td colspan="8" class="text-danger small">${err.message}</td></tr>`;
      });
  }

  /* ════════════════════════════════════════════════════
     SYNC CONFIRM
     ════════════════════════════════════════════════════ */
  async function runSyncForForms(formIds) {
    const confirmBtn = document.getElementById('dm-sync-confirm-btn');
    if (confirmBtn) {
      confirmBtn.disabled = true;
      confirmBtn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Queueing…';
    }

    let succeeded = 0;
    let failed = 0;
    for (const formId of formIds) {
      try {
        await jsonFetch(`/api/v1/data-management/forms/${formId}/sync`, { method: 'POST' });
        succeeded++;
      } catch (err) {
        failed++;
        console.warn(`Sync failed for form ${formId}:`, err.message);
      }
    }

    if (confirmBtn) {
      confirmBtn.disabled = false;
      confirmBtn.innerHTML = `<i class="fa-solid fa-cloud-arrow-down me-1"></i>Queue ${formIds.length} Sync${formIds.length === 1 ? '' : 's'}`;
    }

    if (failed === 0) {
      toast(`Queued ${succeeded} form sync task${succeeded === 1 ? '' : 's'}`, 'success');
    } else {
      toast(`Queueing finished: ${succeeded} queued, ${failed} failed`, 'warning');
    }

    /* close modal, reload runs, start polling */
    const modal = bootstrap.Modal.getInstance(document.getElementById('dm-sync-confirm-modal'));
    if (modal) modal.hide();
    loadSyncRuns().then(runs => {
      if (runs.some(r => r.status === 'running')) startSyncRunsPolling();
    });
    if (gridApi) gridApi.refreshInfiniteCache();
  }

  /* ════════════════════════════════════════════════════
     EVENT WIRING
     ════════════════════════════════════════════════════ */
  function wireEvents() {
    /* toolbar search */
    document.getElementById('dm-apply-filters-btn').addEventListener('click', applyFilters);
    document.getElementById('dm-clear-filters-btn').addEventListener('click', clearAllFilters);
    document.querySelectorAll('.dm-export-btn').forEach((btn) => {
      btn.addEventListener('click', () => startExportJob(btn, btn.dataset.exportKind || 'data'));
    });
    document.getElementById('dm-search-input').addEventListener('keydown', e => {
      if (e.key === 'Enter') applyFilters();
    });

    /* offcanvas filter buttons */
    document.getElementById('dm-offcanvas-apply-btn').addEventListener('click', () => {
      applyFilters();
      bootstrap.Offcanvas.getOrCreateInstance(document.getElementById('dm-filter-offcanvas')).hide();
    });
    document.getElementById('dm-offcanvas-clear-btn').addEventListener('click', clearAllFilters);
    document.getElementById('dm-filter-offcanvas').addEventListener('show.bs.offcanvas', () => {
      loadFilterOptions().then(() => {
        syncInputsFromState();
      }).catch(() => {});
    });

    /* refresh dashboard */
    document.getElementById('dm-refresh-dashboard-btn').addEventListener('click', () => {
      const btn = document.getElementById('dm-refresh-dashboard-btn');
      btn.disabled = true;
      btn.innerHTML = '<span class="spinner-border spinner-border-sm me-1"></span>Refreshing…';
      jsonFetch('/api/v1/analytics/mv/refresh', { method: 'POST' })
        .then(() => {
          toast('Dashboard refreshed', 'success');
          return Promise.all([loadKPIs(), loadProjectSiteChart(), loadCoderDailyStats(), loadDemographicsCharts()]);
        })
        .catch(err => toast('Refresh error: ' + err.message, 'danger'))
        .finally(() => {
          btn.disabled = false;
          btn.innerHTML = '<i class="fa-solid fa-arrows-rotate me-1"></i>Refresh Dashboard';
          if (gridApi) gridApi.refreshInfiniteCache();
        });
    });

    /* sync modal open (absent for a unit-only data manager: no whole-form sync) */
    document.getElementById('dm-open-sync-modal-btn')?.addEventListener('click', () => {
      const modal = new bootstrap.Modal(document.getElementById('dm-sync-confirm-modal'));
      loadFilterOptions()
        .then(() => {
          modal.show();
          initSyncModalSelects();
          loadSyncPreview();
        })
        .catch(() => {});
    });

    /* sync confirm */
    document.getElementById('dm-sync-confirm-btn').addEventListener('click', () => {
      const btn = document.getElementById('dm-sync-confirm-btn');
      const formIds = btn._formIds || [];
      if (!formIds.length) {
        toast('No forms available to queue', 'warning');
        return;
      }
      runSyncForForms(formIds);
    });

    /* refresh sync runs */
    document.getElementById('dm-refresh-sync-runs-btn').addEventListener('click', () => {
      loadSyncRuns().then(runs => {
        if (runs.some(r => r.status === 'running')) startSyncRunsPolling();
      });
    });

    /* ops offcanvas: load runs on open */
    document.getElementById('dm-ops-offcanvas').addEventListener('show.bs.offcanvas', () => {
      loadSyncRuns().then(runs => {
        if (runs.some(r => r.status === 'running')) startSyncRunsPolling();
      });
    });

    const coderDailyBody = document.getElementById('dm-coder-daily-stats-body');
    if (coderDailyBody) {
      coderDailyBody.addEventListener('click', (event) => {
        const trigger = event.target.closest('.dm-coder-daily-name');
        if (!trigger) return;
        event.preventDefault();
        applyCoderNameSearch((trigger.dataset.coderName || '').trim());
      });
    }
  }

  /* ════════════════════════════════════════════════════
     BOOTSTRAP
     ════════════════════════════════════════════════════ */
  function initKpiInfoPopovers() {
    document.querySelectorAll('.dm-kpi-info-btn').forEach(btn => {
      new bootstrap.Popover(btn, { html: false, trigger: 'hover focus', placement: 'top' });
      btn.addEventListener('click', e => e.stopPropagation());
    });
  }

  function deferNonCritical(fn) {
    window.requestAnimationFrame(() => {
      window.setTimeout(fn, 0);
    });
  }

  function init() {
    loadPersistedState();
    loadStateFromUrl();
    initTable();
    initUpstreamChangesModalActions();
    renderColVisibilityPanel();
    wireEvents();
    initKpiInfoPopovers();
    const filterOptionsTask = loadFilterOptions()
      .then(() => {
        syncInputsFromState();
        const hasFilters = Object.values(currentFilters).some(v => v !== '' && v != null);
        if (hasFilters) {
          renderFilterPills();
        }
      })
      .catch(() => {});
    const kpiTask = loadKPIs().catch(() => {});

    deferNonCritical(() => {
      Promise.allSettled([
        filterOptionsTask,
        kpiTask,
        loadProjectSiteChart(),
        loadCoderDailyStats(),
        loadDemographicsCharts(),
      ]);
    });

    renderFilterPills();
  }

  window.DM_DASHBOARD_API = {
    applyWorkflowFilter(state) {
      if (!state) return;
      currentFilters.workflow = state;
      syncInputsFromState();
      applyFilters();
    },
  };

  document.addEventListener('DOMContentLoaded', init);
})();
