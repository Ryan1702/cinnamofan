/* 精确测量顶栏高度与底栏当前在视口内的可见高度，写入 CSS 变量：
 *   --wyf-header-h   = 吸顶顶栏（含内部嵌套的 .md-tabs）总高度，不重复计算
 *   --wyf-footer-vis = 底栏此刻进入视口的高度（未滚到底时为 0，滚到底时逐渐增大）
 * 配合 CSS 中的 flex + height: auto !important，彻底防止左右侧边栏底部内容被截断或压住底栏。
 */
(function () {
  "use strict";

  var ticking = false;

  function update() {
    ticking = false;

    var header = document.querySelector(".md-header");
    var tabs = document.querySelector(".md-tabs");
    var footer = document.querySelector(".md-footer");

    var headerH = header ? header.getBoundingClientRect().height : 0;

    // 只有当 .md-tabs 不在 .md-header 内部且自身吸顶/固定时才额外相加，避免重复计算
    if (tabs && (!header || !header.contains(tabs))) {
      var tabsStyle = window.getComputedStyle(tabs);
      var tabsRect = tabs.getBoundingClientRect();
      var isStickyOrFixed =
        tabsStyle.position === "sticky" || tabsStyle.position === "fixed";
      if (
        tabsStyle.display !== "none" &&
        tabsStyle.visibility !== "hidden" &&
        tabsRect.height > 0 &&
        isStickyOrFixed
      ) {
        headerH += tabsRect.height;
      }
    }

    var footerVis = 0;
    if (footer) {
      var footerRect = footer.getBoundingClientRect();
      var vh = window.innerHeight || document.documentElement.clientHeight;
      footerVis = Math.max(0, Math.min(footerRect.height, vh - footerRect.top));
    }

    var root = document.documentElement;
    root.style.setProperty("--wyf-header-h", Math.round(headerH) + "px");
    root.style.setProperty("--wyf-footer-vis", Math.round(footerVis) + "px");
  }

  function scheduleUpdate() {
    if (!ticking) {
      ticking = true;
      window.requestAnimationFrame(update);
    }
  }

  function init() {
    update();
    window.addEventListener("scroll", scheduleUpdate, { passive: true });
    window.addEventListener("resize", scheduleUpdate, { passive: true });
    window.addEventListener("orientationchange", scheduleUpdate);

    if (window.ResizeObserver) {
      var ro = new ResizeObserver(scheduleUpdate);
      var header = document.querySelector(".md-header");
      var footer = document.querySelector(".md-footer");
      if (header) ro.observe(header);
      if (footer) ro.observe(footer);
    }

    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(scheduleUpdate);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.addEventListener("load", scheduleUpdate);
})();
