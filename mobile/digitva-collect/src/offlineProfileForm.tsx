import { useEffect, useState } from "react";
import { Text, View } from "react-native";

import { t, type StringKey } from "./i18n";
import type { OfflineProfile, StandaloneProfileField } from "./offlineProfile";
import { radius, spacing } from "./theme";
import { Button, Card, ChoiceRow, FieldLabel, Separator, TextField, TextLink, useUiStyles } from "./ui";
import { formatWhen } from "./ui/interviewRows";
import { Select } from "./ui/Select";
import { SMARTVA_COUNTRY_NAMES, smartvaCountryCode } from "./smartvaCountries";

type Sex = NonNullable<OfflineProfile["sex"]>;
type Level = NonNullable<OfflineProfile["hiv_mortality"]>;

export interface OfflineProfileFormProps {
  initialProfile?: OfflineProfile | null;
  submitLabel: string;
  loading?: boolean;
  error?: string;
  savedAt?: string | null;
  onSubmit: (profile: OfflineProfile) => void | Promise<void>;
  onCancel?: () => void;
  cancelLabel?: string;
  /** Standalone setup: every field an interview prefills is asked up front, not under "Optional details". */
  allRequired?: boolean;
}

interface Draft {
  name: string;
  ageYears: string;
  sex: Sex | null;
  designation: string;
  facilityName: string;
  country: string;
  state: string;
  orgCode: string;
  hivMortality: Level | null;
  malariaMortality: Level | null;
}

const EMPTY_DRAFT: Draft = {
  name: "",
  ageYears: "",
  sex: null,
  designation: "",
  facilityName: "",
  country: "",
  state: "",
  orgCode: "",
  hivMortality: null,
  malariaMortality: null,
};

const SEX_OPTIONS: Array<{ value: Sex; labelKey: StringKey }> = [
  { value: "male", labelKey: "offlineProfileMale" },
  { value: "female", labelKey: "offlineProfileFemale" },
  { value: "other", labelKey: "offlineProfileOther" },
];

const LEVEL_OPTIONS: Array<{ value: Level; labelKey: StringKey }> = [
  { value: "none", labelKey: "offlineProfileLevelNone" },
  { value: "low", labelKey: "offlineProfileLevelLow" },
  { value: "high", labelKey: "offlineProfileLevelHigh" },
];

const MISSING_LABELS: Record<StandaloneProfileField, StringKey> = {
  name: "standaloneProfileNameField",
  age_years: "standaloneProfileAgeField",
  sex: "offlineProfileSex",
  country: "offlineProfileCountry",
  hiv_mortality: "offlineProfileHiv",
  malaria_mortality: "offlineProfileMalaria",
};

/** "Complete your profile ... Missing: ..." for the standalone start gate (standaloneProfileMissing). */
export function standaloneProfileMissingText(missing: readonly StandaloneProfileField[]): string {
  return t("standaloneProfileIncomplete", { fields: missing.map((field) => t(MISSING_LABELS[field])).join(", ") });
}

function draftFromProfile(profile: OfflineProfile): Draft {
  return {
    name: profile.name,
    ageYears: profile.age_years === null ? "" : String(profile.age_years),
    sex: profile.sex,
    designation: profile.designation,
    facilityName: profile.facility_name,
    country: smartvaCountryCode(profile.country),
    state: profile.state,
    orgCode: profile.org_code ?? "",
    hivMortality: profile.hiv_mortality,
    malariaMortality: profile.malaria_mortality,
  };
}

function Field({ label, value, onChange, keyboard }: {
  label: string;
  value: string;
  onChange: (value: string) => void;
  keyboard?: "numeric";
}) {
  const { inputHairline } = useUiStyles();
  return (
    <View style={{ gap: spacing.xs }}>
      <FieldLabel label={label} />
      <TextField value={value} onChangeText={onChange} keyboardType={keyboard} accessibilityLabel={label} autoCapitalize="none" style={inputHairline} />
    </View>
  );
}

/** A radio group with "Not set" first, like Register's Sex group (four options do not fit a SegmentedControl). */
function ChoiceGroup({ label, options, value, onChange }: {
  label: string;
  options: Array<{ value: string; label: string }>;
  value: string | null;
  onChange: (value: string | null) => void;
}) {
  const all = [{ value: null, label: t("offlineProfileLevelUnset") }, ...options];
  return (
    <View style={{ gap: spacing.xs }}>
      <FieldLabel label={label} />
      <View accessibilityRole="radiogroup" accessibilityLabel={label} style={{ borderRadius: radius.lg, overflow: "hidden" }}>
        {all.map((option, index) => (
          <View key={option.value ?? "unset"}>
            {index ? <Separator choice /> : null}
            <ChoiceRow label={option.label} selected={option.value === value} onPress={() => onChange(option.value)} />
          </View>
        ))}
      </View>
    </View>
  );
}

