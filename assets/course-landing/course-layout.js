(function () {
  var tabs = Array.prototype.slice.call(document.querySelectorAll(".qx-tabs [data-tab]"));
  var panels = Array.prototype.slice.call(document.querySelectorAll(".tab-panel"));
  var tabsBar = document.querySelector(".qx-tabs");
  var buyCard = document.querySelector(".qx-buy");
  var presale = document.querySelector("#course-presale");

  function panelFromHash() {
    var id = (location.hash || "").replace(/^#/, "");
    if (id === "curriculum" || id === "outline" || id.indexOf("catalog-") === 0 || id.indexOf("module-") === 0) return "outline";
    if (id === "reviews" || id === "results" || id === "feedback") return "reviews";
    return "intro";
  }

  function showPanel(name, updateHash) {
    panels.forEach(function (panel) {
      var on = panel.getAttribute("data-panel") === name;
      panel.hidden = !on;
      panel.classList.toggle("is-active", on);
    });
    if (updateHash) {
      var hash = name === "outline" ? "#curriculum" : name === "reviews" ? "#reviews" : name === "faq" ? "#faq" : "";
      if (location.hash !== hash) history.replaceState(null, "", hash || location.pathname + location.search);
    }
    tabs.forEach(function (tab) {
      var tabName = tab.getAttribute("data-tab");
      var selected = tabName === name || (tabName === "faq" && name === "intro" && (location.hash === "#faq" || location.hash === "#presale"));
      if (tabName === "intro" && selected && (location.hash === "#faq" || location.hash === "#presale")) selected = false;
      tab.setAttribute("aria-selected", selected ? "true" : "false");
    });
  }

  tabs.forEach(function (tab) {
    tab.addEventListener("click", function () {
      var name = tab.getAttribute("data-tab");
      if (name === "faq") {
        showPanel("intro", true);
        history.replaceState(null, "", "#faq");
        tabs.forEach(function (item) {
          item.setAttribute("aria-selected", item.getAttribute("data-tab") === "faq" ? "true" : "false");
        });
        if (presale) presale.scrollIntoView({ block: "start" });
        return;
      }
      showPanel(name, true);
      if (tabsBar) tabsBar.scrollIntoView({ block: "start" });
    });
  });

  window.addEventListener("hashchange", function () {
    var name = panelFromHash();
    showPanel(name, false);
    if ((location.hash === "#faq" || location.hash === "#presale") && presale) {
      showPanel("intro", false);
      tabs.forEach(function (item) {
        item.setAttribute("aria-selected", item.getAttribute("data-tab") === "faq" ? "true" : "false");
      });
      presale.scrollIntoView({ block: "start" });
    }
  });

  if (location.hash === "#faq" || location.hash === "#presale") {
    showPanel("intro", false);
    tabs.forEach(function (item) {
      item.setAttribute("aria-selected", item.getAttribute("data-tab") === "faq" ? "true" : "false");
    });
    if (presale) setTimeout(function () { presale.scrollIntoView({ block: "start" }); }, 0);
  } else {
    showPanel(panelFromHash(), false);
  }

  document.querySelectorAll(".qx-chapter-btn").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var chapter = btn.closest(".qx-chapter");
      var open = btn.getAttribute("aria-expanded") === "true";
      btn.setAttribute("aria-expanded", open ? "false" : "true");
      chapter.classList.toggle("is-collapsed", open);
    });
  });

  function syncBuy() {
    if (tabsBar && buyCard) {
      tabsBar.classList.toggle("is-compact", buyCard.getBoundingClientRect().bottom < 80);
    }
    document.querySelector(".course-landing").classList.toggle("has-mobile-buy", window.scrollY > 280);
  }
  window.addEventListener("scroll", syncBuy, { passive: true });
  window.addEventListener("resize", syncBuy);
  syncBuy();
})();
