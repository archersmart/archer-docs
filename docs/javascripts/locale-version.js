(function () {
  var STORAGE_KEY = 'archer-docs-lang';
  var ROUTE_RE = /^\/(latest|v\d+\.\d+(?:\.\d+)?(?:-[a-z0-9.-]+)?)\/(zh|en)(\/.*)?$/;
  var cachedVersions = null;

  function readMeta(name, fallback) {
    var el = document.querySelector('meta[name="' + name + '"]');
    return (el && el.getAttribute('content')) || fallback;
  }

  function parseRoute() {
    var pathname = window.location.pathname || '/';
    var match = pathname.match(ROUTE_RE);
    if (match) {
      return {
        versioned: true,
        versionSegment: match[1],
        lang: match[2],
        subpath: match[3] || '/',
      };
    }
    return {
      versioned: false,
      versionSegment: readMeta('archer-doc-version', 'v0.1'),
      lang: readMeta('archer-doc-locale', 'zh'),
      subpath: pathname,
    };
  }

  function saveLocalePreference(lang) {
    if (lang !== 'zh' && lang !== 'en') return;
    try {
      window.localStorage.setItem(STORAGE_KEY, lang);
    } catch (_) {
      // Ignore storage restrictions (e.g. private browsing)
    }
  }

  function buildTargetUrl(versionSegment, lang, subpath, includeSearchHash) {
    var normalizedSubpath = subpath && subpath.charAt(0) === '/' ? subpath : '/' + (subpath || '');
    var base = '/' + versionSegment + '/' + lang + normalizedSubpath;
    if (!includeSearchHash) return base;
    return base + (window.location.search || '') + (window.location.hash || '');
  }

  function navigateWithFallback(targetPath, targetFullUrl, fallbackUrl) {
    fetch(targetPath, { method: 'HEAD', credentials: 'same-origin' })
      .then(function (res) {
        window.location.assign(res.ok ? targetFullUrl : fallbackUrl);
      })
      .catch(function () {
        window.location.assign(targetFullUrl);
      });
  }

  function loadVersions() {
    if (cachedVersions) return Promise.resolve(cachedVersions);
    return fetch('/versions.json', { credentials: 'same-origin' })
      .then(function (res) {
        if (!res.ok) throw new Error('HTTP ' + res.status);
        return res.json();
      })
      .then(function (data) {
        if (Array.isArray(data) && data.length > 0) {
          cachedVersions = data;
          return data;
        }
        return null;
      })
      .catch(function () {
        return null;
      });
  }

  function findLatestEntry(versions) {
    if (!versions || !versions.length) return null;
    for (var i = 0; i < versions.length; i++) {
      var aliases = versions[i].aliases || [];
      if (aliases.indexOf('latest') !== -1) return versions[i];
    }
    return versions[0];
  }

  function renderOutdatedBanner(route, versions) {
    var banner = document.getElementById('archer-version-banner');
    if (!banner) return;
    if (!route.versioned || !versions || !versions.length) {
      banner.hidden = true;
      return;
    }

    var latest = findLatestEntry(versions);
    if (!latest) {
      banner.hidden = true;
      return;
    }

    var activeVersion = route.versionSegment === 'latest' ? latest.version : route.versionSegment;
    var isOutdated = route.versionSegment !== 'latest' && activeVersion !== latest.version;
    if (!isOutdated) {
      banner.hidden = true;
      return;
    }

    var latestPath = buildTargetUrl('latest', route.lang, route.subpath, false);
    var latestFull = buildTargetUrl('latest', route.lang, route.subpath, true);
    var fallback = '/' + 'latest/' + route.lang + '/';

    banner.textContent = '';
    var inner = document.createElement('div');
    inner.className = 'archer-version-banner__inner md-grid';

    var text = document.createElement('span');
    if (route.lang === 'en') {
      text.textContent = 'You are viewing an older version (' + activeVersion + '). ';
    } else {
      text.textContent = '你正在查看历史版本 ' + activeVersion + '。';
    }

    var link = document.createElement('a');
    link.className = 'archer-version-banner__link';
    link.href = latestFull;
    link.textContent =
      route.lang === 'en'
        ? 'Go to the latest version (' + latest.version + ') →'
        : '前往最新版本（' + latest.version + '）→';
    link.addEventListener('click', function (ev) {
      if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
      ev.preventDefault();
      navigateWithFallback(latestPath, latestFull, fallback);
    });

    inner.appendChild(text);
    inner.appendChild(link);
    banner.appendChild(inner);
    banner.hidden = false;
  }

  function enhanceLanguageSwitcher(route) {
    var links = document.querySelectorAll('.md-select__link[hreflang]');
    if (!links.length) return;

    for (var i = 0; i < links.length; i++) {
      var link = links[i];
      var targetLang = link.getAttribute('hreflang');
      if (targetLang !== 'zh' && targetLang !== 'en') continue;

      if (targetLang === route.lang) {
        link.setAttribute('aria-current', 'page');
        link.classList.add('archer-select__link--active');
      } else {
        link.removeAttribute('aria-current');
        link.classList.remove('archer-select__link--active');
      }

      if (route.versioned) {
        var targetFull = buildTargetUrl(route.versionSegment, targetLang, route.subpath, true);
        link.setAttribute('href', targetFull);
      }

      if (link.dataset.archerBound === '1') continue;
      link.dataset.archerBound = '1';

      link.addEventListener('click', function (ev) {
        var anchor = ev.currentTarget;
        var chosenLang = anchor.getAttribute('hreflang');
        saveLocalePreference(chosenLang);

        var current = parseRoute();
        if (!current.versioned) return;
        if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;

        ev.preventDefault();
        if (chosenLang === current.lang) return;

        var destPath = buildTargetUrl(current.versionSegment, chosenLang, current.subpath, false);
        var destFull = buildTargetUrl(current.versionSegment, chosenLang, current.subpath, true);
        var fallback = '/' + current.versionSegment + '/' + chosenLang + '/';
        navigateWithFallback(destPath, destFull, fallback);
      });
    }
  }

  function renderVersionSwitcher(route, versions) {
    var primaryTopic = document.querySelector('.md-header__title .md-header__topic');
    if (!primaryTopic) return;

    var existing = document.getElementById('archer-version-switcher');
    if (existing) existing.remove();

    var fallbackVersion = readMeta('archer-doc-version', 'v0.1');
    var list =
      versions && versions.length
        ? versions
        : [{ version: fallbackVersion, title: fallbackVersion, aliases: ['latest'] }];
    var latest = findLatestEntry(list);
    var activeVersion =
      route.versionSegment === 'latest' && latest ? latest.version : route.versionSegment;

    var container = document.createElement('div');
    container.id = 'archer-version-switcher';
    container.className = 'md-version';

    var button = document.createElement('button');
    button.type = 'button';
    button.className = 'md-version__current';
    button.setAttribute('aria-haspopup', 'menu');
    button.setAttribute('aria-expanded', 'false');
    button.setAttribute(
      'aria-label',
      route.lang === 'en' ? 'Switch documentation version' : '切换文档版本'
    );
    button.textContent = activeVersion;

    var menu = document.createElement('ul');
    menu.className = 'md-version__list';
    menu.setAttribute('role', 'menu');

    function closeMenu() {
      container.classList.remove('md-version--open');
      button.setAttribute('aria-expanded', 'false');
      if (document.activeElement && container.contains(document.activeElement)) {
        document.activeElement.blur();
      }
    }

    for (var i = 0; i < list.length; i++) {
      var item = list[i];
      var aliases = item.aliases || [];
      var isLatestItem = aliases.indexOf('latest') !== -1;
      var targetSegment = isLatestItem ? 'latest' : item.version;
      var isActive = item.version === activeVersion;

      var li = document.createElement('li');
      li.className = 'md-version__item';
      li.setAttribute('role', 'none');

      var a = document.createElement('a');
      a.className = 'md-version__link' + (isActive ? ' md-version__link--active' : '');
      a.setAttribute('role', 'menuitem');
      if (isActive) a.setAttribute('aria-current', 'page');

      var titleText = document.createElement('span');
      titleText.textContent = item.title || item.version;
      a.appendChild(titleText);

      if (isLatestItem) {
        var alias = document.createElement('span');
        alias.className = 'md-version__alias';
        alias.textContent = 'latest';
        a.appendChild(alias);
      }

      if (route.versioned) {
        var destPath = buildTargetUrl(targetSegment, route.lang, route.subpath, false);
        var destFull = buildTargetUrl(targetSegment, route.lang, route.subpath, true);
        var fallback = '/' + targetSegment + '/' + route.lang + '/';
        a.href = destFull;

        (function (p, full, fb, ver, seg) {
          a.addEventListener('click', function (ev) {
            if (ev.metaKey || ev.ctrlKey || ev.shiftKey || ev.altKey) return;
            ev.preventDefault();
            closeMenu();
            if (ver === activeVersion && route.versionSegment === seg) return;
            navigateWithFallback(p, full, fb);
          });
        })(destPath, destFull, fallback, item.version, targetSegment);
      } else {
        a.href = './';
        a.addEventListener('click', function (ev) {
          ev.preventDefault();
          closeMenu();
        });
      }

      li.appendChild(a);
      menu.appendChild(li);
    }

    button.addEventListener('click', function (ev) {
      ev.stopPropagation();
      if (container.classList.contains('md-version--open')) {
        closeMenu();
      } else {
        container.classList.add('md-version--open');
        button.setAttribute('aria-expanded', 'true');
      }
    });

    document.addEventListener('click', function (ev) {
      if (!container.contains(ev.target)) closeMenu();
    });

    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape') closeMenu();
    });

    container.appendChild(button);
    container.appendChild(menu);
    primaryTopic.appendChild(container);
  }

  function init() {
    var route = parseRoute();
    enhanceLanguageSwitcher(route);

    if (route.versioned) {
      loadVersions().then(function (versions) {
        renderVersionSwitcher(route, versions);
        renderOutdatedBanner(route, versions);
      });
    } else {
      renderVersionSwitcher(route, null);
      renderOutdatedBanner(route, null);
    }
  }

  if (typeof document$ !== 'undefined' && document$.subscribe) {
    document$.subscribe(init);
  } else if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', init);
  } else {
    init();
  }
})();
