<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Norjal · Acceso</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@300;400&display=swap" rel="stylesheet" />
  <link rel="stylesheet" href="css/login.css" />

  <!-- MSAL Browser — Microsoft Authentication Library -->
  <script src="https://alcdn.msauth.net/browser/2.36.0/js/msal-browser.min.js"></script>
</head>
<body>

<video class="bg-video" autoplay muted loop playsinline preload="auto">
  <source src="assets/Animacin_cinematogrfica_futuri_Kling_30__22048.webm" type="video/webm" />
</video>
<div class="bg-overlay"></div>
<div class="bg-grid"></div>
<div class="bg-glow"></div>
<div class="orb"></div>

<div class="page">
  <div class="card">

    <div class="corner corner-tl"></div>
    <div class="corner corner-tr"></div>
    <div class="corner corner-bl"></div>
    <div class="corner corner-br"></div>

    <!-- Brand -->
    <div class="brand">
      <div class="brand-logo">
        <img src="assets/Norjal Negro.png" alt="Norjal"
             style="filter: brightness(0) invert(1); object-fit: contain;"
             onerror="this.outerHTML='<div class=&quot;brand-fb&quot;><svg width=&quot;22&quot; height=&quot;22&quot; viewBox=&quot;0 0 22 22&quot; fill=&quot;none&quot;><rect x=&quot;1&quot; y=&quot;1&quot; width=&quot;9&quot; height=&quot;9&quot; stroke=&quot;rgba(255,255,255,.55)&quot; stroke-width=&quot;.8&quot;/><rect x=&quot;12&quot; y=&quot;1&quot; width=&quot;9&quot; height=&quot;9&quot; stroke=&quot;rgba(255,255,255,.3)&quot; stroke-width=&quot;.8&quot;/><rect x=&quot;1&quot; y=&quot;12&quot; width=&quot;9&quot; height=&quot;9&quot; stroke=&quot;rgba(255,255,255,.3)&quot; stroke-width=&quot;.8&quot;/><rect x=&quot;12&quot; y=&quot;12&quot; width=&quot;9&quot; height=&quot;9&quot; stroke=&quot;rgba(255,255,255,.15)&quot; stroke-width=&quot;.8&quot;/></svg></div>'" />
      </div>
      <div>
        <div class="brand-name">Norjal</div>
        <div class="brand-sub">Análisis comercial</div>
      </div>
    </div>

    <!-- Error -->
    <div class="error-banner" id="err"></div>

    <!-- Form -->
    <form id="form" method="post" action="/auth/login" autocomplete="on" novalidate>
      <div class="form-group">
        <label class="form-label" for="email">Correo electrónico</label>
        <input class="form-input" type="email" id="email" name="email"
               placeholder="usuario@norjal.com" autocomplete="email" />
      </div>
      <div class="form-group">
        <label class="form-label" for="password">Contraseña</label>
        <input class="form-input" type="password" id="password" name="password"
               placeholder="••••••••" autocomplete="current-password" />
        <div class="forgot-row">
          <a class="forgot" href="/auth/reset">olvidé mi contraseña</a>
        </div>
      </div>
      <button class="btn-primary" type="submit" id="btn-login">
        Iniciar sesión
        <svg class="btn-arrow" width="13" height="13" viewBox="0 0 13 13" fill="none">
          <path d="M2.5 6.5H10.5M10.5 6.5L7 3M10.5 6.5L7 10"
                stroke="currentColor" stroke-width="1"
                stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      </button>
    </form>


<div class="card-footer">
      <span class="footer-tag">v 2.0</span>
      <span class="footer-tag">Acceso restringido</span>
    </div>
  </div>

  <div class="status-bar">
    <div class="status-dot"></div>
    <span class="status-text">
      Sistema operativo &nbsp;·&nbsp; Conexión segura &nbsp;·&nbsp; auth-node-01
    </span>
  </div>
</div>

<script src="js/login.js" defer></script>

</body>
</html>
