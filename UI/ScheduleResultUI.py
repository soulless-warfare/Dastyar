SCHEDULE_RESULT = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>نتایج چیدمان — دستیار</title>
<style>
:root {
  --bg-main: __COLOR_BG_0__;
  --bg-panel: __COLOR_BG_PANEL__;
  --bg-overlay: __COLOR_BG_OVERLAY__;
  --text-main: __COLOR_TEXT__;
  --text-muted: __COLOR_TEXT_2__;
  --text-light: __COLOR_TEXT_3__;
  --border-color: __COLOR_BORDER_BASE__;
  --accent: __COLOR_ACCENT__;
  --accent-hover: __COLOR_ACCENT_HOVER__;
  --accent-2: __COLOR_ACCENT_2__;
  --success: __COLOR_ACCENT_5__;
  --warn: __COLOR_WARN__;
  --danger: __COLOR_DANGER__;
  
  --sidebar-bg: __COLOR_SIDEBAR_BG__;
  --sidebar-hover: __COLOR_SIDEBAR_HOVER__;
  --sidebar-active: __COLOR_SIDEBAR_ACTIVE__;
  --sidebar-text: __COLOR_SIDEBAR_TEXT__;
  --sidebar-text-active: __COLOR_SIDEBAR_TEXT_ACTIVE__;
  --sidebar-border: __COLOR_SIDEBAR_BORDER__;

  --glass-bg: __COLOR_GLASS_BG__;
  --glass-border: __COLOR_GLASS_BORDER__;
  --shadow: __COLOR_SHADOW__;
  --bg-mesh-1: __COLOR_BG_MESH_1__;
  --bg-mesh-2: __COLOR_BG_MESH_2__;

  --font-family: 'Dubai', 'Segoe UI', Tahoma, sans-serif;
}

* {
  box-sizing: border-box;
  margin: 0;
  padding: 0;
  font-family: var(--font-family);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

body {
  background-color: var(--bg-main);
  color: var(--text-main);
  height: 100vh;
  overflow: hidden;
  display: flex;
  background-image: var(--bg-mesh-1), var(--bg-mesh-2);
  background-attachment: fixed;
}

.sidebar {
  width: 260px;
  background-color: var(--sidebar-bg);
  border-left: 1px solid var(--sidebar-border);
  display: flex;
  flex-direction: column;
  height: 100vh;
  flex-shrink: 0;
  z-index: 10;
}

.brand {
  height: 72px;
  display: flex;
  align-items: center;
  padding: 0 24px;
  gap: 10px;
  border-bottom: 1px solid var(--sidebar-border);
}

.brand-icon {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  box-shadow: 0 0 20px rgba(139, 92, 246, 0.4);
}

.brand-icon svg {
  width: 18px;
  height: 18px;
  stroke-width: 2.5;
}

.brand-title {
  font-size: 16px;
  font-weight: 800;
  color: var(--text-main);
  letter-spacing: -0.3px;
}

.nav-menu {
  flex: 1;
  padding: 20px 12px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 4px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 14px;
  border-radius: 8px;
  color: var(--sidebar-text);
  text-decoration: none;
  font-size: 13.5px;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s ease;
  position: relative;
}

.nav-item:hover {
  background-color: var(--sidebar-hover);
  color: var(--text-main);
}

.nav-item.active {
  background-color: var(--sidebar-active);
  color: var(--sidebar-text-active);
}

.nav-item.active::before {
  content: '';
  position: absolute;
  right: 0;
  top: 25%;
  bottom: 25%;
  width: 3px;
  background-color: var(--accent);
  border-radius: 0 3px 3px 0;
}

.nav-item svg {
  width: 18px;
  height: 18px;
  flex-shrink: 0;
  stroke-width: 2;
}

.sidebar-footer {
  padding: 16px 20px;
  border-top: 1px solid var(--sidebar-border);
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-avatar-small {
  width: 32px;
  height: 32px;
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  color: white;
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 14px;
  font-weight: 700;
}

.user-details {
  display: flex;
  flex-direction: column;
}

.user-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-main);
}

.user-role {
  font-size: 11px;
  color: var(--text-light);
}

.main-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  height: 100vh;
  overflow: hidden;
}

.topbar {
  height: 72px;
  background: var(--glass-bg);
  backdrop-filter: blur(16px);
  -webkit-backdrop-filter: blur(16px);
  border-bottom: 1px solid var(--glass-border);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 32px;
  flex-shrink: 0;
  z-index: 5;
}

.topbar-title {
  font-size: 15px;
  font-weight: 700;
  color: var(--text-main);
}

.topbar-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}

.icon-btn {
  background: transparent;
  border: 1px solid var(--border-color);
  color: var(--text-muted);
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
}

.icon-btn:hover {
  background-color: var(--bg-overlay);
  color: var(--accent);
  border-color: var(--accent);
}

.icon-btn svg {
  width: 18px;
  height: 18px;
  stroke-width: 2;
}

.content-body {
  flex: 1;
  padding: 24px 32px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 20px;
  animation: fadeIn 0.4s ease-out;
}

.content-body::-webkit-scrollbar {
  width: 6px;
}
.content-body::-webkit-scrollbar-thumb {
  background: var(--border-color);
  border-radius: 6px;
}

.empty-panel {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  height: 100%;
  text-align: center;
  color: var(--text-muted);
}

.empty-panel svg {
  width: 64px;
  height: 64px;
  margin-bottom: 16px;
  color: var(--text-light);
}

.empty-panel h2 {
  font-size: 20px;
  color: var(--text-main);
  margin-bottom: 8px;
}

.empty-panel p {
  font-size: 14px;
  margin-bottom: 24px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 20px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  border: 1px solid transparent;
  outline: none;
  white-space: nowrap;
  font-family: inherit;
}

.btn-primary {
  background: var(--accent);
  color: white;
  box-shadow: 0 4px 12px rgba(139, 92, 246, 0.3);
}

.btn-primary:hover:not(:disabled) {
  background: var(--accent-hover);
  transform: translateY(-1px);
}

.btn-ghost {
  background: transparent;
  color: var(--text-main);
  border-color: var(--border-color);
}

.btn-ghost:hover:not(:disabled) {
  background: var(--bg-overlay);
  border-color: var(--text-light);
}

.btn-danger {
  background: var(--danger);
  color: white;
}

.btn-danger:hover:not(:disabled) {
  filter: brightness(1.1);
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
  transform: none;
}

.btn svg {
  width: 16px;
  height: 16px;
  stroke-width: 2.5;
}

.tabs {
  display: flex;
  gap: 8px;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 2px;
}

.tab {
  padding: 10px 20px;
  background: transparent;
  border: none;
  border-bottom: 2px solid transparent;
  color: var(--text-muted);
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  display: flex;
  align-items: center;
  gap: 8px;
  font-family: inherit;
}

.tab:hover { color: var(--text-main); }
.tab.active { color: var(--accent); border-bottom-color: var(--accent); }

