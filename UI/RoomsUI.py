ROOMS = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>اتاق‌ها — دستیار</title>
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

.brand-icon svg { width: 18px; height: 18px; stroke-width: 2.5; }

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

.user-details { display: flex; flex-direction: column; }
.user-name { font-size: 13px; font-weight: 600; color: var(--text-main); }
.user-role { font-size: 11px; color: var(--text-light); }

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

.topbar-title { font-size: 15px; font-weight: 700; color: var(--text-main); }
.topbar-actions { display: flex; align-items: center; gap: 12px; }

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

.icon-btn svg { width: 18px; height: 18px; stroke-width: 2; }

.content-body {
  flex: 1;
  padding: 32px 40px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  animation: fadeIn 0.4s ease-out;
}

.content-body::-webkit-scrollbar { width: 6px; }
.content-body::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 6px; }

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  margin-bottom: 24px;
  gap: 16px;
  flex-wrap: wrap;
}

.page-title-area h1 {
  font-size: 28px;
  font-weight: 800;
  color: var(--text-main);
  margin-bottom: 8px;
  letter-spacing: -0.5px;
}

.page-title-area p { font-size: 14px; color: var(--text-muted); }

.toolbar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }

.search-box { position: relative; width: 220px; }

.search-box input {
  width: 100%;
  padding: 10px 16px 10px 40px;
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  color: var(--text-main);
  font-size: 13px;
  outline: none;
  transition: all 0.2s ease;
}

.search-box input:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.15); }

.search-box svg {
  position: absolute;
  right: 12px;
  top: 50%;
  transform: translateY(-50%);
  width: 18px;
  height: 18px;
  color: var(--text-light);
  pointer-events: none;
}

.filter-select {
  padding: 10px 14px;
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  color: var(--text-main);
  font-size: 13px;
  outline: none;
  cursor: pointer;
  min-width: 140px;
  transition: all 0.2s ease;
  font-family: inherit;
}

.filter-select:focus { border-color: var(--accent); }

.btn {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 10px 16px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
  border: 1px solid transparent;
  outline: none;
  white-space: nowrap;
}

.btn-primary {
  background: var(--accent);
  color: white;
  box-shadow: 0 4px 12px rgba(139, 92, 246, 0.3);
}

.btn-primary:hover:not(:disabled) {
  background: var(--accent-hover);
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(139, 92, 246, 0.4);
}

.btn-ghost {
  background: transparent;
  color: var(--text-main);
  border-color: var(--border-color);
}

.btn-ghost:hover:not(:disabled) { background: var(--bg-overlay); border-color: var(--text-light); }

.btn-danger { background: var(--danger); color: white; }
.btn-danger:hover:not(:disabled) { filter: brightness(1.1); transform: translateY(-1px); }

.btn:disabled { opacity: 0.5; cursor: not-allowed; transform: none; }
.btn svg { width: 16px; height: 16px; stroke-width: 2.5; }

.table-container {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: var(--shadow);
  flex: 1;
  display: flex;
  flex-direction: column;
}

.table-wrapper { overflow-x: auto; flex: 1; }

table {
  width: 100%;
  border-collapse: collapse;
  min-width: 1000px;
}

thead th {
  text-align: right;
  padding: 14px 16px;
  font-size: 12.5px;
  font-weight: 600;
  color: var(--text-muted);
  background: var(--bg-overlay);
  border-bottom: 1px solid var(--border-color);
  white-space: nowrap;
}

tbody td {
  padding: 12px 16px;
  font-size: 13.5px;
  color: var(--text-main);
  border-bottom: 1px solid var(--border-color);
  transition: background 0.2s ease;
  vertical-align: middle;
}

tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: var(--bg-overlay); }

.cell-code {
  font-family: monospace;
  font-weight: 600;
  color: var(--accent);
  background: rgba(139, 92, 246, 0.1);
  padding: 4px 8px;
  border-radius: 6px;
  font-size: 12px;
  white-space: nowrap;
}

.cell-name { font-weight: 600; min-width: 140px; }

.cell-sub {
  display: block;
  font-size: 11px;
  color: var(--text-light);
  margin-top: 2px;
  font-weight: 400;
}

.tag {
  display: inline-flex;
  align-items: center;
  padding: 3px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 600;
  white-space: nowrap;
}

.tag.type { background: rgba(6, 182, 212, 0.1); color: var(--accent-2); }
.tag.muted { background: var(--bg-overlay); color: var(--text-muted); }
.tag.faculty { background: rgba(139, 92, 246, 0.1); color: var(--accent); }

.cell-center { text-align: center; font-family: monospace; font-size: 13px; }
.cell-center.warn { color: var(--warn); font-weight: bold; }
.cell-center.ok { color: var(--success); font-weight: bold; }

.action-btns { display: flex; gap: 6px; justify-content: flex-end; }

