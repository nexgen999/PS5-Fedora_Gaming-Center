/* Sélecteur de langue FR / EN injecté dans la barre du haut.
   Le thème shadcn n'a pas de sélecteur natif, celui-ci est ajouté côté client
   par js/lang-switch.js à partir de l'URL courante. */
(function () {
  var LANGS = [
    { code: "fr", label: "FR", title: "Français" },
    { code: "en", label: "EN", title: "English" },
  ];

  /* Chemin de la racine du site, déduit de la feuille de style du thème qui est
     toujours générée relativement à la page courante (ex. "/PS5-Fedora-Wiki"). */
  function siteRoot() {
    var link = document.querySelector('link[href$="css/emu-center.css"]');
    if (link) {
      return new URL(link.getAttribute("href"), document.baseURI).pathname
        .replace(/css\/fedora\.css$/, "")
        .replace(/\/$/, "");
    }
    return "";
  }

  function build() {
    var header = document.querySelector("header .ml-auto");
    if (!header) return;

    var root = siteRoot();
    var enRoot = root + "/en";
    var path = window.location.pathname;

    if (path === root) path += "/";

    var isEn = path === enRoot || path.indexOf(enRoot + "/") === 0;
    var rest = isEn ? path.slice(enRoot.length) : path.slice(root.length);
    if (!rest || rest === "") rest = "/";

    var current = isEn ? "en" : "fr";
    var nav = document.createElement("nav");
    nav.className = "lang-switch";
    nav.setAttribute("aria-label", "Langue / Language");

    LANGS.forEach(function (lang) {
      var a = document.createElement("a");
      a.href = (lang.code === "en" ? enRoot : root) + rest;
      a.textContent = lang.label;
      a.title = lang.title;
      a.setAttribute("hreflang", lang.code);
      if (lang.code === current) {
        a.setAttribute("aria-current", "true");
      }
      nav.appendChild(a);
    });

    if (header.lastElementChild) {
      header.insertBefore(nav, header.lastElementChild);
    } else {
      header.appendChild(nav);
    }
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", build);
  } else {
    build();
  }
})();