.tab .badge {
  background: var(--bg-overlay);
  color: var(--text-muted);
  font-size: 11px;
  padding: 2px 8px;
  border-radius: 10px;
}
.tab.active .badge { background: var(--accent); color: white; }

.tab-content {
  display: none;
  flex: 1;
  flex-direction: column;
  gap: 16px;
}

.tab-content.active { display: flex; }

.toolbar {
  display: flex;
  gap: 12px;
  align-items: center;
  flex-wrap: wrap;
  background: var(--bg-panel);
  padding: 16px;
  border-radius: 12px;
  border: 1px solid var(--border-color);
}

.filter-select {
  padding: 8px 12px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  color: var(--text-main);
  font-size: 13px;
  outline: none;
  cursor: pointer;
  min-width: 140px;
  transition: all 0.2s;
  font-family: inherit;
}

.filter-select:focus { border-color: var(--accent); }

.grid-container {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  overflow: auto;
  flex: 1;
  position: relative;
  box-shadow: var(--shadow);
  min-height: 600px;
}

.grid-inner {
  display: grid;
  grid-template-columns: 80px repeat(7, 1fr);
  min-width: 1000px;
}

.grid-header {
  position: sticky;
  top: 0;
  background: var(--bg-overlay);
  padding: 12px 8px;
  text-align: center;
  font-size: 13px;
  font-weight: 700;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border-color);
  z-index: 10;
}

.grid-header.corner {
  border-left: 1px solid var(--border-color);
  z-index: 11;
}

.grid-col {
  position: relative;
  border-left: 1px solid var(--border-color);
  height: 750px;
}

.grid-time-col {
  position: relative;
  border-left: 1px solid var(--border-color);
  background: var(--bg-overlay);
  height: 750px;
}

.time-label {
  position: absolute;
  right: 12px;
  font-size: 11px;
  font-family: monospace;
  color: var(--text-light);
  transform: translateY(-50%);
}

.hour-line {
  position: absolute;
  left: 0;
  right: 0;
  height: 1px;
  background: var(--border-color);
  opacity: 0.3;
  pointer-events: none;
}

.offering-box {
  position: absolute;
  border-radius: 6px;
  padding: 6px;
  font-size: 11px;
  overflow: hidden;
  cursor: pointer;
  box-shadow: 0 2px 6px rgba(0,0,0,0.15);
  border: 1px solid rgba(255,255,255,0.1);
  transition: transform 0.15s, box-shadow 0.15s;
  z-index: 2;
  color: #fff;
}

.offering-box:hover {
  transform: scale(1.02);
  box-shadow: 0 4px 12px rgba(0,0,0,0.3);
  z-index: 3;
}

.offering-box.locked { border: 2px solid var(--warn); }
.offering-box.placeholder { border: 2px dashed var(--danger); }

.offering-title {
  font-weight: 700;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.offering-meta {
  opacity: 0.9;
  margin-top: 2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.table-container {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  overflow: hidden;
  flex: 1;
}

.table-wrapper {
  overflow: auto;
  max-height: calc(100vh - 250px);
}

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 800px;
}

th {
  text-align: right;
  padding: 14px 16px;
  background: var(--bg-overlay);
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border-color);
  position: sticky;
  top: 0;
}

td {
  padding: 12px 16px;
  font-size: 13px;
  border-bottom: 1px solid var(--border-color);
  color: var(--text-main);
}

tr:hover td { background: var(--bg-overlay); }

.violations-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.violation-group {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  overflow: hidden;
}

.violation-header {
  padding: 16px;
  display: flex;
  align-items: center;
  gap: 12px;
  cursor: pointer;
  background: var(--bg-overlay);
}

.violation-level {
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 700;
}

.violation-level.hard { background: rgba(244,63,94,0.15); color: var(--danger); }
.violation-level.soft { background: rgba(245,158,11,0.15); color: var(--warn); }

.violation-body {
  padding: 16px;
  display: none;
  flex-direction: column;
  gap: 8px;
}
.violation-group.open .violation-body { display: flex; }

.violation-item {
  padding: 10px;
  background: var(--bg-main);
  border-radius: 8px;
  font-size: 13px;
  border-right: 3px solid var(--border-color);
}

.modal-overlay {
  position: fixed;
  inset: 0;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.3s ease;
}

.modal-overlay.open { opacity: 1; pointer-events: auto; }

.modal {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 16px;
  width: 100%;
  max-width: 600px;
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.4);
  transform: translateY(20px) scale(0.95);
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  display: flex;
  flex-direction: column;
  max-height: 90vh;
}

.modal.wide { max-width: 800px; }
.modal-overlay.open .modal { transform: translateY(0) scale(1); }

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.modal-title { font-size: 16px; font-weight: 700; }

.modal-close {
  background: transparent; border: none; color: var(--text-muted); cursor: pointer;
}
.modal-close:hover { color: var(--danger); }

.modal-body {
  padding: 24px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.modal-footer {
  padding: 16px 24px;
  border-top: 1px solid var(--border-color);
  display: flex;
  justify-content: flex-end;
  gap: 12px;
}

.conflict-item {
  padding: 12px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.conflict-title {
  font-size: 13px;
  font-weight: 700;
  color: var(--warn);
}

.conflict-desc {
  font-size: 12px;
  color: var(--text-muted);
}

.conflict-actions {
  display: flex;
  gap: 16px;
  margin-top: 4px;
}

.conflict-actions label {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 12px;
  cursor: pointer;
}

.snap-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 12px 16px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
}

.snap-info .name { font-size: 13px; font-weight: 700; }
.snap-info .date { font-size: 11px; color: var(--text-light); }

.toast {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%) translateY(80px);
  background: var(--bg-panel);
  color: var(--text-main);
  padding: 12px 24px;
  border-radius: 10px;
  border: 1px solid var(--border-color);
  box-shadow: 0 10px 40px rgba(0,0,0,0.2);
  font-size: 14px;
  font-weight: 500;
  opacity: 0;
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  z-index: 1000;
  pointer-events: none;
}
.toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
.toast.success { border-color: var(--success); color: var(--success); }
.toast.error { border-color: var(--danger); color: var(--danger); }

@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

@media (max-width: 1024px) {
  .sidebar { width: 72px; }
  .brand-title, .nav-item span, .sidebar-footer { display: none; }
  .nav-item { justify-content: center; padding: 12px; }
  .brand { justify-content: center; padding: 0; }
}

@media (max-width: 768px) {
  .topbar { padding: 0 16px; }
  .content-body { padding: 16px; }
  .toolbar { flex-direction: column; align-items: stretch; }
  .filter-select { width: 100%; }
}
</style>
</head>
<body>

