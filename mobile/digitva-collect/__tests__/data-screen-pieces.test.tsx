import { act, create, type ReactTestInstance } from "react-test-renderer";

import type { DmSubmissionRow, UpstreamChangeDetails } from "../src/data/api";
import { parseDataQuery, rowState } from "../src/data/query";
import { DataTable, rowActions } from "../src/web/data/DataTable";
import { UpstreamChangesDialog } from "../src/web/data/UpstreamChangesDialog";

const row = (over: Partial<DmSubmissionRow>) => ({ va_sid: "s1", workflow_state: "coded", revision_requested: false, ...over }) as DmSubmissionRow;
const actions = (r: DmSubmissionRow, manage: boolean) => rowActions(r, manage).map((a) => a.action);

describe("row actions", () => {
  test("a viewer can only open the read-only view", () => {
    expect(actions(row({}), false)).toEqual(["view"]);
    expect(actions(row({ workflow_state: "finalized_upstream_changed" }), false)).toEqual(["view"]);
  });

  test("a data manager edits in ODK, reviews upstream changes, or cancels a revision request", () => {
    expect(actions(row({}), true)).toEqual(["view", "edit"]);
    expect(actions(row({ workflow_state: "finalized_upstream_changed" }), true)).toEqual(["view", "changes"]);
    expect(actions(row({ workflow_state: "finalized_upstream_changed", revision_requested: true }), true)).toEqual(["view", "cancel"]);
  });

  test("a Not codeable case the data manager sent back is cancelled and labelled as sent back (digitva-wc76f)", () => {
    const sent = row({ workflow_state: "not_codeable_by_coder", form_source: "web", revision_requested: true });
    expect(actions(sent, true)).toEqual(["view", "cancel"]);
    expect(rowState(sent)).toBe("sent_back_for_revision");
    const held = row({ workflow_state: "not_codeable_by_coder", form_source: "web" });
    expect(actions(held, true)).toEqual(["view"]);
    expect(rowState(held)).toBe("not_codeable_by_coder");
  });
});

describe("sortable headers", () => {
  test("only the active column reports aria-sort, with a vector arrow instead of a glyph", () => {
    const query = parseDataQuery({ sort_field: "site_id", sort_dir: "desc" });
    const columns = [{ key: "site_id", sort: "site_id", defaultVisible: true }, { key: "project_id", sort: "project_id", defaultVisible: true }] as never;
    let tree!: ReturnType<typeof create>;
    act(() => { tree = create(<DataTable rows={[]} columns={columns} query={query} handlers={{ manage: false, onAction: () => undefined }} onQuery={() => undefined} />); });
    const root = tree.root;
    const heads = root.findAll((n) => n.type === "th" && n.props.scope === "col" && n.props["aria-sort"]);
    expect(heads.map((h) => h.props["aria-sort"])).toEqual(["descending", "none"]);
    expect(JSON.stringify(tree.toJSON())).not.toMatch(/[▲▼]/);
  });
});

const details: UpstreamChangeDetails = {
  va_sid: "s1",
  changed_fields: [{ field_id: "age", field_label: "Age", category_code: null, subcategory_code: null, previous_value_display: "40", current_value_display: "<b>41</b>" }],
  non_substantive_changed_fields: [{ field_id: "meta", field_label: null, category_code: null, subcategory_code: null, previous_value_display: "a", current_value_display: "b" }],
  formatting_only_changed_fields: [],
  pii_changed: false,
};
const buttonOf = (root: ReactTestInstance, label: string) => root.findAll((n) => n.props.accessibilityRole === "button" && n.props.accessibilityLabel === label)[0];

describe("UpstreamChangesDialog", () => {
  const show = async (data: UpstreamChangeDetails | null) => {
    const onAccept = jest.fn();
    const onKeep = jest.fn();
    let tree!: ReturnType<typeof create>;
    await act(async () => {
      tree = create(<UpstreamChangesDialog formId="F-1" details={data} loading={false} error="" onAccept={onAccept} onKeep={onKeep} onClose={jest.fn()} />);
    });
    return { tree, onAccept, onKeep };
  };

  test("shows data and metadata tables as text, and offers both decisions", async () => {
    const { tree, onAccept, onKeep } = await show(details);
    const json = JSON.stringify(tree.toJSON());
    expect(json).toContain("Data changes");
    expect(json).toContain("Metadata changes");
    expect(json).not.toContain("Formatting-only changes");
    expect(json).toContain("<b>41</b>");
    await act(async () => buttonOf(tree.root, "Accept and recode").props.onPress());
    await act(async () => buttonOf(tree.root, "Keep current decision").props.onPress());
    expect(onAccept).toHaveBeenCalledTimes(1);
    expect(onKeep).toHaveBeenCalledTimes(1);
  });

  test("with no data change it says so; before the details arrive it offers no decision", async () => {
    expect(JSON.stringify((await show({ ...details, changed_fields: [] })).tree.toJSON())).toContain("No data changes were found for this update.");
    const { tree } = await show(null);
    expect(buttonOf(tree.root, "Accept and recode")).toBeUndefined();
    expect(buttonOf(tree.root, "Close")).toBeDefined();
  });
});

describe("row actions of a phone or web interview", () => {
  test("no Edit in ODK; an ODK row, or one from an older server without form_source, keeps it", () => {
    expect(actions(row({ form_source: "web" }), true)).toEqual(["view"]);
    expect(actions(row({ form_source: "odk" }), true)).toEqual(["view", "edit"]);
    expect(actions(row({}), true)).toEqual(["view", "edit"]);
  });
});
