(() => {
  const panel = document.getElementById('rail');
  const menu = document.getElementById('menu-open');
  const close = document.getElementById('menu-close');
  const shade = document.getElementById('shade');
  const mobile = matchMedia('(max-width: 860px)');
  const main = document.querySelector('main');
  function openMenu(on, focus = true) {
    document.body.classList.toggle('menu-open', on);
    panel.inert = mobile.matches && !on;
    shade.hidden = !on;
    main.inert = on;
    document.querySelector('.mobile-head').inert = on;
    menu.setAttribute('aria-expanded', on);
    if (focus) (on ? close : menu).focus();
  }
  openMenu(false, false);
  mobile.addEventListener('change', () => openMenu(false, false));
  menu.onclick = () => openMenu(true);
  shade.onclick = close.onclick = () => openMenu(false);
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && !shade.hidden) openMenu(false);
  });
  const about = document.querySelector('#about');
  document.querySelectorAll('[data-about]').forEach(button => button.onclick = () => {
    if (!shade.hidden) openMenu(false);
    about.showModal();
  });
  document.getElementById('close-about').onclick = () => about.close();
  about.onclick = e => {
    if (e.target !== about) return;
    const rect = about.getBoundingClientRect();
    if (e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom) about.close();
  };
  const time = new Intl.DateTimeFormat('ru-RU', {timeZone:'Asia/Yekaterinburg',hour:'2-digit',minute:'2-digit'});
  const render = () => document.querySelector('[data-time]').textContent = time.format(new Date());
  render();
  setInterval(render, 15000);

  function sync() {
    for (const link of document.querySelectorAll('.language-switch')) {
      const url = new URL(link.href);
      url.search = location.search;
      url.hash = location.hash;
      link.href = url;
    }
  }
  document.querySelectorAll('.language-switch').forEach(link => link.onclick = () => {
    try { localStorage.setItem('lastie-language',link.lang); } catch {}
  });
  sync();
  window.addEventListener('viewchange',sync);
  window.addEventListener('hashchange',sync);
  const links = [...document.querySelectorAll('.choices a')];
  if (!links.length) return;
  const query = new URLSearchParams(location.search);
  const group = links.some(a=>a.dataset.group===query.get('group')) ? query.get('group') : 'all';
  const work = document.querySelector('.prints, .project-grid');
  if (group !== 'all') work.dataset.group = group;
  for (const entry of work.children) entry.hidden = group !== 'all' && group !== entry.dataset.group;
  document.querySelectorAll('.choices a, [data-section]').forEach(a => {
    if ((a.dataset.group || a.dataset.section) === group) a.setAttribute('aria-current','true');
  });
  const count = document.querySelector('#total');
  if (count) count.textContent = String(work.querySelectorAll('article:not([hidden])').length).padStart(2,'0');
})();
