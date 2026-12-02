// portfolio.js - Portfolio Page GSAP Animations & Filtering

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
