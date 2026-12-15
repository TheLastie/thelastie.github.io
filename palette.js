// Only the surrounding UI changes. No canvas reads, filters or network calls.
(() => {
  const root = document.documentElement;
  const meta = document.querySelector('meta[name=theme-color]');
  const icon = document.querySelector('link[rel=icon]');
  const photoIcon = icon.href;
  const devIcon = document.querySelector('.active-mark .monogram')?.src;
  const tones = new Set(['album','squirrel','hedgehog','dog','tower','lantern','forest','tree']);
  function applyFrameTone(id, development = false) {
    const tone = development ? 'lastie' : tones.has(id) ? id : 'album';
    const mark = development ? 'lastie' : 'satelite';
    const face = root.dataset.paper === 'ivory' && !development ? 'light' : 'dark';
    if (tone === root.dataset.tone && face === root.dataset.surface) return;
    root.dataset.tone = tone;
    root.dataset.surface = face;
    if (mark !== root.dataset.mark) {
      root.dataset.mark = mark;
      const href = development ? devIcon : photoIcon;
      if (href && icon.href !== href) icon.href = href;
    }
    meta.content = getComputedStyle(document.body).getPropertyValue('--bg').trim();
  }
  window.applyFrameTone = applyFrameTone;
  if (document.body.classList.contains('photo')) applyFrameTone('album');
})();
