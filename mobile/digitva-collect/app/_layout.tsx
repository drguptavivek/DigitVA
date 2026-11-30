import "../src/polyfills";
import { Stack } from "expo-router";
import { useNavigationState } from "expo-router/react-navigation";
import * as ScreenOrientation from "expo-screen-orientation";
import { StatusBar } from "expo-status-bar";
import { useEffect, type ReactNode } from "react";
import { ActivityIndicator, Dimensions, LogBox, Platform, Text, View } from "react-native";
import { GestureRoot } from "../src/GestureRoot";
import { SafeAreaProvider } from "react-native-safe-area-context";

import { AppStateProvider, useAppState } from "../src/AppState";
import { applyScreenCaptureBlock } from "../src/screenCapture";
import { useTheme } from "../src/theme";
import { SplashHold } from "../src/startupGate";
import { useWhoWebTheme } from "../src/whoWebTheme";
import { ToastProvider } from "../src/toast";
import { useKeyboardInset } from "../src/keyboardInset";
import { t } from "../src/i18n";
import NativeTermsGate from "../src/NativeTermsGate";
import NativeCollectionGate from "../src/NativeCollectionGate";
import { ShellHeader, ShellRoot, ShellTabs } from "../src/nativeShell/chrome";
import { ClockWarning } from "../src/nativeShell/ClockNotice";
import { LockWarning } from "../src/nativeShell/LockWarning";
import { ModeBanner } from "../src/nativeShell/ModeBanner";
import NativeIcd11DorisFirstLaunchGate from "../src/NativeIcd11DorisFirstLaunchGate";
import { useDemoDocumentTitle } from "../src/DemoBadge";
import { TelemetryPrompt } from "../src/TelemetryPrompt";
import { installPerformanceTelemetryLifecycle } from "../src/performanceTelemetry";
import { loadDebugLogging } from "../src/debugLogSetting";
import { installJsErrorHandler } from "../src/errorLog";
import { coveredBySection } from "../src/web/navTabs";

// The debug build's warning toast ("Open debugger to view warnings") covers the bottom strip of every screen and
// swallows taps there (tab bar, last choices, Next). Warnings still reach Metro and the debugger; a fatal error
// still shows its full-screen report. Release builds have no LogBox.
if (__DEV__) LogBox.ignoreAllLogs();

if (Platform.OS === "android") require("../src/notificationTask");
let notificationRegistrationWarningShown = false;

/** Every touch anywhere restarts the idle-lock timer; the touch itself goes on to its target. */
function ActivityRoot() {
  const { activity, ready, accounts } = useAppState();
  const { colors } = useTheme();
  const [keyboardInset, recheckKeyboardInset] = useKeyboardInset();
  useEffect(() => {
    if (!ready || Platform.OS !== "android") return;
    const eligible = accounts.some(
      (account) => !account.standalone && !account.needs_sign_in && !account.terms_required && !account.access_blocked,
    );
    const { syncNotificationTaskRegistration } = require(
      "../src/notificationTask",
    ) as typeof import("../src/notificationTask");
    void syncNotificationTaskRegistration(eligible).catch(() => {
      if (notificationRegistrationWarningShown) return;
      notificationRegistrationWarningShown = true;
      console.warn("Background notification polling could not be configured.");
    });
  }, [accounts, ready]);
  if (Platform.OS === "web" && !ready) {
    return <View accessibilityRole="progressbar" accessibilityLabel={t("loading")}
      style={{ flex: 1, alignItems: "center", justifyContent: "center", gap: 12, backgroundColor: colors.background }}>
      <ActivityIndicator color={colors.accent} />
      <Text style={{ color: colors.textMuted }}>{t("loading")}</Text>
    </View>;
  }
  return (
    <View
      style={{ flex: 1, backgroundColor: colors.background, paddingBottom: keyboardInset }}
      onStartShouldSetResponderCapture={() => {
        activity();
        recheckKeyboardInset();
        return false;
      }}
    >
      <ShellHeader />
      <ClockWarning />
      <LockWarning />
      <ModeBanner />
      <NativeTermsGate>
        <Stack
          // The canvas behind every screen, so a screen mounting or a transition never shows white.
          screenOptions={{ headerShown: false, animation: "none", contentStyle: { backgroundColor: colors.background } }}
          screenLayout={({ children, route }) => (
            <NativeCollectionGate routeName={route.name} routeParams={route.params}>
              {Platform.OS === "web" ? <WebStackGate routeKey={route.key}>{children}</WebStackGate> : children}
            </NativeCollectionGate>
          )}
        />
      </NativeTermsGate>
      <ShellTabs />
      {ready ? <TelemetryPrompt /> : null}
    </View>
  );
}

/** Web: a screen under a later sidebar section leaves the page (navTabs.coveredBySection, digitva-hre5). */
function WebStackGate({ routeKey, children }: { routeKey: string; children: ReactNode }) {
  const covered = useNavigationState((state) => coveredBySection(state.routes, routeKey));
  return covered ? null : children;
}

export default function RootLayout() {
  const theme = useTheme();
  useWhoWebTheme();
  useDemoDocumentTitle();
  useEffect(() => applyScreenCaptureBlock(), []);
  useEffect(() => installPerformanceTelemetryLifecycle(), []);
  useEffect(() => {
    void loadDebugLogging();
    return installJsErrorHandler();
  }, []);
  // Phones (shortest side under 600 dp) stay portrait; tablets rotate, landscape working like a desktop monitor.
  useEffect(() => {
    if (Platform.OS === "web") return;
    const { width, height } = Dimensions.get("screen");
    if (Math.min(width, height) < 600) {
      ScreenOrientation.lockAsync(ScreenOrientation.OrientationLock.PORTRAIT_UP).catch(() => {});
    }
  }, []);
  // The gesture root wraps everything so the photo viewer's pinch and pan (src/AttachmentImageViewer.tsx) work.
  return (
    <GestureRoot style={{ flex: 1 }}>
      <SafeAreaProvider>
        <AppStateProvider>
          <SplashHold />
          <StatusBar style={theme.mode === "dark" ? "light" : "dark"} />
          <ToastProvider>
            <ShellRoot>
              <NativeIcd11DorisFirstLaunchGate>
                <ActivityRoot />
              </NativeIcd11DorisFirstLaunchGate>
            </ShellRoot>
          </ToastProvider>
        </AppStateProvider>
      </SafeAreaProvider>
    </GestureRoot>
  );
}
