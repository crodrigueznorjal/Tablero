    *, *::before, *::after { box-sizing: border-box; }
    html, body {
      margin: 0;
      min-height: 100%;
      background: #080809;
      font-family: "Montserrat", sans-serif;
      font-weight: 400;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
    }
    #root { min-height: 100vh; }

    /* ── Ambient orb ── */
    .dash-orb {
      position: fixed;
      border-radius: 50%;
      pointer-events: none;
      z-index: 0;
      filter: blur(90px);
      will-change: transform;
    }

    /* ── Glass utility ── */
    .glass {
      backdrop-filter: blur(20px) saturate(180%);
      -webkit-backdrop-filter: blur(20px) saturate(180%);
    }

    /* ── KPI card hover ── */
    .kpi-card {
      transition: transform 0.22s ease, box-shadow 0.25s ease, border-color 0.25s ease;
    }
    .kpi-card:hover {
      transform: translateY(-2px);
    }

    /* ── Filter select ── */
    .filter-select {
      width: 100%;
      padding: 9px 12px;
      border-radius: 10px;
      font-size: 12px;
      font-family: 'Montserrat', sans-serif;
      font-weight: 500;
      outline: none;
      cursor: pointer;
      appearance: none;
      -webkit-appearance: none;
      background-repeat: no-repeat;
      background-position: right 10px center;
      background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='12' height='12' viewBox='0 0 24 24' fill='none' stroke='%237B8CB8' stroke-width='2'%3E%3Cpath d='M6 9l6 6 6-6'/%3E%3C/svg%3E");
      transition: border-color 0.2s ease, box-shadow 0.2s ease;
    }
    .filter-select:focus {
      border-color: rgba(200,169,110,0.5) !important;
      box-shadow: 0 0 0 3px rgba(200,169,110,0.08) !important;
      outline: none;
    }

    /* ── Sidebar scrollbar ── */
    .sidebar-scroll::-webkit-scrollbar { width: 2px; }
    .sidebar-scroll::-webkit-scrollbar-track { background: transparent; }
    .sidebar-scroll::-webkit-scrollbar-thumb { background: rgba(200,169,110,0.35); border-radius: 4px; }
    .sidebar-scroll::-webkit-scrollbar-thumb:hover { background: rgba(200,169,110,0.6); }

    /* ── Global scrollbar ── */
    ::-webkit-scrollbar { width: 6px; height: 6px; }
    ::-webkit-scrollbar-track { background: transparent; border-radius: 10px; }
    ::-webkit-scrollbar-thumb { background: rgba(200,169,110,0.4); border-radius: 10px; }
    ::-webkit-scrollbar-thumb:hover { background: rgba(200,169,110,0.65); }

    /* ── Nav item hover ── */
    .nav-item {
      transition: background 0.2s ease, border-color 0.2s ease, box-shadow 0.25s ease, color 0.2s ease;
    }
    .nav-item:hover {
      background: rgba(255,255,255,0.05) !important;
      border-color: rgba(255,255,255,0.08) !important;
      color: rgba(255,255,255,0.72) !important;
    }

    /* ── Button micro-interaction ── */
    button { transition: opacity 0.18s ease, box-shadow 0.2s ease, transform 0.15s ease; }
    button:active:not(:disabled) { transform: scale(0.975); }

    /* ── Range thumb ── */
    .ti-thumb { position:absolute; width:100%; height:4px; background:transparent; pointer-events:none; margin:0; appearance:none; -webkit-appearance:none; }
    .ti-thumb::-webkit-slider-thumb { pointer-events:all; cursor:grab; width:20px; height:20px; border-radius:50%; -webkit-appearance:none; appearance:none; box-shadow:0 2px 8px rgba(255,138,31,0.4); background:#FF8A1F; }
    .ti-thumb::-webkit-slider-thumb:active { cursor:grabbing; transform:scale(1.15); }
    .ti-thumb::-moz-range-thumb { pointer-events:all; cursor:grab; width:20px; height:20px; border-radius:50%; border:none; box-shadow:0 2px 8px rgba(255,138,31,0.4); background:#FF8A1F; }

    /* ── Keyframes ── */
    @keyframes spin { to { transform: rotate(360deg); } }
    @keyframes ambOrb {
      0%,100% { transform: translate(0,0) scale(1); opacity:.7; }
      40%      { transform: translate(18px,-22px) scale(1.06); opacity:.9; }
      70%      { transform: translate(-12px,14px) scale(.94); opacity:.55; }
    }
    @keyframes ambOrb2 {
      0%,100% { transform: translate(0,0) scale(1); opacity:.5; }
      35%      { transform: translate(-20px,16px) scale(1.08); opacity:.75; }
      68%      { transform: translate(15px,-10px) scale(.92); opacity:.4; }
    }
    @keyframes fadeIn { from { opacity:0; transform:translateY(6px); } to { opacity:1; transform:translateY(0); } }

    /* ── Responsive zoom ── */
    @media (min-width: 1920px) { body { zoom: 1; } }
    @media (max-width: 1919px) and (min-width: 1441px) { body { zoom: 0.9; } }
    @media (max-width: 1440px) and (min-width: 1281px) { body { zoom: 0.8; } }
    @media (max-width: 1280px) and (min-width: 1025px) { body { zoom: 0.67; } }
    @media (max-width: 1024px) and (min-width: 769px) { body { zoom: 0.6; } }
    @media (max-width: 768px) and (min-width: 481px) { body { zoom: 1; } }
    @media (max-width: 480px) { body { zoom: 1; } }
    @media (max-height: 500px) and (orientation: landscape) { body { zoom: 0.8; } }
