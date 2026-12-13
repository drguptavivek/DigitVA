import { useGlobalSearchParams, usePathname, useRouter } from "expo-router";
import { Fragment, useEffect, useId, useRef, useState } from "react";
import Svg, { Path } from "react-native-svg";
import { Image, Platform, Pressable, ScrollView, StyleSheet, Text, View, useWindowDimensions, type ViewProps } from "react-native";

import { useAppState } from "../AppState";
import { ClientApiError } from "../client/api";
import { errorKeyFor } from "../errorMessages";
import { t } from "../i18n";
import { isFetchFailure } from "../network";
import { useUiLanguages } from "../uiPacks";
import { radius, spacing, useTheme } from "../theme";
import { Button, errorReference, Screen, useUiStyles } from "../ui";
import { MenuChoiceRow, XMark } from "../ui/controls";
import { KPI_SCREENS, KpiStrip } from "./KpiStrip";
import { loginRecoveryUrl } from "./loginRecovery";
import { guardedNavigate } from "./navigationGuard";
import { activeTab, navEntries, type NavEntry, type NavParams } from "./navTabs";
import { openServerPage, rememberVisit, ROLE_SCREENS } from "./roleHome";

const DESKTOP_BREAKPOINT = 900;
const RAIL_WIDTH = 56;
const SIDEBAR_WIDTH = 240;

export function browserErrorText(error: unknown): string {
  if (error instanceof ClientApiError) {
    const { key, ref } = errorKeyFor({ code: error.code, status: error.status, platform: "web" });
    return ref ? `${t(key)}\n${errorReference(error)}` : t(key);
  }
  if (isFetchFailure(error)) return t("errNetwork");
  return `${t("serverError")}\n${errorReference(error)}`;
}

export function UiLanguageSwitcher() {
  const instanceId = useId();
  const anchorId = `ui-language-menu-${instanceId}`;
  const triggerId = `ui-language-trigger-${instanceId}`;
  const { uiLocale, chooseUiLocale } = useAppState();
  const theme = useTheme();
  const [open, setOpen] = useState(false);
  const wasOpen = useRef(false);

  useEffect(() => {
    if (wasOpen.current && !open && typeof document !== "undefined") {
      document.getElementById(triggerId)?.focus();
    }
    wasOpen.current = open;
  }, [open, triggerId]);

  useEffect(() => {
    if (!open || typeof document === "undefined") return undefined;
    const closeOnEscapeOrOutside = (event: KeyboardEvent | PointerEvent) => {
      if (event instanceof KeyboardEvent) {
        if (event.key === "Escape") setOpen(false);
        return;
      }
      const root = document.getElementById(anchorId);
      if (root && event.target instanceof Node && !root.contains(event.target)) setOpen(false);
    };
    document.addEventListener("keydown", closeOnEscapeOrOutside);
    document.addEventListener("pointerdown", closeOnEscapeOrOutside);
    return () => {
      document.removeEventListener("keydown", closeOnEscapeOrOutside);
      document.removeEventListener("pointerdown", closeOnEscapeOrOutside);
    };
  }, [open, anchorId]);

  const options = useUiLanguages();
  async function selectLocale(code: string) {
    await chooseUiLocale(code);
    setOpen(false);
  }

  return (
    <View nativeID={anchorId} style={languageStyles.anchor}>
      <Pressable
        nativeID={triggerId}
        accessibilityRole="button"
        accessibilityLabel={t("appLanguage")}
        accessibilityHint={options.find((option) => option.code === uiLocale)?.label ?? uiLocale}
        accessibilityState={{ expanded: open }}
        aria-expanded={open}
        onPress={() => setOpen((current) => !current)}
        style={({ pressed }) => [
          languageStyles.trigger,
          { backgroundColor: theme.colors.surface, borderColor: theme.colors.border, opacity: pressed ? 0.78 : 1 }
        ]}
      >
        <Text style={[languageStyles.triggerText, { color: theme.colors.text }]}>文A</Text>
      </Pressable>
      {open ? (
        <View
          accessibilityRole="radiogroup"
          accessibilityLabel={t("appLanguage")}
          style={[languageStyles.popover, { backgroundColor: theme.colors.surface, borderColor: theme.colors.border, boxShadow: theme.ui.shadow } as object]}
        >
          {options.map((option) => {
            const selected = option.code === uiLocale;
            return (
              <MenuChoiceRow key={option.code} label={option.label} selected={selected} onPress={() => void selectLocale(option.code)} />
            );
          })}
        </View>
      ) : null}
    </View>
  );
}

