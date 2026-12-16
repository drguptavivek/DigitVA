---
title: Policy Docs
doc_type: policy
status: active
owner: engineering
last_updated: 2026-12-13
---

# Policy Docs

This folder contains policy baselines for application behavior.

Current policy docs:

- [Access Control Model](access-control-model.md)
- [New Form Type Onboarding](new-form-type-onboarding.md)
- [Admin Activity Log Policy](admin-activity-log.md)
- [Admin API Access Policy](admin-api-access.md)
- [Attachment Storage and Delivery Policy](attachment-storage.md) — attachment authorization matrix, presence, delivery, AMR derivatives
- [Category Navigation Visibility Policy](category-navigation-visibility.md)
- [Coding Workflow State Machine Policy](coding-workflow-state-machine.md)
- [Coding Allocation Timeout Policy](coding-allocation-timeouts.md)
- [Coding Debug Stats API Policy](coding-debug-stats-api.md)
- [COD Bucket Reporting Policy](cod-bucket-reporting.md)
- [Cause-of-Death Certificate Export](cod-certificate-export.md) — printable WHO-form certificate of a coded org-project case, PII by the viewer gate
- [Data Manager User and Grant Management Policy](dm-user-grant-management.md)
- [App Versions Screen](app-versions-screen.md) — read-only per-project view of which people run which app version, roster-gated
- [Data Manager Workflow Policy](data-manager-workflow.md)
- [Demo Coding Retention Policy](demo-coding-retention.md)
- [Field Data Collection Policy](field-data-collection.md) — permitted collection paths, unmasked collection vs masked coding, device encryption rules
- [Final COD Authority Policy](final-cod-authority.md)
- [Final COD Quick Picks](final-cod-quick-picks.md)
- [Interview Revisions Policy](interview-revisions.md) — who may revise a submitted interview, when it locks, versions and answer fingerprints
- [Migration Chaining Policy](migration-chaining.md) — chain onto committed revisions only, which head moves, why working-tree checks cannot verify it
- [App Notifications Policy](app-notifications.md) — polled per-user nudges, ids and kinds only, 30-day retention
- [Not Codeable ODK Central Sync Policy](not-codeable-odk-central-sync.md)
- [ODK Connection Guard Policy](odk-connection-guard.md)
- [Organization Model Policy](organization-model.md) — per-project health-system tree, unit codes, cadres, workers, export/import
- [Training and Demo Project](training-demo-project.md) — permanent TRN01 practice project: pseudonymised case copies, training sessions, participants, onboarding
- [Training Session Types](training-session-types.md) — draft: interviewer, coder and self-coding sessions, phone training, English-only standard set, graduation by unit tree, coder language counts
- [District Reference Model](district-reference-model.md) — proposed district tree, cadres, grid flags and default roles
- [People and Roles Page](people-and-roles-page.md) — roles matrix and access audit page (active)
- [ODK Retired Submissions Policy](odk-retired-submissions.md) — submissions missing in ODK are kept, not codeable, not counted by default
- [ODK Sync Policy](odk-sync-policy.md) — workflow state guards for ODK sync
- [SmartVA Generation Policy](smartva-generation-policy.md) — when SmartVA runs
- [Social Autopsy Analysis Policy](social-autopsy-analysis.md)
- [Password Breach Check Policy](password-breach-checks.md)
- [Login Passwords and Passkeys](authentication-factors.md) — password/passkey web sign-in, native local unlock, and audited passkey reset
- [Request Method Abuse Control Policy](request-method-abuse-control.md)
- [Site Maintenance Mode Policy](site-maintenance-mode.md)
- [Server Container Log Retention](server-log-retention.md) — container logs copied from json-file to the app host by rsyslog, 180 days, public-demo visitor IPs included, `root:adm` 0640
- [Linguistic Translation and Back-Translation Validation Methodology](linguistic-validation-methodology.md) — 5-stage (Stages 0–4) blinded back-translation, clinical comparison, canonical option unification, deterministic gates, and 79-key clinician spot check for `WHO_2022_VA`
- [Translator Access](translator-access.md) — per-language translator allocation (`auth_translator_locales`), Translator Workbench, single-item AI proposals, and review PDFs
- [UI String Corrections Policy](ui-strings.md) — admin corrections to Expo UI strings, served without a new build
- [VA Cause Definitions](va-cause-definitions.md) — WHO VA codes and definitions in the database, admin rich-text editing, coder lookup
- [Sync Dashboard Operations Policy](sync-dashboard-operations.md)
- [Test Harness Policy](test-harness.md) — session-scoped schema, savepoint isolation, fixture rules
- [UI Notification Policy](ui-notifications.md)
- [User Management CLI Policy](user-management-cli.md)
- [VA Form Project Configuration Policy](va-form-project-configuration.md) — extensions a project enables, narration languages vs display translations, geography codes
- [Web Intake Policy](web-intake.md) — WHO VA 2022 questionnaire filled in DigitVA, death register, interviewer role
- [Death Registration Identifiers Policy](death-registration-identifiers.md) — proposed: per-project identifier types (CRS, MCCD, certificate numbers) with safe validation patterns, late entry by supervisors, audit and PII rules
- [Offline API Contract v1](offline-api-contract.md) — proposed: the contract with the offline PHC app, HTTPS and bundle paths, consent, station roster, station supervisor corrections, purge
- [Offline PHC App, Bundle Format and Transfer](offline-bundle-and-transfer.md) — proposed: `.dvb` bundle bytes, signing, server ingest, signed station config
- [Respondent Consent Notice, Draft Text](respondent-consent-notice-draft.md) — proposed: DPDP notice text, contact variables, consent at registration
- [Personal Data Encryption at Rest Policy](pii-encryption-at-rest.md) — proposed: sealed personal data, Aadhaar last 3 digits, key custody
- [PII Envelope Format Specification](pii-envelope-format.md) — proposed: sealed value and wrapped data key byte layout, test vectors
- [Area Dashboard Policy](area-dashboard.md) — every granted user sees collection and coding progress for their subtree
- [Case List Views Policy](case-list-views.md) — proposed: Deaths, VA Interview, VA Code and Supervision as presets of one scoped case list, navigation, filters, field visibility
- [WHO 2022 Age Derivation Policy](who-2022-age-derivation.md)
- [WHO 2022 ICD-10 Coding Allowability Policy](who-2022-icd10-coding-allowability.md)
- [ICD-10 to ICD-11 Transition for VA Cause Buckets](icd10-to-icd11-transition.md)
- [ICD-11 Client API Tokens](icd11-client-api.md) — scoped, server-to-server tokens for approved applications to use the WHO ICD-11 container

Use `docs/policy` when a change affects:

- access policy
- workflow policy
- data retention or deletion policy
- sync conflict policy
- validation policy
- security-sensitive behavior
- user-visible behavioral rules

Rules:

- policy changes must be written down before or with implementation
- implementation and tests must follow the documented policy baseline
- if behavior changes, update the relevant policy doc
- if no policy doc exists for the area, create one