<aside class="sidebar">
  <div class="brand">
    <div class="brand-icon">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>
      </svg>
    </div>
    <div class="brand-title">دستیار</div>
  </div>

  <nav class="nav-menu">
    <a class="nav-item" data-page="Main">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="14" width="7" height="7" rx="1"></rect><rect x="3" y="14" width="7" height="7" rx="1"></rect></svg>
      <span>داشبورد</span>
    </a>
    <a class="nav-item" data-page="Majors">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg>
      <span>رشته‌ها</span>
    </a>
    <a class="nav-item" data-page="Courses">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg>
      <span>دروس</span>
    </a>
    <a class="nav-item" data-page="Professors">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg>
      <span>استادان</span>
    </a>
    <a class="nav-item" data-page="Faculties">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M3 10h18M5 6l7-3 7 3M4 10v11m16-11v11M8 14v3m4-3v3m4-3v3"/></svg>
      <span>دانشکده‌ها</span>
    </a>
    <a class="nav-item" data-page="Buildings">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M9 8h1M9 12h1M9 16h1M14 8h1M14 12h1M14 16h1M5 21V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16"/></svg>
      <span>ساختمان‌ها</span>
    </a>
    <a class="nav-item" data-page="Rooms">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="3" x2="9" y2="21"></line></svg>
      <span>اتاق‌ها</span>
    </a>
    <a class="nav-item" data-page="RoomTypes">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"></path><line x1="7" y1="7" x2="7.01" y2="7"></line></svg>
      <span>نوع اتاق</span>
    </a>
    <a class="nav-item" data-page="Planning">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
      <span>برنامه‌ریزی</span>
    </a>
    <a class="nav-item active" data-page="Schedule">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <span>نتایج چیدمان</span>
    </a>
  </nav>

  <div class="sidebar-footer">
    <div class="user-avatar-small" id="authAvatar">A</div>
    <div class="user-details">
      <span class="user-name" id="authName">مدیر سیستم</span>
      <span class="user-role" id="authRole">Admin</span>
    </div>
    <button class="logout-btn" id="logoutBtn" title="خروج از حساب">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
    </button>
  </div>
</aside>

<div class="main-wrapper">
  <header class="topbar">
    <div class="topbar-title">نتایج چیدمان</div>
    <div class="topbar-actions">
      <button class="btn btn-ghost" id="importJsonBtn" style="font-size:12px; padding:8px 12px;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
        ورود تنظیمات
      </button>
      <button class="btn btn-ghost" id="snapshotsBtn" style="font-size:12px; padding:8px 12px;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21l-7-5-7 5V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2z"></path></svg>
        اسنپ‌شات‌ها
      </button>
      <button class="btn btn-ghost" id="exportBtn" style="font-size:12px; padding:8px 12px;">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
        خروجی
      </button>
      <button class="icon-btn" id="themeToggle" title="تغییر تم">
        <svg id="themeIcon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
      </button>
    </div>
  </header>

  <main class="content-body">
    
    <div id="emptyState" class="empty-panel" style="display: none;">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg>
      <h2>هیچ برنامه‌ای وجود ندارد</h2>
      <p>ابتدا از صفحه برنامه‌ریزی یک چیدمان اجرا کنید یا یک فایل JSON بارگذاری کنید.</p>
      <button class="btn btn-primary" onclick="window.pywebview.api.navigate('Planning')">رفتن به برنامه‌ریزی</button>
    </div>

    <div id="resultPanel" style="display: none; flex: 1; flex-direction: column; gap: 20px;">

      <div id="statusBanner" style="display:none; padding:12px 16px; border-radius:10px; font-size:13px; line-height:1.9;"></div>

      <div class="toolbar">
        <span style="font-size:12px; font-weight:600; color:var(--text-muted);">فیلترها:</span>
        <input type="text" class="filter-select" id="fSearch" placeholder="جستجو در درس، استاد یا اتاق..." style="min-width:220px;">
        <select class="filter-select" id="fMajor"><option value="">همه رشته‌ها</option></select>
        <select class="filter-select" id="fTerm"><option value="">همه ترم‌ها</option></select>
        <select class="filter-select" id="fProf"><option value="">همه استادان</option></select>
        <select class="filter-select" id="fRoom"><option value="">همه اتاق‌ها</option></select>
        <button class="btn btn-ghost" id="clearFilters" style="padding:8px 12px; font-size:12px;">پاک کردن</button>
        <span id="filterCount" style="margin-right:auto; font-size:12px; color:var(--text-muted);"></span>
      </div>

      <div class="tabs">
        <button class="tab active" data-tab="grid">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="7" height="7"></rect><rect x="14" y="3" width="7" height="7"></rect><rect x="14" y="14" width="7" height="7"></rect><rect x="3" y="14" width="7" height="7"></rect></svg>
          گرید هفتگی
        </button>
        <button class="tab" data-tab="details">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="8" y1="6" x2="21" y2="6"></line><line x1="8" y1="12" x2="21" y2="12"></line><line x1="8" y1="18" x2="21" y2="18"></line><line x1="3" y1="6" x2="3.01" y2="6"></line><line x1="3" y1="12" x2="3.01" y2="12"></line><line x1="3" y1="18" x2="3.01" y2="18"></line></svg>
          جزئیات
        </button>
        <button class="tab" data-tab="violations">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"></path><line x1="12" y1="9" x2="12" y2="13"></line><line x1="12" y1="17" x2="12.01" y2="17"></line></svg>
          نقض‌ها
          <span class="badge" id="vCount">0</span>
        </button>
      </div>

      <div class="tab-content active" id="tab-grid">
        <div class="grid-container">
          <div class="grid-inner" id="gridInner"></div>
        </div>
      </div>

      <div class="tab-content" id="tab-details">
        <div class="table-container">
          <div class="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>کد</th>
                  <th>درس</th>
                  <th>گروه</th>
                  <th>استاد</th>
                  <th>اتاق</th>
                  <th>روز</th>
                  <th>زمان</th>
                  <th>وضعیت</th>
                </tr>
              </thead>
              <tbody id="detailsBody"></tbody>
            </table>
          </div>
        </div>
      </div>

      <div class="tab-content" id="tab-violations">
        <div class="violations-list" id="violationsList"></div>
      </div>

    </div>

  </main>
</div>

<div class="modal-overlay" id="conflictModal">
  <div class="modal wide">
    <div class="modal-header">
      <div class="modal-title" style="color:var(--warn);">تداخل اطلاعات با دیتابیس</div>
    </div>
    <div class="modal-body">
      <p style="font-size:13px; color:var(--text-muted); margin-bottom:8px;">
        برخی از دروس موجود در فایل بارگذاری شده، در دیتابیس فعلی تغییر کرده یا حذف شده‌اند. لطفاً مشخص کنید که کدام نسخه نمایش داده شود:
      </p>
      <div id="conflictList" style="display:flex; flex-direction:column; gap:12px;"></div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-primary" id="resolveConflictsBtn">اعمال انتخاب‌ها و ادامه</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="snapshotsModal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">اسنپ‌شات‌های ذخیره‌شده</div>
      <button class="modal-close" id="snapClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div style="display:flex; gap:8px; margin-bottom:16px;">
        <input type="text" id="snapName" class="filter-select" style="flex:1;" placeholder="نام اسنپ‌شات جدید...">
        <button class="btn btn-primary" id="saveSnapBtn">ذخیره</button>
      </div>
      <div id="snapList" style="display:flex; flex-direction:column; gap:8px; max-height:300px; overflow-y:auto;"></div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="snapFooterClose">بستن</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="exportModal">
  <div class="modal" style="max-width:400px;">
    <div class="modal-header">
      <div class="modal-title">خروجی JSON</div>
      <button class="modal-close" id="expClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div class="form-group">
        <label style="font-size:12px; color:var(--text-muted);">نام فایل</label>
        <input type="text" id="expFilename" class="filter-select" value="schedule.json" style="width:100%; margin-top:6px;">
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="expCancel">انصراف</button>
      <button class="btn btn-primary" id="expConfirm">ذخیره فایل</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