export function LoginLanding() {
  const { loginUrl, actionCode, error, reload } = useAppState();
  const styles = useUiStyles();
  const login = loginRecoveryUrl(loginUrl, actionCode);
  return (
    <Screen title={t("loginTitle")} headerAction={<UiLanguageSwitcher />}>
      <View style={[styles.card, { padding: 24, marginTop: 8 }]}>
        <Text style={styles.headline}>{t("appName")}</Text>
        <Text style={styles.text}>{t("loginSubtitle")}</Text>
        {actionCode ? <Text style={styles.error} accessibilityRole="alert">{t("loginRequiredAction")}</Text> : null}
        {error && !actionCode ? <Text style={styles.error} accessibilityRole="alert">{t("serverUnavailable")}</Text> : null}
        {actionCode ? <Button label={t("continueSignIn")} onPress={() => window.location.assign(login)} /> : null}
        {error && !actionCode ? <Button kind="secondary" label={t("retry")} onPress={() => void reload()} /> : null}
        {!error && !actionCode ? <Button label={t("continueSignIn")} onPress={() => window.location.assign(login)} /> : null}
        <Text style={styles.muted}>{t("loginHelp")}</Text>
      </View>
    </Screen>
  );
}

type NavigationItem = {
  key: string;
  label: string;
  icon: string;
  action: () => void;
  /** Opens a new tab, so it leaves nothing behind and skips the navigation guard. */
  newTab?: boolean;
};

const circle = (cx: number, cy: number, r: number) => `M${cx} ${cy}m-${r} 0a${r} ${r} 0 1 0 ${r * 2} 0a${r} ${r} 0 1 0 -${r * 2} 0`;

/** Tabler outline paths (24px grid) per icon name. */
const ICON_PATHS: Record<string, string[]> = {
  home: ["M5 12l-2 0l9 -9l9 9l-2 0", "M5 12v7a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-7", "M9 21v-6a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v6"],
  fileText: ["M14 3v4a1 1 0 0 0 1 1h4", "M17 21h-10a2 2 0 0 1 -2 -2v-14a2 2 0 0 1 2 -2h7l5 5v11a2 2 0 0 1 -2 2z", "M9 9l1 0", "M9 13l6 0", "M9 17l6 0"],
  clipboardList: ["M9 5h-2a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-12a2 2 0 0 0 -2 -2h-2", "M9 3m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v0a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z", "M9 12l.01 0", "M13 12l2 0", "M9 16l.01 0", "M13 16l2 0"],
  pencil: ["M4 20h4l10.5 -10.5a2.828 2.828 0 1 0 -4 -4l-10.5 10.5v4", "M13.5 6.5l4 4"],
  checks: ["M7 12l5 5l10 -10", "M2 12l5 5m5 -5l5 -5"],
  chartBar: ["M3 12m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v6a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z", "M9 8m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v10a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z", "M15 4m0 1a1 1 0 0 1 1 -1h4a1 1 0 0 1 1 1v14a1 1 0 0 1 -1 1h-4a1 1 0 0 1 -1 -1z", "M4 20l14 0"],
  school: ["M22 9l-10 -4l-10 4l10 4l10 -4v6", "M6 10.6v5.4a6 3 0 0 0 12 0v-5.4"],
  sitemap: ["M3 15m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z", "M15 15m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z", "M9 3m0 2a2 2 0 0 1 2 -2h2a2 2 0 0 1 2 2v2a2 2 0 0 1 -2 2h-2a2 2 0 0 1 -2 -2z", "M6 15v-1a2 2 0 0 1 2 -2h8a2 2 0 0 1 2 2v1", "M12 9l0 3"],
  users: [circle(9, 7, 4), "M3 21v-2a4 4 0 0 1 4 -4h4a4 4 0 0 1 4 4v2", "M16 3.13a4 4 0 0 1 0 7.75", "M21 21v-2a4 4 0 0 0 -3 -3.85"],
  settings: ["M10.325 4.317c.426 -1.756 2.924 -1.756 3.35 0a1.724 1.724 0 0 0 2.573 1.066c1.543 -.94 3.31 .826 2.37 2.37a1.724 1.724 0 0 0 1.065 2.572c1.756 .426 1.756 2.924 0 3.35a1.724 1.724 0 0 0 -1.066 2.573c.94 1.543 -.826 3.31 -2.37 2.37a1.724 1.724 0 0 0 -2.572 1.065c-.426 1.756 -2.924 1.756 -3.35 0a1.724 1.724 0 0 0 -2.573 -1.066c-1.543 .94 -3.31 -.826 -2.37 -2.37a1.724 1.724 0 0 0 -1.065 -2.572c-1.756 -.426 -1.756 -2.924 0 -3.35a1.724 1.724 0 0 0 1.066 -2.573c-.94 -1.543 .826 -3.31 2.37 -2.37c1 .608 2.296 .07 2.572 -1.065z", circle(12, 12, 3)],
  externalLink: ["M12 6h-6a2 2 0 0 0 -2 2v10a2 2 0 0 0 2 2h10a2 2 0 0 0 2 -2v-6", "M11 13l9 -9", "M15 4h5v5"],
  database: ["M12 6m-8 0a8 3 0 1 0 16 0a8 3 0 1 0 -16 0", "M4 6v6a8 3 0 0 0 16 0v-6", "M4 12v6a8 3 0 0 0 16 0v-6"],
  bank: ["M3 21l18 0", "M3 10l18 0", "M5 6l7 -3l7 3", "M4 10l0 11", "M20 10l0 11", "M8 14l0 3", "M12 14l0 3", "M16 14l0 3"],
  shield: ["M12 3a12 12 0 0 0 8.5 3a12 12 0 0 1 -8.5 15a12 12 0 0 1 -8.5 -15a12 12 0 0 0 8.5 -3"],
  logout: ["M14 8v-2a2 2 0 0 0 -2 -2h-7a2 2 0 0 0 -2 2v12a2 2 0 0 0 2 2h7a2 2 0 0 0 2 -2v-2", "M9 12h12l-3 -3", "M18 15l3 -3"],
  dots: [circle(5, 12, 1), circle(12, 12, 1), circle(19, 12, 1)],
  dot: [circle(12, 12, 2)],
};

