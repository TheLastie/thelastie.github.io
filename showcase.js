(() => {
  const stage = document.querySelector('.stage');
  const slides = [...stage.querySelectorAll('.slide')];
  const thumbs = [...document.querySelectorAll('.thumb')];
  const dialog = document.getElementById('full-photo');
  const reduced = matchMedia('(prefers-reduced-motion: reduce)');
  let current = 0;
  function show(index,initial = false) {
    current = (index + slides.length) % slides.length;
    const selected = slides[current];
    window.applyFrameTone(selected.dataset.id, selected.classList.contains('digital'));
    slides.forEach((s,i) => {
      s.hidden = i !== current;
      thumbs[i].setAttribute('aria-pressed', i === current);
    });
    document.getElementById('active-slide').textContent = String(current+1).padStart(2,'0');
    stage.style.setProperty('--length', (current+1)*100/slides.length+'%');
    const strip = thumbs[current].parentElement;
    if (strip.scrollWidth > strip.clientWidth) {
      strip.scrollTo({left:thumbs[current].offsetLeft - (strip.clientWidth-thumbs[current].offsetWidth)/2,behavior:reduced.matches || initial?'instant':'smooth'});
    }
    if (!initial) {
      stage.classList.add('changed');
      const url = new URL(location.href);
      if (current) url.searchParams.set('work', slides[current].dataset.id);
      else url.searchParams.delete('work');
      history.replaceState(null,'',url);
      window.dispatchEvent(new Event('viewchange'));
    }
  }
  const start = new URLSearchParams(location.search).get('work');
  show(Math.max(0,slides.findIndex(s=>s.dataset.id===start)),true);
  document.getElementById('next-slide').onclick = () => show(current+1);
  document.getElementById('back-slide').onclick = () => show(current-1);
  thumbs.forEach((thumb,i) => thumb.onclick = () => show(i));
  for (const button of stage.querySelectorAll('[data-expand]')) {
    button.onclick = e => {
      if (e.ctrlKey || e.metaKey || e.shiftKey) return;
      e.preventDefault();
      const img = dialog.querySelector('img');
      img.alt = slides[current].querySelector('h2').textContent;
      img.src = slides[current].querySelector('img').src;
      dialog.showModal();
    };
  }
  dialog.onclick = () => dialog.close();
  document.addEventListener('keydown', e => {
    if (document.querySelector('dialog[open]') || document.body.classList.contains('menu-open')) return;
    if (e.key === 'ArrowLeft' || e.key === 'ArrowRight') {
      e.preventDefault();
      show(current + (e.key==='ArrowRight' ? 1 : -1));
      if (thumbs.includes(e.target)) thumbs[current].focus({preventScroll:true});
    }
  });
  let first = null;
  stage.addEventListener('touchstart', e => {first = e.touches.length===1 ? e.touches[0] : null;}, {passive:true});
  stage.addEventListener('touchend', e => {
    if (!first) return;
    const dx=e.changedTouches[0].clientX-first.clientX, dy=e.changedTouches[0].clientY-first.clientY;
    if (Math.abs(dx) > Math.max(50, Math.abs(dy)*1.5)) show(current+(dx<0?1:-1));
    first = null;
  }, {passive:true});
})();
