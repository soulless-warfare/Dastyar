PLANNING = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>برنامه‌ریزی — دستیار</title>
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
  gap: 24px;
  animation: fadeIn 0.4s ease-out;
}

.content-body::-webkit-scrollbar { width: 6px; }
.content-body::-webkit-scrollbar-thumb { background: var(--border-color); border-radius: 6px; }

.panel {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 16px;
  padding: 24px;
  box-shadow: var(--shadow);
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.panel-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 1px solid var(--border-color);
  padding-bottom: 16px;
  flex-wrap: wrap;
  gap: 12px;
}

.panel-title {
  font-size: 16px;
  font-weight: 700;
  display: flex;
  align-items: center;
  gap: 8px;
}

.panel-title svg { width: 20px; height: 20px; color: var(--accent); }

.selection-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 24px;
}

@media (max-width: 900px) {
  .selection-grid { grid-template-columns: 1fr; }
}

.builder-box {
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.builder-row {
  display: flex;
  gap: 12px;
  align-items: flex-end;
}

.form-group { display: flex; flex-direction: column; gap: 8px; flex: 1; }

.form-group label {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
}

.form-control {
  width: 100%;
  padding: 10px 14px;
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  color: var(--text-main);
  font-size: 13px;
  outline: none;
  transition: all 0.2s ease;
  font-family: inherit;
}

.form-control:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(139, 92, 246, 0.15); }

.term-chips { display: flex; flex-wrap: wrap; gap: 8px; }

.term-chip {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 6px 12px;
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  font-size: 13px;
  cursor: pointer;
  transition: all 0.2s;
  user-select: none;
}

.term-chip input { display: none; }

.term-chip.active {
  background: rgba(139, 92, 246, 0.15);
  border-color: var(--accent);
  color: var(--accent);
  font-weight: 600;
}

.active-selections {
  display: flex;
  flex-direction: column;
  gap: 8px;
  max-height: 250px;
  overflow-y: auto;
}

.selection-item {
  display: flex;
  flex-direction: column;
  gap: 8px;
  padding: 12px 16px;
  background: var(--bg-overlay);
  border: 1px solid var(--border-color);
  border-radius: 8px;
}

.selection-item .name { font-size: 13px; font-weight: 700; color: var(--text-main); }

.selection-terms-list { display: flex; flex-wrap: wrap; gap: 6px; }

.active-term-chip {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  background: rgba(139, 92, 246, 0.15);
  color: var(--accent);
  border: 1px solid rgba(139, 92, 246, 0.3);
  padding: 2px 8px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
}

.remove-term-btn {
  background: transparent;
  border: none;
  color: var(--accent);
  cursor: pointer;
  font-size: 14px;
  line-height: 1;
  padding: 0;
  margin-right: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: color 0.15s;
}

.remove-term-btn:hover { color: var(--danger); }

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

.btn-ghost:hover:not(:disabled) { background: var(--bg-overlay); border-color: var(--text-light); }

.btn-danger { background: var(--danger); color: white; }
.btn-danger:hover:not(:disabled) { filter: brightness(1.1); }

.btn:disabled { opacity: 0.5; cursor: not-allowed; transform: none; }
.btn svg { width: 16px; height: 16px; stroke-width: 2.5; }

.preview-filters {
  display: flex;
  gap: 12px;
  align-items: center;
  margin-bottom: 16px;
  flex-wrap: wrap;
}

.table-container {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 12px;
  overflow: hidden;
  box-shadow: var(--shadow);
}

.table-wrapper { overflow-x: auto; max-height: 500px; }

table { width: 100%; border-collapse: collapse; min-width: 1100px; }

thead th {
  text-align: right;
  padding: 14px 12px;
  font-size: 12px;
  font-weight: 600;
  color: var(--text-muted);
  background: var(--bg-overlay);
  border-bottom: 1px solid var(--border-color);
  position: sticky;
  top: 0;
  z-index: 2;
  white-space: nowrap;
}

tbody td {
  padding: 12px 12px;
  font-size: 13px;
  color: var(--text-main);
  border-bottom: 1px solid var(--border-color);
  vertical-align: middle;
}

tbody tr:last-child td { border-bottom: none; }
tbody tr:hover td { background: var(--bg-overlay); }

.cell-code {
  font-family: monospace;
  font-size: 11px;
  color: var(--accent);
  background: rgba(139, 92, 246, 0.1);
  padding: 2px 6px;
  border-radius: 4px;
}

.cell-sub {
  display: block;
  font-size: 10px;
  color: var(--text-light);
  margin-top: 2px;
}

.tag {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 11px;
  font-weight: 600;
  margin-left: 4px;
}

.tag.new { background: rgba(16, 185, 129, 0.15); color: var(--success); }
.tag.patch { background: rgba(139, 92, 246, 0.15); color: var(--accent); }
.tag.locked { background: rgba(245, 158, 11, 0.15); color: var(--warn); }
.tag.danger-soft { background: rgba(244, 63, 94, 0.15); color: var(--danger); }
.tag.parallel { background: rgba(6, 182, 212, 0.15); color: var(--accent-2); }

.setup-num-input {
  width: 58px;
  padding: 5px 6px;
  text-align: center;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 6px;
  color: var(--text-main);
  font-family: monospace;
  font-size: 13px;
  font-weight: 700;
  outline: none;
  transition: all 0.2s ease;
}

.setup-num-input:focus {
  border-color: var(--accent);
  box-shadow: 0 0 0 2px rgba(139, 92, 246, 0.15);
}

.setup-parallel-btn {
  padding: 4px 10px;
  font-size: 11px;
  font-weight: 600;
  border-radius: 6px;
  background: var(--bg-main);
  border: 1px dashed var(--border-color);
  color: var(--text-muted);
  cursor: pointer;
  transition: all 0.15s ease;
  font-family: inherit;
  white-space: nowrap;
}

.setup-parallel-btn:hover {
  border-style: solid;
  border-color: var(--accent);
  color: var(--accent);
  background: var(--bg-overlay);
}

.setup-parallel-btn.has-value {
  border-style: solid;
  border-color: var(--accent-2);
  color: var(--accent-2);
  background: rgba(6, 182, 212, 0.08);
}

.action-btns { display: flex; gap: 6px; justify-content: flex-end; }

.btn-icon-small {
  background: transparent;
  border: 1px solid transparent;
  color: var(--text-muted);
  width: 28px;
  height: 28px;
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

.btn-icon-small svg { width: 14px; height: 14px; stroke-width: 2; }

.empty-state {
  padding: 40px 20px;
  text-align: center;
  color: var(--text-muted);
  font-size: 13px;
}

.progress-container {
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 16px;
  padding: 40px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 16px;
}

.progress-bar-wrap {
  width: 100%;
  max-width: 500px;
  height: 12px;
  background: var(--bg-overlay);
  border-radius: 6px;
  overflow: hidden;
  border: 1px solid var(--border-color);
}

.progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  background-size: 200% 100%;
  width: 0%;
  transition: width 0.3s ease;
  animation: shimmer 1.5s infinite;
}

@keyframes shimmer {
  0% { background-position: 100% 0; }
  100% { background-position: -100% 0; }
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
  max-width: 640px;
  box-shadow: 0 24px 64px rgba(0, 0, 0, 0.4);
  transform: translateY(20px) scale(0.95);
  transition: all 0.3s cubic-bezier(0.175, 0.885, 0.32, 1.275);
  display: flex;
  flex-direction: column;
  max-height: 90vh;
}

.modal.narrow { max-width: 440px; }
.modal.wide { max-width: 760px; }

.modal-overlay.open .modal { transform: translateY(0) scale(1); }

.modal-header {
  padding: 20px 24px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-shrink: 0;
}

.modal-title { font-size: 16px; font-weight: 700; }

.modal-title .sub {
  display: block;
  font-size: 11px;
  color: var(--text-light);
  margin-top: 2px;
}

.modal-close {
  background: transparent;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  transition: color 0.2s;
}

.modal-close:hover { color: var(--danger); }
.modal-close svg { width: 20px; height: 20px; }

.modal-body {
  padding: 24px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  overflow-y: auto;
}

.form-grid-2 {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.lock-box {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  cursor: pointer;
}

.lock-box input { width: 18px; height: 18px; accent-color: var(--accent); }
.lock-box span { font-size: 13px; font-weight: 600; color: var(--text-main); }

.lock-fields {
  display: none;
  padding: 16px;
  background: var(--bg-overlay);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  margin-top: -8px;
}

.lock-fields.show { display: block; }

.lock-inline-row {
  display: flex;
  gap: 8px;
  align-items: stretch;
}

.lock-inline-row .form-control { flex: 1; }

.lock-inline {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 10px 14px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 8px;
  font-size: 12px;
  font-weight: 600;
  color: var(--text-main);
  cursor: pointer;
  white-space: nowrap;
  flex-shrink: 0;
  user-select: none;
  transition: all 0.2s;
}

.lock-inline:hover { border-color: var(--accent); }

.lock-inline input[type="checkbox"] {
  width: 16px;
  height: 16px;
  accent-color: var(--accent);
  cursor: pointer;
}

.conflict-add-row {
  display: flex;
  gap: 8px;
  align-items: stretch;
}

.conflict-add-row .form-control:first-child { flex: 1; }
.conflict-add-row .form-control:nth-child(2) { max-width: 130px; }

.conflict-list-empty {
  font-size: 12px;
  color: var(--text-light);
  padding: 10px 12px;
  text-align: center;
  background: var(--bg-main);
  border: 1px dashed var(--border-color);
  border-radius: 8px;
}

.conflict-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  padding: 10px 12px;
  background: var(--bg-overlay);
  border: 1px solid var(--border-color);
  border-radius: 8px;
}

