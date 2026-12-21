for (const reader of document.querySelectorAll('.slide')) {
  const image = reader.querySelector('img');
  const input = reader.querySelector('input');
  const [prev, next, full] = reader.querySelectorAll('button');
  let page = 1;
  function show(value) {
    page = Math.max(1, Math.min(Math.round(value) || page, Number(input.max)));
    image.src = 'slides/' + reader.dataset.deck + '-' + String(page).padStart(2, '0') + '.jpg';
    image.alt = '讲义第 ' + page + ' 页';
    input.value = page;
    prev.disabled = page === 1;
    next.disabled = page === Number(input.max);
  }
  prev.onclick = () => show(page - 1);
  next.onclick = () => show(page + 1);
  input.onchange = () => show(input.valueAsNumber);
  input.onkeydown = event => { if (event.key === 'Enter') input.blur(); };
  reader.onkeydown = event => {
    if (event.target === input) return;
    if (event.key === 'ArrowLeft') show(page - 1);
    if (event.key === 'ArrowRight') show(page + 1);
  };
  if (!document.fullscreenEnabled) full.hidden = true;
  full.onclick = () => document.fullscreenElement ? document.exitFullscreen() : reader.requestFullscreen();
  document.addEventListener('fullscreenchange', () => full.textContent = document.fullscreenElement ? '退出' : '全屏');
}
