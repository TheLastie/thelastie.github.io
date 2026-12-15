// The links and project descriptions work without scripts. Create just the
// selected application and drop its document when the preview closes.
(() => {
  const catalogue = document.querySelector('#web-lab');
  const projects = [...catalogue.querySelectorAll('.demo')];
  const dialog = document.querySelector('#preview');
  const screen = dialog.querySelector('.preview-body');
  const picker = dialog.querySelector('#demo-list');
  const open = dialog.querySelector('#open-app');
  const phone = dialog.querySelector('#phone');
  const full = dialog.querySelector('#expand');
  const en = document.documentElement.lang === 'en';
  const page = new URL(location.href);
  for (const project of projects) {
    picker.add(new Option(project.querySelector('h2').textContent,project.dataset.id));
  }
  function load(id) {
    const project = projects.find(p=>p.dataset.id === id);
    if (!project) return;
    const iframe = document.createElement('iframe');
    open.href = project.querySelector('[data-launch]').href;
    iframe.src = open.href;
    iframe.title = project.querySelector('h2').textContent;
    iframe.allow = 'fullscreen; clipboard-write';
    dialog.querySelector('#preview-title').textContent = iframe.title;
    picker.value = id;
    screen.replaceChildren(iframe);
    if (!dialog.open) dialog.showModal();
    page.searchParams.set('demo', id);
    page.hash = location.hash;
    history.replaceState(null, '', page);
    window.dispatchEvent(new Event('viewchange'));
  }
  catalogue.addEventListener('click', event => {
    const launch = event.target.closest('[data-launch]');
    if (!launch || event.ctrlKey || event.shiftKey || event.metaKey || event.altKey) return;
    event.preventDefault();
    load(launch.closest('.demo').dataset.id);
  });
  picker.onchange = () => load(picker.value);
  dialog.querySelector('#refresh').onclick = () => load(picker.value);
  function toggle(narrow) {
    screen.classList.toggle('phone', narrow);
    phone.setAttribute('aria-pressed', narrow);
    phone.textContent = narrow ? (en ? 'Desktop' : 'Компьютер') : (en ? 'Phone' : 'Телефон');
  }
  try { toggle(localStorage.getItem('lastie-web-lab-device') === 'phone'); } catch {}
  phone.onclick = () => {
    const narrow = !screen.classList.contains('phone');
    toggle(narrow);
    try { localStorage.setItem('lastie-web-lab-device', narrow ? 'phone' : 'wide'); } catch {}
  };
  full.hidden = !document.fullscreenEnabled;
  full.onclick = async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await screen.requestFullscreen();
    } catch { full.hidden = true; }
  };
  dialog.querySelector('#leave').onclick = () => dialog.close();
  dialog.addEventListener('close', () => {
    screen.replaceChildren();
    page.searchParams.delete('demo');
    history.replaceState(null, '', page);
    window.dispatchEvent(new Event('viewchange'));
  });
  const requested = page.searchParams.get('demo');
  if (requested && projects.some(p => p.dataset.id === requested)) load(requested);
  else if (requested && /^(pathfinding-visualizer|branchbook|tonal|exposure-lab|plant-growth|waymark|waterline|mendbook|slatehouse)$/i.test(requested)) {
    location.replace((en ? '/en' : '') + '/projects/' + requested.toLowerCase() + '/');
  }
})();