(function () {
  'use strict';

  const DAY_NAMES = ['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'];
  const START_MIN = 420;
  const END_MIN = 1320;
  const PX_PER_MIN = 50 / 60;

  const state = {
    result: null,
    offerings: [],
    violations: [],
    refData: { majors: {}, professors: {}, rooms: {}, courses: {} },
    currentCourses: [],
    filters: { major: '', term: '', prof: '', room: '', search: '' },
    conflicts: [],
    pendingResult: null
  };

  const el = {
    themeToggle: document.getElementById('themeToggle'), themeIcon: document.getElementById('themeIcon'),
    emptyState: document.getElementById('emptyState'), resultPanel: document.getElementById('resultPanel'),
    importJsonBtn: document.getElementById('importJsonBtn'), snapshotsBtn: document.getElementById('snapshotsBtn'),
    exportBtn: document.getElementById('exportBtn'),
    fMajor: document.getElementById('fMajor'), fTerm: document.getElementById('fTerm'),
    fProf: document.getElementById('fProf'), fRoom: document.getElementById('fRoom'),
    clearFilters: document.getElementById('clearFilters'), filterCount: document.getElementById('filterCount'),
    fSearch: document.getElementById('fSearch'), statusBanner: document.getElementById('statusBanner'),
    gridInner: document.getElementById('gridInner'), detailsBody: document.getElementById('detailsBody'),
    violationsList: document.getElementById('violationsList'), vCount: document.getElementById('vCount'),
    conflictModal: document.getElementById('conflictModal'), conflictList: document.getElementById('conflictList'),
    resolveConflictsBtn: document.getElementById('resolveConflictsBtn'),
    snapshotsModal: document.getElementById('snapshotsModal'), snapClose: document.getElementById('snapClose'), snapFooterClose: document.getElementById('snapFooterClose'),
    snapName: document.getElementById('snapName'), saveSnapBtn: document.getElementById('saveSnapBtn'), snapList: document.getElementById('snapList'),
    exportModal: document.getElementById('exportModal'), expClose: document.getElementById('expClose'),
    expCancel: document.getElementById('expCancel'), expConfirm: document.getElementById('expConfirm'), expFilename: document.getElementById('expFilename'),
    toast: document.getElementById('toast')
  };

  let toastTimer = null;

  function showToast(msg, type) {
    el.toast.textContent = msg;
    el.toast.className = 'toast';
    if (type) el.toast.classList.add(type);
    el.toast.classList.add('show');
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.toast.classList.remove('show'), 3500);
  }

  function api() { return window.pywebview && window.pywebview.api; }

  async function call(name, payload) {
    const a = api();
    if (!a) throw new Error('API not ready');
    const res = await a.run_command(name, payload || {});
    if (!res || !res.ok) throw new Error(res.error || 'Unknown error');
    return res;
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  async function toggleTheme() {
    const a = api();
    if (!a) return;
    try { el.themeToggle.disabled = true; await a.toggle_theme(); } catch (e) { el.themeToggle.disabled = false; showToast('خطا در تغییر تم', 'error'); }
  }

  async function updateThemeIcon() {
    const a = api();
    if (!a) return;
    try {
      const isDark = await a.is_dark_theme();
      el.themeIcon.innerHTML = isDark 
        ? '<circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>'
        : '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>';
    } catch (e) {}
  }

  async function loadRefData() {
    const [majors, profs, rooms, courses] = await Promise.all([
      call('majors.list', {}), call('professors.list', {}), call('rooms.list', {}), call('courses.list', {})
    ]);
    state.refData.majors = {}; (majors.items || []).forEach(m => state.refData.majors[m.code] = m);
    state.refData.professors = {}; (profs.items || []).forEach(p => state.refData.professors[p.code] = p);
    state.refData.rooms = {}; (rooms.items || []).forEach(r => state.refData.rooms[r.code] = r);
    state.refData.courses = {}; (courses.items || []).forEach(c => state.refData.courses[c.code] = c);
    state.currentCourses = courses.items || [];
  }

  function processResult(result) {
    if (!result || !result.offerings) {
      showToast('داده‌های برنامه معتبر نیستند', 'error');
      return;
    }

    state.result = result;

    state.conflicts = [];
    const offerings = Object.values(result.offerings);

    offerings.forEach(o => {
      const currentCourse = state.refData.courses[o.course_code];
      
      if (!currentCourse) {
        state.conflicts.push({
          type: 'deleted',
          offering: o,
          msg: `درس «${o.course_name}» (${o.course_code}) در دیتابیس حذف شده است.`
        });
      } else {
        const nameChanged = o.course_name !== currentCourse.name;
        const timeChanged = o.session_minutes !== currentCourse.session_minutes;
        
        if (nameChanged || timeChanged) {
          state.conflicts.push({
            type: 'modified',
            offering: o,
            current: currentCourse,
            msg: `درس «${o.course_name}» (${o.course_code}) تغییر کرده است.`
          });
        }
      }
    });

    if (state.conflicts.length > 0) {
      state.pendingResult = result;
      renderConflicts();
      el.conflictModal.classList.add('open');
    } else {
      applyResult(result, offerings);
    }
  }

  function renderConflicts() {
    el.conflictList.innerHTML = state.conflicts.map((c, idx) => {
      if (c.type === 'deleted') {
        return `
          <div class="conflict-item">
            <div class="conflict-title">درس حذف‌شده</div>
            <div class="conflict-desc">${escapeHtml(c.msg)}</div>
            <div class="conflict-actions">
              <label><input type="radio" name="conf_${idx}" value="keep" checked> نمایش نسخه قدیمی</label>
              <label><input type="radio" name="conf_${idx}" value="drop"> نادیده گرفتن (حذف از برنامه)</label>
            </div>
          </div>
        `;
      } else {
        return `
          <div class="conflict-item">
            <div class="conflict-title">درس تغییر یافته</div>
            <div class="conflict-desc">
              ${escapeHtml(c.msg)}<br>
              <small style="color:var(--text-light);">نام قبلی: ${escapeHtml(c.offering.course_name)} | مدت: ${c.offering.session_minutes} دقیقه</small><br>
              <small style="color:var(--success);">نام جدید: ${escapeHtml(c.current.name)} | مدت: ${c.current.session_minutes} دقیقه</small>
            </div>
            <div class="conflict-actions">
              <label><input type="radio" name="conf_${idx}" value="old" checked> استفاده از نسخه قدیمی</label>
              <label><input type="radio" name="conf_${idx}" value="new"> استفاده از نسخه جدید</label>
            </div>
          </div>
        `;
      }
    }).join('');
  }

  el.resolveConflictsBtn.addEventListener('click', () => {
    const finalOfferings = [];
    
    state.conflicts.forEach((c, idx) => {
      const radios = document.getElementsByName(`conf_${idx}`);
      let val = 'keep';
      for (let r of radios) { if (r.checked) { val = r.value; break; } }
      
      if (c.type === 'deleted') {
        if (val === 'keep') {
          finalOfferings.push(c.offering);
        }
      } else if (c.type === 'modified') {
        if (val === 'old') {
          finalOfferings.push(c.offering);
        } else {
          const newOff = Object.assign({}, c.offering);
          newOff.course_name = c.current.name;
          newOff.session_minutes = c.current.session_minutes;
          finalOfferings.push(newOff);
        }
      }
    });

    const conflictOfferingCodes = state.conflicts.map(c => c.offering.code);
    Object.values(state.pendingResult.offerings).forEach(o => {
      if (!conflictOfferingCodes.includes(o.code)) {
        finalOfferings.push(o);
      }
    });

    el.conflictModal.classList.remove('open');
    applyResult(state.pendingResult, finalOfferings);
    showToast('برنامه با اعمال تغییرات بارگذاری شد', 'success');
  });

  function applyResult(result, offerings) {
    const newResult = Object.assign({}, result);
    const offeringsMap = {};
    offerings.forEach(o => { offeringsMap[o.code] = o; });
    newResult.offerings = offeringsMap;
    state.result = newResult;
    state.offerings = offerings;

    const finalCodes = new Set(Object.keys(offeringsMap));
    state.violations = (result.violations || []).filter(v => 
      !v.offering_code || finalCodes.has(v.offering_code)
    );
    
    el.emptyState.style.display = 'none';
    el.resultPanel.style.display = 'flex';

    populateFilters();
    render();
  }

  function populateFilters() {
    const majors = [...new Set(state.offerings.map(o => o.major_code))].sort();
    let mOpts = '<option value="">همه رشته‌ها</option>';
    majors.forEach(mc => {
      const m = state.refData.majors[mc];
      mOpts += `<option value="${escapeHtml(mc)}">${escapeHtml(m ? m.name : mc)}</option>`;
    });
    el.fMajor.innerHTML = mOpts;

    const terms = [...new Set(state.offerings.map(o => o.term))].sort((a,b)=>a-b);
    let tOpts = '<option value="">همه ترم‌ها</option>';
    terms.forEach(t => { tOpts += `<option value="${t}">ترم ${t}</option>`; });
    el.fTerm.innerHTML = tOpts;

    const profs = [...new Set(state.offerings.map(o => o.professor_code).filter(Boolean))].sort();
    let pOpts = '<option value="">همه استادان</option>';
    profs.forEach(pc => {
      const p = state.refData.professors[pc];
      pOpts += `<option value="${escapeHtml(pc)}">${escapeHtml(p ? p.name : pc)}</option>`;
    });
    el.fProf.innerHTML = pOpts;

    const rooms = [...new Set(state.offerings.map(o => o.room_code).filter(Boolean))].sort();
    let rOpts = '<option value="">همه اتاق‌ها</option>';
    rooms.forEach(rc => { rOpts += `<option value="${escapeHtml(rc)}">${escapeHtml(rc)}</option>`; });
    el.fRoom.innerHTML = rOpts;
  }

  function renderStatusBanner() {
    if (!el.statusBanner) return;
    const stats = (state.result && state.result.stats) || {};
    const status = stats.status || '';
    const labels = {
      complete_full: 'چیدمان کامل و بدون کمبود منابع',
      complete_missing_resources: 'چیدمان کامل شد — برخی دروس نیازمند تخصیص دستی استاد یا اتاق هستند',
      complete_with_soft_violations: 'چیدمان کامل شد — برخی ترجیحات نرم نقض شده‌اند',
      incomplete: 'چیدمان ناقص است',
      invalid: 'محدودیت سخت نقض شده است'
    };
    const styles = {
      complete_full: 'background:rgba(16,185,129,0.12); color:var(--success);',
      complete_missing_resources: 'background:rgba(245,158,11,0.12); color:var(--warn);',
      complete_with_soft_violations: 'background:rgba(59,130,246,0.12); color:var(--accent);',
      incomplete: 'background:rgba(239,68,68,0.12); color:var(--danger);',
      invalid: 'background:rgba(239,68,68,0.12); color:var(--danger);'
    };
    if (!labels[status]) {
      el.statusBanner.style.display = 'none';
      return;
    }
    const total = stats.total_offerings || state.offerings.length;
    const assigned = stats.assigned || 0;
    const parts = [labels[status], `زمان‌بندی شده: ${assigned} از ${total}`];
    if (stats.missing_professors) parts.push(`بدون استاد: ${stats.missing_professors}`);
    if (stats.missing_rooms) parts.push(`بدون اتاق: ${stats.missing_rooms}`);
    if (stats.missing_both) parts.push(`بدون استاد و اتاق: ${stats.missing_both}`);
    el.statusBanner.textContent = parts.join(' | ');
    el.statusBanner.style.cssText = `display:block; padding:12px 16px; border-radius:10px; font-size:13px; line-height:1.9; ${styles[status]}`;
  }

  function render() {
    renderStatusBanner();
    const q = (state.filters.search || '').trim().toLowerCase();
    const filtered = state.offerings.filter(o => {
      if (state.filters.major && o.major_code !== state.filters.major) return false;
      if (state.filters.term && String(o.term) !== state.filters.term) return false;
      if (state.filters.prof && o.professor_code !== state.filters.prof) return false;
      if (state.filters.room && o.room_code !== state.filters.room) return false;
      if (!q) return true;
      const m = state.refData.majors[o.major_code];
      const p = state.refData.professors[o.professor_code];
      const hay = [
        o.code, o.course_code, o.course_name, o.major_code,
        m ? m.name : '', String(o.term), o.professor_code || '',
        p ? p.name : '', o.room_code || ''
      ].join(' ').toLowerCase();
      return hay.includes(q);
    });

    el.filterCount.textContent = filtered.length === state.offerings.length 
      ? `کل: ${filtered.length} ارائه`
      : `نمایش ${filtered.length} از ${state.offerings.length}`;

    renderGrid(filtered);
    renderDetails(filtered);
    renderViolations();
  }

  function computeLanes(dayOfferings) {
    const sorted = dayOfferings.slice().sort((a, b) => a.slot.start_min - b.slot.start_min);
    const result = [];
    let i = 0;
    while (i < sorted.length) {
      const cluster = [sorted[i]];
      let clusterEnd = sorted[i].slot.end_min;
      let j = i + 1;
      while (j < sorted.length && sorted[j].slot.start_min < clusterEnd) {
        cluster.push(sorted[j]);
        if (sorted[j].slot.end_min > clusterEnd) clusterEnd = sorted[j].slot.end_min;
        j++;
      }
      const lanes = [];
      const clusterResult = [];
      cluster.forEach(o => {
        let placed = false;
        for (let k = 0; k < lanes.length; k++) {
          let conflict = false;
          for (let m = 0; m < lanes[k].length; m++) {
            if (o.slot.start_min < lanes[k][m].slot.end_min && lanes[k][m].slot.start_min < o.slot.end_min) {
              conflict = true; break;
            }
          }
          if (!conflict) {
            lanes[k].push(o);
            clusterResult.push({ offering: o, lane: k, totalLanes: 0 });
            placed = true;
            break;
          }
        }
        if (!placed) {
          lanes.push([o]);
          clusterResult.push({ offering: o, lane: lanes.length - 1, totalLanes: 0 });
        }
      });
      clusterResult.forEach(cr => { cr.totalLanes = lanes.length; });
      clusterResult.forEach(cr => { result.push(cr); });
      i = j;
    }
    return result;
  }

  function renderGrid(offerings) {
    let html = `<div class="grid-header corner">ساعت</div>`;
    DAY_NAMES.forEach(d => { html += `<div class="grid-header">${d}</div>`; });

    let timeCol = `<div class="grid-time-col">`;
    for (let m = START_MIN; m <= END_MIN; m += 60) {
      const top = (m - START_MIN) * PX_PER_MIN;
      timeCol += `<div class="time-label" style="top:${top}px;">${String(Math.floor(m/60)).padStart(2,'0')}:00</div>`;
    }
    timeCol += `</div>`;
    html += timeCol;

    for (let d = 0; d < 7; d++) {
      let col = `<div class="grid-col">`;
      for (let m = START_MIN; m <= END_MIN; m += 60) {
        const top = (m - START_MIN) * PX_PER_MIN;
        col += `<div class="hour-line" style="top:${top}px;"></div>`;
      }

      const dayOffs = offerings.filter(o => o.slot && o.slot.day === d);
      const laned = computeLanes(dayOffs);
      
      laned.forEach(item => {
        const o = item.offering;
        const s = o.slot.start_min;
        const e = o.slot.end_min;
        const top = (s - START_MIN) * PX_PER_MIN;
        const height = (e - s) * PX_PER_MIN;
        
        const widthPct = 100 / item.totalLanes;
        const rightPct = item.lane * widthPct;
        
        const m = state.refData.majors[o.major_code];
        const color = getColor(m ? m.code : o.major_code);
        
        let cls = 'offering-box';
        if (o.locked) cls += ' locked';
        if (o.requires_room || !o.room_code) cls += ' placeholder';

        const p = state.refData.professors[o.professor_code];
        const pName = p ? p.name : (o.professor_code || '—');
        const rName = o.room_code || '—';

        col += `
          <div class="${cls}" style="top:${top}px; height:${height}px; right:calc(${rightPct}% + 2px); width:calc(${widthPct}% - 4px); background:${color};" title="${escapeHtml(o.course_name)} (${o.course_code})">
            <div class="offering-title">${escapeHtml(o.course_name)}</div>
            <div class="offering-meta">${escapeHtml(pName)} • ${escapeHtml(rName)}</div>
          </div>
        `;
      });

      col += `</div>`;
      html += col;
    }

    el.gridInner.innerHTML = html;
  }

  function renderDetails(offerings) {
    el.detailsBody.innerHTML = offerings.slice().sort((a,b) => {
      const da = a.slot ? a.slot.day : 99;
      const db = b.slot ? b.slot.day : 99;
      if (da !== db) return da - db;
      return (a.slot ? a.slot.start_min : 0) - (b.slot ? b.slot.start_min : 0);
    }).map(o => {
      const m = state.refData.majors[o.major_code];
      const p = state.refData.professors[o.professor_code];
      const day = o.slot ? DAY_NAMES[o.slot.day] : '—';
      const time = o.slot ? `${o.slot.start} - ${o.slot.end}` : '—';
      
      const needsProf = o.requires_professor === true || !o.professor_code;
      const needsRoom = o.requires_room === true || !o.room_code;
      let st = '';
      if (!o.slot) st = '<span style="color:var(--danger);">چیده نشده</span>';
      else if (needsProf && needsRoom) st = '<span style="color:var(--danger);">بدون استاد و اتاق</span>';
      else if (needsProf) st = '<span style="color:var(--warn);">بدون استاد</span>';
      else if (needsRoom) st = '<span style="color:var(--warn);">بدون اتاق</span>';
      else st = '<span style="color:var(--success);">عادی</span>';

      return `
        <tr>
          <td><span style="font-family:monospace; color:var(--accent); background:rgba(139,92,246,0.1); padding:2px 6px; border-radius:4px; font-size:11px;">${escapeHtml(o.code)}</span></td>
          <td>
            <strong>${escapeHtml(o.course_name)}</strong><br>
            <small style="color:var(--text-light);">${escapeHtml(o.course_code)}</small>
          </td>
          <td>${escapeHtml(m ? m.name : o.major_code)} / ترم ${o.term}</td>
          <td>${escapeHtml(p ? p.name : (o.professor_code || '—'))}</td>
          <td>${escapeHtml(o.room_code || '—')}</td>
          <td>${day}</td>
          <td style="font-family:monospace;">${time}</td>
          <td>${st}</td>
        </tr>
      `;
    }).join('');
  }

  function renderViolations() {
    el.vCount.textContent = state.violations.length;
    if (state.violations.length === 0) {
      el.violationsList.innerHTML = '<div class="empty-panel" style="padding:40px;"><h2>هیچ نقضی وجود ندارد ✓</h2></div>';
      return;
    }

    const groups = {};
    state.violations.forEach(v => {
      if (!groups[v.level]) groups[v.level] = { label: v.level_label, items: [] };
      groups[v.level].items.push(v);
    });

    let html = '';
    Object.keys(groups).sort((a,b) => b-a).forEach(lvl => {
      const g = groups[lvl];
      const isHard = g.items.some(v => v.is_hard === true) || Number(lvl) >= 100;
      html += `
        <div class="violation-group">
          <div class="violation-header" onclick="this.parentElement.classList.toggle('open')">
            <span class="violation-level ${isHard ? 'hard' : 'soft'}">${escapeHtml(g.label)}</span>
            <span style="font-size:12px; color:var(--text-muted);">${g.items.length} مورد</span>
            <span style="margin-right:auto; font-size:11px; color:var(--text-light);">${isHard ? 'محدودیت سخت' : 'هشدار نرم'}</span>
          </div>
          <div class="violation-body">
            ${g.items.map(v => `
              <div class="violation-item">
                <div>${escapeHtml(v.message)}</div>
                ${v.offering_code ? `<small style="color:var(--text-light);">کد ارائه: ${escapeHtml(v.offering_code)}</small>` : ''}
              </div>
            `).join('')}
          </div>
        </div>
      `;
    });
    el.violationsList.innerHTML = html;
  }

  function getColor(code) {
    let hash = 0;
    for (let i=0; i<code.length; i++) hash = code.charCodeAt(i) + ((hash << 5) - hash);
    const h = Math.abs(hash) % 360;
    return `hsl(${h}, 60%, 45%)`;
  }

  document.querySelectorAll('.tab').forEach(tab => {
    tab.addEventListener('click', () => {
      document.querySelectorAll('.tab').forEach(t => t.classList.remove('active'));
      document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
      tab.classList.add('active');
      document.getElementById(`tab-${tab.getAttribute('data-tab')}`).classList.add('active');
    });
  });

  [el.fMajor, el.fTerm, el.fProf, el.fRoom].forEach(sel => {
    sel.addEventListener('change', () => {
      state.filters.major = el.fMajor.value;
      state.filters.term = el.fTerm.value;
      state.filters.prof = el.fProf.value;
      state.filters.room = el.fRoom.value;
      render();
    });
  });

  el.fSearch.addEventListener('input', () => {
    state.filters.search = el.fSearch.value;
    render();
  });

  el.clearFilters.addEventListener('click', () => {
    el.fMajor.value = ''; el.fTerm.value = ''; el.fProf.value = ''; el.fRoom.value = '';
    el.fSearch.value = '';
    state.filters = { major: '', term: '', prof: '', room: '', search: '' };
    render();
  });

  el.importJsonBtn.addEventListener('click', async () => {
    try {
      const a = api();
      if (!a) return;
      const res = await a.import_json();
      if (res.ok && res.data) {
        processResult(res.data);
      } else if (res.error !== 'cancelled') {
        showToast(res.error || 'خطا در خواندن فایل', 'error');
      }
    } catch (e) { showToast('خطا در ورود فایل', 'error'); }
  });

  el.snapshotsBtn.addEventListener('click', async () => {
    try {
      const res = await call('schedule.list_snapshots', {});
      const items = res.items || [];
      el.snapList.innerHTML = items.length === 0 
        ? '<div style="text-align:center; padding:20px; color:var(--text-muted);">اسنپ‌شاتی وجود ندارد</div>'
        : items.map(s => `
            <div class="snap-item">
              <div class="snap-info">
                <div class="name">${escapeHtml(s.name)}</div>
                <div class="date">${escapeHtml(s.created_at)}</div>
              </div>
              <div style="display:flex; gap:6px;">
                <button class="btn btn-primary" style="padding:4px 12px; font-size:11px;" data-load="${s.id}">بارگذاری</button>
                <button class="btn btn-ghost" style="padding:4px 12px; font-size:11px; color:var(--danger); border-color:var(--danger);" data-del="${s.id}">حذف</button>
              </div>
            </div>
          `).join('');
      el.snapshotsModal.classList.add('open');
    } catch (e) { showToast('خطا در دریافت اسنپ‌شات‌ها', 'error'); }
  });

  el.snapList.addEventListener('click', async (e) => {
    const loadBtn = e.target.closest('button[data-load]');
    const delBtn = e.target.closest('button[data-del]');
    
    if (loadBtn) {
      const id = parseInt(loadBtn.getAttribute('data-load'), 10);
      try {
        const res = await call('schedule.load_snapshot', { id });
        if (res.ok && res.snapshot && res.snapshot.payload) {
          el.snapshotsModal.classList.remove('open');
          processResult(res.snapshot.payload);
        }
      } catch (e) { showToast('خطا در بارگذاری', 'error'); }
    } else if (delBtn) {
      const id = parseInt(delBtn.getAttribute('data-del'), 10);
      try {
        await call('schedule.delete_snapshot', { id });
        el.snapshotsBtn.click();
      } catch (e) { showToast('خطا در حذف', 'error'); }
    }
  });

  el.saveSnapBtn.addEventListener('click', async () => {
    const name = el.snapName.value.trim();
    if (!name) return showToast('نام را وارد کنید', 'error');
    if (!state.result) return showToast('برنامه‌ای برای ذخیره وجود ندارد', 'error');
    try {
      await call('schedule.save_snapshot', { name, payload: state.result });
      el.snapName.value = '';
      el.snapshotsBtn.click();
      showToast('ذخیره شد', 'success');
    } catch (e) { showToast('خطا در ذخیره', 'error'); }
  });

  el.exportBtn.addEventListener('click', () => {
    if (!state.result) return showToast('برنامه‌ای وجود ندارد', 'error');
    el.expFilename.value = 'schedule.json';
    el.exportModal.classList.add('open');
  });

  el.expConfirm.addEventListener('click', async () => {
    const fname = el.expFilename.value.trim() || 'schedule.json';
    try {
      const a = api();
      if (!a) return;
      const res = await a.export_json(state.result, fname);
      if (res.ok) {
        el.exportModal.classList.remove('open');
        showToast('فایل ذخیره شد', 'success');
      } else if (res.error !== 'cancelled') {
        showToast(res.error || 'خطا در ذخیره فایل', 'error');
      }
    } catch (e) { showToast('خطا در ذخیره فایل', 'error'); }
  });

  el.snapClose.addEventListener('click', () => el.snapshotsModal.classList.remove('open'));
  el.snapFooterClose.addEventListener('click', () => el.snapshotsModal.classList.remove('open'));
  el.expClose.addEventListener('click', () => el.exportModal.classList.remove('open'));
  el.expCancel.addEventListener('click', () => el.exportModal.classList.remove('open'));
  el.themeToggle.addEventListener('click', toggleTheme);

  document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const p = item.getAttribute('data-page');
      if (p) api().navigate(p);
    });
  });

  window.addEventListener('pywebviewready', async () => {
    setTimeout(() => {
      try {
        if (window.pywebview && window.pywebview.api && typeof window.pywebview.api.maximize_window === 'function') {
          const r = window.pywebview.api.maximize_window();
          if (r && typeof r.catch === 'function') r.catch(() => {});
        }
      } catch (e) {}
    }, 150);
    
    updateThemeIcon();
    await loadRefData();
    
    try {
      const res = await call('schedule.result', {});
      if (res.ok && res.result) {
        processResult(res.result);
      } else {
        el.emptyState.style.display = 'flex';
      }
    } catch (e) {
      el.emptyState.style.display = 'flex';
    }
  });

  if (window.pywebview && window.pywebview.api) {
    updateThemeIcon();
    loadRefData().then(async () => {
      try {
        const res = await call('schedule.result', {});
        if (res.ok && res.result) processResult(res.result);
        else el.emptyState.style.display = 'flex';
      } catch (e) { el.emptyState.style.display = 'flex'; }
    });
  }

})();
</script>

