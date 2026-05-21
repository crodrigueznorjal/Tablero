*, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }

html, body {
  height: 100%;
  background: #070708;
  font-family: 'Montserrat', sans-serif;
  font-weight: 400;
  color: rgba(255,255,255,0.88);
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
  overflow: hidden;
}

/* ── Fondos decorativos ── */
.bg-video {
  position: fixed; inset: 0; z-index: 0;
  width: 100%; height: 100%;
  object-fit: cover;
  pointer-events: none;
  opacity: 0.55;
}
.bg-overlay {
  position: fixed; inset: 0; z-index: 0;
  background: linear-gradient(
    to bottom,
    rgba(7,7,8,0.62) 0%,
    rgba(7,7,8,0.48) 50%,
    rgba(7,7,8,0.72) 100%
  );
  pointer-events: none;
}
.bg-grid {
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background-image:
    linear-gradient(rgba(255,255,255,0.024) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.024) 1px, transparent 1px);
  background-size: 52px 52px;
}
.bg-glow {
  position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background:
    radial-gradient(ellipse 100% 60% at 50% -8%,  rgba(255,255,255,0.025) 0%, transparent 65%),
    radial-gradient(ellipse  55% 45% at 108% 108%, rgba(255,255,255,0.015) 0%, transparent 55%);
}
.orb {
  position: fixed; border-radius: 50%; pointer-events: none;
  filter: blur(100px); z-index: 0;
  width: 560px; height: 560px;
  top: -260px; left: 50%; transform: translateX(-50%);
  background: rgba(255,255,255,0.015);
}

/* ── Page wrapper — scale(0.9) iguala al 90% de zoom del browser ── */
.page {
  position: relative; z-index: 1;
  min-height: 100vh;
  display: flex; flex-direction: column;
  align-items: center; justify-content: center;
  padding: 24px;
  transform: scale(0.9);
}

/* ── Card ── */
@keyframes fadeUp {
  from { opacity: 0; transform: translateY(18px); }
  to   { opacity: 1; transform: translateY(0); }
}

.card {
  position: relative;
  width: 100%; max-width: 392px;
  padding: 48px 44px 40px;
  background: rgba(7,7,8,0.01);   /* ← transparencia: 0.0 (vidrio puro) — 1.0 (sólido) */
  backdrop-filter: blur(6px);     /* ← blur del vidrio esmerilado */
  -webkit-backdrop-filter: blur(28px);
  border-radius: 18px;             /* ← redondeo de esquinas */
  border: 1px solid rgba(255,255,255,0.09);
  overflow: hidden;
  animation: fadeUp 0.55s cubic-bezier(0.22,1,0.36,1) forwards;
}

.card::before {
  content: '';
  position: absolute; top: 0; left: 0; right: 0; height: 1px;
  background: linear-gradient(90deg,
    transparent 0%, rgba(255,255,255,0.5) 22%,
    rgba(255,255,255,0.22) 72%, transparent 100%);
}

@keyframes scan {
  0%   { top: -2px; opacity: 0; }
  4%   {            opacity: 0.7; }
  96%  {            opacity: 0.3; }
  100% { top: 102%; opacity: 0; }
}
.card::after {
  content: '';
  position: absolute; left: 0; right: 0; height: 1px;
  background: linear-gradient(90deg, transparent,
    rgba(255,255,255,0.05), rgba(255,255,255,0.09),
    rgba(255,255,255,0.05), transparent);
  animation: scan 9s linear infinite;
  pointer-events: none;
}

.corner { position: absolute; width: 14px; height: 14px; }
.corner-tl { top:0; left:0;    border-top:1.5px solid rgba(255,255,255,0.45); border-left:1.5px solid rgba(255,255,255,0.45); }
.corner-tr { top:0; right:0;   border-top:1.5px solid rgba(255,255,255,0.45); border-right:1.5px solid rgba(255,255,255,0.45); }
.corner-bl { bottom:0; left:0; border-bottom:1.5px solid rgba(255,255,255,0.15); border-left:1.5px solid rgba(255,255,255,0.15); }
.corner-br { bottom:0; right:0;border-bottom:1.5px solid rgba(255,255,255,0.15); border-right:1.5px solid rgba(255,255,255,0.15); }

/* ── Brand ── */
.brand {
  display: flex; align-items: center; gap: 14px;
  margin-bottom: 42px;
}
.brand-logo {
  width: 42px; height: 42px; border-radius: 9px;
  overflow: hidden; border: 1.5px solid rgba(255,255,255,0.22); flex-shrink: 0;
  background: transparent;
}
.brand-logo img { width: 100%; height: 100%; object-fit: contain; display: block; }
.brand-fb {
  width: 100%; height: 100%; display: flex; align-items: center; justify-content: center;
  background: rgba(255,255,255,0.05);
}
.brand-name {
  font-size: 15px; font-weight: 300; letter-spacing: 0.48em;
  color: rgba(255,255,255,0.88); text-transform: uppercase; line-height: 1; margin-bottom: 6px;
}
.brand-sub {
  font-size: 9px; font-weight: 400; letter-spacing: 0.2em;
  color: rgba(255,255,255,0.27); text-transform: uppercase;
}

/* ── Error banner ── */
.error-banner {
  display: none;
  background: rgba(239,68,68,0.07);
  border-left: 2px solid rgba(239,68,68,0.55);
  padding: 10px 14px;
  margin-bottom: 24px;
  font-size: 11px; font-weight: 400;
  color: rgba(248,113,113,0.9);
  letter-spacing: 0.03em; line-height: 1.5;
}
.error-banner.visible { display: block; }

