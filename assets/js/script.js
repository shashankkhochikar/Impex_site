// script.js - Global Scripts (Navbar, Footer, universal GSAP setups)

gsap.registerPlugin(ScrollTrigger);

const SERVICE_LINK_DEFS = [
  { href: "tv-advertising.html", key: "services.tvAdvertising", fallback: "TV Advertising" },
  { href: "digital-marketing.html", key: "services.digitalMarketing", fallback: "Digital Marketing" },
  { href: "branding.html", key: "services.branding", fallback: "Branding" },
  { href: "printing.html", key: "services.printing", fallback: "Printing" },
  { href: "consulting.html", key: "services.consulting", fallback: "Consulting" },
  { href: "software-development.html", key: "services.softwareDevelopment", fallback: "Software Development" },
];

function i18nText(key, fallback) {
  if (window.ImpexI18n && typeof window.ImpexI18n.t === "function") {
    return window.ImpexI18n.t(key, fallback);
  }
  return fallback;
}

function getServiceLinks() {
  return SERVICE_LINK_DEFS.map((s) => ({
    href: s.href,
    label: i18nText(s.key, s.fallback),
    key: s.key,
  }));
}

/** @deprecated use getServiceLinks(); kept for any external refs */
const SERVICE_LINKS = SERVICE_LINK_DEFS.map((s) => ({ href: s.href, label: s.fallback }));

function currentPage() {
  const path = (window.location.pathname.split("/").pop() || "index.html").toLowerCase();
  return path === "" ? "index.html" : path;
}

function isServiceDetail(page) {
  return SERVICE_LINK_DEFS.some((s) => s.href === page);
}

function bootNav() {
  enhanceServicesDropdown();
  enhanceMobileServices();
  markActiveNav();
  initMobileMenu();
}

document.addEventListener("DOMContentLoaded", () => {
  gsap.from("header", {
    y: -50,
    opacity: 0,
    duration: 1,
    ease: "power3.out",
    delay: 0.2,
  });

  bootNav();
});

document.addEventListener("impex:langchange", () => {
  refreshInjectedNavLabels();
});

document.addEventListener("impex:i18nready", () => {
  refreshInjectedNavLabels();
});

function refreshInjectedNavLabels() {
  document.querySelectorAll("[data-i18n-nav]").forEach((el) => {
    const key = el.getAttribute("data-i18n-nav");
    if (key) el.textContent = i18nText(key, el.textContent);
  });
}

function enhanceServicesDropdown() {
  document.querySelectorAll("header nav > a[href='services.html']").forEach((link) => {
    if (link.closest(".nav-services")) return;

    const wrap = document.createElement("div");
    wrap.className = "nav-services relative";

    link.classList.add("nav-services__trigger");
    link.setAttribute("aria-haspopup", "true");
    link.setAttribute("aria-expanded", "false");

    const menu = document.createElement("div");
    menu.className = "nav-services__menu";
    menu.setAttribute("role", "menu");

    const all = document.createElement("a");
    all.href = "services.html";
    all.className = "nav-services__item";
    all.textContent = i18nText("nav.allServices", "All Services");
    all.setAttribute("data-i18n-nav", "nav.allServices");
    all.setAttribute("role", "menuitem");
    menu.appendChild(all);

    getServiceLinks().forEach((s) => {
      const a = document.createElement("a");
      a.href = s.href;
      a.className = "nav-services__item";
      a.textContent = s.label;
      a.setAttribute("data-i18n-nav", s.key);
      a.setAttribute("role", "menuitem");
      menu.appendChild(a);
    });

    link.parentNode.insertBefore(wrap, link);
    wrap.appendChild(link);
    wrap.appendChild(menu);

    wrap.addEventListener("mouseenter", () => link.setAttribute("aria-expanded", "true"));
    wrap.addEventListener("mouseleave", () => link.setAttribute("aria-expanded", "false"));
    wrap.addEventListener("focusin", () => link.setAttribute("aria-expanded", "true"));
    wrap.addEventListener("focusout", (e) => {
      if (!wrap.contains(e.relatedTarget)) link.setAttribute("aria-expanded", "false");
    });
  });
}

