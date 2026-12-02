// index.js - Homepage GSAP Animations

document.addEventListener("DOMContentLoaded", () => {
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  if (!reduceMotion && typeof gsap !== "undefined") {
    const tl = gsap.timeline();
    gsap.set(".hero-content", { visibility: "visible" });

    tl.fromTo(
      ".hero-content .text-reveal",
      { y: 40, opacity: 0 },
      { y: 0, opacity: 1, duration: 1.2, ease: "power3.out", delay: 0.2 }
    ).fromTo(
      ".hero-content .fade-up, .hero-content.fade-up, header .fade-up",
      { y: 20, opacity: 0 },
      { y: 0, opacity: 1, duration: 1, stagger: 0.15, ease: "power3.out" },
      "-=0.8"
    );

    gsap.utils.toArray(".parallax-bg, .parallax-img").forEach((bg) => {
      gsap.to(bg, {
        yPercent: 15,
        ease: "none",
        scrollTrigger: {
          trigger: bg.parentElement,
          start: "top bottom",
          end: "bottom top",
          scrub: true,
        },
      });
    });

    gsap.utils
      .toArray("section:not(.h-screen) .fade-up, section:not(.h-screen) .text-reveal")
      .forEach((element) => {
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
  } else {
    document.querySelectorAll(".hero-content").forEach((el) => {
      el.style.visibility = "visible";
    });
  }

  // Selected Works cover-flow carousel
  const stage = document.getElementById("works-stage");
  const prevBtn = document.getElementById("works-prev");
  const nextBtn = document.getElementById("works-next");

  if (stage && prevBtn && nextBtn) {
    const slides = Array.from(stage.querySelectorAll(".works-slide"));
    let active = Math.min(3, Math.floor(slides.length / 2));
    let startX = 0;
    let deltaX = 0;
    let dragging = false;

    const spacing = () => {
      const w = window.innerWidth;
      if (w < 768) return 48;
      if (w < 1024) return 54;
      return 58;
    };

    const render = () => {
      slides.forEach((slide, i) => {
        const offset = i - active;
        const abs = Math.abs(offset);
        const scale = Math.max(0.58, 1 - abs * 0.11);
        const opacity = abs > 3 ? 0 : Math.max(0.45, 1 - abs * 0.12);
        const x = offset * spacing();
        const brightness = abs === 0 ? 1 : Math.min(1.55, 1.18 + abs * 0.12);
        const saturate = abs === 0 ? 1 : Math.max(0.55, 1 - abs * 0.18);

        slide.style.transform = `translate(-50%, -50%) translateX(${x}%) scale(${scale})`;
        slide.style.opacity = String(opacity);
        slide.style.zIndex = String(100 - abs);
        slide.style.filter =
          abs === 0
            ? "none"
            : `brightness(${brightness}) saturate(${saturate}) contrast(0.92)`;
        slide.classList.toggle("is-active", offset === 0);
        slide.setAttribute("aria-hidden", offset === 0 ? "false" : "true");
      });

      prevBtn.disabled = active <= 0;
      nextBtn.disabled = active >= slides.length - 1;
    };

    const goTo = (index) => {
      active = Math.max(0, Math.min(slides.length - 1, index));
      render();
    };

    prevBtn.addEventListener("click", () => goTo(active - 1));
    nextBtn.addEventListener("click", () => goTo(active + 1));

    slides.forEach((slide, i) => {
      slide.addEventListener("click", (e) => {
        if (i !== active) {
          e.preventDefault();
          goTo(i);
        }
      });
    });

    stage.addEventListener("pointerdown", (e) => {
      dragging = true;
      startX = e.clientX;
      deltaX = 0;
      stage.setPointerCapture(e.pointerId);
    });

    stage.addEventListener("pointermove", (e) => {
      if (!dragging) return;
      deltaX = e.clientX - startX;
    });

    const endDrag = () => {
      if (!dragging) return;
      dragging = false;
      if (Math.abs(deltaX) > 40) {
        goTo(active + (deltaX < 0 ? 1 : -1));
      }
      deltaX = 0;
    };

    stage.addEventListener("pointerup", endDrag);
    stage.addEventListener("pointercancel", endDrag);

    window.addEventListener("resize", render);
    render();
  }
});