/** Sidebar icon name per navEntries key; decorative, every link carries its label. */
const NAV_ICONS: Record<string, string> = {
  "/": "home", "/death-registration": "fileText", "/collection": "clipboardList", "/coding": "pencil", "/reviewing": "checks", "/statistics": "chartBar", "/training": "school",
  "/organization": "sitemap", "/users": "users", "/settings": "settings", "/data": "database", "/mentoring": "bank", "/admin/": "shield", "/admin/translator-workbench": "pencil",
};

function NavIcon({ name, color }: { name: string; color: string }) {
  return (
    <View style={navigationStyles.icon} aria-hidden>
      <Svg width={20} height={20} viewBox="0 0 24 24">
        {(ICON_PATHS[name] ?? ICON_PATHS.dot).map((d) => <Path key={d} d={d} stroke={color} strokeWidth={2} fill="none" strokeLinecap="round" strokeLinejoin="round" />)}
      </Svg>
    </View>
  );
}

function NavigationLink({
  item,
  active,
  compact,
  expanded,
  onPress
}: {
  item: NavigationItem;
  active: boolean;
  compact: boolean;
  expanded?: boolean;
  onPress: () => void;
}) {
  const theme = useTheme();
  return (
    <Pressable
      accessibilityRole="button"
      accessibilityLabel={item.label}
      accessibilityHint={active ? t("active") : undefined}
      accessibilityState={{ selected: active, ...(expanded === undefined ? {} : { expanded }) }}
      onPress={onPress}
      style={({ pressed }) => [
        navigationStyles.link,
        compact && navigationStyles.compactLink,
        {
          backgroundColor: active ? theme.colors.accentSoft : "transparent",
          borderColor: active ? theme.colors.focus : "transparent",
          opacity: pressed ? 0.78 : 1
        }
      ]}
    >
      <NavIcon name={item.icon} color={active ? theme.colors.accent : theme.colors.text} />
      {!compact ? <Text style={[navigationStyles.linkText, { color: theme.colors.text }]}>{item.label}</Text> : null}
    </Pressable>
  );
}

/**
 * The left menu of wide screens (a compact rail with a drawer from 768 to 899px): the items of navEntries, the
 * same as the phone bottom bar, which replaces this menu below 768px. Every item but a new-tab one goes through
 * the navigation guard (navigationGuard.ts).
 */
