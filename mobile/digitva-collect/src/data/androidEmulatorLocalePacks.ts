/** Draft app, theme and form text used for Android emulator review. */
import bn from "../strings/bn.json";
import kn from "../strings/kn.json";
import ml from "../strings/ml.json";
import or from "../strings/or.json";
import ta from "../strings/ta.json";
import themeBn from "../strings/theme-bn.json";
import themeKn from "../strings/theme-kn.json";
import themeMl from "../strings/theme-ml.json";
import themeOr from "../strings/theme-or.json";
import themeTa from "../strings/theme-ta.json";
import formBn from "../strings/form-bn.json";
import formKn from "../strings/form-kn.json";
import formMl from "../strings/form-ml.json";
import formOr from "../strings/form-or.json";
import formTa from "../strings/form-ta.json";

export const androidEmulatorLocalePacks = {
  kn: { label: "ಕನ್ನಡ", language: "kn-IN", strings: { ...kn, ...themeKn }, form: formKn },
  ta: { label: "தமிழ்", language: "ta-IN", strings: { ...ta, ...themeTa }, form: formTa },
  ml: { label: "മലയാളം", language: "ml-IN", strings: { ...ml, ...themeMl }, form: formMl },
  or: { label: "ଓଡ଼ିଆ", language: "or-IN", strings: { ...or, ...themeOr }, form: formOr },
  bn: { label: "বাংলা", language: "bn-IN", strings: { ...bn, ...themeBn }, form: formBn },
};