.btn-icon-small {
  background: transparent;
  border: 1px solid transparent;
  color: var(--text-muted);
  width: 32px;
  height: 32px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-icon-small:hover {
  background: var(--bg-overlay);
  color: var(--accent);
  border-color: var(--border-color);
}

.btn-icon-small.danger:hover {
  background: rgba(244, 63, 94, 0.1);
  color: var(--danger);
  border-color: rgba(244, 63, 94, 0.2);
}

.btn-icon-small svg { width: 16px; height: 16px; stroke-width: 2; }

.empty-state { padding: 60px 20px; text-align: center; color: var(--text-muted); }

.empty-state svg {
  width: 48px;
  height: 48px;
  color: var(--text-light);
  margin-bottom: 16px;
  stroke-width: 1.5;
}

.empty-state h3 {
  font-size: 16px;
  font-weight: 600;
  color: var(--text-main);
  margin-bottom: 8px;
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

.modal.narrow { max-width: 440px; }
.modal.wide { max-width: 720px; }

.modal-overlay.open .modal { transform: translateY(0) scale(1); }

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.modal-title { font-size: 17px; font-weight: 700; color: var(--text-main); }

.modal-title .sub {
  display: block;
  font-size: 12px;
  font-weight: 500;
  color: var(--text-muted);
  margin-top: 4px;
}

.modal-close {
  background: transparent;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  transition: color 0.2s;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-close:hover { color: var(--danger); }
.modal-close svg { width: 20px; height: 20px; }

.modal-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 18px;
  overflow-y: auto;
}

.form-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.form-group { display: flex; flex-direction: column; gap: 8px; }
.form-group.full { grid-column: 1 / -1; }

.form-group label {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-muted);
}

.form-group label span { color: var(--danger); margin-right: 4px; }

.form-control {
  width: 100%;
  padding: 10px 14px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  color: var(--text-main);
  font-size: 13.5px;
  outline: none;
  transition: all 0.2s ease;
  font-family: inherit;
}

.form-control:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.15); }
.form-control:disabled { opacity: 0.6; cursor: not-allowed; }

.modal-footer {
  padding: 18px 24px;
  border-top: 1px solid var(--border-color);
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  flex-shrink: 0;
}

.times-list {
  border: 1px solid var(--border-color);
  border-radius: 8px;
  max-height: 250px;
  overflow-y: auto;
  background: var(--bg-main);
}

.time-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 16px;
  border-bottom: 1px solid var(--border-color);
}

.time-item:last-child { border-bottom: none; }

.time-item .ti-day {
  font-size: 13px;
  font-weight: 600;
  color: var(--accent);
  min-width: 80px;
}

.time-item .ti-range {
  font-family: monospace;
  font-size: 13px;
  color: var(--text-main);
}

.times-add-row {
  display: grid;
  grid-template-columns: 1fr 1fr 1fr auto;
  gap: 12px;
  align-items: end;
  background: var(--bg-overlay);
  padding: 16px;
  border-radius: 8px;
  border: 1px solid var(--border-color);
}

.errors-table-wrap {
  border: 1px solid var(--border-color);
  border-radius: 8px;
  overflow: auto;
  max-height: 420px;
  background: var(--bg-main);
}

.errors-table { width: 100%; border-collapse: collapse; min-width: 400px; }

.errors-table thead th {
  position: sticky;
  top: 0;
  background: var(--bg-overlay);
  text-align: right;
  padding: 10px 14px;
  font-size: 12px;
  font-weight: 700;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border-color);
  z-index: 1;
}

.errors-table tbody td {
  padding: 10px 14px;
  font-size: 12.5px;
  color: var(--text-main);
  border-bottom: 1px solid var(--border-color);
  vertical-align: top;
}

.errors-table tbody tr:last-child td { border-bottom: none; }

.errors-table .err-row {
  font-family: monospace;
  font-weight: 700;
  color: var(--danger);
  text-align: center;
  width: 70px;
}

.errors-table .err-col {
  font-family: monospace;
  color: var(--accent-2);
  white-space: nowrap;
  width: 130px;
}

.errors-table .err-msg { color: var(--text-main); line-height: 1.7; }

.errors-summary {
  padding: 12px 14px;
  background: rgba(244, 63, 94, 0.08);
  border: 1px solid rgba(244, 63, 94, 0.25);
  border-radius: 8px;
  font-size: 13px;
  color: var(--danger);
  font-weight: 600;
  line-height: 1.7;
}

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
  max-width: 80vw;
  white-space: pre-wrap;
  word-break: break-word;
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
  .form-grid { grid-template-columns: 1fr; }
  .times-add-row { grid-template-columns: 1fr; }
}

