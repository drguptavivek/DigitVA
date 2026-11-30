import React from "react";
import { Keyboard, Modal, StyleSheet, Text, TextInput, View } from "react-native";
import { act, create, type ReactTestRenderer } from "react-test-renderer";

/** The shared single-choice dropdown (src/ui/Select.tsx). */

jest.mock("react-native/Libraries/Utilities/useWindowDimensions", () => ({
  __esModule: true,
  default: () => ({ width: 1024, height: 800, scale: 1, fontScale: 1 }),
}));
jest.mock("../src/i18n", () => ({ t: (key: string) => key }));

import { spacing } from "../src/theme";
import { Select } from "../src/ui/Select";

const options = [{ value: "a", label: "CMO Office › Alpha" }, { value: "b", label: "CMO Office › Beta" }, { value: "c", label: "Gamma" }];

async function render(props: Partial<React.ComponentProps<typeof Select>> = {}) {
  const all = { label: "Unit", placeholder: "Pick one", options, value: "", onChange: jest.fn(), searchable: true, ...props };
  let tree!: ReactTestRenderer;
  await act(async () => { tree = create(<Select {...all} />); });
  return { tree, props: all };
}
const find = (tree: ReactTestRenderer, label: string) =>
  tree.root.findAll((node) => node.props.accessibilityLabel === label && typeof node.props.onPress === "function")[0];
const press = (tree: ReactTestRenderer, label: string) => act(async () => find(tree, label).props.onPress());
const menuOpen = (tree: ReactTestRenderer) => tree.root.findByType(Modal).props.visible;

test("shows the placeholder, then the selected label", async () => {
  const { tree } = await render();
  expect(find(tree, "Unit").props.accessibilityRole).toBe("button");
  expect(JSON.stringify(tree.toJSON())).toContain("Pick one");
  await act(async () => tree.update(<Select label="Unit" placeholder="Pick one" options={options} value="c" onChange={jest.fn()} />));
  expect(find(tree, "Unit: Gamma")).toBeDefined();
});

test("opens, filters by a case-insensitive substring, shows no-match, and a pick reports the value and closes", async () => {
  const { tree, props } = await render({ value: "c", searchLabel: "Search" });
  await press(tree, "Unit: Gamma");
  expect(menuOpen(tree)).toBe(true);
  expect(find(tree, "Gamma").props.accessibilityState).toEqual({ checked: true });
  const search = tree.root.findByType(TextInput);
  await act(async () => search.props.onChangeText("beta"));
  expect(find(tree, "CMO Office › Beta")).toBeDefined();
  expect(find(tree, "CMO Office › Alpha")).toBeUndefined();
  await act(async () => search.props.onChangeText("zzz"));
  expect(JSON.stringify(tree.toJSON())).toContain("pickerNoMatch");
  await act(async () => search.props.onChangeText("beta"));
  await press(tree, "CMO Office › Beta");
  expect(props.onChange).toHaveBeenCalledWith("b");
  expect(menuOpen(tree)).toBe(false);
});

test("a menu that is not searchable has no search box and closes on the backdrop", async () => {
  const { tree } = await render({ searchable: false });
  await press(tree, "Unit");
  expect(tree.root.findAllByType(TextInput)).toHaveLength(0);
  await press(tree, "closeList");
  expect(menuOpen(tree)).toBe(false);
});

describe("option detail", () => {
  const withDetail = [{ value: "a", label: "Taluka Hospital", detail: "Distrit hospital" }, { value: "b", label: "PHC 1", detail: "CHC 01 < BK HOSPITAL" }, { value: "c", label: "Gamma" }];

  test("renders the detail line and folds it into the accessibility label; no-detail options are unchanged", async () => {
    const { tree } = await render({ options: withDetail });
    await press(tree, "Unit");
    expect(find(tree, "Taluka Hospital, Distrit hospital")).toBeDefined();
    expect(JSON.stringify(tree.toJSON())).toContain("Distrit hospital");
    expect(find(tree, "Gamma")).toBeDefined();
    expect(find(tree, "Gamma, undefined")).toBeUndefined();
  });

  test("search matches the detail, case-insensitively", async () => {
    const { tree } = await render({ options: withDetail });
    await press(tree, "Unit");
    await act(async () => tree.root.findByType(TextInput).props.onChangeText("bk hosp"));
    expect(find(tree, "PHC 1, CHC 01 < BK HOSPITAL")).toBeDefined();
    expect(find(tree, "Taluka Hospital, Distrit hospital")).toBeUndefined();
    expect(find(tree, "Gamma")).toBeUndefined();
  });

  test("the closed field shows the label with the detail on its own line underneath, and names both", async () => {
    const { tree } = await render({ options: withDetail, value: "a" });
    const field = find(tree, "Unit: Taluka Hospital, Distrit hospital");
    expect(field).toBeDefined();
    const lines = field.findAllByType(Text).map((node) => node.props.children);
    expect(lines).toEqual(["Taluka Hospital", "Distrit hospital"]);
  });
});