function enhanceMobileServices() {
  const overlay = document.getElementById("mobile-menu-overlay");
  if (!overlay || overlay.querySelector(".mobile-services")) return;

  const servicesLink = overlay.querySelector("a[href='services.html']");
  if (!servicesLink) return;

  const block = document.createElement("div");
  block.className = "mobile-services flex flex-col items-center gap-3 w-full px-4";

  const label = document.createElement("span");
  label.className = "text-xs font-semibold uppercase tracking-widest text-gray-500 py-1";
  label.textContent = i18nText("nav.services", "Services");
  label.setAttribute("data-i18n-nav", "nav.services");
  block.appendChild(label);

  const all = document.createElement("a");
  all.href = "services.html";
  all.className = "text-xs font-semibold uppercase tracking-widest hover:text-gray-400 transition-colors py-1";
  all.textContent = i18nText("nav.allServices", "All Services");
  all.setAttribute("data-i18n-nav", "nav.allServices");
  block.appendChild(all);

  getServiceLinks().forEach((s) => {
    const a = document.createElement("a");
    a.href = s.href;
    a.className = "text-xs font-semibold uppercase tracking-widest text-gray-400 hover:text-white transition-colors py-1";
    a.textContent = s.label;
    a.setAttribute("data-i18n-nav", s.key);
    block.appendChild(a);
  });

  servicesLink.replaceWith(block);
}

function markActiveNav() {
  const page = currentPage();
  const serviceParent = isServiceDetail(page);

  const targets = [
    ...document.querySelectorAll("header nav a[href], #mobile-menu-overlay a[href], footer nav a[href], .nav-services__item"),
  ];

  targets.forEach((a) => {
    const href = (a.getAttribute("href") || "").split("#")[0].toLowerCase();
    if (!href || href.startsWith("http") || href.startsWith("mailto") || href.startsWith("tel")) return;

    const isExact = href === page;
    const isServicesParent = serviceParent && href === "services.html" && !a.classList.contains("nav-services__item");
    const isServiceChild = href === page && a.classList.contains("nav-services__item");

    if (isExact || isServicesParent || isServiceChild) {
      a.classList.add("nav-link--active");
      if (isExact || isServiceChild || (isServicesParent && !serviceParent)) {
        a.setAttribute("aria-current", "page");
      } else if (isServicesParent) {
        a.setAttribute("aria-current", "true");
      }
    }
  });

  // Hide duplicate Contact CTA on contact page
  if (page === "contact.html") {
    document.querySelectorAll("header a[href='contact.html']").forEach((el) => {
      if (el.closest("nav") || el.closest("#mobile-menu-overlay")) return;
      if (el.classList.contains("rounded-full")) el.classList.add("hide-on-contact");
    });
  }
}

function initMobileMenu() {
  const btn = document.getElementById("mobile-menu-btn");
  const overlay = document.getElementById("mobile-menu-overlay");
  if (!btn || !overlay) return;

  const lines = btn.querySelectorAll("span");
  const desktopNavMq = window.matchMedia("(min-width: 1024px)");

  const setBodyLock = (locked) => {
    document.documentElement.classList.toggle("mobile-menu-open", locked);
    document.body.classList.toggle("mobile-menu-open", locked);
  };

  const openMenu = () => {
    overlay.classList.remove("opacity-0", "pointer-events-none", "translate-y-[-10px]");
    overlay.classList.add("opacity-100", "pointer-events-auto", "translate-y-0");
    btn.setAttribute("aria-expanded", "true");
    setBodyLock(true);
    if (lines[0]) lines[0].style.transform = "translateY(3.5px) rotate(45deg)";
    if (lines[1]) lines[1].style.transform = "translateY(-3.5px) rotate(-45deg)";
  };

  const closeMenu = () => {
    overlay.classList.remove("opacity-100", "pointer-events-auto", "translate-y-0");
    overlay.classList.add("opacity-0", "pointer-events-none", "translate-y-[-10px]");
    btn.setAttribute("aria-expanded", "false");
    setBodyLock(false);
    if (lines[0]) lines[0].style.transform = "none";
    if (lines[1]) lines[1].style.transform = "none";
  };

  const isOpen = () => overlay.classList.contains("opacity-100");

  btn.setAttribute("aria-expanded", "false");
  btn.setAttribute("aria-controls", "mobile-menu-overlay");

  btn.addEventListener("click", (e) => {
    e.stopPropagation();
    if (isOpen()) closeMenu();
    else openMenu();
  });

  overlay.querySelectorAll("a").forEach((a) => a.addEventListener("click", closeMenu));

  // Re-bind after dynamic service links are injected
  const observer = new MutationObserver(() => {
    overlay.querySelectorAll("a").forEach((a) => {
      if (a.dataset.closeBound) return;
      a.dataset.closeBound = "1";
      a.addEventListener("click", closeMenu);
    });
  });
  observer.observe(overlay, { childList: true, subtree: true });
  overlay.querySelectorAll("a").forEach((a) => {
    a.dataset.closeBound = "1";
  });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && isOpen()) closeMenu();
  });

  document.addEventListener("click", (e) => {
    if (!isOpen()) return;
    if (overlay.contains(e.target) || btn.contains(e.target)) return;
    closeMenu();
  });

  const onBreakpointChange = () => {
    if (desktopNavMq.matches && isOpen()) closeMenu();
  };
  if (desktopNavMq.addEventListener) {
    desktopNavMq.addEventListener("change", onBreakpointChange);
  } else if (desktopNavMq.addListener) {
    desktopNavMq.addListener(onBreakpointChange);
  }
  window.addEventListener("resize", onBreakpointChange);
}

