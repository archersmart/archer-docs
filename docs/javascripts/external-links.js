(function () {
  function markExternalLinks(root) {
    var anchors = (root || document).querySelectorAll('a[href]');
    for (var i = 0; i < anchors.length; i++) {
      var a = anchors[i];
      var href = a.getAttribute('href');
      if (!href || href.startsWith('#') || href.startsWith('/')) continue;
      try {
        var url = new URL(a.href, window.location.href);
        if (
          (url.protocol === 'http:' || url.protocol === 'https:') &&
          url.origin !== window.location.origin
        ) {
          a.setAttribute('target', '_blank');
          var rel = (a.getAttribute('rel') || '').split(/\s+/).filter(Boolean);
          if (rel.indexOf('noopener') === -1) rel.push('noopener');
          if (rel.indexOf('noreferrer') === -1) rel.push('noreferrer');
          a.setAttribute('rel', rel.join(' '));
        }
      } catch (_) {
        // Ignore malformed URLs
      }
    }
  }

  if (typeof document$ !== 'undefined' && document$.subscribe) {
    document$.subscribe(function () {
      markExternalLinks(document);
    });
  } else if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () {
      markExternalLinks(document);
    });
  } else {
    markExternalLinks(document);
  }
})();
