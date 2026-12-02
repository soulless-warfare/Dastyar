USERS = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>کاربران — دستیار</title>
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
* { box-sizing: border-box; margin: 0; padding: 0; font-family: var(--font-family); }
body {
  background-color: var(--bg-main);
  color: var(--text-main);
  height: 100vh;
  overflow: hidden;
  display: flex;
  background-image: var(--bg-mesh-1), var(--bg-mesh-2);
}
.sidebar {
  width: 260px; background-color: var(--sidebar-bg);
  border-left: 1px solid var(--sidebar-border);
  display: flex; flex-direction: column; height: 100vh; flex-shrink: 0;
}
.brand { height: 72px; display: flex; align-items: center; padding: 0 24px; gap: 10px; border-bottom: 1px solid var(--sidebar-border); }
.brand-icon { width: 32px; height: 32px; background: linear-gradient(135deg, var(--accent), var(--accent-2)); border-radius: 8px; display: flex; align-items: center; justify-content: center; color: white; }
.brand-icon svg { width: 18px; height: 18px; stroke-width: 2.5; }
.brand-title { font-size: 16px; font-weight: 800; }
.nav-menu { flex: 1; padding: 20px 12px; overflow-y: auto; display: flex; flex-direction: column; gap: 4px; }
.nav-item { display: flex; align-items: center; gap: 12px; padding: 10px 14px; border-radius: 8px; color: var(--sidebar-text); text-decoration: none; font-size: 13.5px; font-weight: 500; cursor: pointer; transition: all 0.2s ease; }
.nav-item:hover { background-color: var(--sidebar-hover); color: var(--text-main); }
.nav-item.active { background-color: var(--sidebar-active); color: var(--sidebar-text-active); }
.nav-item svg { width: 18px; height: 18px; flex-shrink: 0; stroke-width: 2; }
.sidebar-footer { padding: 16px 20px; border-top: 1px solid var(--sidebar-border); display: flex; align-items: center; gap: 10px; }
.user-avatar-small { width: 32px; height: 32px; background: linear-gradient(135deg, var(--accent), var(--accent-2)); color: white; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-size: 14px; font-weight: 700; }
.user-details { display: flex; flex-direction: column; }
.user-name { font-size: 13px; font-weight: 600; }
.user-role { font-size: 11px; color: var(--text-light); }
.main-wrapper { flex: 1; display: flex; flex-direction: column; height: 100vh; overflow: hidden; }
.topbar { height: 72px; background: var(--glass-bg); border-bottom: 1px solid var(--glass-border); display: flex; align-items: center; justify-content: space-between; padding: 0 32px; flex-shrink: 0; }
.topbar-title { font-size: 15px; font-weight: 700; }
.topbar-actions { display: flex; align-items: center; gap: 12px; }
.icon-btn { background: transparent; border: 1px solid var(--border-color); color: var(--text-muted); width: 36px; height: 36px; border-radius: 8px; display: flex; align-items: center; justify-content: center; cursor: pointer; transition: all 0.2s ease; }
.icon-btn:hover { background-color: var(--bg-overlay); color: var(--accent); border-color: var(--accent); }
.icon-btn svg { width: 18px; height: 18px; stroke-width: 2; }
.content-body { flex: 1; padding: 32px 40px; overflow-y: auto; }
.page-header { display: flex; justify-content: space-between; align-items: flex-end; margin-bottom: 24px; gap: 16px; flex-wrap: wrap; }
.page-title-area h1 { font-size: 28px; font-weight: 800; margin-bottom: 8px; }
.page-title-area p { font-size: 14px; color: var(--text-muted); }
.toolbar { display: flex; gap: 10px; align-items: center; flex-wrap: wrap; }
.search-box { position: relative; width: 230px; }
.search-box input { width: 100%; padding: 10px 16px 10px 40px; background: var(--bg-panel); border: 1px solid var(--border-color); border-radius: 8px; color: var(--text-main); font-size: 13px; outline: none; }
.search-box svg { position: absolute; right: 12px; top: 50%; transform: translateY(-50%); width: 18px; height: 18px; color: var(--text-light); pointer-events: none; }
.btn { display: inline-flex; align-items: center; gap: 8px; padding: 10px 16px; border-radius: 8px; font-size: 13px; font-weight: 600; cursor: pointer; border: 1px solid transparent; }
.btn-primary { background: var(--accent); color: white; }
.btn-primary:hover { background: var(--accent-hover); }
.btn-ghost { background: transparent; color: var(--text-main); border-color: var(--border-color); }
.btn-danger { background: var(--danger); color: #fff; }
.table-container { background: var(--bg-panel); border: 1px solid var(--border-color); border-radius: 12px; overflow: hidden; }
table { width: 100%; border-collapse: collapse; }
thead th { background: var(--bg-overlay); text-align: right; padding: 14px 16px; font-size: 12px; font-weight: 700; color: var(--text-muted); border-bottom: 1px solid var(--border-color); }
tbody td { padding: 13px 16px; font-size: 13px; border-bottom: 1px solid var(--border-color); }
tbody tr:last-child td { border-bottom: none; }
.cell-code { font-family: monospace; font-weight: 700; color: var(--accent); }
.cell-name { font-weight: 600; }
.tag { display: inline-block; padding: 3px 9px; border-radius: 6px; font-size: 11.5px; font-weight: 700; background: var(--bg-overlay); color: var(--text-muted); }
.tag.admin { background: rgba(109,40,217,0.12); color: var(--accent); }
.action-btns { display: flex; gap: 6px; }
.btn-icon-small { width: 30px; height: 30px; border-radius: 7px; border: 1px solid var(--border-color); background: transparent; color: var(--text-muted); cursor: pointer; display: inline-flex; align-items: center; justify-content: center; }
.btn-icon-small:hover { border-color: var(--accent); color: var(--accent); }
.btn-icon-small.danger:hover { border-color: var(--danger); color: var(--danger); }
.btn-icon-small svg { width: 15px; height: 15px; }
.modal-overlay { position: fixed; inset: 0; background: rgba(0,0,0,0.45); display: none; align-items: center; justify-content: center; z-index: 500; }
.modal-overlay.open { display: flex; }
.modal { width: 560px; max-height: 90vh; background: var(--bg-panel); border: 1px solid var(--border-color); border-radius: 14px; box-shadow: var(--shadow); display: flex; flex-direction: column; }
.modal.narrow { width: 420px; }
.modal-header { display: flex; justify-content: space-between; align-items: center; padding: 18px 22px; border-bottom: 1px solid var(--border-color); }
.modal-title { font-size: 15px; font-weight: 800; }
.modal-close { background: transparent; border: none; color: var(--text-muted); cursor: pointer; width: 30px; height: 30px; display: flex; align-items: center; justify-content: center; border-radius: 6px; }
.modal-close:hover { background: var(--bg-overlay); }
.modal-close svg { width: 18px; height: 18px; }
.modal-body { padding: 22px; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }
.modal-footer { display: flex; justify-content: flex-end; gap: 10px; padding: 16px 22px; border-top: 1px solid var(--border-color); }
.form-group label { display: block; font-size: 12.5px; font-weight: 700; color: var(--text-muted); margin-bottom: 6px; }
.form-control { width: 100%; padding: 10px 13px; background: var(--bg-main); border: 1px solid var(--border-color); border-radius: 8px; color: var(--text-main); font-size: 13.5px; outline: none; }
.form-control:focus { border-color: var(--accent); }
.form-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }
.form-grid .full { grid-column: 1 / -1; }
.major-box { border: 1px solid var(--border-color); border-radius: 8px; max-height: 220px; overflow-y: auto; background: var(--bg-main); }
.major-item { display: flex; align-items: center; gap: 10px; padding: 9px 14px; border-bottom: 1px solid var(--border-color); cursor: pointer; font-size: 13px; }
.major-item:last-child { border-bottom: none; }
.major-item:hover { background: var(--bg-overlay); }
.major-item input { width: 16px; height: 16px; accent-color: var(--accent); }
.ss-wrap { position: relative; }
.ss-native { display: none !important; }
.ss-list { position: absolute; z-index: 1200; top: 100%; left: 0; right: 0; max-height: 220px; overflow-y: auto; background: var(--bg-panel); border: 1px solid var(--border-color); border-radius: 8px; box-shadow: var(--shadow); display: none; margin-top: 4px; }
.ss-option { padding: 9px 13px; font-size: 13px; cursor: pointer; }
.ss-option:hover, .ss-option.selected { background: var(--bg-overlay); color: var(--accent); }
.toast { position: fixed; bottom: 24px; left: 50%; transform: translateX(-50%) translateY(80px); background: var(--bg-panel); border: 1px solid var(--border-color); padding: 12px 24px; border-radius: 10px; font-size: 14px; opacity: 0; transition: all 0.3s; z-index: 1000; }
.toast.show { opacity: 1; transform: translateX(-50%) translateY(0); }
.toast.success { border-color: var(--success); color: var(--success); }
.toast.error { border-color: var(--danger); color: var(--danger); }
body.readonly .action-btns, body.readonly #addBtn, body.readonly #importExcelBtn, body.readonly #templateBtn { display: none !important; }
@media (max-width: 900px) {
  .sidebar { width: 72px; }
  .brand-title, .nav-item span, .sidebar-footer .user-details { display: none; }
  .nav-item { justify-content: center; padding: 14px; }
  .form-grid { grid-template-columns: 1fr; }
}
</style>
</head>
<body>