function NavigationMenu() {
  const router = useRouter();
  const pathname = usePathname();
  const params = useGlobalSearchParams() as NavParams;
  const { width } = useWindowDimensions();
  const { bootstrap: scopedBootstrap, unscopedBootstrap, logout } = useAppState();
  // Inside the Training screens the page sees only the training project; the menu is the user's own.
  const bootstrap = unscopedBootstrap ?? scopedBootstrap;
  const theme = useTheme();
  const [drawerOpen, setDrawerOpen] = useState(false);
  const current = activeTab(pathname, params);
  const entries = bootstrap ? navEntries(bootstrap) : { primary: [], more: [] };
  const moreCurrent = entries.more.some((entry) => entry.key === current);
  // Opens by itself when the current page lives under More, so the highlighted item is visible.
  const [moreOpen, setMoreOpen] = useState(moreCurrent);
  const wide = width >= DESKTOP_BREAKPOINT;
  const navigationLandmarkProps = Platform.OS === "web"
    ? ({ role: "navigation", "aria-label": t("menuLabel") } as unknown as ViewProps)
    : { accessibilityLabel: t("menuLabel") };
  const drawerDialogProps = Platform.OS === "web"
    ? ({ role: "dialog", "aria-modal": true, "aria-label": t("menuLabel") } as unknown as ViewProps)
    : { accessibilityLabel: t("menuLabel"), accessibilityViewIsModal: true };

  useEffect(() => {
    if (wide) setDrawerOpen(false);
  }, [wide]);

  useEffect(() => {
    if (!drawerOpen || wide || typeof window === "undefined") return;
    const closeOnEscape = (event: KeyboardEvent) => {
      if (event.key === "Escape") setDrawerOpen(false);
      if (event.key !== "Tab" || typeof document === "undefined") return;
      const drawer = document.getElementById("digitva-navigation-drawer");
      const focusable = drawer?.querySelectorAll<HTMLElement>("button, a, [tabindex]:not([tabindex='-1'])");
      if (!focusable?.length) return;
      const first = focusable[0];
      const last = focusable[focusable.length - 1];
      if (event.shiftKey && document.activeElement === first) {
        event.preventDefault();
        last.focus();
      } else if (!event.shiftKey && document.activeElement === last) {
        event.preventDefault();
        first.focus();
      }
    };
    window.addEventListener("keydown", closeOnEscape);
    return () => window.removeEventListener("keydown", closeOnEscape);
  }, [drawerOpen, wide]);

  useEffect(() => {
    if (typeof document === "undefined") return;
    if (drawerOpen && !wide) {
      document.getElementById("digitva-navigation-close")?.focus();
    } else if (!drawerOpen && !wide) {
      document.getElementById("digitva-navigation-trigger")?.focus();
    }
  }, [drawerOpen, wide]);

  // Below 768px on the web the phone bottom bar carries these destinations; the rail never shows there, also where
  // the bar is hidden on purpose (a case in focus mode).
  if (!bootstrap || (Platform.OS === "web" && width < 768)) return null;

  const userId = bootstrap.user.user_id;
  const toItem = (entry: NavEntry): NavigationItem => ({
    key: entry.key,
    label: t(entry.labelKey),
    icon: NAV_ICONS[entry.key] ?? "dot",
    action: entry.route
      ? () => router.push(entry.params ? { pathname: entry.route as never, params: entry.params } : (entry.route as never))
      : entry.serverPath
        ? () => openServerPage(userId, entry.serverPath!)
        : () => void window.open(entry.href, "_blank", "noopener"),
    newTab: !entry.route && !entry.serverPath,
  });

  function navigate(item: NavigationItem) {
    if (item.newTab) {
      item.action();
      return;
    }
    guardedNavigate(() => {
      setDrawerOpen(false);
      item.action();
    });
  }

  async function signOut() {
    await guardedNavigate(async () => {
      setDrawerOpen(false);
      await logout?.();
    });
  }

  const signOutItem: NavigationItem = { key: "signOut", label: t("signOut"), icon: "logout", action: () => void signOut() };
  const moreItem: NavigationItem = { key: "more", label: t("navMore"), icon: "dots", action: () => setMoreOpen((open) => !open) };
  const link = (item: NavigationItem, compact: boolean) => (
    <NavigationLink key={item.key} item={item} compact={compact} active={item.key === current} onPress={() => navigate(item)} />
  );

  const linksFor = (compact: boolean) => (
    <View style={navigationStyles.linkList}>
      {entries.primary.map((entry) => (
        <Fragment key={entry.key}>
          {link(toItem(entry), compact)}
          {entry.children ? (
            <View style={[navigationStyles.linkList, !compact && navigationStyles.subList, { borderLeftColor: theme.colors.border }]}>
              {entry.children.map((child) => link(toItem(child), compact))}
            </View>
          ) : null}
        </Fragment>
      ))}
      <NavigationLink item={moreItem} compact={compact} active={moreCurrent && !moreOpen} expanded={moreOpen} onPress={moreItem.action} />
      {moreOpen ? (
        <View style={[navigationStyles.linkList, !compact && navigationStyles.subList, { borderLeftColor: theme.colors.border }]}>
          {entries.more.map((entry) => link(toItem(entry), compact))}
          <NavigationLink item={signOutItem} compact={compact} active={false} onPress={signOutItem.action} />
        </View>
      ) : null}
    </View>
  );

  const menuBody = (
    <>
      <View style={navigationStyles.brand} accessibilityRole="header" accessibilityLabel={t("appName")}>
        <Image
          source={{ uri: "/static/digitva_logo.png" }}
          accessibilityLabel={t("appName")}
          resizeMode="contain"
          style={navigationStyles.brandLogo}
        />
      </View>
      <Text style={[navigationStyles.user, { color: theme.colors.textMuted }]} numberOfLines={2}>{bootstrap.user.name}</Text>
      {linksFor(false)}
    </>
  );

  const railBody = (
    <>
      <Pressable
        nativeID="digitva-navigation-trigger"
        accessibilityRole="button"
        accessibilityLabel={t("openMenu")}
        accessibilityHint={t("menuLabel")}
        accessibilityState={{ expanded: drawerOpen }}
        onPress={() => setDrawerOpen(true)}
        style={({ pressed }) => [navigationStyles.menuButton, { borderColor: theme.colors.border, opacity: pressed ? 0.78 : 1 }]}
      >
        <Svg width={22} height={22} viewBox="0 0 24 24" aria-hidden>
          <Path d="M4 6h16M4 12h16M4 18h16" stroke={theme.colors.text} strokeWidth={2.2} strokeLinecap="round" fill="none" />
        </Svg>
      </Pressable>
      {linksFor(true)}
    </>
  );

  return (
    <>
      {wide ? (
        <View {...navigationLandmarkProps} style={[navigationStyles.sidebar, { backgroundColor: theme.colors.surface, borderRightColor: theme.colors.border }]}>
          <ScrollView keyboardDismissMode="on-drag" style={navigationStyles.scroll} contentContainerStyle={navigationStyles.sidebarContent}>{menuBody}</ScrollView>
        </View>
      ) : (
        <View {...navigationLandmarkProps} style={[navigationStyles.rail, { backgroundColor: theme.colors.surface, borderRightColor: theme.colors.border }]}>
          <ScrollView keyboardDismissMode="on-drag" style={navigationStyles.scroll} contentContainerStyle={navigationStyles.railContent}>{railBody}</ScrollView>
        </View>
      )}
      {!wide && drawerOpen ? (
        <View style={navigationStyles.drawerLayer} accessibilityViewIsModal>
          <Pressable accessibilityRole="button" accessibilityLabel={t("closeMenu")} onPress={() => setDrawerOpen(false)} style={[navigationStyles.scrim, { backgroundColor: theme.ui.scrim }]} />
          <View nativeID="digitva-navigation-drawer" {...drawerDialogProps} style={[navigationStyles.drawer, { backgroundColor: theme.colors.surface, borderRightColor: theme.colors.border }]}>
            <View style={navigationStyles.drawerHeader}>
              <Text style={[navigationStyles.drawerTitle, { color: theme.colors.text }]}>{t("menuLabel")}</Text>
              <Pressable nativeID="digitva-navigation-close" accessibilityRole="button" accessibilityLabel={t("closeMenu")} onPress={() => setDrawerOpen(false)} style={[navigationStyles.closeButton, { borderColor: theme.colors.border }]}>
                <XMark color={theme.colors.text} size={20} />
              </Pressable>
            </View>
            <ScrollView keyboardDismissMode="on-drag" style={navigationStyles.scroll} contentContainerStyle={navigationStyles.drawerContent}>{menuBody}</ScrollView>
          </View>
        </View>
      ) : null}
    </>
  );
}

