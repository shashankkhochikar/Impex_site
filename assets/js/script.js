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
  refreshWhatsAppLinks();
});

document.addEventListener("impex:i18nready", () => {
  refreshInjectedNavLabels();
  refreshWhatsAppLinks();
});

function refreshInjectedNavLabels() {
  document.querySelectorAll("[data-i18n-nav]").forEach((el) => {
    const key = el.getAttribute("data-i18n-nav");
    if (key) el.textContent = i18nText(key, el.textContent);
  });
}

function refreshWhatsAppLinks() {
  const prefill = encodeURIComponent(
    i18nText("common.whatsappPrefill", "Hi Impex, I'd like to discuss a project.")
  );
  const href = `https://wa.me/919503008804?text=${prefill}`;
  document.querySelectorAll("[data-whatsapp-link]").forEach((a) => {
    a.setAttribute("href", href);
  });
}

function enhanceServicesDropdown() {
  const desktopMq = window.matchMedia("(min-width: 1024px)");

  document.querySelectorAll("header nav > a[href='services.html']").forEach((link) => {
    if (link.closest(".nav-services")) return;

    const wrap = document.createElement("div");
    wrap.className = "nav-services relative";

    link.classList.add("nav-services__trigger");
    link.setAttribute("aria-haspopup", "true");
    link.setAttribute("aria-expanded", "false");

    const menu = document.createElement("div");
    menu.className = "nav-services__menu";

    const panel = document.createElement("div");
    panel.className = "nav-services__menu-panel";
    panel.setAttribute("role", "menu");

    const all = document.createElement("a");
    all.href = "services.html";
    all.className = "nav-services__item";
    all.textContent = i18nText("nav.allServices", "All Services");
    all.setAttribute("data-i18n-nav", "nav.allServices");
    all.setAttribute("role", "menuitem");
    panel.appendChild(all);

    getServiceLinks().forEach((s) => {
      const a = document.createElement("a");
      a.href = s.href;
      a.className = "nav-services__item";
      a.textContent = s.label;
      a.setAttribute("data-i18n-nav", s.key);
      a.setAttribute("role", "menuitem");
      panel.appendChild(a);
    });

    menu.appendChild(panel);
    link.parentNode.insertBefore(wrap, link);
    wrap.appendChild(link);
    wrap.appendChild(menu);

    const setOpen = (open) => {
      wrap.classList.toggle("is-open", open);
      link.setAttribute("aria-expanded", open ? "true" : "false");
    };

    const syncExpanded = () => {
      const open =
        wrap.classList.contains("is-open") ||
        wrap.matches(":hover") ||
        wrap.contains(document.activeElement);
      link.setAttribute("aria-expanded", open ? "true" : "false");
    };

    // Desktop: click toggles dropdown instead of navigating away
    link.addEventListener("click", (event) => {
      if (!desktopMq.matches) return;
      event.preventDefault();
      setOpen(!wrap.classList.contains("is-open"));
    });

    wrap.addEventListener("mouseenter", syncExpanded);
    wrap.addEventListener("mouseleave", () => {
      if (!wrap.classList.contains("is-open")) {
        link.setAttribute("aria-expanded", "false");
      }
    });
    wrap.addEventListener("focusin", () => link.setAttribute("aria-expanded", "true"));
    wrap.addEventListener("focusout", (e) => {
      if (!wrap.contains(e.relatedTarget)) {
        setOpen(false);
      }
    });

    document.addEventListener("click", (event) => {
      if (!wrap.contains(event.target)) setOpen(false);
    });

    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") setOpen(false);
    });

    desktopMq.addEventListener("change", () => setOpen(false));
  });
}

