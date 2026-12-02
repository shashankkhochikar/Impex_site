// contact.js - Contact page animations + mailto / WhatsApp form handoff

document.addEventListener("DOMContentLoaded", () => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (!reduceMotion && typeof gsap !== "undefined") {
    const tl = gsap.timeline();

    tl.fromTo(
      ".text-reveal",
      { y: 40, opacity: 0 },
      { y: 0, opacity: 1, duration: 1.2, ease: "power3.out", delay: 0.2 }
    ).fromTo(
      ".fade-up",
      { y: 20, opacity: 0 },
      { y: 0, opacity: 1, duration: 1, stagger: 0.1, ease: "power3.out" },
      "-=0.8"
    );

    gsap.fromTo(
      "form > div",
      { y: 20, opacity: 0 },
      {
        y: 0,
        opacity: 1,
        duration: 0.8,
        stagger: 0.1,
        ease: "power3.out",
        delay: 0.5,
      }
    );

    gsap.fromTo(
      "form button, form .contact-form-actions a",
      { y: 20, opacity: 0 },
      {
        y: 0,
        opacity: 1,
        duration: 0.8,
        ease: "power3.out",
        delay: 0.9,
      }
    );

    gsap.utils.toArray("section .fade-up").forEach((element) => {
      if (element.closest(".pt-40")) return;
      gsap.fromTo(
        element,
        { y: 40, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 1,
          ease: "power3.out",
          scrollTrigger: {
            trigger: element,
            start: "top 85%",
            toggleActions: "play none none reverse",
          },
        }
      );
    });
  }

  const form = document.getElementById("contact-form");
  if (!form) return;

  const hint = document.getElementById("contact-form-hint");
  const live = document.getElementById("i18n-live");

  function t(key, fallback) {
    if (window.ImpexI18n && typeof window.ImpexI18n.t === "function") {
      return window.ImpexI18n.t(key, fallback);
    }
    return fallback;
  }

  function announce(msg) {
    if (hint) {
      hint.textContent = msg;
      hint.hidden = false;
    }
    if (live) live.textContent = msg;
  }

  function readFields() {
    const firstName = (form.querySelector("#firstName")?.value || "").trim();
    const lastName = (form.querySelector("#lastName")?.value || "").trim();
    const category = form.querySelector("#category")?.value || "";
    const email = (form.querySelector("#email")?.value || "").trim();
    const message = (form.querySelector("#message")?.value || "").trim();
    const categoryLabel =
      form.querySelector("#category option:checked")?.textContent?.trim() || category;
    return { firstName, lastName, category, categoryLabel, email, message };
  }

  function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  function buildBody(fields) {
    const name = `${fields.firstName} ${fields.lastName}`.trim();
    return [
      `Name: ${name}`,
      `Email: ${fields.email}`,
      `Category: ${fields.categoryLabel || fields.category}`,
      `Page: ${window.location.href}`,
      "",
      fields.message,
    ].join("\n");
  }

  function validate(fields) {
    if (!fields.firstName || !fields.lastName || !fields.email || !fields.message) {
      return false;
    }
    if (!fields.category) return false;
    return isValidEmail(fields.email);
  }

  form.addEventListener("submit", (e) => {
    e.preventDefault();
    const fields = readFields();
    if (!validate(fields)) {
      announce(
        t("contact.form.validationError", "Please fill in all required fields with a valid email.")
      );
      return;
    }
    const subject = encodeURIComponent(
      `Impex inquiry — ${fields.categoryLabel || fields.category}`
    );
    const body = encodeURIComponent(buildBody(fields));
    announce(
      t(
        "contact.form.hintEmail",
        "Your email app should open with this message. If it does not, email impexkop@gmail.com directly."
      )
    );
    window.location.href = `mailto:impexkop@gmail.com?subject=${subject}&body=${body}`;
  });

  const waBtn = document.getElementById("contact-whatsapp-btn");
  if (waBtn) {
    waBtn.addEventListener("click", (e) => {
      e.preventDefault();
      const fields = readFields();
      if (!validate(fields)) {
        announce(
          t(
            "contact.form.validationError",
            "Please fill in all required fields with a valid email."
          )
        );
        return;
      }
      const text = encodeURIComponent(buildBody(fields));
      announce(
        t(
          "contact.form.hintWhatsApp",
          "WhatsApp should open with this message. If it does not, message +91 95030 08804."
        )
      );
      window.open(`https://wa.me/919503008804?text=${text}`, "_blank", "noopener,noreferrer");
    });
  }
});