.conflict-row-info {
  display: flex;
  gap: 10px;
  align-items: center;
  flex-wrap: wrap;
  min-width: 0;
  flex: 1;
}

.conflict-row-course {
  font-size: 12px;
  font-weight: 600;
  color: var(--text-main);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.conflict-level-chip {
  display: inline-flex;
  align-items: center;
  padding: 2px 10px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 700;
  white-space: nowrap;
}

.conflict-level-1 { background: rgba(139, 92, 246, 0.15); color: var(--accent); }
.conflict-level-2 { background: rgba(245, 158, 11, 0.15); color: var(--warn); }
.conflict-level-3 { background: rgba(244, 63, 94, 0.15); color: var(--danger); }

.course-list-box {
  border: 1px solid var(--border-color);
  border-radius: 8px;
  max-height: 350px;
  overflow-y: auto;
  background: var(--bg-main);
}

.course-group-header {
  padding: 10px 16px;
  background: var(--bg-overlay);
  font-size: 12px;
  font-weight: 700;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border-color);
  position: sticky;
  top: 0;
  z-index: 1;
}

.course-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border-color);
  cursor: pointer;
  transition: background 0.15s;
}

.course-item:last-child { border-bottom: none; }
.course-item:hover { background: var(--bg-overlay); }
.course-item.selected { background: rgba(139, 92, 246, 0.15); border-right: 3px solid var(--accent); }

.course-item .ci-code { font-family: monospace; font-size: 11px; color: var(--accent); font-weight: 700; min-width: 80px; }
.course-item .ci-name { flex: 1; font-size: 13px; color: var(--text-main); }
.course-item .ci-meta { font-size: 11px; color: var(--text-light); }

.course-item input[type="checkbox"] {
  width: 16px;
  height: 16px;
  accent-color: var(--accent);
  cursor: pointer;
}

.modal-footer {
  padding: 16px 24px;
  border-top: 1px solid var(--border-color);
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  flex-shrink: 0;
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
  .form-grid-2 { grid-template-columns: 1fr; }
}