export function WebShell({
  title,
  children,
  headerAction,
  headerProject,
  footer,
  lead,
  wide
}: {
  title: string;
  children: React.ReactNode;
  /** Use the full page width instead of the 720px reading column. */
  wide?: boolean;
  headerAction?: React.ReactNode;
  /** The project switcher: sits in the title row, immediately left of the header action. */
  headerProject?: React.ReactNode;
  footer?: React.ReactNode;
  /** Rendered above the title inside the scroller (Screen `lead`); the interview passes its header bar here. */
  lead?: React.ReactNode;
}) {
  const { bootstrap, ready } = useAppState();
  const pathname = usePathname();
  const uiStyles = useUiStyles();
  const userId = bootstrap?.user.user_id;
  useEffect(() => {
    if (userId && ROLE_SCREENS.includes(pathname)) rememberVisit(userId, pathname);
  }, [pathname, userId]);
  if (!ready) return <Screen title={t("appName")}><Text style={uiStyles.muted}>{t("loading")}</Text></Screen>;
  if (!bootstrap) return <LoginLanding />;
  const resolvedHeaderAction = headerAction === undefined ? <UiLanguageSwitcher /> : headerAction;
  const titleActions = headerProject ? (
    <View style={{ flexDirection: "row", alignItems: "center", gap: spacing.xs, flexShrink: 1 }}>{headerProject}{resolvedHeaderAction}</View>
  ) : resolvedHeaderAction;
  return (
    <Screen title={title} sidebar={<NavigationMenu />} headerAction={titleActions} footer={footer} lead={lead} wide={wide} keepTitleWhole={Boolean(headerProject)}>
      {KPI_SCREENS.includes(pathname) ? <KpiStrip csrf={bootstrap.csrf} /> : null}
      {children}
    </Screen>
  );
}