// Custom cursor (desktop / fine pointer only)
document.addEventListener("DOMContentLoaded", () => {
  const finePointer = window.matchMedia("(hover: hover) and (pointer: fine)").matches;
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (!finePointer || reduceMotion) return;

  document.documentElement.classList.add("has-custom-cursor");

  const dot = document.createElement("div");
  const ring = document.createElement("div");
  dot.className = "impex-cursor";
  ring.className = "impex-cursor-ring";
  document.body.appendChild(dot);
  document.body.appendChild(ring);

  let mouseX = 0;
  let mouseY = 0;
  let ringX = 0;
  let ringY = 0;
  let visible = false;
  let clicking = false;

  const interactiveSelector =
    'a, button, input, textarea, select, label, summary, [role="button"], .cursor-pointer, .service-item';

  const setHover = (on) => {
    dot.classList.toggle("is-hover", on);
    ring.classList.toggle("is-hover", on);
  };

  const scale = () => (clicking ? 0.85 : 1);

  document.addEventListener("mousemove", (e) => {
    mouseX = e.clientX;
    mouseY = e.clientY;
    dot.style.transform = `translate3d(${mouseX}px, ${mouseY}px, 0) scale(${scale()})`;
    if (!visible) {
      visible = true;
      dot.classList.add("is-visible");
      ring.classList.add("is-visible");
      ringX = mouseX;
      ringY = mouseY;
    }
  });

  document.addEventListener("mouseover", (e) => {
    setHover(Boolean(e.target.closest(interactiveSelector)));
  });

  document.addEventListener("mousedown", () => {
    clicking = true;
    dot.style.transform = `translate3d(${mouseX}px, ${mouseY}px, 0) scale(${scale()})`;
  });
  document.addEventListener("mouseup", () => {
    clicking = false;
    dot.style.transform = `translate3d(${mouseX}px, ${mouseY}px, 0) scale(${scale()})`;
  });

  document.addEventListener("mouseleave", () => {
    visible = false;
    clicking = false;
    dot.classList.remove("is-visible");
    ring.classList.remove("is-visible");
  });

  const animateRing = () => {
    ringX += (mouseX - ringX) * 0.18;
    ringY += (mouseY - ringY) * 0.18;
    ring.style.transform = `translate3d(${ringX}px, ${ringY}px, 0) scale(${scale()})`;
    requestAnimationFrame(animateRing);
  };
  requestAnimationFrame(animateRing);
});

// Accordion Exclusive Open Logic
document.addEventListener("DOMContentLoaded", () => {
  const accordions = document.querySelectorAll("details");
  accordions.forEach((accordion) => {
    accordion.addEventListener("click", () => {
      if (!accordion.hasAttribute("open")) {
        accordions.forEach((other) => {
          if (other !== accordion && other.hasAttribute("open")) {
            other.removeAttribute("open");
          }
        });
      }
    });
  });
});