<aside class="sidebar">
  <div class="brand">
    <div class="brand-icon">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/></svg>
    </div>
    <div class="brand-title">دستیار</div>
  </div>
  <nav class="nav-menu">
    <a class="nav-item" data-page="Main"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="3" width="7" height="7" rx="1"></rect><rect x="14" y="14" width="7" height="7" rx="1"></rect><rect x="3" y="14" width="7" height="7" rx="1"></rect></svg><span>داشبورد</span></a>
    <a class="nav-item" data-page="Majors"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M22 10v6M2 10l10-5 10 5-10 5z"/><path d="M6 12v5c3 3 9 3 12 0v-5"/></svg><span>رشته‌ها</span></a>
    <a class="nav-item" data-page="Courses"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"></path><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"></path></svg><span>دروس</span></a>
    <a class="nav-item" data-page="Professors"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><path d="M23 21v-2a4 4 0 0 0-3-3.87"></path><path d="M16 3.13a4 4 0 0 1 0 7.75"></path></svg><span>استادان</span></a>
    <a class="nav-item" data-page="Faculties"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M3 10h18M5 6l7-3 7 3M4 10v11m16-11v11M8 14v3m4-3v3m4-3v3"/></svg><span>دانشکده‌ها</span></a>
    <a class="nav-item" data-page="Buildings"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M3 21h18M9 8h1M9 12h1M9 16h1M14 8h1M14 12h1M14 16h1M5 21V5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16"/></svg><span>ساختمان‌ها</span></a>
    <a class="nav-item" data-page="Rooms"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"></rect><line x1="9" y1="3" x2="9" y2="21"></line></svg><span>اتاق‌ها</span></a>
    <a class="nav-item" data-page="RoomTypes"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"></path><line x1="7" y1="7" x2="7.01" y2="7"></line></svg><span>نوع اتاق</span></a>
    <a class="nav-item" data-page="Planning"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><rect x="3" y="4" width="18" height="18" rx="2" ry="2"></rect><line x1="16" y1="2" x2="16" y2="6"></line><line x1="8" y1="2" x2="8" y2="6"></line><line x1="3" y1="10" x2="21" y2="10"></line></svg><span>برنامه‌ریزی</span></a>
    <a class="nav-item" data-page="Schedule"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"></polyline></svg><span>نتایج چیدمان</span></a>
    <a class="nav-item active" data-page="Users"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"></path><circle cx="9" cy="7" r="4"></circle><line x1="19" y1="8" x2="19" y2="14"></line><line x1="22" y1="11" x2="16" y2="11"></line></svg><span>کاربران</span></a>
  </nav>
  <div class="sidebar-footer" id="authFooter">
    <div class="user-avatar-small" id="authAvatar">A</div>
    <div class="user-details">
      <span class="user-name" id="authName">مدیر سیستم</span>
      <span class="user-role" id="authRole">Admin</span>
    </div>
  </div>