@media (max-width: 768px) {
  .topbar { padding: 0 16px; }
  .content-body { padding: 24px 16px; }
  .page-header { flex-direction: column; align-items: stretch; }
  .toolbar { flex-direction: column; align-items: stretch; }
  .search-box { width: 100%; }
  .filter-select { width: 100%; }
  .btn { justify-content: center; }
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
    <a class="nav-item active" data-page="Rooms">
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
    <a class="nav-item" data-page="Schedule">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg>
      <span>نتایج چیدمان</span>
    </a>
    <a class="nav-item" data-page="Users">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><line x1="19" y1="8" x2="19" y2="14"></line><line x1="22" y1="11" x2="16" y2="11"></line></svg>
      <span>کاربران</span>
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
    <div class="topbar-title">مدیریت اتاق‌ها</div>
    <div class="topbar-actions">
      <button class="icon-btn" id="themeToggle" title="تغییر تم">
        <svg id="themeIcon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
      </button>
    </div>
  </header>

  <main class="content-body">
    <div class="page-header">
      <div class="page-title-area">
        <h1>اتاق‌ها</h1>
        <p>مدیریت اتاق‌های آموزشی، نوع اتاق و زمان‌های آزاد</p>
      </div>
      <div class="toolbar">
        <div class="search-box">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input type="text" id="searchInput" placeholder="جستجو در کد یا ساختمان...">
        </div>
        <select class="filter-select" id="facultyFilter">
          <option value="">همه دانشکده‌ها</option>
        </select>
        <select class="filter-select" id="buildingFilter">
          <option value="">همه ساختمان‌ها</option>
        </select>
        <select class="filter-select" id="roomTypeFilter">
          <option value="">همه نوع‌ها</option>
        </select>
        <button class="btn btn-ghost" id="importExcelBtn" title="ورود داده‌ها از فایل اکسل">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="7 10 12 15 17 10"></polyline><line x1="12" y1="15" x2="12" y2="3"></line></svg>
          ورود از اکسل
        </button>
        <button class="btn btn-ghost" id="exportExcelBtn" title="خروجی داده‌ها به فایل اکسل">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path><polyline points="17 8 12 3 7 8"></polyline><line x1="12" y1="3" x2="12" y2="15"></line></svg>
          خروجی اکسل
        </button>
        <button class="btn btn-ghost" id="templateBtn" title="دانلود قالب اکسل">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="12" y1="18" x2="12" y2="12"></line><line x1="9" y1="15" x2="15" y2="15"></line></svg>
          دانلود قالب
        </button>
        <button class="btn btn-primary" id="addBtn">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
          اتاق جدید
        </button>
      </div>
    </div>

    <div class="table-container">
      <div class="table-wrapper">
        <table>
          <thead>
            <tr>
              <th style="width: 12%;">کد اتاق</th>
              <th style="width: 22%;">ساختمان</th>
              <th style="width: 18%;">دانشکده</th>
              <th style="width: 15%;">نوع اتاق</th>
              <th style="width: 10%; text-align: center;">زمان‌های آزاد</th>
              <th style="width: 13%; text-align: left;">عملیات</th>
            </tr>
          </thead>
          <tbody id="tableBody">
          </tbody>
        </table>
      </div>
    </div>
  </main>
</div>

<div class="modal-overlay" id="formModal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="modalTitle">افزودن اتاق جدید</div>
      <button class="modal-close" id="modalClose">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <div class="form-grid">
        <div class="form-group full">
          <label>کد اتاق <span>*</span></label>
          <input type="text" class="form-control" id="fCode" placeholder="مثلاً: 101-A" maxlength="40">
        </div>
        <div class="form-group full">
          <label class="checkbox-row" for="fCodeRandom">
            <input type="checkbox" id="fCodeRandom" checked>
            <span>کد تصادفی (خودکار)</span>
          </label>
        </div>
        <div class="form-group full">
          <label>ساختمان <span>*</span></label>
          <select class="form-control" id="fBuilding"></select>
        </div>
        <div class="form-group">
          <label>نوع اتاق</label>
          <select class="form-control" id="fRoomType"></select>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="cancelBtn">انصراف</button>
      <button class="btn btn-primary" id="saveBtn">ذخیره تغییرات</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="deleteModal">
  <div class="modal narrow">
    <div class="modal-header">
      <div class="modal-title">حذف اتاق</div>
      <button class="modal-close" id="deleteClose">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <p style="font-size: 14px; line-height: 1.8; color: var(--text-muted);">
        آیا از حذف اتاق <strong style="color: var(--text-main);" id="deleteName"></strong> مطمئن هستید؟
      </p>
      <div id="deleteWarning" style="display: none; margin-top: 12px; padding: 12px; background: rgba(244, 63, 94, 0.1); border: 1px solid var(--danger); border-radius: 8px; font-size: 13px; color: var(--danger);">
        <strong>هشدار:</strong> این اتاق دارای <span id="deleteTimeCount"></span> بازه زمانی است. با حذف آن، تمام زمان‌های آزاد مرتبط نیز حذف خواهند شد.
      </div>
      <p style="font-size: 13px; margin-top: 12px; color: var(--text-light);">این عمل قابل بازگشت نیست.</p>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="deleteCancel">انصراف</button>
      <button class="btn btn-danger" id="deleteConfirm">بله، حذف شود</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="timesModal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">
        زمان‌های آزاد اتاق
        <span class="sub" id="timesSubtitle">—</span>
      </div>
      <button class="modal-close" id="timesClose">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <div class="times-list" id="timesList"></div>
      <div class="times-add-row">
        <div class="form-group">
          <label>روز</label>
          <select class="form-control" id="tDay">
            <option value="0">شنبه</option>
            <option value="1">یکشنبه</option>
            <option value="2">دوشنبه</option>
            <option value="3">سه‌شنبه</option>
            <option value="4">چهارشنبه</option>
            <option value="5">پنجشنبه</option>
            <option value="6">جمعه</option>
          </select>
        </div>
        <div class="form-group">
          <label>از ساعت</label>
          <input type="time" class="form-control" id="tStart" step="1800" value="08:00">
        </div>
        <div class="form-group">
          <label>تا ساعت</label>
          <input type="time" class="form-control" id="tEnd" step="1800" value="12:00">
        </div>
        <button class="btn btn-primary" id="tAddBtn" style="height: 42px;">افزودن</button>
      </div>
      <div style="font-size: 11px; color: var(--text-light);">
        ساعت‌ها باید مضرب ۳۰ دقیقه و بین ۰۷:۰۰ تا ۲۲:۰۰ باشند.
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-primary" id="timesDone">بستن</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="importErrorsModal">
  <div class="modal wide">
    <div class="modal-header">
      <div class="modal-title" style="color: var(--danger);">خطاهای ورود داده</div>
      <button class="modal-close" id="importErrorsClose">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
      </button>
    </div>
    <div class="modal-body">
      <div class="errors-summary" id="importErrorsSummary"></div>
      <div class="errors-table-wrap">
        <table class="errors-table">
          <thead>
            <tr>
              <th class="err-row">ردیف</th>
              <th class="err-col">ستون</th>
              <th>پیام</th>
            </tr>
          </thead>
          <tbody id="importErrorsBody"></tbody>
        </table>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="importErrorsDone">بستن</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
(function () {
  'use strict';

  const DAY_NAMES = ['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه','جمعه'];

  const state = {
    rooms: [],
    filtered: [],
    faculties: [],
    buildings: [],
    roomTypes: [],
    facultiesMap: {},
    buildingsMap: {},
    roomTypesMap: {},
    freeTimesCounts: {},
    editingCode: null,
    deletingCode: null,
    currentRoomCode: null,
    freeTimes: []
  };

  const el = {
    themeToggle: document.getElementById('themeToggle'),
    themeIcon: document.getElementById('themeIcon'),
    searchInput: document.getElementById('searchInput'),
    facultyFilter: document.getElementById('facultyFilter'),
    buildingFilter: document.getElementById('buildingFilter'),
    roomTypeFilter: document.getElementById('roomTypeFilter'),
    addBtn: document.getElementById('addBtn'),
    importExcelBtn: document.getElementById('importExcelBtn'),
    exportExcelBtn: document.getElementById('exportExcelBtn'),
    templateBtn: document.getElementById('templateBtn'),
    tableBody: document.getElementById('tableBody'),
    
    formModal: document.getElementById('formModal'),
    modalTitle: document.getElementById('modalTitle'),
    modalClose: document.getElementById('modalClose'),
    fCode: document.getElementById('fCode'),
    fCodeRandom: document.getElementById('fCodeRandom'),
    fBuilding: document.getElementById('fBuilding'),
    fRoomType: document.getElementById('fRoomType'),
    cancelBtn: document.getElementById('cancelBtn'),
    saveBtn: document.getElementById('saveBtn'),

    deleteModal: document.getElementById('deleteModal'),
    deleteName: document.getElementById('deleteName'),
    deleteWarning: document.getElementById('deleteWarning'),
    deleteTimeCount: document.getElementById('deleteTimeCount'),
    deleteClose: document.getElementById('deleteClose'),
    deleteCancel: document.getElementById('deleteCancel'),
    deleteConfirm: document.getElementById('deleteConfirm'),

    timesModal: document.getElementById('timesModal'),
    timesSubtitle: document.getElementById('timesSubtitle'),
    timesClose: document.getElementById('timesClose'),
    timesDone: document.getElementById('timesDone'),
    timesList: document.getElementById('timesList'),
    tDay: document.getElementById('tDay'),
    tStart: document.getElementById('tStart'),
    tEnd: document.getElementById('tEnd'),
    tAddBtn: document.getElementById('tAddBtn'),

    importErrorsModal: document.getElementById('importErrorsModal'),
    importErrorsClose: document.getElementById('importErrorsClose'),
    importErrorsDone: document.getElementById('importErrorsDone'),
    importErrorsSummary: document.getElementById('importErrorsSummary'),
    importErrorsBody: document.getElementById('importErrorsBody'),

    toast: document.getElementById('toast')
  };

  let toastTimer = null;

  function api() { return window.pywebview && window.pywebview.api; }

  async function call(name, payload) {
    const a = api();
    if (!a) throw new Error('API not ready');
    const res = await a.run_command(name, payload || {});
    if (!res || !res.ok) throw new Error(res.error || 'Unknown error');
    return res;
  }

  function showToast(msg, type) {
    el.toast.textContent = msg;
    el.toast.className = 'toast';
    if (type) el.toast.classList.add(type);
    el.toast.classList.add('show');
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.toast.classList.remove('show'), 3500);
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s)
      .replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  async function navigate(page) {
    const a = api();
    if (a) await a.navigate(page);
  }

  async function toggleTheme() {
    const a = api();
    if (!a) return;
    try {
      el.themeToggle.disabled = true;
      await a.toggle_theme();
    } catch (e) {
      el.themeToggle.disabled = false;
      showToast('خطا در تغییر تم', 'error');
    }
  }

  async function updateThemeIcon() {
    const a = api();
    if (!a) return;
    try {
      const isDark = await a.is_dark_theme();
      if (isDark) {
        el.themeIcon.innerHTML = '<circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>';
      } else {
        el.themeIcon.innerHTML = '<path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>';
      }
    } catch (e) {}
  }

  async function loadData() {
    try {
      const [roomsRes, facRes, bldRes, rtRes] = await Promise.all([
        call('rooms.list', {}),
        call('faculties.list', {}),
        call('buildings.list', {}),
        call('room_types.list', {})
      ]);
      
      state.rooms = roomsRes.items || [];
      state.freeTimesCounts = roomsRes.free_times_count || {};
      
      state.faculties = facRes.items || [];
      state.facultiesMap = {};
      state.faculties.forEach(f => state.facultiesMap[f.code] = f);
      
      state.buildings = bldRes.items || [];
      state.buildingsMap = {};
      state.buildings.forEach(b => state.buildingsMap[b.code] = b);
      
      state.roomTypes = rtRes.items || [];
      state.roomTypesMap = {};
      state.roomTypes.forEach(rt => state.roomTypesMap[rt.code] = rt);
      
      populateFilters();
      refreshFormDropdowns();
      applyFilter();
    } catch (e) {
      showToast('خطا در بارگذاری اطلاعات', 'error');
    }
  }

  function populateFilters() {
    const curF = el.facultyFilter.value;
    let fOpts = '<option value="">همه دانشکده‌ها</option>';
    state.faculties.forEach(f => {
      fOpts += `<option value="${escapeHtml(f.code)}">${escapeHtml(f.code)} — ${escapeHtml(f.name)}</option>`;
    });
    el.facultyFilter.innerHTML = fOpts;
    el.facultyFilter.value = curF;

    const curB = el.buildingFilter.value;
    const ff = el.facultyFilter.value;
    let bOpts = '<option value="">همه ساختمان‌ها</option>';
    state.buildings.forEach(b => {
      if (ff && b.faculty_code !== ff) return;
      bOpts += `<option value="${escapeHtml(b.code)}">${escapeHtml(b.code)} — ${escapeHtml(b.name)}</option>`;
    });
    el.buildingFilter.innerHTML = bOpts;
    el.buildingFilter.value = curB;
    if (el.buildingFilter.value !== curB) el.buildingFilter.value = '';

    const curT = el.roomTypeFilter.value;
    let tOpts = '<option value="">همه نوع‌ها</option><option value="__none__">بدون نوع</option>';
    state.roomTypes.forEach(rt => {
      tOpts += `<option value="${escapeHtml(rt.code)}">${escapeHtml(rt.code)} — ${escapeHtml(rt.name || '')}</option>`;
    });
    el.roomTypeFilter.innerHTML = tOpts;
    el.roomTypeFilter.value = curT;
  }

  function refreshFormDropdowns() {
    const groups = {};
    state.buildings.forEach(b => {
      const fc = b.faculty_code || '_';
      if (!groups[fc]) groups[fc] = [];
      groups[fc].push(b);
    });

    const facOrder = state.faculties.map(f => f.code);
    const sortedFacs = Object.keys(groups).sort((a, b) => {
      const ia = facOrder.indexOf(a);
      const ib = facOrder.indexOf(b);
      return (ia === -1 ? 999 : ia) - (ib === -1 ? 999 : ib);
    });

    let bOpts = '<option value="">— انتخاب کنید —</option>';
    sortedFacs.forEach(fc => {
      const fac = state.facultiesMap[fc];
      const facName = fac ? fac.name : fc;
      bOpts += `<optgroup label="${escapeHtml(facName)}">`;
      groups[fc].sort((a, b) => a.code.localeCompare(b.code)).forEach(b => {
        bOpts += `<option value="${escapeHtml(b.code)}">${escapeHtml(b.code)} — ${escapeHtml(b.name)}</option>`;
      });
      bOpts += '</optgroup>';
    });
    el.fBuilding.innerHTML = bOpts;

    let tOpts = '<option value="">— بدون نوع —</option>';
    state.roomTypes.forEach(rt => {
      tOpts += `<option value="${escapeHtml(rt.code)}">${escapeHtml(rt.code)} — ${escapeHtml(rt.name || '')}</option>`;
    });
    el.fRoomType.innerHTML = tOpts;
  }

  function applyFilter() {
    const q = el.searchInput.value.trim().toLowerCase();
    const ff = el.facultyFilter.value;
    const bf = el.buildingFilter.value;
    const tf = el.roomTypeFilter.value;

    state.filtered = state.rooms.filter(r => {
      if (bf && r.building_code !== bf) return false;
      if (ff) {
        const b = state.buildingsMap[r.building_code];
        if (!b || b.faculty_code !== ff) return false;
      }
      if (tf !== '') {
        if (tf === '__none__') {
          if (r.room_type_code) return false;
        } else if (r.room_type_code !== tf) {
          return false;
        }
      }
      if (!q) return true;
      
      const b = state.buildingsMap[r.building_code];
      const f = b ? state.facultiesMap[b.faculty_code] : null;
      const rt = state.roomTypesMap[r.room_type_code];
      const hay = [
        r.code, r.building_code, r.room_type_code,
        b ? b.name : '', f ? f.name : '', rt ? rt.name : ''
      ].join(' ').toLowerCase();
      return hay.includes(q);
    });
    renderTable();
  }

  function renderTable() {
    if (state.filtered.length === 0) {
      el.tableBody.innerHTML = `
        <tr>
          <td colspan="6">
            <div class="empty-state">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="3" x2="9" y2="21"></line></svg>
              <h3>هیچ اتاقی یافت نشد</h3>
              <p>برای افزودن اتاق جدید از دکمه بالا استفاده کنید.</p>
            </div>
          </td>
        </tr>
      `;
      return;
    }

    el.tableBody.innerHTML = state.filtered.map(r => {
      const b = state.buildingsMap[r.building_code];
      const f = b ? state.facultiesMap[b.faculty_code] : null;
      const rt = state.roomTypesMap[r.room_type_code];
      
      const bText = b ? `${escapeHtml(b.name)}<span class="cell-sub">${escapeHtml(b.code)}</span>` : escapeHtml(r.building_code || '—');
      const fText = f ? escapeHtml(f.name) : '—';
      
      let rtText = '<span class="tag muted">—</span>';
      if (r.room_type_code) {
        rtText = rt ? `<span class="tag type">${escapeHtml(rt.name)}</span>` : `<span class="tag type">${escapeHtml(r.room_type_code)}</span>`;
      }
      
      const ftc = state.freeTimesCounts[r.code] || 0;
      const ftClass = ftc === 0 ? 'cell-center warn' : 'cell-center ok';

      return `
        <tr>
          <td><span class="cell-code">${escapeHtml(r.code)}</span></td>
          <td><div class="cell-name">${bText}</div></td>
          <td><span class="tag faculty">${fText}</span></td>
          <td>${rtText}</td>
          <td style="text-align: center;"><span class="${ftClass}">${ftc}</span></td>
          <td>
            <div class="action-btns">
              <button class="btn-icon-small" data-action="edit" data-code="${escapeHtml(r.code)}" title="ویرایش">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path></svg>
              </button>
              <button class="btn-icon-small" data-action="times" data-code="${escapeHtml(r.code)}" title="زمان‌های آزاد">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10"></circle><polyline points="12 6 12 12 16 14"></polyline></svg>
              </button>
              <button class="btn-icon-small danger" data-action="delete" data-code="${escapeHtml(r.code)}" title="حذف">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path><line x1="10" y1="11" x2="10" y2="17"></line><line x1="14" y1="11" x2="14" y2="17"></line></svg>
              </button>
            </div>
          </td>
        </tr>
      `;
    }).join('');
  }

  function openForm(mode, item) {
    state.editingCode = mode === 'edit' ? item.code : null;
    el.modalTitle.textContent = mode === 'edit' ? 'ویرایش اتاق' : 'افزودن اتاق جدید';
    
    el.fCode.value = mode === 'edit' ? item.code : '';
    el.fCode.disabled = mode === 'edit';
    if (mode === 'edit') { el.fCodeRandom.checked=false; el.fCodeRandom.disabled=true; }
    else { el.fCodeRandom.disabled=false; el.fCodeRandom.checked=true; el.fCode.disabled=true; el.fCode.value=''; }
    el.fBuilding.value = mode === 'edit' ? item.building_code : '';
    el.fRoomType.value = mode === 'edit' ? (item.room_type_code || '') : '';
    
    el.formModal.classList.add('open');
    setTimeout(() => {
      if (mode === 'edit') el.fBuilding.focus();
      else el.fCode.focus();
    }, 100);
  }

  function closeForm() {
    el.formModal.classList.remove('open');
    state.editingCode = null;
  }

  async function saveForm() {
    const randomMode = el.fCodeRandom && el.fCodeRandom.checked;
    const code = randomMode ? '' : el.fCode.value.trim();
    const building_code = el.fBuilding.value;
    const room_type_code = el.fRoomType.value;

    if (!randomMode && !code) return showToast('کد اتاق الزامی است', 'error');
    if (!building_code) return showToast('انتخاب ساختمان الزامی است', 'error');

    el.saveBtn.disabled = true;
    el.saveBtn.textContent = 'در حال ذخیره...';

    try {
      if (state.editingCode) {
        await call('rooms.update', {
          code: state.editingCode,
          data: { building_code, room_type_code }
        });
        showToast('اتاق با موفقیت ویرایش شد', 'success');
      } else {
        await call('rooms.create', {
          data: { code, building_code, room_type_code }
        });
        showToast('اتاق جدید اضافه شد', 'success');
      }
      closeForm();
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در ذخیره اطلاعات', 'error');
    } finally {
      el.saveBtn.disabled = false;
      el.saveBtn.textContent = 'ذخیره تغییرات';
    }
  }

  function openDelete(code) {
    const item = state.rooms.find(r => r.code === code);
    if (!item) return;
    state.deletingCode = code;
    
    const b = state.buildingsMap[item.building_code];
    el.deleteName.textContent = b ? `${item.code} (${b.name})` : item.code;
    
    const ftc = state.freeTimesCounts[code] || 0;
    if (ftc > 0) {
      el.deleteTimeCount.textContent = ftc;
      el.deleteWarning.style.display = 'block';
    } else {
      el.deleteWarning.style.display = 'none';
    }
    
    el.deleteModal.classList.add('open');
  }

  function closeDelete() {
    el.deleteModal.classList.remove('open');
    state.deletingCode = null;
  }

  async function confirmDelete() {
    if (!state.deletingCode) return;
    el.deleteConfirm.disabled = true;
    el.deleteConfirm.textContent = 'در حال حذف...';
    try {
      await call('rooms.delete', { code: state.deletingCode });
      showToast('اتاق با موفقیت حذف شد', 'success');
      closeDelete();
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در حذف اتاق', 'error');
    } finally {
      el.deleteConfirm.disabled = false;
      el.deleteConfirm.textContent = 'بله، حذف شود';
    }
  }

  async function openTimesModal(roomCode) {
    const room = state.rooms.find(r => r.code === roomCode);
    if (!room) return;
    state.currentRoomCode = roomCode;
    
    const b = state.buildingsMap[room.building_code];
    el.timesSubtitle.textContent = b ? `${room.code} — ${b.name}` : room.code;
    
    el.tDay.value = '0';
    el.tStart.value = '08:00';
    el.tEnd.value = '12:00';
    
    el.timesModal.classList.add('open');
    await loadFreeTimes();
  }

  async function loadFreeTimes() {
    if (!state.currentRoomCode) return;
    try {
      const res = await call('room_free_times.list', { room_code: state.currentRoomCode });
      state.freeTimes = res.items || [];
      renderTimes();
    } catch (e) {
      state.freeTimes = [];
      renderTimes();
    }
  }

  function renderTimes() {
    if (state.freeTimes.length === 0) {
      el.timesList.innerHTML = '<div style="padding: 20px; text-align: center; color: var(--text-muted); font-size: 13px;">هنوز بازه‌ای تعریف نشده است</div>';
      return;
    }

    const byDay = {};
    state.freeTimes.forEach(t => {
      if (!byDay[t.day]) byDay[t.day] = [];
      byDay[t.day].push(t);
    });

    let html = '';
    for (let d = 0; d < 7; d++) {
      if (!byDay[d]) continue;
      byDay[d].sort((a, b) => a.start_min - b.start_min);
      
      byDay[d].forEach(t => {
        html += `
          <div class="time-item">
            <span class="ti-day">${DAY_NAMES[d]}</span>
            <span class="ti-range">${escapeHtml(t.start)} تا ${escapeHtml(t.end)}</span>
            <button class="btn-icon-small danger" data-time-id="${t.id}" title="حذف">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>
            </button>
          </div>
        `;
      });
    }
    el.timesList.innerHTML = html;
  }

  function parseTimeToMinutes(v) {
    if (!v) return null;
    const parts = String(v).split(':');
    if (parts.length !== 2) return null;
    const h = parseInt(parts[0], 10);
    const m = parseInt(parts[1], 10);
    if (!Number.isFinite(h) || !Number.isFinite(m)) return null;
    if (m % 30 !== 0) return null;
    return h * 60 + m;
  }

  async function addTime() {
    if (!state.currentRoomCode) return;
    const day = parseInt(el.tDay.value, 10);
    const s = parseTimeToMinutes(el.tStart.value);
    const e = parseTimeToMinutes(el.tEnd.value);

    if (s === null || e === null) return showToast('ساعت باید مضرب ۳۰ دقیقه باشد', 'error');
    if (e <= s) return showToast('ساعت پایان باید بعد از شروع باشد', 'error');
    if (s < 420 || e > 1320) return showToast('ساعت‌ها باید بین 07:00 تا 22:00 باشند', 'error');

    el.tAddBtn.disabled = true;
    try {
      const res = await call('room_free_times.add', {
        room_code: state.currentRoomCode,
        day, start: el.tStart.value, end: el.tEnd.value
      });
      if (res.added) showToast('بازه آزاد اضافه شد', 'success');
      else showToast('این بازه از قبل وجود دارد', 'error');
      
      state.freeTimes = res.items || [];
      renderTimes();
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در افزودن بازه', 'error');
    } finally {
      el.tAddBtn.disabled = false;
    }
  }

  async function deleteTime(id) {
    if (!state.currentRoomCode) return;
    try {
      await call('room_free_times.delete', { id });
      showToast('بازه حذف شد', 'success');
      await loadFreeTimes();
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در حذف بازه', 'error');
    }
  }

  function openImportErrors(errors, summaryText) {
    el.importErrorsSummary.textContent = summaryText || 'برخی از ردیف‌های فایل اکسل معتبر نبودند.';
    if (!errors || errors.length === 0) {
      el.importErrorsBody.innerHTML = '<tr><td colspan="3" style="text-align:center; color:var(--text-muted);">جزئیاتی برای نمایش وجود ندارد.</td></tr>';
    } else {
      el.importErrorsBody.innerHTML = errors.map(err => {
        const row = err && err.row != null ? escapeHtml(err.row) : '—';
        const col = err && err.column != null && err.column !== '' ? escapeHtml(err.column) : '—';
        const msg = err && err.message ? escapeHtml(err.message) : '—';
        return `<tr><td class="err-row">${row}</td><td class="err-col">${col}</td><td class="err-msg">${msg}</td></tr>`;
      }).join('');
    }
    el.importErrorsModal.classList.add('open');
  }

  function closeImportErrors() {
    el.importErrorsModal.classList.remove('open');
  }

  async function doImportExcel() {
    const a = api();
    if (!a) return;
    el.importExcelBtn.disabled = true;
    const oldHtml = el.importExcelBtn.innerHTML;
    el.importExcelBtn.innerHTML = 'در حال ورود...';
    try {
      const res = await a.run_command('rooms.import_excel', {});
      if (!res || res.ok === false) {
        const err = res && res.error ? res.error : 'خطای نامشخص';
        if (err !== 'cancelled') showToast(err, 'error');
        return;
      }
      const imported = Number(res.imported || 0);
      const replaced = Number(res.replaced || 0);
      const errors = Array.isArray(res.errors) ? res.errors : [];
      if (errors.length > 0) {
        showToast('ورود انجام شد اما برخی ردیف‌ها خطا داشتند.', 'error');
        openImportErrors(
          errors,
          `ورود انجام شد: ${imported} ردیف وارد شد، ${replaced} ردیف جایگزین شد. اما ${errors.length} خطا رخ داد.`
        );
      } else {
        showToast(`${imported} ردیف وارد شد، ${replaced} ردیف جایگزین شد`, 'success');
      }
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در ورود از اکسل', 'error');
    } finally {
      el.importExcelBtn.disabled = false;
      el.importExcelBtn.innerHTML = oldHtml;
    }
  }

  async function doExportExcel() {
    const a = api();
    if (!a) return;
    el.exportExcelBtn.disabled = true;
    const oldHtml = el.exportExcelBtn.innerHTML;
    el.exportExcelBtn.innerHTML = 'در حال خروجی...';
    try {
      const res = await a.run_command('rooms.export_excel', {});
      if (!res || res.ok === false) {
        const err = res && res.error ? res.error : 'خطای نامشخص';
        if (err !== 'cancelled') showToast(err, 'error');
        return;
      }
      showToast(`ذخیره شد: ${res.path || ''}`, 'success');
    } catch (e) {
      showToast(e.message || 'خطا در خروجی اکسل', 'error');
    } finally {
      el.exportExcelBtn.disabled = false;
      el.exportExcelBtn.innerHTML = oldHtml;
    }
  }

  async function doTemplate() {
    const a = api();
    if (!a) return;
    el.templateBtn.disabled = true;
    const oldHtml = el.templateBtn.innerHTML;
    el.templateBtn.innerHTML = 'در حال ساخت...';
    try {
      const res = await a.run_command('rooms.template', {});
      if (!res || res.ok === false) {
        const err = res && res.error ? res.error : 'خطای نامشخص';
        if (err !== 'cancelled') showToast(err, 'error');
        return;
      }
      showToast(`قالب ذخیره شد: ${res.path || ''}`, 'success');
    } catch (e) {
      showToast(e.message || 'خطا در ساخت قالب', 'error');
    } finally {
      el.templateBtn.disabled = false;
      el.templateBtn.innerHTML = oldHtml;
    }
  }

  document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const page = item.getAttribute('data-page');
      if (page) navigate(page);
    });
  });

  el.tableBody.addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-action]');
    if (!btn) return;
    const action = btn.getAttribute('data-action');
    const code = btn.getAttribute('data-code');
    
    if (action === 'edit') {
      const item = state.rooms.find(r => r.code === code);
      if (item) openForm('edit', item);
    } else if (action === 'delete') {
      openDelete(code);
    } else if (action === 'times') {
      openTimesModal(code);
    }
  });

  el.searchInput.addEventListener('input', applyFilter);
  
  el.facultyFilter.addEventListener('change', () => {
    populateFilters();
    applyFilter();
  });
  
  el.buildingFilter.addEventListener('change', applyFilter);
  el.roomTypeFilter.addEventListener('change', applyFilter);
  
  el.addBtn.addEventListener('click', () => openForm('add', {}));
  el.importExcelBtn.addEventListener('click', doImportExcel);
  el.exportExcelBtn.addEventListener('click', doExportExcel);
  el.templateBtn.addEventListener('click', doTemplate);
  el.modalClose.addEventListener('click', closeForm);
  el.cancelBtn.addEventListener('click', closeForm);
  el.saveBtn.addEventListener('click', saveForm);
  if (el.fCodeRandom) { el.fCodeRandom.addEventListener('change', () => { if (el.fCodeRandom.checked){el.fCode.value='';el.fCode.disabled=true;} else {el.fCode.disabled=false;el.fCode.focus();} }); }
  
  el.deleteClose.addEventListener('click', closeDelete);
  el.deleteCancel.addEventListener('click', closeDelete);
  el.deleteConfirm.addEventListener('click', confirmDelete);

  el.timesClose.addEventListener('click', () => el.timesModal.classList.remove('open'));
  el.timesDone.addEventListener('click', () => el.timesModal.classList.remove('open'));
  el.tAddBtn.addEventListener('click', addTime);
  
  el.timesList.addEventListener('click', (e) => {
    const btn = e.target.closest('button[data-time-id]');
    if (btn) deleteTime(parseInt(btn.getAttribute('data-time-id'), 10));
  });

  el.importErrorsClose.addEventListener('click', closeImportErrors);
  el.importErrorsDone.addEventListener('click', closeImportErrors);

  el.themeToggle.addEventListener('click', toggleTheme);

  el.formModal.addEventListener('click', (e) => { if (e.target === el.formModal) closeForm(); });
  el.deleteModal.addEventListener('click', (e) => { if (e.target === el.deleteModal) closeDelete(); });
  el.timesModal.addEventListener('click', (e) => { if (e.target === el.timesModal) el.timesModal.classList.remove('open'); });
  el.importErrorsModal.addEventListener('click', (e) => { if (e.target === el.importErrorsModal) closeImportErrors(); });

  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      if (el.importErrorsModal.classList.contains('open')) closeImportErrors();
      else if (el.deleteModal.classList.contains('open')) closeDelete();
      else if (el.formModal.classList.contains('open')) closeForm();
      else if (el.timesModal.classList.contains('open')) el.timesModal.classList.remove('open');
    }
    if (e.key === 'Enter') {
      if (el.formModal.classList.contains('open') && document.activeElement.tagName !== 'BUTTON' && document.activeElement.tagName !== 'SELECT') {
        saveForm();
      }
    }
  });

  window.addEventListener('pywebviewready', () => {
    setTimeout(() => {
      try {
        if (window.pywebview && window.pywebview.api && typeof window.pywebview.api.maximize_window === 'function') {
          const r = window.pywebview.api.maximize_window();
          if (r && typeof r.catch === 'function') r.catch(() => {});
        }
      } catch (e) {}
    }, 150);
    
    updateThemeIcon();
    loadData();
  });

  if (window.pywebview && window.pywebview.api) {
    updateThemeIcon();
    loadData();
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
