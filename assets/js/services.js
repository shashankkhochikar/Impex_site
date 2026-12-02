// services.js - Services & Pricing GSAP Animations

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