const navigationStyles = StyleSheet.create({
  // The menus scroll inside themselves: on a short window (1080p at 150%) the entries outgrow the viewport.
  sidebar: { width: SIDEBAR_WIDTH, flexShrink: 0, borderRightWidth: 1 },
  sidebarContent: { padding: 16, gap: 8 },
  rail: { width: RAIL_WIDTH, flexShrink: 0, borderRightWidth: 1 },
  railContent: { paddingVertical: 8, paddingHorizontal: 4, alignItems: "center", gap: 8 },
  scroll: { flex: 1 },
  brand: { minHeight: 68, justifyContent: "center", paddingBottom: 8 },
  brandLogo: { width: 208, height: 68 },
  user: { fontSize: 14, lineHeight: 20, paddingBottom: 8 },
  linkList: { gap: 8 },
  link: { minHeight: 48, borderWidth: 1, borderRadius: radius.md, paddingHorizontal: 12, flexDirection: "row", alignItems: "center", gap: 10 },
  compactLink: { width: 48, paddingHorizontal: 0, justifyContent: "center" },
  icon: { width: 22, alignItems: "center", justifyContent: "center" },
  linkText: { fontSize: 16, fontWeight: "600", flexShrink: 1 },
  subList: { paddingLeft: 8, marginLeft: 12, borderLeftWidth: 1 },
  menuButton: { width: 48, minHeight: 48, borderWidth: 1, borderRadius: radius.md, alignItems: "center", justifyContent: "center" },
  drawerLayer: { position: "absolute", left: 0, right: 0, top: 0, bottom: 0, zIndex: 10, flexDirection: "row" },
  scrim: { position: "absolute", left: 0, right: 0, top: 0, bottom: 0 },
  drawer: { width: 280, maxWidth: "85%", height: "100%", padding: 16, borderRightWidth: 1, gap: 8, zIndex: 11 },
  drawerContent: { gap: 8 },
  drawerHeader: { minHeight: 48, flexDirection: "row", alignItems: "center", justifyContent: "space-between" },
  drawerTitle: { fontSize: 18, fontWeight: "700", flexShrink: 1 },
  closeButton: { width: 48, minHeight: 48, borderWidth: 1, borderRadius: radius.md, alignItems: "center", justifyContent: "center" }
});

const languageStyles = StyleSheet.create({
  anchor: { position: "relative", zIndex: 20 },
  trigger: { minWidth: 48, minHeight: 44, borderWidth: 1, borderRadius: radius.md, alignItems: "center", justifyContent: "center" },
  triggerText: { fontSize: 16, fontWeight: "700" },
  popover: { position: "absolute", right: 0, top: 52, minWidth: 192, padding: 8, borderWidth: 1, borderRadius: radius.lg, gap: 4, zIndex: 21, elevation: 4 },
});
