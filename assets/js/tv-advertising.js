// TV Advertising — YouTube showcase carousel
(function () {
  const DATA_URL = "assets/data/youtube-showcase.json";
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  function t(key, fallback) {
    if (window.ImpexI18n && typeof window.ImpexI18n.t === "function") {
      return window.ImpexI18n.t(key, fallback);
    }
    return fallback;
  }

  function thumbUrl(id) {
    return `https://i.ytimg.com/vi/${id}/hqdefault.jpg`;
  }

  function embedUrl(id) {
    return `https://www.youtube.com/embed/${id}?autoplay=1&rel=0&modestbranding=1&playsinline=1`;
  }

  document.addEventListener("DOMContentLoaded", () => {
    const root = document.querySelector("[data-yt-carousel]");
    const track = document.getElementById("yt-carousel-track");
    const prevBtn = document.querySelector("[data-yt-prev]");
    const nextBtn = document.querySelector("[data-yt-next]");
    const dotsWrap = document.querySelector("[data-yt-dots]");
    const section = document.getElementById("youtube-showcase");
    if (!root || !track || !prevBtn || !nextBtn) return;

    let videos = [];
    let active = 0;
    let playingId = null;
    let startX = 0;
    let deltaX = 0;
    let dragging = false;

    const spacing = () => {
      const w = window.innerWidth;
      if (w < 768) return 78;
      if (w < 1024) return 72;
      return 68;
    };

    function stopPlayback() {
      track.querySelectorAll(".yt-carousel__slide").forEach((slide) => {
        const frame = slide.querySelector(".yt-carousel__frame");
        const iframe = frame && frame.querySelector("iframe");
        const play = frame && frame.querySelector(".yt-carousel__play");
        if (iframe) iframe.remove();
        if (play) play.hidden = false;
      });
      playingId = null;
    }

    function playSlide(slide) {
      if (!slide) return;
      // Ensure this slide is active before mounting the player
      const slides = Array.from(track.querySelectorAll(".yt-carousel__slide"));
      const index = slides.indexOf(slide);
      if (index >= 0 && index !== active) {
        active = index;
        renderPositions();
      }
      if (!slide.classList.contains("is-active")) return;

      const id = slide.getAttribute("data-video-id");
      const title = slide.getAttribute("data-video-title") || "YouTube video";
      const frame = slide.querySelector(".yt-carousel__frame");
      const play = slide.querySelector(".yt-carousel__play");
      if (!id || !frame) return;

      stopPlayback();
      if (play) play.hidden = true;

      const iframe = document.createElement("iframe");
      iframe.className = "yt-carousel__iframe";
      iframe.src = embedUrl(id);
      iframe.title = title;
      iframe.setAttribute("allowfullscreen", "");
      iframe.setAttribute(
        "allow",
        "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
      );
      iframe.referrerPolicy = "strict-origin-when-cross-origin";
      frame.appendChild(iframe);
      playingId = id;
    }

    function renderPositions() {
      const slides = Array.from(track.querySelectorAll(".yt-carousel__slide"));
      slides.forEach((slide, i) => {
        const offset = i - active;
        const abs = Math.abs(offset);
        const scale = Math.max(0.72, 1 - abs * 0.12);
        const opacity = abs > 2 ? 0 : Math.max(0.35, 1 - abs * 0.28);
        const x = offset * spacing();

        slide.style.transform = `translate(-50%, -50%) translateX(${x}%) scale(${scale})`;
        slide.style.opacity = String(opacity);
        slide.style.zIndex = String(100 - abs);
        slide.classList.toggle("is-active", offset === 0);
        slide.setAttribute("aria-hidden", offset === 0 ? "false" : "true");
        if (reduceMotion) {
          slide.style.transition = "none";
        }
      });

      prevBtn.disabled = active <= 0;
      nextBtn.disabled = active >= slides.length - 1;

      if (dotsWrap) {
        dotsWrap.querySelectorAll(".yt-carousel__dot").forEach((dot, i) => {
          const on = i === active;
          dot.classList.toggle("is-active", on);
          if (on) dot.setAttribute("aria-current", "true");
          else dot.removeAttribute("aria-current");
        });
      }
    }

    function goTo(index, { keepPlay } = {}) {
      const slides = track.querySelectorAll(".yt-carousel__slide");
      const next = Math.max(0, Math.min(slides.length - 1, index));
      if (next !== active) {
        stopPlayback();
      }
      active = next;
      renderPositions();
      if (keepPlay) {
        const slide = slides[active];
        if (slide) playSlide(slide);
      }
    }

    function buildSlides(list) {
      track.innerHTML = "";
      if (dotsWrap) dotsWrap.innerHTML = "";

      list.forEach((video, i) => {
        const slide = document.createElement("article");
        slide.className = "yt-carousel__slide";
        slide.setAttribute("data-video-id", video.id);
        slide.setAttribute("data-video-title", video.title || "");
        slide.setAttribute("aria-hidden", "true");

        const frame = document.createElement("div");
        frame.className = "yt-carousel__frame";

        const play = document.createElement("button");
        play.type = "button";
        play.className = "yt-carousel__play";
        play.setAttribute(
          "aria-label",
          `${t("aria.playVideo", "Play video")}: ${video.title || video.id}`
        );

        const img = document.createElement("img");
        img.src = thumbUrl(video.id);
        img.alt = "";
        img.loading = "lazy";
        img.decoding = "async";
        play.appendChild(img);

        const cue = document.createElement("span");
        cue.className = "yt-carousel__play-cue";
        cue.setAttribute("aria-hidden", "true");
        cue.innerHTML =
          '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M8 5.5v13l11-6.5L8 5.5z"/></svg>';
        play.appendChild(cue);

        let playLockUntil = 0;
        const startPlay = (e) => {
          e.preventDefault();
          e.stopPropagation();
          dragging = false;
          deltaX = 0;
          const now = Date.now();
          if (now < playLockUntil) return;
          playLockUntil = now + 400;
          playSlide(slide);
        };
        // pointerup avoids lost clicks when the viewport captures the pointer for swipe
        play.addEventListener("pointerup", startPlay);
        play.addEventListener("click", startPlay);

        frame.appendChild(play);
        slide.appendChild(frame);

        const title = document.createElement("h3");
        title.className = "yt-carousel__title";
        title.textContent = video.title || video.id;
        slide.appendChild(title);

        slide.addEventListener("click", () => {
          if (i !== active) goTo(i);
        });

        track.appendChild(slide);

        if (dotsWrap && list.length <= 8) {
          const dot = document.createElement("button");
          dot.type = "button";
          dot.className = "yt-carousel__dot";
          dot.setAttribute("aria-label", `Go to video ${i + 1}`);
          dot.addEventListener("click", () => goTo(i));
          dotsWrap.appendChild(dot);
        }
      });

      if (dotsWrap) {
        dotsWrap.hidden = list.length <= 1 || list.length > 8;
      }
    }

    function bindControls() {
      prevBtn.addEventListener("click", () => goTo(active - 1));
      nextBtn.addEventListener("click", () => goTo(active + 1));

      const viewport = root.querySelector(".yt-carousel__viewport");
      if (viewport) {
        viewport.addEventListener("pointerdown", (e) => {
          // Don't steal pointer from play / nav — that blocked the play click
          if (e.target.closest(".yt-carousel__play, .yt-carousel__nav, .yt-carousel__dot")) {
            return;
          }
          dragging = true;
          startX = e.clientX;
          deltaX = 0;
          viewport.setPointerCapture(e.pointerId);
        });
        viewport.addEventListener("pointermove", (e) => {
          if (!dragging) return;
          deltaX = e.clientX - startX;
        });
        const endDrag = (e) => {
          if (!dragging) return;
          dragging = false;
          try {
            viewport.releasePointerCapture(e.pointerId);
          } catch (_) {}
          if (Math.abs(deltaX) > 50) {
            goTo(active + (deltaX < 0 ? 1 : -1));
          }
          deltaX = 0;
        };
        viewport.addEventListener("pointerup", endDrag);
        viewport.addEventListener("pointercancel", endDrag);
      }

      if (section) {
        section.addEventListener("keydown", (e) => {
          if (e.key === "ArrowLeft") {
            e.preventDefault();
            goTo(active - 1);
          } else if (e.key === "ArrowRight") {
            e.preventDefault();
            goTo(active + 1);
          } else if (e.key === "Escape") {
            stopPlayback();
          }
        });
      }

      window.addEventListener("resize", () => renderPositions());
    }

    fetch(DATA_URL)
      .then((res) => {
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        return res.json();
      })
      .then((data) => {
        videos = Array.isArray(data.videos) ? data.videos.filter((v) => v && v.id) : [];
        if (!videos.length) {
          root.hidden = true;
          return;
        }
        root.hidden = false;
        active = 0;
        buildSlides(videos);
        bindControls();
        renderPositions();
      })
      .catch(() => {
        root.hidden = true;
      });
  });
})();