function enhanceMobileServices() {
  const overlay = document.getElementById("mobile-menu-overlay");
  if (!overlay || overlay.querySelector(".mobile-services")) return;

  const servicesLink =
    overlay.querySelector(".site-mobile-menu__services-seed") ||
    overlay.querySelector("a[href='services.html']");
  if (!servicesLink) return;

  const panelId = "mobile-services-panel";
  const block = document.createElement("div");
  block.className = "mobile-services";

  const toggle = document.createElement("button");
  toggle.type = "button";
  toggle.className = "mobile-services__toggle";
  toggle.setAttribute("aria-expanded", "false");
  toggle.setAttribute("aria-controls", panelId);

  const toggleLabel = document.createElement("span");
  toggleLabel.textContent = i18nText("nav.services", "Services");
  toggleLabel.setAttribute("data-i18n-nav", "nav.services");
  toggle.appendChild(toggleLabel);

  const chevron = document.createElement("span");
  chevron.className = "mobile-services__chevron";
  chevron.setAttribute("aria-hidden", "true");
  chevron.innerHTML =
    '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path stroke-linecap="round" stroke-linejoin="round" d="M6 9l6 6 6-6"/></svg>';
  toggle.appendChild(chevron);

  const panel = document.createElement("div");
  panel.id = panelId;
  panel.className = "mobile-services__panel";
  panel.hidden = true;

  const all = document.createElement("a");
  all.href = "services.html";
  all.textContent = i18nText("nav.allServices", "All Services");
  all.setAttribute("data-i18n-nav", "nav.allServices");
  panel.appendChild(all);

  getServiceLinks().forEach((s) => {
    const a = document.createElement("a");
    a.href = s.href;
    a.textContent = s.label;
    a.setAttribute("data-i18n-nav", s.key);
    panel.appendChild(a);
  });

  const setOpen = (open) => {
    block.classList.toggle("is-open", open);
    toggle.setAttribute("aria-expanded", open ? "true" : "false");
    panel.hidden = !open;
  };

  toggle.addEventListener("click", (e) => {
    e.preventDefault();
    e.stopPropagation();
    setOpen(!block.classList.contains("is-open"));
  });

  block.appendChild(toggle);
  block.appendChild(panel);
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
    overlay.hidden = false;
    // Force reflow so the open transition runs after unhiding
    void overlay.offsetWidth;
    overlay.classList.add("is-open");
    btn.setAttribute("aria-expanded", "true");
    setBodyLock(true);
    if (lines[0]) lines[0].style.transform = "translateY(3.5px) rotate(45deg)";
    if (lines[1]) lines[1].style.transform = "translateY(-3.5px) rotate(-45deg)";
  };

  const closeMenu = () => {
    overlay.classList.remove("is-open");
    btn.setAttribute("aria-expanded", "false");
    setBodyLock(false);
    if (lines[0]) lines[0].style.transform = "none";
    if (lines[1]) lines[1].style.transform = "none";
    window.setTimeout(() => {
      if (!overlay.classList.contains("is-open")) overlay.hidden = true;
    }, 300);
  };

  const isOpen = () => overlay.classList.contains("is-open");

  btn.setAttribute("aria-expanded", "false");
  btn.setAttribute("aria-controls", "mobile-menu-overlay");

  btn.addEventListener("click", (e) => {
    e.stopPropagation();
    if (isOpen()) closeMenu();
    else openMenu();
  });

  const bindCloseLinks = () => {
    overlay.querySelectorAll("a").forEach((a) => {
      if (a.dataset.closeBound) return;
      a.dataset.closeBound = "1";
      a.addEventListener("click", closeMenu);
    });
  };

  bindCloseLinks();

  // Re-bind after dynamic service links are injected
  const observer = new MutationObserver(bindCloseLinks);
  observer.observe(overlay, { childList: true, subtree: true });

  document.addEventListener("keydown", (e) => {
    if (e.key === "Escape" && isOpen()) closeMenu();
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

// Format cards → fullscreen reference preview (video / animated demo / image)
document.addEventListener("DOMContentLoaded", () => {
  const cards = document.querySelectorAll(".format-preview-card");
  const lightbox = document.getElementById("format-preview-lightbox");
  if (!cards.length || !lightbox) return;

  const img = lightbox.querySelector(".format-lightbox__img");
  const video = lightbox.querySelector(".format-lightbox__video");
  const demoHost = lightbox.querySelector(".format-lightbox__demo");
  const caption = lightbox.querySelector(".format-lightbox__caption");
  const note = lightbox.querySelector(".format-lightbox__note");
  const closeBtn = lightbox.querySelector(".format-lightbox__close");
  let lastFocus = null;
  let activeMode = "image";

  const hideSurface = (el) => {
    if (!el) return;
    el.hidden = true;
  };

  const showSurface = (el) => {
    if (!el) return;
    el.hidden = false;
  };

  const resetMedia = () => {
    if (video) {
      try {
        video.pause();
      } catch (_) {}
      video.removeAttribute("src");
      video.load();
      hideSurface(video);
    }
    if (img) {
      img.removeAttribute("src");
      img.alt = "";
      hideSurface(img);
    }
    if (demoHost) {
      demoHost.innerHTML = "";
      hideSurface(demoHost);
    }
    if (note) hideSurface(note);
    activeMode = "image";
  };

  const escapeAttr = (value) =>
    String(value || "")
      .replace(/&/g, "&amp;")
      .replace(/"/g, "&quot;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;");

  const buildDemo = (type, posterSrc, posterAlt) => {
    const safeSrc = escapeAttr(posterSrc);
    const safeAlt = escapeAttr(posterAlt);
    const bg = `<img class="format-demo__bg" src="${safeSrc}" alt="${safeAlt}" />`;

    const demos = {
      scroll: `
        <div class="format-demo" data-demo-type="scroll">
          ${bg}
          <div class="format-demo__scroll" aria-hidden="true">
            <div class="format-demo__scroll-track">
              <span>Your brand offer scrolls here during live news · Call now · Limited-time launch</span>
              <span>Your brand offer scrolls here during live news · Call now · Limited-time launch</span>
            </div>
          </div>
        </div>`,
      aston: `
        <div class="format-demo" data-demo-type="aston">
          ${bg}
          <div class="format-demo__aston" aria-hidden="true">
            <div class="format-demo__aston-accent"></div>
            <div class="format-demo__aston-body">
              <div class="format-demo__aston-brand">Sponsored by Your Brand</div>
              <div class="format-demo__aston-line">Lower-third presence while the story continues</div>
            </div>
          </div>
        </div>`,
      lband: `
        <div class="format-demo" data-demo-type="lband">
          ${bg}
          <div class="format-demo__lband" aria-hidden="true">
            <div class="format-demo__lband-side">
              <div class="format-demo__lband-logo">LOGO</div>
              <div class="format-demo__lband-logo">ADS</div>
            </div>
            <div class="format-demo__lband-bottom">
              <div class="format-demo__lband-text">Your Brand · L Band</div>
            </div>
          </div>
        </div>`,
      breaking: `
        <div class="format-demo" data-demo-type="breaking">
          ${bg}
          <div class="format-demo__breaking-badge" aria-hidden="true">Breaking</div>
          <div class="format-demo__breaking-band" aria-hidden="true">
            <div class="format-demo__breaking-sponsor">Presented by Your Brand</div>
            <div class="format-demo__breaking-copy">Brand presence tied to high-attention coverage windows</div>
          </div>
        </div>`,
      headline: `
        <div class="format-demo" data-demo-type="headline">
          ${bg}
          <div class="format-demo__headline-top" aria-hidden="true">
            <span class="format-demo__headline-show">Headline Hour</span>
            <span class="format-demo__headline-sponsor">Brought to you by Your Brand</span>
          </div>
          <div class="format-demo__headline-list" aria-hidden="true">
            <div class="format-demo__headline-item"><strong>01</strong> City update — regional brief</div>
            <div class="format-demo__headline-item"><strong>02</strong> Market watch — midday roundup</div>
            <div class="format-demo__headline-item"><strong>03</strong> Community desk — tonight</div>
          </div>
        </div>`,
    };

    return demos[type] || null;
  };

  const showImage = (source, titleText) => {
    if (!img || !source) return false;
    hideSurface(video);
    hideSurface(demoHost);
    img.src = source.currentSrc || source.src;
    img.alt = source.alt || titleText || "Format preview";
    showSurface(img);
    if (note) hideSurface(note);
    activeMode = "image";
    return true;
  };

  const openPreview = (card) => {
    const source = card.querySelector("img");
    const title = card.querySelector("h3");
    const titleText = title ? title.textContent.trim() : "Format reference";
    const preview = (card.dataset.preview || "").toLowerCase();
    const videoSrc = card.dataset.videoSrc || "";
    const demoType = (card.dataset.demo || "").toLowerCase();

    lastFocus = document.activeElement;
    resetMedia();
    if (caption) caption.textContent = titleText;

    let opened = false;

    if (preview === "video" && video && videoSrc) {
      hideSurface(img);
      hideSurface(demoHost);
      video.src = videoSrc;
      showSurface(video);
      if (note) hideSurface(note);
      activeMode = "video";
      opened = true;
      const playPromise = video.play();
      if (playPromise && typeof playPromise.catch === "function") {
        playPromise.catch(() => {
          /* Autoplay may be blocked; controls remain available. */
        });
      }
      video.onerror = () => {
        if (activeMode !== "video") return;
        resetMedia();
        showImage(source, titleText);
      };
    } else if (preview === "demo" && demoHost && demoType) {
      const markup = buildDemo(
        demoType,
        source ? source.currentSrc || source.src : "",
        source ? source.alt : titleText
      );
      if (markup) {
        hideSurface(img);
        hideSurface(video);
        demoHost.innerHTML = markup;
        showSurface(demoHost);
        if (note) showSurface(note);
        activeMode = "demo";
        opened = true;
      }
    }

    if (!opened) {
      if (!showImage(source, titleText)) return;
    }

    lightbox.hidden = false;
    lightbox.setAttribute("aria-hidden", "false");
    requestAnimationFrame(() => lightbox.classList.add("is-open"));
    document.body.classList.add("format-lightbox-open");
    closeBtn?.focus();
  };

  const closePreview = () => {
    if (lightbox.hidden) return;
    lightbox.classList.remove("is-open");
    lightbox.setAttribute("aria-hidden", "true");
    document.body.classList.remove("format-lightbox-open");

    if (video) {
      try {
        video.pause();
      } catch (_) {}
    }

    const finish = () => {
      lightbox.hidden = true;
      resetMedia();
      if (caption) caption.textContent = "";
      if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
      lastFocus = null;
    };

    window.setTimeout(finish, 250);
  };

  cards.forEach((card) => {
    card.addEventListener("click", () => openPreview(card));
    card.addEventListener("keydown", (event) => {
      if (event.key === "Enter" || event.key === " ") {
        event.preventDefault();
        openPreview(card);
      }
    });
  });

  closeBtn?.addEventListener("click", (event) => {
    event.stopPropagation();
    closePreview();
  });

  lightbox.addEventListener("click", (event) => {
    if (event.target === lightbox) closePreview();
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && !lightbox.hidden) closePreview();
  });
});