/* ── Inputs ── */
.form-group { margin-bottom: 30px; }

.form-label {
  display: block;
  font-size: 8.5px; font-weight: 400; letter-spacing: 0.24em;
  color: rgba(255,255,255,0.3); text-transform: uppercase; margin-bottom: 11px;
}

.form-input {
  width: 100%; background: transparent;
  border: none; border-bottom: 1px solid rgba(255,255,255,0.1);
  padding: 7px 0 10px;
  font-size: 13px; font-weight: 400;
  font-family: 'Montserrat', sans-serif;
  color: rgba(255,255,255,0.88); outline: none;
  letter-spacing: 0.04em;
  transition: border-color 0.25s ease;
  -webkit-appearance: none;
}
.form-input::placeholder {
  color: rgba(255,255,255,0.13); font-weight: 300;
  font-size: 12px; letter-spacing: 0.04em;
}
.form-input:focus { border-bottom-color: rgba(255,255,255,0.5); }
.form-input.invalid { border-bottom-color: rgba(239,68,68,0.55); }

.form-input:-webkit-autofill,
.form-input:-webkit-autofill:focus {
  -webkit-box-shadow: 0 0 0 100px rgba(7,7,8,0.9) inset;
  -webkit-text-fill-color: rgba(255,255,255,0.88);
  transition: background-color 9999s;
}

.forgot-row { display: flex; justify-content: flex-end; margin-top: 8px; }
.forgot {
  font-size: 9.5px; font-weight: 400; letter-spacing: 0.07em;
  color: rgba(255,255,255,0.24); text-decoration: none; transition: color 0.22s;
}
.forgot:hover { color: rgba(255,255,255,0.65); }

/* ── Botón primario ── */
.btn-primary {
  width: 100%; height: 44px; margin-top: 6px;
  background: rgba(255,255,255,0.92);
  border: none; cursor: pointer;
  font-family: 'Montserrat', sans-serif;
  font-size: 10px; font-weight: 400; letter-spacing: 0.28em;
  color: #0a0a0c; text-transform: uppercase;
  transition: opacity 0.2s, transform 0.15s;
  display: flex; align-items: center; justify-content: center; gap: 8px;
}
.btn-primary:hover  { opacity: 0.86; transform: translateY(-1px); }
.btn-primary:active { opacity: 1;    transform: translateY(0); }
.btn-primary:disabled { opacity: 0.45; cursor: not-allowed; transform: none; }

.btn-arrow { opacity: 0.7; transition: transform 0.2s; flex-shrink: 0; }
.btn-primary:hover:not(:disabled) .btn-arrow { transform: translateX(3px); opacity: 1; }

/* ── Divider ── */
.divider {
  display: flex; align-items: center; gap: 14px; margin: 26px 0;
}
.divider::before, .divider::after {
  content: ''; flex: 1; height: 1px; background: rgba(255,255,255,0.06);
}
.divider-text {
  font-size: 8px; font-weight: 400; letter-spacing: 0.2em;
  color: rgba(255,255,255,0.2); text-transform: uppercase; white-space: nowrap;
}

/* ── Botón Microsoft ── */
.btn-ms {
  width: 100%; height: 44px;
  display: flex; align-items: center; justify-content: center; gap: 12px;
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.09);
  cursor: pointer;
  font-family: 'Montserrat', sans-serif;
  font-size: 11px; font-weight: 400; letter-spacing: 0.09em;
  color: rgba(255,255,255,0.55);
  transition: background 0.22s, border-color 0.22s, color 0.22s, transform 0.15s;
}
.btn-ms:hover:not(:disabled) {
  background: rgba(255,255,255,0.075);
  border-color: rgba(255,255,255,0.16);
  color: rgba(255,255,255,0.82);
  transform: translateY(-1px);
}
.btn-ms:active:not(:disabled) { transform: translateY(0); }
.btn-ms:disabled { opacity: 0.4; cursor: not-allowed; }

@keyframes spin { to { transform: rotate(360deg); } }
.spinner {
  width: 14px; height: 14px; border-radius: 50%;
  border: 1.5px solid rgba(255,255,255,0.15);
  border-top-color: rgba(255,255,255,0.6);
  animation: spin 0.7s linear infinite; flex-shrink: 0;
}

/* ── Footer de la card ── */
.card-footer {
  margin-top: 30px; padding-top: 18px;
  border-top: 1px solid rgba(255,255,255,0.04);
  display: flex; justify-content: space-between; align-items: center;
}
.footer-tag {
  font-size: 8px; font-weight: 400; letter-spacing: 0.18em;
  color: rgba(255,255,255,0.15); text-transform: uppercase;
}

/* ── Status bar ── */
.status-bar { margin-top: 26px; display: flex; align-items: center; gap: 10px; }

@keyframes blink {
  0%, 100% { opacity: 0.45; }
  50%       { opacity: 1; }
}
.status-dot {
  width: 5px; height: 5px; border-radius: 50%;
  background: rgba(74,222,128,0.6); flex-shrink: 0;
  animation: blink 2.6s ease-in-out infinite;
}
.status-text {
  font-size: 8px; font-weight: 400; letter-spacing: 0.2em;
  color: rgba(255,255,255,0.13); text-transform: uppercase;
}

@media (max-width: 480px) {
  .card { padding: 40px 28px 32px; }
}