export function OfflineProfileForm({
  initialProfile,
  submitLabel,
  loading = false,
  error,
  savedAt,
  onSubmit,
  onCancel,
  cancelLabel,
  allRequired = false,
}: OfflineProfileFormProps) {
  const styles = useUiStyles();
  const [draft, setDraft] = useState<Draft>(() => initialProfile ? draftFromProfile(initialProfile) : EMPTY_DRAFT);
  const [optionalOpen, setOptionalOpen] = useState(Boolean(initialProfile) || allRequired);

  useEffect(() => {
    if (initialProfile) {
      setDraft(draftFromProfile(initialProfile));
      setOptionalOpen(true);
    }
  }, [initialProfile]);

  const update = <K extends keyof Draft>(key: K, value: Draft[K]) => {
    setDraft((current) => ({ ...current, [key]: value }));
  };

  const submit = () => {
    const age = draft.ageYears.trim();
    void onSubmit({
      name: draft.name,
      age_years: age === "" ? null : Number(age),
      sex: draft.sex,
      designation: draft.designation,
      facility_name: draft.facilityName,
      country: draft.country,
      state: draft.state,
      org_code: draft.orgCode,
      hiv_mortality: draft.hivMortality,
      malaria_mortality: draft.malariaMortality,
      updated_at: initialProfile?.updated_at ?? "",
    });
  };

  const sexOptions = SEX_OPTIONS.map((option) => ({ value: option.value, label: t(option.labelKey) }));
  const levelOptions = LEVEL_OPTIONS.map((option) => ({ value: option.value, label: t(option.labelKey) }));
  const saved = savedAt ? formatWhen(savedAt) : "";

  return (
    <View style={{ gap: spacing.md }}>
      <Card label={t("offlineProfileSectionProfile")}>
        <Field label={t("offlineProfileName")} value={draft.name} onChange={(value) => update("name", value)} />
        <FieldLabel label={t("offlineProfileCountry")} required />
        <Select
          label={t("offlineProfileCountry")}
          placeholder={t("offlineProfileCountry")}
          testID="profile-country"
          searchable
          searchLabel={t("offlineProfileCountry")}
          // An older profile may hold free text: keep it selectable so saving does not drop it.
          options={[...(!draft.country || SMARTVA_COUNTRY_NAMES.some(([code]) => code === draft.country) ? [] : [{ value: draft.country, label: draft.country }]), ...SMARTVA_COUNTRY_NAMES.map(([code, name]) => ({ value: code, label: name }))]}
          value={draft.country}
          onChange={(value) => update("country", value)}
        />
        {allRequired ? null : (
          <TextLink
            label={t(optionalOpen ? "offlineProfileHideOptional" : "offlineProfileShowOptional")}
            accessibilityLabel={t(optionalOpen ? "offlineProfileHideOptional" : "offlineProfileShowOptional")}
            onPress={() => setOptionalOpen((open) => !open)}
          />
        )}
      </Card>
      {optionalOpen ? (
        <>
          <Card label={t("offlineProfileSectionOptional")}>
            <Field label={t("offlineProfileAge")} value={draft.ageYears} onChange={(value) => update("ageYears", value)} keyboard="numeric" />
            <ChoiceGroup label={t("offlineProfileSex")} options={sexOptions} value={draft.sex} onChange={(value) => update("sex", value as Sex | null)} />
            <Field label={t("offlineProfileDesignation")} value={draft.designation} onChange={(value) => update("designation", value)} />
            <Field label={t("offlineProfileFacility")} value={draft.facilityName} onChange={(value) => update("facilityName", value)} />
            <Field label={t("offlineProfileState")} value={draft.state} onChange={(value) => update("state", value)} />
            <Field label={t("offlineProfileOrgCode")} value={draft.orgCode} onChange={(value) => update("orgCode", value)} />
          </Card>
          <Card label={t("offlineProfileSectionPresets")}>
            <ChoiceGroup label={t("offlineProfileHiv")} options={levelOptions} value={draft.hivMortality} onChange={(value) => update("hivMortality", value as Level | null)} />
            <ChoiceGroup label={t("offlineProfileMalaria")} options={levelOptions} value={draft.malariaMortality} onChange={(value) => update("malariaMortality", value as Level | null)} />
          </Card>
        </>
      ) : null}
      {saved ? <Text style={styles.muted}>{t("offlineProfileSaved", { time: saved })}</Text> : null}
      <Button label={submitLabel} loading={loading} disabled={loading} onPress={submit} />
      {error ? <Text accessibilityRole="alert" style={styles.error}>{error}</Text> : null}
      {onCancel && cancelLabel ? <Button kind="secondary" label={cancelLabel} disabled={loading} onPress={onCancel} /> : null}
    </View>
  );
}