test("when the keyboard rises over the open menu, the menu moves above the field instead of under the keyboard", async () => {
  const handlers: Record<string, (event: { endCoordinates: { height: number } }) => void> = {};
  const remove = jest.fn();
  const spy = jest.spyOn(Keyboard, "addListener").mockImplementation(((name: string, handler: never) => { handlers[name] = handler; return { remove }; }) as never);
  // The jest View mock has no layout: give the field a place (x 20, y 300, 300 x 48) in the 1024 x 800 window.
  const measure = jest.spyOn(View.prototype as unknown as { measureInWindow: (cb: (x: number, y: number, w: number, h: number) => void) => void }, "measureInWindow")
    .mockImplementation((cb) => cb(20, 300, 300, 48));
  const { tree } = await render();
  await press(tree, "Unit");
  const menuStyle = () => StyleSheet.flatten(tree.root.findAll((node) => node.props.accessibilityViewIsModal === true)[0].props.style);
  expect(menuStyle().opacity).toBe(1);
  expect(menuStyle().top).toBe(300 + 48 + spacing.xxs);
  expect(menuStyle().bottom).toBeUndefined();
  await act(async () => handlers.keyboardDidShow({ endCoordinates: { height: 400 } }));
  expect(menuStyle().top).toBeUndefined();
  expect(menuStyle().bottom).toBe(800 - 300 + spacing.xxs);
  await act(async () => handlers.keyboardDidHide({ endCoordinates: { height: 0 } }));
  expect(menuStyle().top).toBe(300 + 48 + spacing.xxs);
  await press(tree, "closeList");
  expect(remove).toHaveBeenCalledTimes(2);
  measure.mockRestore();
  spy.mockRestore();
});

test("the menu is invisible until the field is measured, then shows at the field", async () => {
  let report: (x: number, y: number, w: number, h: number) => void = () => undefined;
  const measure = jest.spyOn(View.prototype as unknown as { measureInWindow: (cb: typeof report) => void }, "measureInWindow").mockImplementation((cb) => { report = cb; });
  const { tree } = await render();
  await press(tree, "Unit");
  const menuStyle = () => StyleSheet.flatten(tree.root.findAll((node) => node.props.accessibilityViewIsModal === true)[0].props.style);
  expect(menuStyle().opacity).toBe(0);
  await act(async () => report(20, 300, 300, 48));
  expect(menuStyle().opacity).toBe(1);
  expect(menuStyle().top).toBe(300 + 48 + spacing.xxs);
  measure.mockRestore();
});

test("a menu opened while the keyboard is already up is placed above it", async () => {
  const measure = jest.spyOn(View.prototype as unknown as { measureInWindow: (cb: (x: number, y: number, w: number, h: number) => void) => void }, "measureInWindow")
    .mockImplementation((cb) => cb(20, 300, 300, 48));
  const metrics = jest.spyOn(Keyboard, "metrics").mockReturnValue({ height: 400, screenX: 0, screenY: 400, width: 1024 });
  const { tree } = await render();
  await press(tree, "Unit");
  const style = StyleSheet.flatten(tree.root.findAll((node) => node.props.accessibilityViewIsModal === true)[0].props.style);
  expect(style.top).toBeUndefined();
  expect(style.bottom).toBe(800 - 300 + spacing.xxs);
  metrics.mockRestore();
  measure.mockRestore();
});
