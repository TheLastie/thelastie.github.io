(() => {
  const appearance = document.querySelector('#paper');
  const root = document.documentElement;
  const meta = document.querySelector('meta[name="theme-color"]');
  const ru = root.lang === 'ru';
  function theme(light) {
    root.dataset.paper = light ? 'ivory' : 'ink';
    if(window.applyFrameTone) window.applyFrameTone(root.dataset.tone || 'album');
    else meta.content = light ? '#f5f0e5' : '#201914';
    appearance.title = light ? (ru ? 'Тёмный фон' : 'Dark background') : (ru ? 'Светлый фон' : 'Light background');
    appearance.setAttribute('aria-label', appearance.title);
    appearance.setAttribute('aria-pressed', String(light));
  }
  theme(root.dataset.paper === 'ivory');
  appearance.hidden = false;
  appearance.addEventListener('click', () => {
    theme(root.dataset.paper !== 'ivory');
    try { localStorage.setItem('satelite-paper', root.dataset.paper); } catch {}
  });

  // Keep the hands on Ufa time even when the visitor is elsewhere.
  const face = document.querySelector('.timepiece');
  const hours = face.querySelector('#clock-hour');
  const minutes = face.querySelector('#clock-minute');
  const seconds = face.querySelector('#clock-second');
  const clock = new Intl.DateTimeFormat('en-GB', {
    timeZone:'Asia/Yekaterinburg',hourCycle:'h23',hour:'2-digit',minute:'2-digit',second:'2-digit'
  });
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const rotate = (hand, angle) => hand.setAttribute('transform', 'rotate(' + angle + ')');
  let timer;
  function setTime() {
    clearTimeout(timer);
    if (document.hidden || !face.getClientRects().length) return;
    if (matchMedia('(max-width: 860px)').matches && !document.body.classList.contains('menu-open')) return;
    const time = clock.format(new Date());
    const [h,m,s] = time.split(':').map(Number);
    rotate(hours, 30 * (h % 12) + .5*m);
    rotate(minutes, 6*m+(still.matches ? 0 : .1*s));
    rotate(seconds, 6*s);
    document.querySelector('[data-time]').textContent = time.slice(0,5);
    const interval = still.matches ? 60000 : 1000;
    timer = setTimeout(setTime, interval - Date.now() % interval + 10);
  }
  document.addEventListener('visibilitychange',setTime);
  new MutationObserver(setTime).observe(document.body,{attributes:true,attributeFilter:['class']});
  still.addEventListener('change',setTime);
  if ('ResizeObserver' in window) new ResizeObserver(setTime).observe(face);
  else window.addEventListener('resize',setTime);
  setTime();
})();
