(() => {
  // Hide navigation while at the top of the landing screen
  const root = document.documentElement;
  const syncTopState = () => {
    const threshold = Math.min(180, window.innerHeight * 0.25);
    root.classList.toggle("at-top", window.scrollY < threshold);
  };
  syncTopState();
  requestAnimationFrame(() => requestAnimationFrame(() => root.classList.add("nav-ready")));
  window.addEventListener("scroll", syncTopState, { passive: true });
  window.addEventListener("resize", syncTopState, { passive: true });

  // Active section tracking for desktop & mobile nav
  const sections = Array.from(document.querySelectorAll("main section[id]"));
  const navLinks = Array.from(document.querySelectorAll(".toc a, .mobile-nav a"));

  const setActive = (id) => {
    navLinks.forEach((link) => {
      const isCurrent = link.getAttribute("href") === `#${id}`;
      link.classList.toggle("active", isCurrent);
      if (isCurrent) {
        link.setAttribute("aria-current", "location");
      } else {
        link.removeAttribute("aria-current");
      }
    });
  };

  if (sections.length > 0 && "IntersectionObserver" in window) {
    const visible = new Set();
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            visible.add(entry.target.id);
          } else {
            visible.delete(entry.target.id);
          }
        });
        if (visible.size > 0) {
          const first = sections.find((s) => visible.has(s.id));
          if (first) setActive(first.id);
        }
      },
      { rootMargin: "-12% 0px -65% 0px", threshold: 0 }
    );
    sections.forEach((section) => observer.observe(section));
    setActive(sections[0].id);
  }
})();
