/* 给侧边栏测量顶栏（含吸顶标签栏）与底栏的实际高度，写入 CSS 变量，
 * 让左右侧边栏的可滚动高度 = 视口高度 - 顶栏(含Tabs) - 底栏，滚到底时不会压到黑色底栏。
 */
(function () {
  "use strict";

  function update() {
    var header = document.querySelector(".md-header");
    var tabs = document.querySelector(".md-tabs");
    var footer = document.querySelector(".md-footer");

    var headerH = header ? header.getBoundingClientRect().height : 0;

    if (tabs) {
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

    var footerH = footer ? footer.getBoundingClientRect().height : 0;

    var root = document.documentElement;
    root.style.setProperty("--wyf-header-h", Math.round(headerH) + "px");
    root.style.setProperty("--wyf-footer-h", Math.round(footerH) + "px");
  }

  function init() {
    update();
    window.addEventListener("resize", update);
    window.addEventListener("orientationchange", update);
    // 字体加载完成后高度可能变化，再补一次
    if (document.fonts && document.fonts.ready) {
      document.fonts.ready.then(update);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }

  window.addEventListener("load", update);
})();
