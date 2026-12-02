LOGIN = r"""
<!DOCTYPE html>
<html lang="fa" dir="rtl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>ورود — دستیار</title>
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
  --danger: __COLOR_DANGER__;
  --success: __COLOR_ACCENT_5__;
  --shadow: __COLOR_SHADOW__;
  --bg-mesh-1: __COLOR_BG_MESH_1__;
  --bg-mesh-2: __COLOR_BG_MESH_2__;
  --font-family: 'Dubai', 'Segoe UI', Tahoma, sans-serif;
}
* { box-sizing: border-box; margin: 0; padding: 0; font-family: var(--font-family); }
body {
  background-color: var(--bg-main);
  background-image: var(--bg-mesh-1), var(--bg-mesh-2);
  color: var(--text-main);
  height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
}
.card {
  width: 380px;
  background: var(--bg-panel);
  border: 1px solid var(--border-color);
  border-radius: 18px;
  box-shadow: var(--shadow);
  padding: 36px 32px;
  animation: fadeIn 0.4s ease-out;
}
.brand { display: flex; align-items: center; gap: 12px; margin-bottom: 8px; }
.brand-icon {
  width: 44px; height: 44px; border-radius: 12px;
  background: linear-gradient(135deg, var(--accent), var(--accent-2));
  display: flex; align-items: center; justify-content: center; color: white;
}
.brand-icon svg { width: 24px; height: 24px; stroke-width: 2.2; }
.brand-title { font-size: 20px; font-weight: 800; }
.subtitle { font-size: 13px; color: var(--text-muted); margin-bottom: 26px; }
.form-group { margin-bottom: 16px; }
.form-group label { display: block; font-size: 12.5px; font-weight: 700; color: var(--text-muted); margin-bottom: 7px; }
.form-control {
  width: 100%;
  padding: 11px 14px;
  background: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 9px;
  color: var(--text-main);
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s, box-shadow 0.2s;
}
.form-control:focus { border-color: var(--accent); box-shadow: 0 0 0 3px rgba(109,40,217,0.15); }
.btn {
  width: 100%;
  padding: 12px;
  border: none;
  border-radius: 9px;
  background: var(--accent);
  color: #fff;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: background 0.2s, transform 0.1s;
}
.btn:hover:not(:disabled) { background: var(--accent-hover); }
.btn:disabled { opacity: 0.65; cursor: default; }
.error {
  display: none;
  margin-bottom: 14px;
  padding: 10px 12px;
  border-radius: 8px;
  font-size: 12.5px;
  font-weight: 600;
  color: var(--danger);
  background: rgba(225, 29, 72, 0.08);
  border: 1px solid rgba(225, 29, 72, 0.25);
}
.hint { margin-top: 18px; font-size: 11.5px; color: var(--text-light); text-align: center; line-height: 1.9; }
@keyframes fadeIn { from { opacity: 0; transform: translateY(12px); } to { opacity: 1; transform: translateY(0); } }
</style>
</head>
<body>
<div class="card">
  <div class="brand">
    <div class="brand-icon">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 2L2 7l10 5 10-5-10-5zM2 17l10 5 10-5M2 12l10 5 10-5"/>
      </svg>
    </div>
    <div class="brand-title">دستیار</div>
  </div>
  <div class="subtitle">برای ادامه وارد حساب کاربری خود شوید</div>
  <div class="error" id="loginError"></div>
  <div class="form-group">
    <label>نام کاربری</label>
    <input type="text" class="form-control" id="username" autocomplete="username">
  </div>
  <div class="form-group">
    <label>رمز عبور</label>
    <input type="password" class="form-control" id="password" autocomplete="current-password">
  </div>
  <button class="btn" id="loginBtn">ورود به سیستم</button>
</div>

<script>
(function () {
  'use strict';
  const el = {
    username: document.getElementById('username'),
    password: document.getElementById('password'),
    btn: document.getElementById('loginBtn'),
    error: document.getElementById('loginError')
  };

  function api() { return window.pywebview && window.pywebview.api; }

  function showError(msg) {
    el.error.textContent = msg;
    el.error.style.display = 'block';
  }

  async function login() {
    const a = api();
    if (!a) return;
    const username = el.username.value.trim();
    const password = el.password.value;
    if (!username || !password) return showError('نام کاربری و رمز عبور را وارد کنید');
    el.error.style.display = 'none';
    el.btn.disabled = true;
    el.btn.textContent = 'در حال ورود...';
    try {
      const res = await a.run_command('auth.login', { username, password });
      if (!res || !res.ok) {
        showError((res && res.error) || 'ورود ناموفق بود');
        return;
      }
      await a.navigate('Main');
    } catch (e) {
      showError('خطا در برقراری ارتباط با سرور');
    } finally {
      el.btn.disabled = false;
      el.btn.textContent = 'ورود به سیستم';
    }
  }

  el.btn.addEventListener('click', login);
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Enter') login();
  });
  window.addEventListener('pywebviewready', () => {
    try {
      if (window.pywebview && window.pywebview.api &&
          typeof window.pywebview.api.maximize_window === 'function') {
        const r = window.pywebview.api.maximize_window();
        if (r && typeof r.catch === 'function') r.catch(() => {});
      }
    } catch (e) {}
    setTimeout(() => el.username.focus(), 120);
  });
})();
</script>
</body>
</html>
"""