</aside>

<div class="main-wrapper">
  <header class="topbar">
    <div class="topbar-title">مدیریت کاربران</div>
    <div class="topbar-actions">
      <button class="icon-btn" id="logoutBtn" title="خروج">
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4"></path><polyline points="16 17 21 12 16 7"></polyline><line x1="21" y1="12" x2="9" y2="12"></line></svg>
      </button>
    </div>
  </header>

  <main class="content-body">
    <div class="page-header">
      <div class="page-title-area">
        <h1>کاربران</h1>
        <p>ایجاد و مدیریت حساب‌ها و تعیین سطح دسترسی</p>
      </div>
      <div class="toolbar">
        <div class="search-box">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input type="text" id="searchInput" placeholder="جستجوی نام کاربری یا نام...">
        </div>
        <button class="btn btn-primary" id="addBtn">کاربر جدید</button>
      </div>
    </div>

    <div class="table-container">
      <table>
        <thead>
          <tr>
            <th style="width: 18%;">نام کاربری</th>
            <th style="width: 22%;">نام</th>
            <th style="width: 18%;">نقش</th>
            <th style="width: 26%;">رشته‌های مجاز</th>
            <th style="width: 16%;">عملیات</th>
          </tr>
        </thead>
        <tbody id="tableBody"></tbody>
      </table>
    </div>
  </main>
