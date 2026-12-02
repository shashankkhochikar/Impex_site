/**
 * Impex Multiservices — client-side EN/MR i18n
 * Attributes:
 *   data-i18n="key.path"           → textContent
 *   data-i18n-html="key.path"      → innerHTML (for <br> / inline markup)
 *   data-i18n-alt="key.path"       → img alt
 *   data-i18n-aria="key.path"      → aria-label
 *   data-i18n-title="key.path"     → title attribute
 *   data-i18n-placeholder="key"    → placeholder
 */
(function () {
  const STORAGE_KEY = "impex-lang";
  const SUPPORTED = ["en", "mr"];
  const DEFAULT_LANG = "en";

  let dictionaries = { en: null, mr: null };
  let currentLang = DEFAULT_LANG;
  let ready = false;

  function getByPath(obj, path) {
    if (!obj || !path) return undefined;
    return path.split(".").reduce((acc, key) => {
      if (acc == null) return undefined;
      return acc[key];
    }, obj);
  }

  function t(key, fallback) {
    const dict = dictionaries[currentLang] || dictionaries.en;
    const val = getByPath(dict, key);
    if (typeof val === "string") return val;
    const enVal = getByPath(dictionaries.en, key);
    if (typeof enVal === "string") return enVal;
    return fallback != null ? fallback : key;
  }

  function applyToElement(el) {
    if (el.hasAttribute("data-i18n")) {
      const key = el.getAttribute("data-i18n");
      const val = t(key, el.textContent);
      el.textContent = val;
    }
    if (el.hasAttribute("data-i18n-html")) {
      const key = el.getAttribute("data-i18n-html");
      const val = t(key, el.innerHTML);
      el.innerHTML = val;
    }
    if (el.hasAttribute("data-i18n-alt")) {
      el.setAttribute("alt", t(el.getAttribute("data-i18n-alt"), el.getAttribute("alt") || ""));
    }
    if (el.hasAttribute("data-i18n-aria")) {
      el.setAttribute("aria-label", t(el.getAttribute("data-i18n-aria"), el.getAttribute("aria-label") || ""));
    }
    if (el.hasAttribute("data-i18n-title")) {
      el.setAttribute("title", t(el.getAttribute("data-i18n-title"), el.getAttribute("title") || ""));
    }
    if (el.hasAttribute("data-i18n-placeholder")) {
      el.setAttribute(
        "placeholder",
        t(el.getAttribute("data-i18n-placeholder"), el.getAttribute("placeholder") || "")
      );
    }
  }

  function applyTranslations(root) {
    const scope = root || document;
    const selector =
      "[data-i18n],[data-i18n-html],[data-i18n-alt],[data-i18n-aria],[data-i18n-title],[data-i18n-placeholder]";
    scope.querySelectorAll(selector).forEach(applyToElement);
    if (scope.nodeType === 1 && scope.matches && scope.matches(selector)) {
      applyToElement(scope);
    }

    // Document title via <title data-i18n="...">
    const titleEl = document.querySelector("title[data-i18n]");
    if (titleEl) {
      document.title = t(titleEl.getAttribute("data-i18n"), document.title);
    }

    // Meta description + OG/Twitter content attrs
    document
      .querySelectorAll(
        'meta[name="description"][data-i18n], meta[property="og:title"][data-i18n], meta[property="og:description"][data-i18n], meta[name="twitter:title"][data-i18n], meta[name="twitter:description"][data-i18n]'
      )
      .forEach((meta) => {
        meta.setAttribute(
          "content",
          t(meta.getAttribute("data-i18n"), meta.getAttribute("content") || "")
        );
      });
  }

  function updateToggleUI() {
    document.querySelectorAll("[data-lang-toggle]").forEach((toggle) => {
      toggle.setAttribute("data-active", currentLang);
      toggle.setAttribute("aria-pressed", currentLang === "mr" ? "true" : "false");
      const thumb = toggle.querySelector(".lang-toggle__thumb");
      if (thumb) {
        thumb.setAttribute("data-lang", currentLang);
      }
      toggle.querySelectorAll("[data-lang-option]").forEach((btn) => {
        const lang = btn.getAttribute("data-lang-option");
        const active = lang === currentLang;
        btn.classList.toggle("is-active", active);
        btn.setAttribute("aria-pressed", active ? "true" : "false");
      });
    });
  }

  function setDocumentLang(lang) {
    document.documentElement.lang = lang;
    document.documentElement.setAttribute("data-lang", lang);
    document.documentElement.classList.toggle("lang-mr", lang === "mr");
    document.documentElement.classList.toggle("lang-en", lang === "en");
  }

  function revealBody() {
    document.documentElement.classList.remove("i18n-pending");
  }

  async function loadDictionaries() {
    // Prefer embedded bundle (works on file:// and static hosts)
    if (window.IMPEX_I18N && window.IMPEX_I18N.en && window.IMPEX_I18N.mr) {
      dictionaries.en = window.IMPEX_I18N.en;
      dictionaries.mr = window.IMPEX_I18N.mr;
      return;
    }
    const base =
      document.querySelector("script[data-i18n-base]")?.getAttribute("data-i18n-base") ||
      "assets/i18n";
    const [enRes, mrRes] = await Promise.all([
      fetch(`${base}/en.json`),
      fetch(`${base}/mr.json`),
    ]);
    if (!enRes.ok || !mrRes.ok) {
      throw new Error("Failed to load locale files");
    }
    dictionaries.en = await enRes.json();
    dictionaries.mr = await mrRes.json();
  }

  function setLanguage(lang, { persist = true, announce = true } = {}) {
    if (!SUPPORTED.includes(lang)) lang = DEFAULT_LANG;
    currentLang = lang;
    if (persist) {
      try {
        localStorage.setItem(STORAGE_KEY, lang);
      } catch (_) {}
    }
    setDocumentLang(lang);
    if (ready) {
      applyTranslations();
      updateToggleUI();
      document.dispatchEvent(
        new CustomEvent("impex:langchange", { detail: { lang } })
      );
    }
    if (announce) {
      const live = document.getElementById("i18n-live");
      if (live) {
        live.textContent = lang === "mr" ? "भाषा: मराठी" : "Language: English";
      }
    }
  }

  function bindToggles() {
    document.querySelectorAll("[data-lang-toggle]").forEach((toggle) => {
      if (toggle.dataset.bound === "1") return;
      toggle.dataset.bound = "1";

      toggle.querySelectorAll("[data-lang-option]").forEach((btn) => {
        btn.addEventListener("click", (e) => {
          e.preventDefault();
          e.stopPropagation();
          const lang = btn.getAttribute("data-lang-option");
          if (lang && lang !== currentLang) setLanguage(lang);
        });
      });

      // Whole control as segmented switch: click inactive side
      toggle.addEventListener("keydown", (e) => {
        if (e.key !== "ArrowLeft" && e.key !== "ArrowRight" && e.key !== " ") return;
        e.preventDefault();
        if (e.key === " ") {
          setLanguage(currentLang === "en" ? "mr" : "en");
          return;
        }
        setLanguage(e.key === "ArrowLeft" ? "en" : "mr");
      });
    });
  }

  function readStoredLang() {
    try {
      const stored = localStorage.getItem(STORAGE_KEY);
      if (SUPPORTED.includes(stored)) return stored;
    } catch (_) {}
    return DEFAULT_LANG;
  }

  async function init() {
    currentLang = readStoredLang();
    setDocumentLang(currentLang);

    try {
      await loadDictionaries();
      ready = true;
      applyTranslations();
      bindToggles();
      updateToggleUI();
      document.dispatchEvent(
        new CustomEvent("impex:i18nready", { detail: { lang: currentLang } })
      );
    } catch (err) {
      console.error("[i18n]", err);
      currentLang = DEFAULT_LANG;
      setDocumentLang(DEFAULT_LANG);
    } finally {
      revealBody();
    }
  }

  window.ImpexI18n = {
    t,
    setLanguage,
    getLanguage: () => currentLang,
    applyTranslations,
    init,
  };

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