<style>
body.readonly .action-btns, body.readonly #addBtn, body.readonly #importExcelBtn, body.readonly #templateBtn, body.readonly #tAddBtn, body.readonly #selectAllCourses, body.readonly #clearAllCourses, body.readonly #startBtn, body.readonly #saveSnapBtn, body.readonly #snapName, body.readonly #snapList .btn-icon-small { display: none !important; }
.logout-btn {
  margin-right: auto;
  width: 30px; height: 30px; border-radius: 7px;
  border: 1px solid var(--border-color); background: transparent;
  color: var(--text-light); cursor: pointer;
  display: inline-flex; align-items: center; justify-content: center;
}
.logout-btn:hover { border-color: var(--danger); color: var(--danger); }
.logout-btn svg { width: 15px; height: 15px; }
.ss-wrap { position: relative; }
.ss-native { display: none !important; }
.ss-list {
  position: absolute; z-index: 1200; top: 100%; left: 0; right: 0;
  max-height: 230px; overflow-y: auto;
  background: var(--bg-panel); border: 1px solid var(--border-color);
  border-radius: 8px; box-shadow: 0 10px 30px rgba(0,0,0,0.18);
  display: none; margin-top: 4px;
}
.ss-option { padding: 9px 13px; font-size: 13px; cursor: pointer; color: var(--text-main); }
.ss-option:hover, .ss-option.selected { background: var(--bg-overlay); color: var(--accent); }
</style>
<script>
(function () {
  'use strict';
  if (window.__commonBooted) return;
  window.__commonBooted = true;

  function api() { return window.pywebview && window.pywebview.api; }

  function enhanceSelect(select) {
    if (!select || select.dataset.ss === '1') return;
    if (select.closest('.ss-wrap')) return;
    select.dataset.ss = '1';
    const wrap = document.createElement('div');
    wrap.className = 'ss-wrap';
    select.parentNode.insertBefore(wrap, select);
    wrap.appendChild(select);
    select.classList.add('ss-native');
    const input = document.createElement('input');
    input.type = 'text';
    input.className = 'form-control';
    input.placeholder = 'جستجو...';
    if (select.classList.contains('filter-select')) input.classList.add('filter-select');
    input.autocomplete = 'off';
    const list = document.createElement('div');
    list.className = 'ss-list';
    wrap.appendChild(input);
    wrap.appendChild(list);

    function text() {
      const o = select.options[select.selectedIndex];
      return o ? o.textContent : '';
    }
    function rebuild() {
      const q = input.value.trim().toLowerCase();
      list.innerHTML = '';
      Array.from(select.options).forEach(o => {
        const label = o.textContent || '';
        if (q && label.toLowerCase().indexOf(q) < 0 && String(o.value).toLowerCase().indexOf(q) < 0) return;
        const d = document.createElement('div');
        d.className = 'ss-option' + (o.selected ? ' selected' : '');
        d.textContent = label;
        d.addEventListener('mousedown', (e) => {
          e.preventDefault();
          select.value = o.value;
          input.value = label;
          list.style.display = 'none';
          select.dispatchEvent(new Event('input', { bubbles: true }));
          select.dispatchEvent(new Event('change', { bubbles: true }));
        });
        list.appendChild(d);
      });
      list.style.display = 'block';
    }
    input.addEventListener('focus', () => { input.value = ''; rebuild(); });
    input.addEventListener('input', rebuild);
    input.addEventListener('blur', () => setTimeout(() => {
      list.style.display = 'none';
      input.value = text();
    }, 160));
    input.addEventListener('keydown', (e) => {
      if (e.key === 'Escape') {
        e.stopPropagation();
        list.style.display = 'none';
        input.blur();
      } else if (e.key === 'Enter') {
        const first = list.querySelector('.ss-option');
        if (first) {
          e.preventDefault();
          e.stopPropagation();
          first.dispatchEvent(new MouseEvent('mousedown', { bubbles: true }));
        }
      }
    });
    new MutationObserver(() => {
      if (document.activeElement !== input) input.value = text();
    }).observe(select, { childList: true, subtree: true, attributes: true });
    select.addEventListener('change', () => {
      if (document.activeElement !== input) input.value = text();
    });
    setInterval(() => {
      if (document.activeElement !== input && input.value !== text()) input.value = text();
    }, 250);
    input.value = text();
  }

  function enhanceAll() {
    document.querySelectorAll('select').forEach(enhanceSelect);
  }

  function applyAuth(me) {
    if (!me || !me.ok) return;
    const user = me.user || {};
    const perms = me.permissions || {};

    const name = document.getElementById('authName');
    const role = document.getElementById('authRole');
    const avatar = document.getElementById('authAvatar');
    if (name) name.textContent = user.full_name || user.username || '';
    if (role) role.textContent = perms.role_label || user.role || '';
    if (avatar) avatar.textContent = String(user.username || 'A').charAt(0).toUpperCase();

    document.querySelectorAll('.nav-item[data-page="Users"]').forEach(
      n => { n.style.display = perms.can_manage_users ? '' : 'none'; });
    document.querySelectorAll('.nav-item[data-page="Planning"]').forEach(
      n => { n.style.display = perms.can_plan ? '' : 'none'; });
    document.querySelectorAll('[data-page="Planning"]').forEach(
      n => { if (!n.classList.contains('nav-item')) n.style.display = perms.can_plan ? '' : 'none'; });

    const active = document.querySelector('.nav-item.active');
    const page = active ? active.getAttribute('data-page') : '';
    if (page && !(perms.edit_pages || []).includes(page)) {
      document.body.classList.add('readonly');
    } else {
      document.body.classList.remove('readonly');
    }
    if (user.role === 'group_manager' && page === 'Majors') {
      ['addBtn', 'importExcelBtn', 'templateBtn'].forEach(id => {
        const b = document.getElementById(id);
        if (b) b.style.display = 'none';
      });
    }
    window.dispatchEvent(new CustomEvent('authready', { detail: me }));
  }

  async function bootAuth() {
    const a = api();
    if (!a) return;
    try {
      const me = await a.run_command('auth.me', {});
      if (!me || !me.ok) {
        if (me && me.auth_required) await a.navigate('Login');
        return;
      }
      window.__auth = me;
      applyAuth(me);
    } catch (e) {}
  }

  function bindLogout() {
    const btn = document.getElementById('logoutBtn');
    if (!btn || btn.dataset.bound === '1') return;
    btn.dataset.bound = '1';
    btn.addEventListener('click', async () => {
      const a = api();
      if (!a) return;
      await a.run_command('auth.logout', {});
      await a.navigate('Login');
    });
  }

  function startObserver() {
    if (window.__ssObserver) return;
    window.__ssObserver = new MutationObserver(() => enhanceAll());
    window.__ssObserver.observe(document.body, { childList: true, subtree: true });
  }

  function init() {
    enhanceAll();
    bindLogout();
    startObserver();
    bootAuth();
  }

  window.addEventListener('pywebviewready', init);
  if (window.pywebview && window.pywebview.api) {
    enhanceAll();
    bindLogout();
    startObserver();
    bootAuth();
  }
})();
</script>

</body>
</html>
"""