</div>

<div class="modal-overlay" id="formModal">
  <div class="modal">
    <div class="modal-header">
      <div class="modal-title" id="modalTitle">کاربر جدید</div>
      <button class="modal-close" id="modalClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <div class="form-grid">
        <div class="form-group">
          <label>نام کاربری *</label>
          <input type="text" class="form-control" id="fUsername" maxlength="60">
        </div>
        <div class="form-group">
          <label>نام و نام خانوادگی</label>
          <input type="text" class="form-control" id="fFullName" maxlength="120">
        </div>
        <div class="form-group">
          <label>رمز عبور <span id="passHint"></span></label>
          <input type="password" class="form-control" id="fPassword" autocomplete="new-password">
        </div>
        <div class="form-group">
          <label>نقش *</label>
          <select class="form-control" id="fRole">
            <option value="reporter">گزارش گیرنده</option>
            <option value="group_manager">مدیر گروه</option>
            <option value="facility_manager">مسئول برگزاری</option>
            <option value="admin">مدیر کل</option>
          </select>
        </div>
      </div>
      <div class="form-group" id="majorsGroup">
        <label>رشته‌های مجاز (برای مدیر گروه)</label>
        <div class="search-box" style="width:100%;margin-bottom:8px;">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="8"></circle><line x1="21" y1="21" x2="16.65" y2="16.65"></line></svg>
          <input type="text" id="majorSearch" placeholder="جستجوی رشته...">
        </div>
        <div class="major-box" id="majorsBox"></div>
      </div>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="cancelBtn">انصراف</button>
      <button class="btn btn-primary" id="saveBtn">ذخیره</button>
    </div>
  </div>
</div>

