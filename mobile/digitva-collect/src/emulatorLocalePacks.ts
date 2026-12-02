import { Platform } from "react-native";

type EmulatorLocalePack = {
  label: string;
  language: string;
  strings: Record<string, string>;
  form: Record<string, string>;
};

/** Include the local draft packs only during Android emulator review. */
export const emulatorLocalePacks: Readonly<Record<string, EmulatorLocalePack>> =
  __DEV__ && Platform?.OS === "android" && require("expo-device").isDevice === false
    ? require("./data/androidEmulatorLocalePacks").androidEmulatorLocalePacks
    : {};
