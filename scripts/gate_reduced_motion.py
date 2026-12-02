# -*- coding: utf-8 -*-
"""Add prefers-reduced-motion early-return wrappers for GSAP page scripts."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1] / "assets" / "js"

ABOUT = r'''// about.js - About Page GSAP Animations

document.addEventListener("DOMContentLoaded", () => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion || typeof gsap === "undefined") return;

  const tl = gsap.timeline();

  tl.fromTo(
    ".text-reveal",
    { y: 40, opacity: 0 },
    { y: 0, opacity: 1, duration: 1.2, ease: "power3.out", delay: 0.2 }
  ).fromTo(
    ".fade-up",
    { y: 20, opacity: 0 },
    { y: 0, opacity: 1, duration: 1, stagger: 0.15, ease: "power3.out" },
    "-=0.8"
  );

  gsap.utils.toArray("[data-speed]").forEach((img) => {
    gsap.to(img, {
      yPercent: 20,
      ease: "none",
      scrollTrigger: {
        trigger: img.parentElement,
        start: "top bottom",
        end: "bottom top",
        scrub: true,
      },
    });
  });

  gsap.utils.toArray("section .fade-up").forEach((element) => {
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
});
'''

SERVICES = r'''// services.js - Services & Pricing GSAP Animations

document.addEventListener("DOMContentLoaded", () => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if (reduceMotion || typeof gsap === "undefined") return;

  const tl = gsap.timeline();

  tl.fromTo(
    ".text-reveal",
    { y: 40, opacity: 0 },
    { y: 0, opacity: 1, duration: 1.2, ease: "power3.out", delay: 0.2 }
  ).fromTo(
    ".fade-up",
    { y: 20, opacity: 0 },
    { y: 0, opacity: 1, duration: 1, stagger: 0.15, ease: "power3.out" },
    "-=0.8"
  );

  gsap.utils.toArray("section").forEach((section) => {
    const fadeElements = section.querySelectorAll(".fade-up");
    if (section.classList.contains("pt-40")) return;
    if (fadeElements.length > 0) {
      gsap.fromTo(
        fadeElements,
        { y: 40, opacity: 0 },
        {
          y: 0,
          opacity: 1,
          duration: 0.8,
          stagger: 0.1,
          ease: "power3.out",
          scrollTrigger: {
            trigger: section,
            start: "top 85%",
            toggleActions: "play none none reverse",
          },
        }
      );
    }
  });
});
'''

PORTFOLIO = r'''// portfolio.js - Portfolio Page GSAP Animations & Filtering

document.addEventListener("DOMContentLoaded", () => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const canAnimate = !reduceMotion && typeof gsap !== "undefined";

  if (canAnimate) {
    const tl = gsap.timeline();
    tl.fromTo(
      ".text-reveal",
      { y: 40, opacity: 0 },
      { y: 0, opacity: 1, duration: 1.2, ease: "power3.out", delay: 0.2 }
    ).fromTo(
      ".fade-up",
      { y: 20, opacity: 0 },
      { y: 0, opacity: 1, duration: 1, stagger: 0.15, ease: "power3.out" },
      "-=0.8"
    );
  }

  const filterBtns = document.querySelectorAll(".filter-btn");
  const workItems = document.querySelectorAll(".work-item");

  filterBtns.forEach((btn) => {
    btn.addEventListener("click", () => {
      filterBtns.forEach((b) => {
        b.classList.remove("text-brand-light", "active");
        b.classList.add("text-gray-500");
      });
      btn.classList.add("text-brand-light", "active");
      btn.classList.remove("text-gray-500");

      const filterValue = btn.getAttribute("data-filter");

      const applyFilter = () => {
        workItems.forEach((item) => {
          const category = item.getAttribute("data-category");
          const show = filterValue === "all" || category === filterValue;
          item.style.display = show ? "" : "none";
          if (canAnimate) {
            gsap.to(item, {
              scale: show ? 1 : 0.9,
              opacity: show ? 1 : 0,
              duration: 0.35,
              ease: "power2.out",
            });
          } else {
            item.style.opacity = show ? "1" : "0";
          }
        });
      };

      if (canAnimate) {
        gsap.to(workItems, {
          scale: 0.9,
          opacity: 0,
          duration: 0.3,
          ease: "power2.inOut",
          onComplete: applyFilter,
        });
      } else {
        applyFilter();
      }
    });
  });

  if (canAnimate) {
    gsap.utils.toArray("section .fade-up, .work-item").forEach((element) => {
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
            start: "top 90%",
            toggleActions: "play none none reverse",
          },
        }
      );
    });
  }
});
'''


def main() -> None:
    (ROOT / "about.js").write_text(ABOUT, encoding="utf-8")
    (ROOT / "services.js").write_text(SERVICES, encoding="utf-8")
    (ROOT / "portfolio.js").write_text(PORTFOLIO, encoding="utf-8")
    print("wrote about.js, services.js, portfolio.js")


if __name__ == "__main__":
    main()