<div class="modal-overlay" id="deleteModal">
  <div class="modal narrow">
    <div class="modal-header">
      <div class="modal-title">حذف کاربر</div>
      <button class="modal-close" id="deleteClose"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg></button>
    </div>
    <div class="modal-body">
      <p style="font-size:14px;line-height:1.9;color:var(--text-muted);">آیا از حذف کاربر <strong id="deleteName" style="color:var(--text-main);"></strong> مطمئن هستید؟</p>
    </div>
    <div class="modal-footer">
      <button class="btn btn-ghost" id="deleteCancel">انصراف</button>
      <button class="btn btn-danger" id="deleteConfirm">حذف</button>
    </div>
  </div>
</div>

<div class="toast" id="toast"></div>

<script>
(function () {
  'use strict';

  const ROLE_LABELS = {
    admin: 'مدیر کل',
    group_manager: 'مدیر گروه',
    facility_manager: 'مسئول برگزاری',
    reporter: 'گزارش گیرنده'
  };

  const state = {
    users: [],
    majors: [],
    editing: null,
    deleting: null,
    selectedMajors: new Set()
  };

  const el = {
    searchInput: document.getElementById('searchInput'),
    addBtn: document.getElementById('addBtn'),
    logoutBtn: document.getElementById('logoutBtn'),
    tableBody: document.getElementById('tableBody'),
    formModal: document.getElementById('formModal'),
    modalTitle: document.getElementById('modalTitle'),
    modalClose: document.getElementById('modalClose'),
    fUsername: document.getElementById('fUsername'),
    fFullName: document.getElementById('fFullName'),
    fPassword: document.getElementById('fPassword'),
    fRole: document.getElementById('fRole'),
    passHint: document.getElementById('passHint'),
    majorsGroup: document.getElementById('majorsGroup'),
    majorsBox: document.getElementById('majorsBox'),
    majorSearch: document.getElementById('majorSearch'),
    cancelBtn: document.getElementById('cancelBtn'),
    saveBtn: document.getElementById('saveBtn'),
    deleteModal: document.getElementById('deleteModal'),
    deleteName: document.getElementById('deleteName'),
    deleteClose: document.getElementById('deleteClose'),
    deleteCancel: document.getElementById('deleteCancel'),
    deleteConfirm: document.getElementById('deleteConfirm'),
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

  async function loadData() {
    try {
      const [usersRes, majorsRes] = await Promise.all([
        call('users.list', {}),
        call('majors.list', {})
      ]);
      state.users = usersRes.items || [];
      state.majors = majorsRes.items || [];
      renderMajorsBox();
      renderTable();
    } catch (e) {
      showToast('خطا در بارگذاری کاربران', 'error');
    }
  }

  function majorsText(codes) {
    if (!codes || !codes.length) return '<span class="tag">همه</span>';
    return codes.map(c => `<span class="tag">${escapeHtml(c)}</span>`).join(' ');
  }

  function renderTable() {
    const q = el.searchInput.value.trim().toLowerCase();
    const rows = state.users.filter(u => {
      if (!q) return true;
      return [u.username, u.full_name, u.role].join(' ').toLowerCase().includes(q);
    });
    if (!rows.length) {
      el.tableBody.innerHTML = '<tr><td colspan="5" style="text-align:center;color:var(--text-muted);padding:30px;">کاربری یافت نشد</td></tr>';
      return;
    }
    el.tableBody.innerHTML = rows.map(u => `
      <tr>
        <td><span class="cell-code">${escapeHtml(u.username)}</span></td>
        <td class="cell-name">${escapeHtml(u.full_name || '—')}</td>
        <td><span class="tag ${u.role === 'admin' ? 'admin' : ''}">${escapeHtml(ROLE_LABELS[u.role] || u.role)}</span></td>
        <td>${majorsText(u.major_codes || [])}</td>
        <td>
          <div class="action-btns">
            <button class="btn-icon-small" data-action="edit" data-user="${escapeHtml(u.username)}" title="ویرایش">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><path d="M11 4H4a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h14a2 2 0 0 0 2-2v-7"></path><path d="M18.5 2.5a2.121 2.121 0 0 1 3 3L12 15l-4 1 1-4 9.5-9.5z"></path></svg>
            </button>
            ${u.username === 'admin' ? '' : `
            <button class="btn-icon-small danger" data-action="delete" data-user="${escapeHtml(u.username)}" title="حذف">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round"><polyline points="3 6 5 6 21 6"></polyline><path d="M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6m3 0V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"></path></svg>
            </button>`}
          </div>
        </td>
      </tr>`).join('');
  }

  function renderMajorsBox() {
    const q = el.majorSearch.value.trim().toLowerCase();
    const list = state.majors.filter(m => {
      if (!q) return true;
      return (m.code + ' ' + m.name).toLowerCase().includes(q);
    });
    if (!list.length) {
      el.majorsBox.innerHTML = '<div style="padding:16px;text-align:center;color:var(--text-muted);font-size:12.5px;">رشته‌ای یافت نشد</div>';
      return;
    }
    el.majorsBox.innerHTML = list.map(m => `
      <label class="major-item">
        <input type="checkbox" value="${escapeHtml(m.code)}" ${state.selectedMajors.has(m.code) ? 'checked' : ''}>
        <span>${escapeHtml(m.code)} — ${escapeHtml(m.name)}</span>
      </label>`).join('');
  }

  function updateMajorsVisibility() {
    const role = el.fRole.value;
    el.majorsGroup.style.display = role === 'group_manager' ? 'block' : 'none';
  }

  function openForm(mode, item) {
    state.editing = mode === 'edit' ? item.username : null;
    el.modalTitle.textContent = mode === 'edit' ? 'ویرایش کاربر' : 'کاربر جدید';
    el.fUsername.value = mode === 'edit' ? item.username : '';
    el.fUsername.disabled = mode === 'edit';
    el.fFullName.value = mode === 'edit' ? (item.full_name || '') : '';
    el.fPassword.value = '';
    el.fRole.value = mode === 'edit' ? (item.role || 'reporter') : 'reporter';
    el.passHint.textContent = mode === 'edit' ? '(خالی = بدون تغییر)' : '';
    state.selectedMajors = new Set(mode === 'edit' ? (item.major_codes || []) : []);
    el.majorSearch.value = '';
    renderMajorsBox();
    updateMajorsVisibility();
    el.formModal.classList.add('open');
  }

  function closeForm() { el.formModal.classList.remove('open'); }

  async function saveForm() {
    const username = el.fUsername.value.trim();
    const full_name = el.fFullName.value.trim();
    const password = el.fPassword.value;
    const role = el.fRole.value;
    const major_codes = Array.from(state.selectedMajors);

    if (!username) return showToast('نام کاربری الزامی است', 'error');
    if (!state.editing && !password) return showToast('رمز عبور الزامی است', 'error');

    el.saveBtn.disabled = true;
    try {
      if (state.editing) {
        const data = { full_name, role, major_codes };
        if (password) data.password = password;
        await call('users.update', { username: state.editing, data });
        showToast('کاربر ویرایش شد', 'success');
      } else {
        await call('users.create', { data: { username, full_name, password, role, major_codes } });
        showToast('کاربر ایجاد شد', 'success');
      }
      closeForm();
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در ذخیره کاربر', 'error');
    } finally {
      el.saveBtn.disabled = false;
    }
  }

  function openDelete(username) {
    const u = state.users.find(x => x.username === username);
    if (!u) return;
    state.deleting = username;
    el.deleteName.textContent = u.username;
    el.deleteModal.classList.add('open');
  }

  async function confirmDelete() {
    if (!state.deleting) return;
    el.deleteConfirm.disabled = true;
    try {
      await call('users.delete', { username: state.deleting });
      showToast('کاربر حذف شد', 'success');
      el.deleteModal.classList.remove('open');
      await loadData();
    } catch (e) {
      showToast(e.message || 'خطا در حذف کاربر', 'error');
    } finally {
      el.deleteConfirm.disabled = false;
    }
  }

  function enhanceSelect(select) {
    if (!select || select.dataset.ss === '1') return;
    select.dataset.ss = '1';
    const wrap = document.createElement('div');
    wrap.className = 'ss-wrap';
    select.parentNode.insertBefore(wrap, select);
    wrap.appendChild(select);
    select.classList.add('ss-native');
    const input = document.createElement('input');
    input.type = 'text';
    input.className = 'form-control';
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
        if (q && (o.textContent || '').toLowerCase().indexOf(q) < 0) return;
        const d = document.createElement('div');
        d.className = 'ss-option' + (o.selected ? ' selected' : '');
        d.textContent = o.textContent;
        d.addEventListener('mousedown', (e) => {
          e.preventDefault();
          select.value = o.value;
          input.value = o.textContent;
          list.style.display = 'none';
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
    }, 150));
    new MutationObserver(() => {
      if (document.activeElement !== input) input.value = text();
    }).observe(select, { childList: true, attributes: true });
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
    const foot = document.getElementById('authFooter');
    if (foot) {
      const name = document.getElementById('authName');
      const role = document.getElementById('authRole');
      const av = document.getElementById('authAvatar');
      if (name) name.textContent = user.full_name || user.username || '';
      if (role) role.textContent = perms.role_label || user.role || '';
      if (av) av.textContent = String(user.username || 'A').charAt(0).toUpperCase();
    }
    document.querySelectorAll('.nav-item[data-page="Users"]').forEach(
      n => { n.style.display = perms.can_manage_users ? '' : 'none'; });
    document.querySelectorAll('.nav-item[data-page="Planning"]').forEach(
      n => { n.style.display = perms.can_plan ? '' : 'none'; });
    const active = document.querySelector('.nav-item.active');
    const page = active ? active.getAttribute('data-page') : '';
    if (page && !(perms.edit_pages || []).includes(page)) {
      document.body.classList.add('readonly');
    }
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
    const username = btn.getAttribute('data-user');
    if (btn.getAttribute('data-action') === 'edit') {
      const u = state.users.find(x => x.username === username);
      if (u) openForm('edit', u);
    } else {
      openDelete(username);
    }
  });

  el.searchInput.addEventListener('input', renderTable);
  el.majorSearch.addEventListener('input', renderMajorsBox);
  el.majorsBox.addEventListener('change', (e) => {
    const cb = e.target.closest('input[type="checkbox"]');
    if (!cb) return;
    if (cb.checked) state.selectedMajors.add(cb.value);
    else state.selectedMajors.delete(cb.value);
  });
  el.fRole.addEventListener('change', updateMajorsVisibility);
  el.addBtn.addEventListener('click', () => openForm('add', {}));
  el.modalClose.addEventListener('click', closeForm);
  el.cancelBtn.addEventListener('click', closeForm);
  el.saveBtn.addEventListener('click', saveForm);
  el.deleteClose.addEventListener('click', () => el.deleteModal.classList.remove('open'));
  el.deleteCancel.addEventListener('click', () => el.deleteModal.classList.remove('open'));
  el.deleteConfirm.addEventListener('click', confirmDelete);
  el.logoutBtn.addEventListener('click', async () => {
    const a = api();
    if (!a) return;
    await a.run_command('auth.logout', {});
    await a.navigate('Login');
  });

  window.addEventListener('pywebviewready', () => {
    enhanceAll();
    new MutationObserver(() => enhanceAll()).observe(document.body, { childList: true, subtree: true });
    bootAuth();
    loadData();
  });

  if (window.pywebview && window.pywebview.api) {
    enhanceAll();
    bootAuth();
    loadData();
  }
})();
</script>
</body>
</html>
"""
