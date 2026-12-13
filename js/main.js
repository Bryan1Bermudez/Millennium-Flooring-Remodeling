// Small, dependency-free behaviour for the site.
(function () {
  const params = new URLSearchParams(window.location.search);

  // Highlight placeholder text still waiting on real details: index.html?todo
  if (params.has("todo")) {
    document.body.classList.add("show-todo");
  }

  // Mobile menu
  const toggle = document.querySelector(".nav-toggle");
  const nav = document.getElementById("site-nav");
  if (toggle && nav) {
    toggle.addEventListener("click", () => {
      const open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      nav.classList.toggle("is-open", !open);
    });
    nav.addEventListener("click", (e) => {
      if (e.target.closest("a")) {
        toggle.setAttribute("aria-expanded", "false");
        nav.classList.remove("is-open");
      }
    });
  }

  // Gallery filter
  const filters = document.querySelectorAll(".filter");
  const shots = document.querySelectorAll(".shot");
  filters.forEach((btn) => {
    btn.addEventListener("click", () => {
      const cat = btn.dataset.filter;
      filters.forEach((b) => b.classList.toggle("is-active", b === btn));
      shots.forEach((s) => {
        const cats = (s.dataset.cat || "").split(/\s+/);
        s.classList.toggle("is-hidden", cat !== "all" && !cats.includes(cat));
      });
    });
  });

  // Photo viewer: click a gallery photo to see it large; arrows / swipe to move.
  const links = Array.from(document.querySelectorAll(".shot-link"));
  if (links.length && "HTMLDialogElement" in window) {
    const box = document.createElement("dialog");
    box.className = "lightbox";
    box.setAttribute("aria-label", "Project photo");
    box.innerHTML =
      '<figure><img alt=""><figcaption></figcaption></figure>' +
      '<button class="lb-close" aria-label="Close">&times;</button>' +
      '<button class="lb-prev" aria-label="Previous photo">&lsaquo;</button>' +
      '<button class="lb-next" aria-label="Next photo">&rsaquo;</button>';
    document.body.appendChild(box);
    const img = box.querySelector("img");
    const cap = box.querySelector("figcaption");
    let list = [], idx = 0;

    const show = (i) => {
      idx = (i + list.length) % list.length;
      const a = list[idx];
      const thumb = a.querySelector("img");
      img.src = a.getAttribute("href");
      img.alt = thumb.alt;
      cap.textContent = a.closest(".shot").querySelector("figcaption").lastChild.textContent;
    };
    links.forEach((a) => {
      a.addEventListener("click", (e) => {
        e.preventDefault();
        list = links.filter((l) => !l.closest(".shot").classList.contains("is-hidden"));
        show(list.indexOf(a));
        box.showModal();
      });
    });
    box.querySelector(".lb-close").addEventListener("click", () => box.close());
    box.querySelector(".lb-prev").addEventListener("click", () => show(idx - 1));
    box.querySelector(".lb-next").addEventListener("click", () => show(idx + 1));
    box.addEventListener("click", (e) => { if (e.target === box) box.close(); });
    box.addEventListener("keydown", (e) => {
      if (e.key === "ArrowLeft") show(idx - 1);
      if (e.key === "ArrowRight") show(idx + 1);
    });
    let startX = null;
    box.addEventListener("touchstart", (e) => { startX = e.touches[0].clientX; }, { passive: true });
    box.addEventListener("touchend", (e) => {
      if (startX === null) return;
      const dx = e.changedTouches[0].clientX - startX;
      if (Math.abs(dx) > 50) show(idx + (dx < 0 ? 1 : -1));
      startX = null;
    });
  }

  // Contact form: basic validation. Until a form service is connected
  // (set the form's action attribute), show a friendly message instead.
  const form = document.querySelector(".contact-form");
  if (form) {
    const status = form.querySelector(".form-status");
    form.addEventListener("submit", (e) => {
      let ok = true;
      form.querySelectorAll("[required]").forEach((input) => {
        const bad = !input.value.trim();
        input.classList.toggle("is-invalid", bad);
        if (bad) ok = false;
      });
      if (!ok) {
        e.preventDefault();
        status.textContent = "Please add your name and phone number.";
        return;
      }
      if (!form.getAttribute("action")) {
        e.preventDefault();
        // No form service yet: open the visitor's email app with the request filled in.
        const v = (n) => (form.elements[n] ? form.elements[n].value.trim() : "");
        const body =
          "Name: " + v("name") + "\nPhone: " + v("phone") + "\nEmail: " + v("email") +
          "\nService: " + v("service") + "\n\n" + v("message");
        window.location.href =
          "mailto:Jacintobermudez@yahoo.es?subject=" +
          encodeURIComponent("Free estimate request: " + v("service")) +
          "&body=" + encodeURIComponent(body);
        status.textContent =
          "Your email app should open with your request filled in. Just press Send. " +
          "Or call or text 786-873-8233.";
      }
    });
  }

  // Footer year
  document.querySelectorAll("[data-year]").forEach((el) => {
    el.textContent = new Date().getFullYear();
  });
})();