@media (max-width: 768px) {
  .topbar { padding: 0 16px; }
  .content-body { padding: 24px 16px; }
  .builder-row { flex-direction: column; align-items: stretch; }
  .panel { padding: 16px; }
  .lock-inline-row { flex-direction: column; align-items: stretch; }
  .lock-inline { justify-content: center; }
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
    <a class="nav-item active" data-page="Planning">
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
    <div class="topbar-title">برنامه‌ریزی و چیدمان</div>
    <div class="topbar-actions">
      <button class="icon-btn" id="themeToggle" title="تغییر تم">
        <svg id="themeIcon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="5"></circle><line x1="12" y1="1" x2="12" y2="3"></line><line x1="12" y1="21" x2="12" y2="23"></line><line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line><line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line><line x1="1" y1="12" x2="3" y2="12"></line><line x1="21" y1="12" x2="23" y2="12"></line><line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line><line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line></svg>
      </button>
    </div>
  </header>

  <main class="content-body">
    
    <div id="selectionPanel">
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M12 20h9"></path><path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"></path></svg>
            مرحله ۱: انتخاب رشته و ترم
          </div>
        </div>
        <div class="selection-grid">
          
          <div class="builder-box">
            <div class="builder-row">
              <div class="form-group">
                <label>انتخاب رشته</label>
                <select class="form-control" id="addMajorSelect">
                  <option value="">— انتخاب کنید —</option>
                </select>
              </div>
            </div>
            <div class="form-group">
              <label>ترم‌های موجود برای این رشته</label>
              <div class="term-chips" id="addTermChips">
                <div style="font-size: 12px; color: var(--text-light);">ابتدا یک رشته انتخاب کنید</div>
              </div>
            </div>
            <button class="btn btn-primary" id="addSelectionBtn" disabled>
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
              افزودن به برنامه
            </button>
          </div>

          <div class="builder-box">
            <div class="form-group">
              <label>انتخاب‌های فعال</label>
              <div class="active-selections" id="activeSelectionsList">
                <div class="empty-state" style="padding: 20px 0;">هیچ رشته‌ای انتخاب نشده است</div>
              </div>
            </div>
          </div>

        </div>

        <div class="builder-box" style="margin-top: 16px;">
          <div class="form-group">
            <label>دروس اختیاری — انتخاب دستی برای چیدمان</label>
            <div style="display: flex; gap: 8px; align-items: center; margin-bottom: 8px;">
              <input type="text" id="optionalSearch" class="form-control" placeholder="جستجو در کد یا نام درس اختیاری..." style="flex: 1;">
              <button class="btn btn-ghost" id="optionalClearBtn" type="button">پاک کردن انتخاب‌ها</button>
            </div>
            <div class="course-list-box" id="optionalCourseList" style="max-height: 220px;"></div>
            <div class="form-hint" id="optionalSummary">دروس اختیاری به‌طور خودکار انتخاب نمی‌شوند.</div>
          </div>
        </div>

        <div style="display: flex; justify-content: flex-end; margin-top: 16px;">
          <button class="btn btn-primary" id="previewBtn" style="padding: 12px 32px; font-size: 14px;">
            مشاهده و تنظیم ارائه‌ها
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>
          </button>
        </div>
      </div>
    </div>

    <div id="previewPanel" style="display: none;">
      <div class="panel">
        <div class="panel-header">
          <div class="panel-title">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path><polyline points="14 2 14 8 20 8"></polyline><line x1="16" y1="13" x2="8" y2="13"></line><line x1="16" y1="17" x2="8" y2="17"></line><polyline points="10 9 9 9 8 9"></polyline></svg>
            مرحله ۲: تنظیم ارائه‌ها
          </div>
          <div style="display: flex; gap: 10px; flex-wrap: wrap;">
            <button class="btn btn-ghost" id="backToSelectionBtn">بازگشت</button>
            <button class="btn btn-ghost" id="addOfferingBtn">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
              افزودن ارائه دستی
            </button>
            <button class="btn btn-ghost" id="saveSetupsBtn" title="ذخیره تنظیمات ارائه‌ها در سرور">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"></path><polyline points="17 21 17 13 7 13 7 21"></polyline><polyline points="7 3 7 8 15 8"></polyline></svg>
              ذخیره تنظیمات
            </button>
            <button class="btn btn-ghost" id="resetOverridesBtn">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="23 4 23 10 17 10"></polyline><path d="M20.49 15a9 9 0 1 1-2.12-9.36L23 10"></path></svg>
              بازنشانی
            </button>
            <button class="btn btn-primary" id="startBtn">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polygon points="5 3 19 12 5 21 5 3"></polygon></svg>
              شروع چیدمان
            </button>
          </div>
        </div>

        <div class="preview-filters">
          <div class="form-group" style="max-width: 220px;">
            <select class="form-control" id="previewMajorFilter">
              <option value="">همه رشته‌ها</option>
            </select>
          </div>
          <div class="form-group" style="max-width: 150px;">
            <select class="form-control" id="previewTermFilter">
              <option value="">همه ترم‌ها</option>
            </select>
          </div>
          <div class="form-group" style="max-width: 280px;">
            <input type="text" class="form-control" id="previewSearch" placeholder="جستجو در درس، استاد یا اتاق...">
          </div>
        </div>
        
        <div class="table-container">
          <div class="table-wrapper">
            <table>
              <thead>
                <tr>
                  <th>کد ارائه</th>
                  <th>درس</th>
                  <th>گروه</th>
                  <th>مدت</th>
                  <th>استاد</th>
                  <th>اتاق</th>
                  <th>وضعیت</th>
                  <th style="text-align: center;">تعداد ارائه</th>
                  <th style="text-align: center;">موازی با</th>
                  <th style="text-align: left;">عملیات</th>
                </tr>
              </thead>
              <tbody id="offeringsTableBody"></tbody>
            </table>
          </div>
        </div>
      </div>
    </div>

    <div id="progressPanel" style="display: none;">
      <div class="panel">
        <div class="progress-container">
          <div class="panel-title" style="font-size: 20px;">در حال چیدمان...</div>
          <div id="progressMessage" style="font-size: 14px; color: var(--text-muted);">آماده‌سازی...</div>
          <div class="progress-bar-wrap">
            <div class="progress-bar-fill" id="progressBarFill"></div>
          </div>
          <div style="font-family: monospace; font-size: 18px; font-weight: bold;" id="progressPercent">0%</div>
          <button class="btn btn-danger" id="cancelBtn" style="margin-top: 16px;">لغو چیدمان</button>
        </div>
      </div>
    </div>

    <div id="donePanel" style="display: none;">
      <div class="panel">
        <div class="progress-container">
          <div class="panel-title" style="font-size: 24px;" id="doneTitle">چیدمان با موفقیت انجام شد</div>
          <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; width: 100%; max-width: 640px; margin-top: 24px;" id="doneStats">
          </div>
          <div style="display: flex; gap: 12px; margin-top: 24px;">
            <button class="btn btn-primary" id="viewResultBtn">مشاهده برنامه هفتگی</button>
            <button class="btn btn-ghost" id="restartBtn">شروع مجدد</button>
          </div>
        </div>
      </div>
    </div>

  </main>
</div>

<div class="modal-overlay" id="editModal">
  <div class="modal wide">
    <div class="modal-header">
      <div class="modal-title">
        ویرایش ارائه
        <span class="sub" id="editSubtitle">—</span>
      </div>
      <button class="modal-close" id="editClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div class="form-group">
        <label>استاد</label>
        <input type="text" class="form-control" id="eProfSearch" placeholder="جستجوی استاد..." style="margin-bottom: 6px;">
        <div class="lock-inline-row">
          <select class="form-control" id="eProfessor"></select>
          <label class="lock-inline" title="قفل روی این استاد">
            <input type="checkbox" id="eLockProf">
            قفل
          </label>
        </div>
      </div>

      <div class="form-group">
        <label>اتاق</label>
        <input type="text" class="form-control" id="eRoomSearch" placeholder="جستجوی اتاق..." style="margin-bottom: 6px;">
        <div class="lock-inline-row">
          <select class="form-control" id="eRoom"></select>
          <label class="lock-inline" title="قفل روی این اتاق">
            <input type="checkbox" id="eLockRoom">
            قفل
          </label>
        </div>
      </div>

      <label class="lock-box" for="eLockSlot">
        <input type="checkbox" id="eLockSlot">
        <span>قفل کردن به زمان مشخص</span>
      </label>
      <div class="lock-fields" id="slotFields">
        <div class="form-grid-2">
          <div class="form-group">
            <label>روز</label>
            <select class="form-control" id="eDay">
              <option value="0">شنبه</option>
              <option value="1">یکشنبه</option>
              <option value="2">دوشنبه</option>
              <option value="3">سه‌شنبه</option>
              <option value="4">چهارشنبه</option>
              <option value="5">پنجشنبه</option>
            </select>
          </div>
          <div class="form-group">
            <label>ساعت شروع</label>
            <input type="time" class="form-control" id="eStart" step="1800" value="08:00">
          </div>
        </div>
      </div>

      <div class="form-group">
        <label>تداخل‌های دستی با دروس دیگر</label>
        <div id="manualConflictsList" class="active-selections" style="max-height: 200px;"></div>
        <input type="text" class="form-control" id="mcSearch" placeholder="جستجوی درس برای تداخل..." style="margin-bottom: 6px;">
        <div class="conflict-add-row" style="margin-top: 4px;">
          <select class="form-control" id="mcCourse"></select>
          <select class="form-control" id="mcLevel">
            <option value="1">سطح ۱</option>
            <option value="2">سطح ۲</option>
            <option value="3">سطح ۳</option>
          </select>
          <button class="btn btn-ghost" id="mcAdd" type="button">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="12" y1="5" x2="12" y2="19"></line><line x1="5" y1="12" x2="19" y2="12"></line></svg>
            افزودن
          </button>
        </div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="editCancel">انصراف</button>
      <button class="btn btn-primary" id="editSave">ذخیره تغییرات</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="addModal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title">
        افزودن ارائه دستی
        <span class="sub">یک درس را انتخاب کنید تا ارائه جدیدی برای آن ساخته شود</span>
      </div>
      <button class="modal-close" id="addClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div class="form-grid-2">
        <div class="form-group">
          <label>فیلتر رشته</label>
          <select class="form-control" id="addFilterMajor">
            <option value="">همه رشته‌ها</option>
          </select>
        </div>
        <div class="form-group">
          <label>فیلتر ترم</label>
          <select class="form-control" id="addFilterTerm">
            <option value="">همه ترم‌ها</option>
          </select>
        </div>
      </div>
      <div class="form-group" style="margin-top: 8px;">
        <input type="text" class="form-control" id="addSearch" placeholder="جستجو در کد یا نام درس...">
      </div>
      <div class="course-list-box" id="addCourseList"></div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="addCancel">انصراف</button>
      <button class="btn btn-primary" id="addSave" disabled>افزودن ارائه</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="parallelModal">
  <div class="modal wide">
    <div class="modal-header">
      <div class="modal-title">
        ادغام با دروس دیگر
        <span class="sub" id="parallelSubtitle">—</span>
      </div>
      <button class="modal-close" id="parallelClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div class="search-box" style="position: relative; width: 100%;">
        <svg style="position:absolute; right:12px; top:50%; transform:translateY(-50%); width:18px; height:18px; color:var(--text-light); pointer-events:none;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
        <input type="text" id="parallelSearch" placeholder="جستجوی درس..." style="width:100%; padding:10px 16px 10px 40px; background:var(--bg-main); border:1px solid var(--border-color); border-radius:8px; color:var(--text-main); font-size:13px; outline:none; font-family:inherit;">
      </div>
      <div style="font-size: 12px; color: var(--text-light); line-height: 1.7;">
        دروسی که انتخاب می‌کنید، هنگام چیدمان به‌صورت موازی با این درس در نظر گرفته می‌شوند (زمان مشترک ندارند).
      </div>
      <div class="course-list-box" id="parallelList" style="max-height: 400px;"></div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="parallelCancel">انصراف</button>
      <button class="btn btn-primary" id="parallelSave">تایید ادغام</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="confirmModal">
  <div class="modal narrow">
    <div class="modal-header">
      <div class="modal-title" id="confirmTitle">تأیید</div>
      <button class="modal-close" id="confirmClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <p style="font-size: 14px; line-height: 1.8; color: var(--text-muted);" id="confirmMessage"></p>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="confirmCancel">انصراف</button>
      <button class="btn btn-danger" id="confirmOk">تأیید</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
(function () {
  'use strict';

  const DAY_NAMES = ['شنبه','یکشنبه','دوشنبه','سه‌شنبه','چهارشنبه','پنجشنبه'];
  const PHASE_LABELS = {
    'idle': 'بی‌کار', 'init': 'آماده‌سازی',
    'search': 'جست‌وجوی چیدمان', 'improve': 'بهبود چیدمان',
    'evaluate': 'ارزیابی نهایی', 'fallback': 'اضطراری', 'done': 'پایان'
  };

  const state = {
    majors: [], courses: [], professors: [], rooms: [], roomTypes: [],
    majorsMap: {}, coursesMap: {}, professorsMap: {}, roomsMap: {}, roomTypesMap: {},
    courseProfessors: {}, roomsByType: {},
    selectedGroups: [],
    optionalSelected: new Set(),
    tempSelectedTerms: new Set(),
    offerings: [],
    aggregatedGroups: {},
    overrides: { add: [], remove: [], patch: {} },
    courseSetups: {},
    editingCode: null,
    editingConflicts: [],
    addSelectedCourse: null,
    parallelCourseCode: null,
    parallelSelected: new Set(),
    refreshTimer: null,
    running: false, pollTimer: null, pollFailCount: 0,
    lastResult: null, ovrCounter: 0
  };

  const el = {
    themeToggle: document.getElementById('themeToggle'), themeIcon: document.getElementById('themeIcon'),
    selectionPanel: document.getElementById('selectionPanel'), previewPanel: document.getElementById('previewPanel'),
    progressPanel: document.getElementById('progressPanel'), donePanel: document.getElementById('donePanel'),
    addMajorSelect: document.getElementById('addMajorSelect'), addTermChips: document.getElementById('addTermChips'),
    addSelectionBtn: document.getElementById('addSelectionBtn'), activeSelectionsList: document.getElementById('activeSelectionsList'),
    optionalSearch: document.getElementById('optionalSearch'),
    optionalClearBtn: document.getElementById('optionalClearBtn'),
    optionalCourseList: document.getElementById('optionalCourseList'),
    optionalSummary: document.getElementById('optionalSummary'),
    previewSearch: document.getElementById('previewSearch'),
    eProfSearch: document.getElementById('eProfSearch'),
    eRoomSearch: document.getElementById('eRoomSearch'),
    mcSearch: document.getElementById('mcSearch'),
    addSearch: document.getElementById('addSearch'),
    previewBtn: document.getElementById('previewBtn'),
    backToSelectionBtn: document.getElementById('backToSelectionBtn'), addOfferingBtn: document.getElementById('addOfferingBtn'),
    saveSetupsBtn: document.getElementById('saveSetupsBtn'),
    resetOverridesBtn: document.getElementById('resetOverridesBtn'), startBtn: document.getElementById('startBtn'),
    previewMajorFilter: document.getElementById('previewMajorFilter'), previewTermFilter: document.getElementById('previewTermFilter'),
    offeringsTableBody: document.getElementById('offeringsTableBody'),
    progressMessage: document.getElementById('progressMessage'), progressBarFill: document.getElementById('progressBarFill'),
    progressPercent: document.getElementById('progressPercent'), cancelBtn: document.getElementById('cancelBtn'),
    doneTitle: document.getElementById('doneTitle'), doneStats: document.getElementById('doneStats'),
    viewResultBtn: document.getElementById('viewResultBtn'), restartBtn: document.getElementById('restartBtn'),
    editModal: document.getElementById('editModal'), editSubtitle: document.getElementById('editSubtitle'),
    editClose: document.getElementById('editClose'), editCancel: document.getElementById('editCancel'), editSave: document.getElementById('editSave'),
    eProfessor: document.getElementById('eProfessor'), eRoom: document.getElementById('eRoom'),
    eLockProf: document.getElementById('eLockProf'), eLockRoom: document.getElementById('eLockRoom'), eLockSlot: document.getElementById('eLockSlot'),
    slotFields: document.getElementById('slotFields'),
    eDay: document.getElementById('eDay'), eStart: document.getElementById('eStart'),
    manualConflictsList: document.getElementById('manualConflictsList'),
    mcCourse: document.getElementById('mcCourse'), mcLevel: document.getElementById('mcLevel'), mcAdd: document.getElementById('mcAdd'),
    addModal: document.getElementById('addModal'), addClose: document.getElementById('addClose'), addCancel: document.getElementById('addCancel'),
    addSave: document.getElementById('addSave'), addFilterMajor: document.getElementById('addFilterMajor'),
    addFilterTerm: document.getElementById('addFilterTerm'), addCourseList: document.getElementById('addCourseList'),
    parallelModal: document.getElementById('parallelModal'),
    parallelSubtitle: document.getElementById('parallelSubtitle'),
    parallelClose: document.getElementById('parallelClose'),
    parallelCancel: document.getElementById('parallelCancel'),
    parallelSave: document.getElementById('parallelSave'),
    parallelSearch: document.getElementById('parallelSearch'),
    parallelList: document.getElementById('parallelList'),
    confirmModal: document.getElementById('confirmModal'), confirmTitle: document.getElementById('confirmTitle'),
    confirmMessage: document.getElementById('confirmMessage'), confirmClose: document.getElementById('confirmClose'),
    confirmCancel: document.getElementById('confirmCancel'), confirmOk: document.getElementById('confirmOk'),
    toast: document.getElementById('toast')
  };

  let toastTimer = null, confirmResolver = null;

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
    if (!res || !res.ok) throw new Error(res && res.error ? res.error : 'Unknown error');
    return res;
  }

  function escapeHtml(s) {
    return String(s == null ? '' : s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;').replace(/'/g, '&#39;');
  }

  async function navigate(page) {
    const a = api();
    if (a) await a.navigate(page);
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

  function showPanel(panel) {
    el.selectionPanel.style.display = panel === 'selection' ? 'block' : 'none';
    el.previewPanel.style.display = panel === 'preview' ? 'block' : 'none';
    el.progressPanel.style.display = panel === 'progress' ? 'block' : 'none';
    el.donePanel.style.display = panel === 'done' ? 'block' : 'none';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  async function loadReferenceData() {
    try {
      const [majors, courses, professors, rooms, roomTypes] = await Promise.all([
        call('majors.list', {}), call('courses.list', {}), call('professors.list', {}),
        call('rooms.list', {}), call('room_types.list', {})
      ]);
      state.majors = majors.items || [];
      state.courses = courses.items || [];
      state.professors = professors.items || [];
      state.rooms = rooms.items || [];
      state.roomTypes = roomTypes.items || [];

      state.majorsMap = {}; state.majors.forEach(m => state.majorsMap[m.code] = m);
      state.coursesMap = {}; state.courses.forEach(c => state.coursesMap[c.code] = c);
      state.professorsMap = {}; state.professors.forEach(p => state.professorsMap[p.code] = p);
      state.roomsMap = {}; state.rooms.forEach(r => state.roomsMap[r.code] = r);
      state.roomTypesMap = {}; state.roomTypes.forEach(rt => state.roomTypesMap[rt.code] = rt);

      state.courseProfessors = {};
      state.professors.forEach(p => {
        (p.course_codes || []).forEach(cc => {
          if (!state.courseProfessors[cc]) state.courseProfessors[cc] = [];
          state.courseProfessors[cc].push(p.code);
        });
      });

      state.roomsByType = {};
      state.rooms.forEach(r => {
        if (r.room_type_code) {
          if (!state.roomsByType[r.room_type_code]) state.roomsByType[r.room_type_code] = [];
          state.roomsByType[r.room_type_code].push(r.code);
        }
      });

      let mOpts = '<option value="">— انتخاب کنید —</option>';
      state.majors.forEach(m => {
        mOpts += `<option value="${escapeHtml(m.code)}">${escapeHtml(m.code)} — ${escapeHtml(m.name)}</option>`;
      });
      el.addMajorSelect.innerHTML = mOpts;

      let fmOpts = '<option value="">همه رشته‌ها</option>';
      state.majors.forEach(m => {
        fmOpts += `<option value="${escapeHtml(m.code)}">${escapeHtml(m.code)} — ${escapeHtml(m.name)}</option>`;
      });
      el.addFilterMajor.innerHTML = fmOpts;

      renderOptionalCourses();

    } catch (e) {
      showToast('خطا در بارگذاری اطلاعات پایه', 'error');
    }
  }

  el.addMajorSelect.addEventListener('change', function() {
    const mc = this.value;
    state.tempSelectedTerms.clear();
    el.addTermChips.innerHTML = '';
    el.addSelectionBtn.disabled = true;

    if (!mc) {
      el.addTermChips.innerHTML = '<div style="font-size: 12px; color: var(--text-light);">ابتدا یک رشته انتخاب کنید</div>';
      return;
    }

    const m = state.majorsMap[mc];
    const tc = parseInt(m.term_count, 10) || 0;

    if (tc === 0) {
      el.addTermChips.innerHTML = '<div style="font-size: 12px; color: var(--warn);">تعداد ترم برای این رشته تعریف نشده است</div>';
      return;
    }

    for (let i = 1; i <= tc; i++) {
      const chip = document.createElement('label');
      chip.className = 'term-chip';
      chip.innerHTML = `<input type="checkbox" value="${i}"><span>ترم ${i}</span>`;
      
      chip.querySelector('input').addEventListener('change', function() {
        if (this.checked) {
          state.tempSelectedTerms.add(i);
          chip.classList.add('active');
        } else {
          state.tempSelectedTerms.delete(i);
          chip.classList.remove('active');
        }
        el.addSelectionBtn.disabled = state.tempSelectedTerms.size === 0;
      });
      
      el.addTermChips.appendChild(chip);
    }
  });

  el.addSelectionBtn.addEventListener('click', function() {
    const mc = el.addMajorSelect.value;
    if (!mc || state.tempSelectedTerms.size === 0) return;

    const terms = Array.from(state.tempSelectedTerms).sort((a,b) => a-b);
    
    terms.forEach(t => {
      const exists = state.selectedGroups.some(g => g.major_code === mc && g.term === t);
      if (!exists) state.selectedGroups.push({ major_code: mc, term: t });
    });

    state.tempSelectedTerms.clear();
    el.addTermChips.querySelectorAll('input').forEach(cb => cb.checked = false);
    el.addTermChips.querySelectorAll('.term-chip').forEach(c => c.classList.remove('active'));
    el.addSelectionBtn.disabled = true;

    renderActiveSelections();
    updatePreviewFilters();
    renderOptionalCourses();
  });

  function renderActiveSelections() {
    if (state.selectedGroups.length === 0) {
      el.activeSelectionsList.innerHTML = '<div class="empty-state" style="padding: 20px 0;">هیچ رشته‌ای انتخاب نشده است</div>';
      return;
    }

    const grouped = {};
    state.selectedGroups.forEach(g => {
      if (!grouped[g.major_code]) grouped[g.major_code] = [];
      grouped[g.major_code].push(g.term);
    });

    let html = '';
    Object.keys(grouped).sort().forEach(mc => {
      const m = state.majorsMap[mc];
      const mName = m ? m.name : mc;
      const terms = grouped[mc].sort((a,b) => a-b);
      
      let termChips = terms.map(t => `
        <span class="active-term-chip">
          ترم ${t}
          <button class="remove-term-btn" data-major="${escapeHtml(mc)}" data-term="${t}" title="حذف ترم">&times;</button>
        </span>
      `).join('');

      html += `
        <div class="selection-item">
          <div class="name">${escapeHtml(mName)}</div>
          <div class="selection-terms-list">${termChips}</div>
        </div>
      `;
    });
    el.activeSelectionsList.innerHTML = html;
  }

  el.activeSelectionsList.addEventListener('click', function(e) {
    const btn = e.target.closest('.remove-term-btn');
    if (!btn) return;
    const mc = btn.getAttribute('data-major');
    const term = parseInt(btn.getAttribute('data-term'), 10);
    
    state.selectedGroups = state.selectedGroups.filter(g => !(g.major_code === mc && g.term === term));
    renderActiveSelections();
    updatePreviewFilters();
    renderOptionalCourses();
  });

  function updatePreviewFilters() {
    const majors = [...new Set(state.selectedGroups.map(g => g.major_code))];
    let mOpts = '<option value="">همه رشته‌ها</option>';
    majors.forEach(mc => {
      const m = state.majorsMap[mc];
      mOpts += `<option value="${escapeHtml(mc)}">${escapeHtml(m ? m.name : mc)}</option>`;
    });
    el.previewMajorFilter.innerHTML = mOpts;

    const terms = [...new Set(state.selectedGroups.map(g => g.term))].sort((a,b)=>a-b);
    let tOpts = '<option value="">همه ترم‌ها</option>';
    terms.forEach(t => {
      tOpts += `<option value="${t}">ترم ${t}</option>`;
    });
    el.previewTermFilter.innerHTML = tOpts;
  }

  function isOptionalCourse(course) {
    return course.is_optional === true || Number(course.is_optional) === 1 || String(course.is_optional) === '1';
  }

  function optionalCoursesForSelection() {
    const q = (el.optionalSearch.value || '').trim().toLowerCase();
    const majors = new Set(state.selectedGroups.map(g => g.major_code));
    const terms = new Set(state.selectedGroups.map(g => Number(g.term)));
    return state.courses.filter(c => {
      if (!isOptionalCourse(c)) return false;
      if (majors.size && !majors.has(c.major_code)) return false;
      if (terms.size && !terms.has(Number(c.term))) return false;
      if (!q) return true;
      const m = state.majorsMap[c.major_code];
      const hay = [c.code, c.name, c.major_code, m ? m.name : '', String(c.term)].join(' ').toLowerCase();
      return hay.includes(q);
    });
  }

  function updateOptionalSummary() {
    if (!el.optionalSummary) return;
    const count = state.optionalSelected.size;
    el.optionalSummary.textContent = count
      ? `${count} درس اختیاری برای چیدمان انتخاب شده است`
      : 'دروس اختیاری به‌طور خودکار انتخاب نمی‌شوند؛ برای ارائه آن‌ها را انتخاب کنید.';
  }

  function renderOptionalCourses() {
    if (!el.optionalCourseList) return;
    if (state.selectedGroups.length === 0) {
      el.optionalCourseList.innerHTML = '<div style="padding:16px; text-align:center; color:var(--text-muted); font-size:12px;">ابتدا رشته و ترم را انتخاب کنید</div>';
      updateOptionalSummary();
      return;
    }
    const items = optionalCoursesForSelection().slice().sort((a, b) => a.code.localeCompare(b.code));
    if (items.length === 0) {
      el.optionalCourseList.innerHTML = '<div style="padding:16px; text-align:center; color:var(--text-muted); font-size:12px;">درس اختیاری مطابق جستجو یافت نشد</div>';
      updateOptionalSummary();
      return;
    }
    el.optionalCourseList.innerHTML = items.map(c => {
      const m = state.majorsMap[c.major_code];
      const checked = state.optionalSelected.has(c.code) ? 'checked' : '';
      return `
        <label class="course-item">
          <input type="checkbox" value="${escapeHtml(c.code)}" ${checked}>
          <span class="ci-code">${escapeHtml(c.code)}</span>
          <span class="ci-name">${escapeHtml(c.name)}</span>
          <span class="ci-meta">${escapeHtml(m ? m.name : c.major_code)} - ترم ${c.term}</span>
        </label>
      `;
    }).join('');
    updateOptionalSummary();
  }

  async function refreshPreview() {
    const uniqueMajors = [...new Set(state.selectedGroups.map(g => g.major_code))];
    const uniqueTerms = [...new Set(state.selectedGroups.map(g => g.term))];
    
    const res = await call('schedule.preview', {
      majors: uniqueMajors,
      terms: uniqueTerms,
      overrides: state.overrides,
      course_setups: state.courseSetups,
      optional_courses: Array.from(state.optionalSelected)
    });
    let rawOfferings = res.offerings || [];
    
    state.offerings = rawOfferings.filter(o => 
      state.selectedGroups.some(g => g.major_code === o.major_code && g.term === o.term)
    );

    renderOfferings();
  }

  el.previewBtn.addEventListener('click', async function() {
    if (state.selectedGroups.length === 0) return showToast('حداقل یک رشته و ترم انتخاب کنید', 'error');
    
    this.disabled = true;
    this.textContent = 'در حال بارگذاری...';

    try {
      await refreshPreview();
      showPanel('preview');
    } catch (e) {
      showToast(e.message || 'خطا در دریافت پیش‌نمایش', 'error');
    } finally {
      this.disabled = false;
      this.innerHTML = 'مشاهده و تنظیم ارائه‌ها <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="9 18 15 12 9 6"></polyline></svg>';
    }
  });

  el.backToSelectionBtn.addEventListener('click', () => showPanel('selection'));

  el.previewMajorFilter.addEventListener('change', renderOfferings);
  el.previewTermFilter.addEventListener('change', renderOfferings);

  function debouncedRefresh() {
    if (state.refreshTimer) clearTimeout(state.refreshTimer);
    state.refreshTimer = setTimeout(async () => {
      try {
        await refreshPreview();
      } catch (e) {
        showToast(e.message || 'خطا در بازخوانی', 'error');
      }
    }, 500);
  }

  function aggregateByCourse(offerings) {
    const map = new Map();
    offerings.forEach(o => {
      if (!map.has(o.course_code)) {
        map.set(o.course_code, { rep: o, all: [o] });
      } else {
        map.get(o.course_code).all.push(o);
      }
    });
    return Array.from(map.values());
  }

  function getSetup(courseCode) {
    if (!state.courseSetups[courseCode]) {
      state.courseSetups[courseCode] = { num_offerings: 1, parallel_with: [] };
    }
    return state.courseSetups[courseCode];
  }

  function renderOfferings() {
    const fm = el.previewMajorFilter.value;
    const ft = el.previewTermFilter.value;
    const q = (el.previewSearch ? el.previewSearch.value : '').trim().toLowerCase();

    const filtered = state.offerings.filter(o => {
      if (fm && o.major_code !== fm) return false;
      if (ft && String(o.term) !== ft) return false;
      if (!q) return true;
      const m = state.majorsMap[o.major_code];
      const professor = state.professorsMap[o.professor_code];
      const hay = [
        o.code, o.course_code, o.course_name, o.major_code,
        m ? m.name : '', String(o.term), o.professor_code || '',
        professor ? professor.name : '', o.room_code || '', o.room_type_code || ''
      ].join(' ').toLowerCase();
      return hay.includes(q);
    });

    if (filtered.length === 0) {
      el.offeringsTableBody.innerHTML = '<tr><td colspan="10"><div class="empty-state">هیچ درسی با فیلتر فعلی یافت نشد</div></td></tr>';
      state.aggregatedGroups = {};
      return;
    }

    const aggregated = aggregateByCourse(filtered);
    state.aggregatedGroups = {};
    aggregated.forEach(ag => {
      state.aggregatedGroups[ag.rep.course_code] = ag;
    });

    el.offeringsTableBody.innerHTML = aggregated.map(({ rep: o }) => {
      const m = state.majorsMap[o.major_code];
      const mName = m ? m.name : o.major_code;
      const group = `${escapeHtml(mName)} <span class="cell-code" style="margin-right:4px;">${escapeHtml(o.major_code)}</span> - ترم ${o.term}`;
      
      const session = parseInt(o.session_minutes, 10) || 0;
      const dur = session > 0 ? `${session} دقیقه` : '⚠ تعریف نشده';
      
      const p = state.professorsMap[o.professor_code];
      const profText = p ? p.name : (o.professor_code || 'خودکار');
      
      const r = state.roomsMap[o.room_code];
      const roomText = r ? r.code : (o.room_code || 'خودکار');
      
      let tags = '';
      if (o.lock_slot) tags += '<span class="tag locked" title="زمان قفل شده است">زمان</span>';
      if (o.lock_professor) tags += '<span class="tag locked" title="استاد قفل شده است">استاد</span>';
      if (o.lock_room) tags += '<span class="tag locked" title="اتاق قفل شده است">اتاق</span>';
      if (o.requires_room || !o.room_code) tags += '<span class="tag danger-soft" title="اتاق مشخص ندارد">بدون اتاق</span>';
      if (o.requires_professor || !o.professor_code) tags += '<span class="tag danger-soft" title="استاد مشخص ندارد">بدون استاد</span>';
      if (o.manual_conflicts && o.manual_conflicts.length > 0) {
        tags += `<span class="tag patch" title="تداخل‌های دستی">${o.manual_conflicts.length} تداخل</span>`;
      }
      if (!tags) tags = '<span style="color:var(--text-light);font-size:11px;">—</span>';

      const setup = getSetup(o.course_code);
      const numOfferings = Math.max(1, Math.min(10, parseInt(setup.num_offerings, 10) || 1));
      const parallelWith = Array.isArray(setup.parallel_with) ? setup.parallel_with : [];
      const parallelHasValue = parallelWith.length > 0;
      const parallelText = parallelHasValue ? `${parallelWith.length} مورد` : 'انتخاب...';
      const parallelTitle = parallelHasValue ? parallelWith.join(', ') : '';

      return `
        <tr>
          <td><span class="cell-code">${escapeHtml(o.code)}</span></td>
          <td>
            <span style="font-weight:600;">${escapeHtml(o.course_name)}</span>
            <span class="cell-sub">${escapeHtml(o.course_code)}</span>
          </td>
          <td>${group}</td>
          <td style="font-family:monospace; text-align:center;">${dur}</td>
          <td>${escapeHtml(profText)}</td>
          <td>${escapeHtml(roomText)}</td>
          <td style="text-align:center;">${tags}</td>
          <td style="text-align:center;">
            <input type="number" class="setup-num-input" min="1" max="10" value="${numOfferings}" data-course-code="${escapeHtml(o.course_code)}" title="تعداد ارائه برای این درس">
          </td>
          <td style="text-align:center;">
            <button class="setup-parallel-btn ${parallelHasValue ? 'has-value' : ''}" data-course-code="${escapeHtml(o.course_code)}" title="${escapeHtml(parallelTitle)}">${parallelText}</button>
          </td>
          <td>
            <div class="action-btns">
              <button class="btn-icon-small" data-action="edit" data-code="${escapeHtml(o.code)}" title="ویرایش">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path></svg>
              </button>
              <button class="btn-icon-small danger" data-action="remove" data-code="${escapeHtml(o.code)}" title="حذف">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path><line x1="10" y1="11" x2="10" y2="17"></line><line x1="14" y1="11" x2="14" y2="17"></line></svg>
              </button>
            </div>
          </td>
        </tr>
      `;
    }).join('');
  }

  el.offeringsTableBody.addEventListener('change', function(e) {
    const input = e.target.closest('.setup-num-input');
    if (!input) return;
    const cc = input.getAttribute('data-course-code');
    let v = parseInt(input.value, 10);
    if (!Number.isFinite(v) || v < 1) v = 1;
    if (v > 10) v = 10;
    input.value = v;
    const setup = getSetup(cc);
    setup.num_offerings = v;
    state.courseSetups[cc] = setup;
    debouncedRefresh();
  });

  el.offeringsTableBody.addEventListener('click', async function(e) {
    const numIn = e.target.closest('.setup-num-input');
    if (numIn) return;

    const pBtn = e.target.closest('.setup-parallel-btn');
    if (pBtn) {
      openParallelModal(pBtn.getAttribute('data-course-code'));
      return;
    }

    const btn = e.target.closest('button[data-action]');
    if (!btn) return;
    const action = btn.getAttribute('data-action');
    const code = btn.getAttribute('data-code');

    if (action === 'edit') {
      const o = state.offerings.find(x => x.code === code);
      if (o) openEditModal(o);
    } else if (action === 'remove') {
      const o = state.offerings.find(x => x.code === code);
      if (!o) return;
      const ag = state.aggregatedGroups[o.course_code];
      const codes = ag ? ag.all.map(x => x.code) : [code];
      const ok = await askConfirm('حذف ارائه', `آیا از حذف ارائه «${o.course_name}» مطمئن هستید؟`, 'حذف');
      if (!ok) return;
      
      codes.forEach(c => {
        const isAdded = state.overrides.add.some(a => a.code === c);
        if (isAdded) {
          state.overrides.add = state.overrides.add.filter(a => a.code !== c);
          delete state.overrides.patch[c];
        } else {
          if (!state.overrides.remove.includes(c)) state.overrides.remove.push(c);
        }
      });
      el.previewBtn.click();
    }
  });

  function openParallelModal(courseCode) {
    state.parallelCourseCode = courseCode;
    const setup = getSetup(courseCode);
    state.parallelSelected = new Set(setup.parallel_with || []);
    
    const course = state.coursesMap[courseCode];
    const courseName = course ? course.name : courseCode;
    el.parallelSubtitle.textContent = `${courseName} (${courseCode})`;
    el.parallelSearch.value = '';
    renderParallelList();
    el.parallelModal.classList.add('open');
  }

  function renderParallelList() {
    const q = el.parallelSearch.value.trim().toLowerCase();
    
    const seen = new Set();
    const uniqueCourses = [];
    state.offerings.forEach(o => {
      if (o.course_code === state.parallelCourseCode) return;
      if (seen.has(o.course_code)) return;
      seen.add(o.course_code);
      uniqueCourses.push(o);
    });
    
    const filtered = q ? uniqueCourses.filter(o => 
      String(o.course_code).toLowerCase().includes(q) || 
      String(o.course_name).toLowerCase().includes(q)
    ) : uniqueCourses;
    
    if (filtered.length === 0) {
      el.parallelList.innerHTML = '<div style="padding: 30px; text-align: center; color: var(--text-muted); font-size: 13px;">درسی برای انتخاب یافت نشد</div>';
      return;
    }
    
    const groups = {};
    filtered.forEach(o => {
      const key = `${o.major_code}|${o.term}`;
      if (!groups[key]) groups[key] = [];
      groups[key].push(o);
    });
    
    let html = '';
    Object.keys(groups).sort((a, b) => {
      const [ma, ta] = a.split('|');
      const [mb, tb] = b.split('|');
      if (ma !== mb) return ma.localeCompare(mb);
      return parseInt(ta, 10) - parseInt(tb, 10);
    }).forEach(key => {
      const [major, term] = key.split('|');
      const m = state.majorsMap[major];
      const mName = m ? m.name : major;
      html += `<div class="course-group-header">${escapeHtml(mName)} — ترم ${term}</div>`;
      groups[key].sort((a, b) => a.course_code.localeCompare(b.course_code)).forEach(o => {
        const checked = state.parallelSelected.has(o.course_code) ? 'checked' : '';
        html += `
          <label class="course-item">
            <input type="checkbox" value="${escapeHtml(o.course_code)}" ${checked}>
            <span class="ci-code">${escapeHtml(o.course_code)}</span>
            <span class="ci-name">${escapeHtml(o.course_name)}</span>
          </label>
        `;
      });
    });
    el.parallelList.innerHTML = html;
  }

  el.parallelSearch.addEventListener('input', renderParallelList);

  el.parallelList.addEventListener('change', (e) => {
    if (e.target.matches('input[type="checkbox"]')) {
      const cc = e.target.value;
      if (e.target.checked) state.parallelSelected.add(cc);
      else state.parallelSelected.delete(cc);
    }
  });

  el.parallelClose.addEventListener('click', () => el.parallelModal.classList.remove('open'));
  el.parallelCancel.addEventListener('click', () => el.parallelModal.classList.remove('open'));

  el.parallelSave.addEventListener('click', () => {
    if (!state.parallelCourseCode) return;
    const setup = getSetup(state.parallelCourseCode);
    setup.parallel_with = Array.from(state.parallelSelected);
    state.courseSetups[state.parallelCourseCode] = setup;
    el.parallelModal.classList.remove('open');
    renderOfferings();
    debouncedRefresh();
    showToast('تنظیمات ادغام به‌روزرسانی شد', 'success');
  });

  function openEditModal(o) {
    state.editingCode = o.code;
    state.editingConflicts = (o.manual_conflicts || []).map(c => ({
      with_course_code: c.with || c.with_course_code,
      level: c.level
    }));

    el.editSubtitle.textContent = o.course_name + ' (' + o.code + ')';
    el.eProfSearch.value = '';
    el.eRoomSearch.value = '';
    el.mcSearch.value = '';

    const profs = state.courseProfessors[o.course_code] || [];
    let pOpts = '<option value="">— خودکار —</option>';
    profs.forEach(pc => {
      const p = state.professorsMap[pc];
      if (!p) return;
      const sel = o.professor_code === pc ? 'selected' : '';
      pOpts += `<option value="${escapeHtml(pc)}" ${sel}>${escapeHtml(p.name)} (${escapeHtml(pc)})</option>`;
    });
    el.eProfessor.innerHTML = pOpts;
    el.eLockProf.checked = !!o.lock_professor;

    const rooms = o.room_type_code ? (state.roomsByType[o.room_type_code] || []) : state.rooms.map(r => r.code);
    let rOpts = '<option value="">— خودکار —</option>';
    rooms.forEach(rc => {
      const r = state.roomsMap[rc];
      if (!r) return;
      const sel = o.room_code === rc ? 'selected' : '';
      rOpts += `<option value="${escapeHtml(rc)}" ${sel}>${escapeHtml(rc)}</option>`;
    });
    el.eRoom.innerHTML = rOpts;
    el.eLockRoom.checked = !!o.lock_room;

    el.eLockSlot.checked = !!o.lock_slot;
    el.slotFields.classList.toggle('show', !!o.lock_slot);
    if (o.slot) {
      el.eDay.value = String(o.slot.day);
      el.eStart.value = o.slot.start;
    } else {
      el.eDay.value = '0';
      el.eStart.value = '08:00';
    }

    renderConflictCourseOptions(o);
    renderManualConflicts();

    el.editModal.classList.add('open');
  }

  el.editClose.addEventListener('click', () => el.editModal.classList.remove('open'));
  el.editCancel.addEventListener('click', () => el.editModal.classList.remove('open'));
  el.eLockSlot.addEventListener('change', function() {
    el.slotFields.classList.toggle('show', this.checked);
  });

  el.editSave.addEventListener('click', function() {
    if (!state.editingCode) return;
    const o = state.offerings.find(x => x.code === state.editingCode);
    if (!o) return;

    const prof = el.eProfessor.value;
    const room = el.eRoom.value;
    const lockProf = el.eLockProf.checked;
    const lockRoom = el.eLockRoom.checked;
    const lockSlot = el.eLockSlot.checked;

    const patch = {
      professor_code: prof || '',
      room_code: room || '',
      lock_professor: lockProf,
      lock_room: lockRoom,
      lock_slot: lockSlot,
      slot: null,
      manual_conflicts: state.editingConflicts.map(c => ({
        with: c.with_course_code,
        level: c.level
      }))
    };

    if (lockSlot) {
      const sParts = el.eStart.value.split(':');
      const sMin = parseInt(sParts[0], 10) * 60 + parseInt(sParts[1], 10);
      const sm = parseInt(o.session_minutes, 10) || 0;
      if (sm <= 0) {
        showToast('مدت جلسه معتبر نیست', 'error');
        return;
      }
      const eMin = sMin + sm;
      if (eMin > 1320) {
        showToast('پایان از ۲۲:۰۰ فراتر می‌رود', 'error');
        return;
      }
      patch.slot = { day: parseInt(el.eDay.value, 10), start_min: sMin, end_min: eMin };
    }

    state.overrides.patch[state.editingCode] = patch;
    el.editModal.classList.remove('open');
    el.previewBtn.click();
  });

  function renderConflictCourseOptions(offering) {
    const currentCourseCode = offering.course_code;
    const q = (el.mcSearch ? el.mcSearch.value : '').trim().toLowerCase();
    const selectedCode = el.mcCourse.value;
    const grouped = {};
    state.courses.forEach(c => {
      if (c.code === currentCourseCode) return;
      if (q) {
        const m = state.majorsMap[c.major_code];
        const hay = [c.code, c.name, c.major_code, m ? m.name : '', String(c.term)].join(' ').toLowerCase();
        if (!hay.includes(q)) return;
      }
      const key = `${c.major_code}|${c.term}`;
      if (!grouped[key]) grouped[key] = [];
      grouped[key].push(c);
    });

    let opts = '<option value="">— انتخاب درس برای تداخل —</option>';
    const keys = Object.keys(grouped).sort((a, b) => {
      const [ma, ta] = a.split('|');
      const [mb, tb] = b.split('|');
      if (ma !== mb) return ma.localeCompare(mb);
      return parseInt(ta, 10) - parseInt(tb, 10);
    });

    if (keys.length === 0) {
      opts += '<option value="" disabled>درسی برای انتخاب وجود ندارد</option>';
    }

    keys.forEach(key => {
      const [major, term] = key.split('|');
      const m = state.majorsMap[major];
      const mName = m ? m.name : major;
      opts += `<optgroup label="${escapeHtml(mName)} — ترم ${term}">`;
      grouped[key]
        .sort((a, b) => a.code.localeCompare(b.code))
        .forEach(c => {
          opts += `<option value="${escapeHtml(c.code)}">${escapeHtml(c.code)} — ${escapeHtml(c.name)}</option>`;
        });
      opts += '</optgroup>';
    });

    el.mcCourse.innerHTML = opts;
    if (selectedCode) {
      const stillThere = Array.from(el.mcCourse.options).some(o => o.value === selectedCode);
      el.mcCourse.value = stillThere ? selectedCode : '';
    }
  }

  function renderManualConflicts() {
    if (state.editingConflicts.length === 0) {
      el.manualConflictsList.innerHTML = '<div class="conflict-list-empty">تداخل دستی تعریف نشده است</div>';
      return;
    }

    el.manualConflictsList.innerHTML = state.editingConflicts.map((c, idx) => {
      const course = state.coursesMap[c.with_course_code];
      const courseName = course ? course.name : '—';
      const courseCode = c.with_course_code;
      const levelClass = `conflict-level-${c.level}`;
      const levelLabel = c.level === 1 ? 'سطح ۱ (کم)' : c.level === 2 ? 'سطح ۲ (متوسط)' : 'سطح ۳ (سخت)';
      return `
        <div class="conflict-row">
          <div class="conflict-row-info">
            <span class="cell-code">${escapeHtml(courseCode)}</span>
            <span class="conflict-row-course">${escapeHtml(courseName)}</span>
            <span class="conflict-level-chip ${levelClass}">${levelLabel}</span>
          </div>
          <button class="btn-icon-small danger" data-conflict-idx="${idx}" title="حذف این تداخل">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6"></path></svg>
          </button>
        </div>
      `;
    }).join('');
  }

  el.manualConflictsList.addEventListener('click', function(e) {
    const btn = e.target.closest('[data-conflict-idx]');
    if (!btn) return;
    const idx = parseInt(btn.getAttribute('data-conflict-idx'), 10);
    if (isNaN(idx) || idx < 0 || idx >= state.editingConflicts.length) return;
    state.editingConflicts.splice(idx, 1);
    renderManualConflicts();
  });

  el.mcAdd.addEventListener('click', function() {
    const code = el.mcCourse.value;
    const level = parseInt(el.mcLevel.value, 10) || 1;
    if (!code) {
      showToast('یک درس برای تداخل انتخاب کنید', 'error');
      return;
    }
    const existingIdx = state.editingConflicts.findIndex(c => c.with_course_code === code);
    if (existingIdx >= 0) {
      state.editingConflicts[existingIdx].level = level;
    } else {
      state.editingConflicts.push({ with_course_code: code, level: level });
    }
    el.mcCourse.value = '';
    el.mcLevel.value = '1';
    renderManualConflicts();
  });

  el.resetOverridesBtn.addEventListener('click', async function() {
    if (!state.overrides.add.length && !state.overrides.remove.length && !Object.keys(state.overrides.patch).length) {
      return showToast('تغییری برای بازنشانی وجود ندارد', 'error');
    }
    const ok = await askConfirm('بازنشانی', 'تمام تغییرات دستی (شامل قفل‌ها، تداخل‌های دستی و ارائه‌های اضافه) لغو می‌شوند. ادامه می‌دهید؟', 'بازنشانی');
    if (!ok) return;
    state.overrides = { add: [], remove: [], patch: {} };
    el.previewBtn.click();
  });

  el.saveSetupsBtn.addEventListener('click', async function() {
    const items = [];
    Object.keys(state.courseSetups).forEach(cc => {
      const s = state.courseSetups[cc];
      items.push({
        course_code: cc,
        num_offerings: Math.max(1, parseInt(s.num_offerings, 10) || 1),
        parallel_with: Array.isArray(s.parallel_with) ? s.parallel_with : []
      });
    });
    if (items.length === 0) return showToast('تنظیماتی برای ذخیره وجود ندارد', 'error');
    
    this.disabled = true;
    const oldHtml = this.innerHTML;
    this.innerHTML = 'در حال ذخیره...';
    try {
      await call('course_setups.replace', { items });
      showToast('تنظیمات ذخیره شد', 'success');
    } catch (e) {
      showToast(e.message || 'خطا در ذخیره تنظیمات', 'error');
    } finally {
      this.disabled = false;
      this.innerHTML = oldHtml;
    }
  });

  el.addOfferingBtn.addEventListener('click', function() {
    state.addSelectedCourse = null;
    el.addSave.disabled = true;
    el.addFilterMajor.value = '';
    el.addSearch.value = '';
    populateAddTerms('');
    renderAddCourses();
    el.addModal.classList.add('open');
  });

  el.addClose.addEventListener('click', () => el.addModal.classList.remove('open'));
  el.addCancel.addEventListener('click', () => el.addModal.classList.remove('open'));

  function populateAddTerms(majorCode) {
    let max = 0;
    if (majorCode) {
      const m = state.majorsMap[majorCode];
      max = m ? (parseInt(m.term_count, 10) || 0) : 0;
    } else {
      state.majors.forEach(m => {
        const tc = parseInt(m.term_count, 10) || 0;
        if (tc > max) max = tc;
      });
    }
    if (max === 0) max = 12;

    let opts = '<option value="">همه ترم‌ها</option>';
    for (let i = 1; i <= max; i++) {
      opts += `<option value="${i}">ترم ${i}</option>`;
    }
    el.addFilterTerm.innerHTML = opts;
  }

  el.addFilterMajor.addEventListener('change', function() {
    populateAddTerms(this.value);
    renderAddCourses();
  });
  el.addFilterTerm.addEventListener('change', renderAddCourses);

  function renderAddCourses() {
    const fm = el.addFilterMajor.value;
    const ft = el.addFilterTerm.value;
    const q = (el.addSearch ? el.addSearch.value : '').trim().toLowerCase();

    const filtered = state.courses.filter(c => {
      if (fm && c.major_code !== fm) return false;
      if (ft && String(c.term) !== ft) return false;
      if (!q) return true;
      const m = state.majorsMap[c.major_code];
      const hay = [c.code, c.name, c.major_code, m ? m.name : '', String(c.term)].join(' ').toLowerCase();
      return hay.includes(q);
    });

    if (filtered.length === 0) {
      el.addCourseList.innerHTML = '<div style="padding: 20px; text-align: center; color: var(--text-muted); font-size: 13px;">درسی یافت نشد</div>';
      return;
    }

    el.addCourseList.innerHTML = filtered.sort((a,b) => a.code.localeCompare(b.code)).map(c => {
      const m = state.majorsMap[c.major_code];
      const sel = state.addSelectedCourse === c.code ? 'selected' : '';
      return `
        <div class="course-item ${sel}" data-code="${escapeHtml(c.code)}">
          <span class="ci-code">${escapeHtml(c.code)}</span>
          <span class="ci-name">${escapeHtml(c.name)}</span>
          <span class="ci-meta">${escapeHtml(m ? m.name : c.major_code)} - ترم ${c.term}</span>
        </div>
      `;
    }).join('');
  }

  el.addCourseList.addEventListener('click', function(e) {
    const item = e.target.closest('.course-item');
    if (!item) return;
    state.addSelectedCourse = item.getAttribute('data-code');
    el.addCourseList.querySelectorAll('.course-item').forEach(i => i.classList.remove('selected'));
    item.classList.add('selected');
    el.addSave.disabled = false;
  });

  el.addSave.addEventListener('click', function() {
    if (!state.addSelectedCourse) return;
    const c = state.coursesMap[state.addSelectedCourse];
    if (!c) return;

    state.ovrCounter += 1;
    const newCode = 'OVR-' + String(state.ovrCounter).padStart(4, '0');
    state.overrides.add.push({ code: newCode, course_code: c.code });
    
    el.addModal.classList.remove('open');
    el.previewBtn.click();
    showToast('ارائه جدید اضافه شد', 'success');
  });

  el.startBtn.addEventListener('click', async function() {
    if (state.offerings.length === 0) return showToast('ارائه‌ای وجود ندارد', 'error');

    const uniqueMajors = [...new Set(state.selectedGroups.map(g => g.major_code))];
    const uniqueTerms = [...new Set(state.selectedGroups.map(g => g.term))];

    this.disabled = true;
    try {
      await call('schedule.start', {
        majors: uniqueMajors,
        terms: uniqueTerms,
        overrides: state.overrides,
        course_setups: state.courseSetups,
        optional_courses: Array.from(state.optionalSelected)
      });
      state.running = true;
      state.pollFailCount = 0;
      showPanel('progress');
      el.progressBarFill.style.width = '0%';
      el.progressPercent.textContent = '0%';
      el.progressMessage.textContent = 'آماده‌سازی...';
      el.cancelBtn.disabled = false;
      el.cancelBtn.textContent = 'لغو چیدمان';
      state.pollTimer = setTimeout(pollProgress, 200);
    } catch (e) {
      this.disabled = false;
      showToast(e.message || 'خطا در شروع چیدمان', 'error');
    }
  });

  async function pollProgress() {
    if (!state.running) return;
    try {
      const res = await call('schedule.progress', {});
      state.pollFailCount = 0;
      const ps = res.state || {};
      
      const pct = Math.max(0, Math.min(100, Number(ps.percent) || 0));
      el.progressBarFill.style.width = pct + '%';
      el.progressPercent.textContent = Math.round(pct) + '%';
      el.progressMessage.textContent = ps.message || PHASE_LABELS[ps.phase] || 'در حال اجرا...';

      if (ps.done) {
        state.running = false;
        let result = null;
        try {
          const rr = await call('schedule.result', {});
          result = rr.result;
        } catch (e) {}
        handleDone(result);
        return;
      }
    } catch (e) {
      state.pollFailCount += 1;
      if (state.pollFailCount >= 10) {
        state.running = false;
        showToast('ارتباط قطع شد', 'error');
        showPanel('preview');
        el.startBtn.disabled = false;
        return;
      }
    }
    if (state.running) {
      state.pollTimer = setTimeout(pollProgress, 500);
    }
  }

  el.cancelBtn.addEventListener('click', async function() {
    if (!state.running) return;
    try { await call('schedule.cancel', {}); } catch (e) {}
    this.disabled = true;
    this.textContent = 'در حال لغو...';
  });

  function handleDone(result) {
    el.cancelBtn.disabled = false;
    el.cancelBtn.textContent = 'لغو چیدمان';
    state.lastResult = result;

    if (!result) {
      el.doneTitle.textContent = 'خطا در دریافت نتیجه';
      el.doneStats.innerHTML = '';
      el.viewResultBtn.disabled = true;
      showPanel('done');
      return;
    }

    if (result.error && result.error.indexOf('لغو') !== -1) {
      el.doneTitle.textContent = 'چیدمان لغو شد';
      el.doneStats.innerHTML = '';
      el.viewResultBtn.disabled = true;
      showPanel('done');
      return;
    }

    if (!result.ok) {
      el.doneTitle.textContent = 'چیدمان کامل نشد';
      el.doneStats.innerHTML = `<div style="grid-column: 1/-1; color: var(--danger); line-height:1.9;">${escapeHtml(result.error || 'خطای نامشخص')}</div>`;
      el.viewResultBtn.disabled = !result.offerings || Object.keys(result.offerings).length === 0;
      showPanel('done');
      return;
    }

    const stats = result.stats || {};
    const status = stats.status || '';
    const titles = {
      complete_full: 'چیدمان کامل و بدون کمبود منابع',
      complete_missing_resources: 'چیدمان کامل شد — برخی دروس نیاز به تخصیص دستی استاد یا اتاق دارند',
      complete_with_soft_violations: 'چیدمان کامل شد — برخی ترجیحات نرم نقض شد',
      incomplete: 'چیدمان ناقص است',
      invalid: 'چیدمان کامل شد ولی محدودیت سخت نقض شده است'
    };
    el.doneTitle.textContent = titles[status] || 'چیدمان انجام شد';
    el.viewResultBtn.disabled = false;

    const violations = result.violations || [];
    const hard = violations.filter(v => v.is_hard).length;
    const soft = violations.length - hard;
    const missingProf = stats.missing_professors || 0;
    const missingRoom = stats.missing_rooms || 0;
    const missingBoth = stats.missing_both || 0;
    const placeholdersTotal = missingProf + missingRoom;
    const placeholderColor = placeholdersTotal > 0 ? 'var(--warn)' : 'var(--text-main)';
    const hardColor = hard > 0 ? 'var(--danger)' : 'var(--text-main)';
    const relaxed = Array.isArray(stats.relaxations) ? stats.relaxations : [];
    const relaxedHtml = relaxed.length === 0
      ? ''
      : `<div style="grid-column: 1/-1; text-align:right; line-height:1.9;">
           <div style="font-size:12px; color:var(--text-muted); margin-bottom:6px;">ترجیحات تخفیف‌داده‌شده:</div>
           ${relaxed.map(r => `<div style="font-size:12px; color:var(--text-main);">
             <strong>${escapeHtml(r.label)}</strong> — ${r.count} مورد
             ${Array.isArray(r.samples) && r.samples.length ? `<div style="color:var(--text-light); font-size:11px;">${escapeHtml(r.samples[0])}</div>` : ''}
           </div>`).join('')}
         </div>`;

    el.doneStats.innerHTML = `
      <div class="selection-item" style="flex-direction:column; align-items:center; padding:20px;">
        <span style="font-size:12px; color:var(--text-muted); margin-bottom:8px;">زمان‌بندی شده</span>
        <strong style="font-size:20px; color:var(--success);">${stats.assigned || 0} / ${stats.total_offerings || 0}</strong>
      </div>
      <div class="selection-item" style="flex-direction:column; align-items:center; padding:20px;">
        <span style="font-size:12px; color:var(--text-muted); margin-bottom:8px;">نیازمند تخصیص دستی</span>
        <strong style="font-size:20px; color:${placeholderColor};">${placeholdersTotal}</strong>
        <span style="font-size:10px; color:var(--text-light); margin-top:2px;">${missingProf} بدون استاد، ${missingRoom} بدون اتاق، ${missingBoth} هر دو</span>
      </div>
      <div class="selection-item" style="flex-direction:column; align-items:center; padding:20px;">
        <span style="font-size:12px; color:var(--text-muted); margin-bottom:8px;">نقض سخت / نرم</span>
        <strong style="font-size:20px; color:${hardColor};">${hard} / ${soft}</strong>
        <span style="font-size:10px; color:var(--text-light); margin-top:2px;">${escapeHtml(stats.status_label || stats.max_level_label || '—')}</span>
      </div>
      ${relaxedHtml}
    `;

    showPanel('done');
  }

  el.viewResultBtn.addEventListener('click', () => navigate('Schedule'));
  el.restartBtn.addEventListener('click', () => {
    state.lastResult = null;
    el.startBtn.disabled = false;
    showPanel('preview');
  });

  function askConfirm(title, msg, okText) {
    return new Promise(resolve => {
      confirmResolver = resolve;
      el.confirmTitle.textContent = title;
      el.confirmMessage.textContent = msg;
      el.confirmOk.textContent = okText || 'تأیید';
      el.confirmModal.classList.add('open');
    });
  }

  el.confirmClose.addEventListener('click', () => { if(confirmResolver){confirmResolver(false);confirmResolver=null;} el.confirmModal.classList.remove('open'); });
  el.confirmCancel.addEventListener('click', () => { if(confirmResolver){confirmResolver(false);confirmResolver=null;} el.confirmModal.classList.remove('open'); });
  el.confirmOk.addEventListener('click', () => { if(confirmResolver){confirmResolver(true);confirmResolver=null;} el.confirmModal.classList.remove('open'); });

  document.querySelectorAll('.nav-item').forEach(item => {
    item.addEventListener('click', (e) => {
      e.preventDefault();
      const page = item.getAttribute('data-page');
      if (page) navigate(page);
    });
  });

  function filterSelectOptions(select, query) {
    const q = String(query || '').trim().toLowerCase();
    Array.from(select.options).forEach(opt => {
      if (!opt.value) { opt.hidden = false; return; }
      const text = (opt.textContent || '').toLowerCase();
      opt.hidden = q ? (!text.includes(q) && !opt.selected) : false;
    });
  }

  el.previewSearch.addEventListener('input', renderOfferings);
  el.addSearch.addEventListener('input', renderAddCourses);
  el.eProfSearch.addEventListener('input', () => filterSelectOptions(el.eProfessor, el.eProfSearch.value));
  el.eRoomSearch.addEventListener('input', () => filterSelectOptions(el.eRoom, el.eRoomSearch.value));
  el.mcSearch.addEventListener('input', () => {
    const offering = state.offerings.find(x => x.code === state.editingCode);
    if (offering) renderConflictCourseOptions(offering);
  });
  el.optionalSearch.addEventListener('input', renderOptionalCourses);
  el.optionalCourseList.addEventListener('change', (e) => {
    if (!e.target.matches('input[type="checkbox"]')) return;
    const code = e.target.value;
    if (e.target.checked) state.optionalSelected.add(code);
    else state.optionalSelected.delete(code);
    updateOptionalSummary();
  });
  el.optionalClearBtn.addEventListener('click', () => {
    state.optionalSelected.clear();
    renderOptionalCourses();
  });

  el.themeToggle.addEventListener('click', toggleTheme);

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
    loadReferenceData();
  });

  if (window.pywebview && window.pywebview.api) {
    updateThemeIcon();
    loadReferenceData();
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
