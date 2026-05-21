(function () {
  if (!document.getElementById("form")) return;

  /* ═══════════════════════════════════════════════════════════════
     CONFIGURACIÓN — completar con los datos de Azure AD
     ───────────────────────────────────────────────────────────────
     1. Portal Azure → Azure Active Directory → Registros de aplicaciones
     2. Crear nuevo registro (o usar existente)
     3. Copiar "Id. de aplicación (cliente)" → CLIENT_ID
     4. Copiar "Id. de directorio (inquilino)" → TENANT_ID
     5. En "URI de redirección" agregar: el origen de esta página
        Ejemplo: https://dashboard.norjal.com/login.html
     ═══════════════════════════════════════════════════════════════ */
  const CLIENT_ID  = "00000000-0000-0000-0000-000000000000"; // ← reemplazar
  const TENANT_ID  = "00000000-0000-0000-0000-000000000000"; // ← reemplazar
  const DASHBOARD  = "index.html";   // ruta al dashboard después del login
  const DOMAIN     = "@norjal.com";  // único dominio permitido
  const API_BASE   = window.location.port === "5500" ? "http://127.0.0.1:8000" : "";
  /* ═══════════════════════════════════════════════════════════════ */

  /* ── DOM ── */
  const errEl    = document.getElementById("err");
  const emailEl  = document.getElementById("email");
  const passEl   = document.getElementById("password");
  const form     = document.getElementById("form");
  const btnMs    = document.getElementById("btn-ms");
  const msIcon   = document.getElementById("ms-icon");
  const msLabel  = document.getElementById("ms-label");
  const btnLogin = document.getElementById("btn-login");

  /* ── Helpers ── */
  function showError(msg) {
    errEl.textContent = msg;
    errEl.classList.add("visible");
  }
  function clearError() {
    errEl.classList.remove("visible");
    emailEl.classList.remove("invalid");
  }
  function validateDomain(email) {
    return email.toLowerCase().endsWith(DOMAIN);
  }
  function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  /* ── Input listeners ── */
  [emailEl, passEl].forEach(el =>
    el.addEventListener("input", () => { clearError(); el.classList.remove("invalid"); })
  );

  /* ── Form submit ── */
  form.addEventListener("submit", async e => {
    e.preventDefault();
    clearError();
    const email = emailEl.value.trim().toLowerCase();
    const pass  = passEl.value;

    if (!email) {
      showError("Ingresá tu correo electrónico.");
      emailEl.focus();
      return;
    }
    if (!isValidEmail(email)) {
      emailEl.classList.add("invalid");
      showError("El formato del correo no es válido.");
      emailEl.focus();
      return;
    }
    if (!validateDomain(email)) {
      emailEl.classList.add("invalid");
      showError(`Solo se permiten cuentas del dominio ${DOMAIN}.`);
      emailEl.focus();
      return;
    }
    if (!pass) {
      showError("Ingresá tu contraseña.");
      passEl.focus();
      return;
    }

    btnLogin.disabled = true;
    try {
      const fd = new FormData();
      fd.append("email", email);
      fd.append("password", pass);
      const res  = await fetch(API_BASE + "/auth/login", { method: "POST", body: fd, credentials: "include" });
      const data = await res.json();
      if (data.ok) {
        sessionStorage.setItem("auth_account", JSON.stringify({
          name:   data.user.Nombre,
          email:  data.user.Correo,
          puesto: data.user.Puesto,
          area:   data.user.Area,
          ts:     Date.now(),
        }));
        window.location.href = DASHBOARD;
      } else {
        showError(data.error || "Credenciales incorrectas.");
        btnLogin.disabled = false;
      }
    } catch {
      showError("Error de conexión. Intentá de nuevo.");
      btnLogin.disabled = false;
    }
  });

  /* ── Microsoft MSAL ── */
  let pca = null;

  const msalConfig = {
    auth: {
      clientId:   CLIENT_ID,
      authority:  `https://login.microsoftonline.com/${TENANT_ID}`,
      redirectUri: window.location.origin + window.location.pathname,
      navigateToLoginRequestUrl: false,
    },
    cache: {
      cacheLocation: "sessionStorage",
      storeAuthStateInCookie: false,
    },
  };

  const loginRequest = {
    scopes: ["openid", "profile", "email", "User.Read"],
    prompt: "select_account",
  };

  async function initMSAL() {
    if (typeof msal === "undefined") {
      console.warn("[Auth] MSAL no disponible — verificar conexión a internet.");
      return;
    }
    const unconfigured =
      CLIENT_ID === "00000000-0000-0000-0000-000000000000" ||
      TENANT_ID === "00000000-0000-0000-0000-000000000000";

    if (unconfigured) {
      if (btnMs) btnMs.title = "Configurar CLIENT_ID y TENANT_ID en login.js";
      console.warn("[Auth] Azure AD no configurado. Actualizá CLIENT_ID y TENANT_ID.");
      return;
    }

    try {
      pca = new msal.PublicClientApplication(msalConfig);
      if (typeof pca.initialize === "function") await pca.initialize();
      const result = await pca.handleRedirectPromise();
      if (result) handleAuthResult(result);
    } catch (err) {
      console.error("[MSAL init]", err);
    }
  }

  function setMsLoading(loading) {
    if (!btnMs || !msIcon || !msLabel) return;
    btnMs.disabled = loading;
    msIcon.style.display = loading ? "none" : "block";
    if (loading) {
      const s = document.createElement("div");
      s.className = "spinner"; s.id = "ms-spinner";
      btnMs.insertBefore(s, msLabel);
      msLabel.textContent = "Conectando…";
    } else {
      const s = document.getElementById("ms-spinner");
      if (s) s.remove();
      msLabel.textContent = "Microsoft";
    }
  }

  function handleAuthResult(result) {
    if (!result) return;
    const email = (result.account?.username || "").toLowerCase();

    if (!validateDomain(email)) {
      if (pca) {
        pca.logoutPopup({ account: result.account })
           .catch(() => pca.logoutRedirect({ account: result.account }).catch(() => {}));
      }
      setMsLoading(false);
      showError(`Solo cuentas ${DOMAIN} tienen acceso al sistema.\nSe detectó: ${email}`);
      return;
    }

    sessionStorage.setItem("auth_account", JSON.stringify({
      name:    result.account.name || email,
      email:   result.account.username,
      idToken: result.idToken,
      ts:      Date.now(),
    }));

    window.location.href = DASHBOARD;
  }

  if (btnMs) btnMs.addEventListener("click", async () => {
    clearError();

    if (!pca) {
      const unconfigured =
        CLIENT_ID === "00000000-0000-0000-0000-000000000000" ||
        TENANT_ID === "00000000-0000-0000-0000-000000000000";
      showError(
        unconfigured
          ? "Azure AD no está configurado. Editá CLIENT_ID y TENANT_ID en login.js."
          : "La autenticación de Microsoft no está disponible. Recargá la página."
      );
      return;
    }

    setMsLoading(true);
    try {
      const result = await pca.loginPopup(loginRequest);
      handleAuthResult(result);
    } catch (err) {
      setMsLoading(false);
      if (err.errorCode === "user_cancelled" || err.errorCode === "popup_window_error") return;
      if (err.errorCode === "popup_blocked") {
        showError("El popup fue bloqueado por el navegador. Permitilo para este sitio e intentá de nuevo.");
        return;
      }
      showError("No se pudo completar el inicio de sesión con Microsoft. Intentá de nuevo.");
      console.error("[MSAL loginPopup]", err);
    }
  });

  initMSAL();
})();
