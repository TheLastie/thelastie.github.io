(() => {
  const panel = document.querySelector('#photo-viewer');
  const currentImage = panel.querySelector('#viewer-image');
  const prints = [...document.querySelectorAll('figure:not([hidden]) [data-photo]')];
  let index = 0;
  let touch = null;

  const url = new URL(location.href);
  const album = document.querySelector('.prints');
  let activeInFeed = null;
  let queued = false;
  function refreshBackdrop() {
    queued = false;
    if (panel.open) return;
    if (!album.classList.contains('feed')) {
      activeInFeed = null;
      window.applyFrameTone(album.dataset.group ? prints[0]?.dataset.photo : 'album');
      return;
    }
    const line = innerHeight * .46;
    const candidate = prints.reduce((best, link) => {
      const box = link.getBoundingClientRect();
      const distance = Math.max(0, box.top - line, line - box.bottom);
      return distance < best.distance ? {link,distance} : best;
    }, {link:null,distance:Infinity}).link;
    if (candidate && candidate !== activeInFeed) {
      activeInFeed = candidate;
      window.applyFrameTone(candidate.dataset.photo);
    }
  }
  function queueBackdrop() {
    if (!queued && album.classList.contains('feed') && !panel.open) {
      queued = true;
      requestAnimationFrame(refreshBackdrop);
    }
  }
  window.addEventListener('scroll', queueBackdrop, {passive:true});
  window.addEventListener('resize', queueBackdrop);
  refreshBackdrop();
  function show(next) {
    index = (next + prints.length) % prints.length;
    const link = prints[index];
    const image = link.querySelector('img');
    window.applyFrameTone(link.dataset.photo);
    url.searchParams.set('shot', link.dataset.photo);
    history.replaceState(null, '', url);
    window.dispatchEvent(new Event('viewchange'));
    currentImage.hidden = false;
    currentImage.nextElementSibling.hidden = true;
    currentImage.alt = image.alt;
    currentImage.src = image.currentSrc || image.src;
    panel.querySelector('#viewer-original').href = link.href;
    panel.querySelector('#viewer-title').textContent = link.nextElementSibling.querySelector('[data-caption]').textContent;
    panel.querySelector('#viewer-counter').textContent = [index + 1, prints.length].map(n=>String(n).padStart(2,'0')).join(' / ');
  }
  prints.forEach((link,i) => {
    link.nextElementSibling.querySelector('b').textContent = String(i + 1).padStart(2,'0');
    const img = link.querySelector('img');
    const onError = () => link.classList.add('unavailable');
    img.addEventListener('error', onError);
    img.addEventListener('load', () => link.classList.remove('unavailable'));
    if (img.complete && !img.naturalWidth) onError();
    link.addEventListener('click', event => {
      if (event.ctrlKey || event.metaKey || event.shiftKey || link.classList.contains('unavailable')) return;
      event.preventDefault();
      show(i);
      panel.showModal();
    });
  });
  currentImage.addEventListener('error', () => {
    currentImage.hidden = true;
    currentImage.nextElementSibling.hidden = false;
  });
  panel.querySelector('#viewer-close').onclick = () => panel.close();
  panel.querySelector('#viewer-prev').onclick = () => show(index - 1);
  panel.querySelector('#viewer-next').onclick = () => show(index + 1);
  panel.addEventListener('keydown', event => {
    if (event.key === 'ArrowLeft') show(index - 1);
    if (event.key === 'ArrowRight') show(index + 1);
  });
  panel.addEventListener('click', event => {
    if (event.target === panel || event.target.matches('.viewer-stage')) panel.close();
  });
  panel.addEventListener('touchstart', event => { touch = event.touches.length === 1 ? event.touches[0] : null; }, {passive:true});
  panel.addEventListener('touchend', event => {
    if (!touch) return;
    const dx = event.changedTouches[0].clientX - touch.clientX;
    const dy = event.changedTouches[0].clientY - touch.clientY;
    if (Math.abs(dx) > Math.max(50, Math.abs(dy)*1.5)) show(index + (dx < 0 ? 1 : -1));
    touch = null;
  }, {passive:true});
  const shot = url.searchParams.get('shot');
  const start = prints.findIndex(p=>p.dataset.photo===shot);
  if (start >= 0) prints[start].click();
  panel.addEventListener('close', () => {
    activeInFeed = null;
    refreshBackdrop();
    url.searchParams.delete('shot');
    history.replaceState(null, '', url);
    window.dispatchEvent(new Event('viewchange'));
  });
  const controls = document.querySelector('.views');
  controls.hidden = false;
  for (const button of controls.querySelectorAll('[data-mode]')) button.onclick = () => {
    for (const b of controls.querySelectorAll('[data-mode]')) b.setAttribute('aria-pressed', b === button);
    album.classList.toggle('feed', button.dataset.mode === 'feed');
    refreshBackdrop();
  };
})();
