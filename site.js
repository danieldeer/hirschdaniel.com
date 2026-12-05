{
  // tmux clock, like the default status-right: 14:38 05-Dec-26
  const clock = document.querySelector('.clock');
  const mon = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  const two = n => String(n).padStart(2, '0');
  const tick = () => {
    const d = new Date();
    clock.textContent = two(d.getHours()) + ':' + two(d.getMinutes()) + ' ' + two(d.getDate()) + '-' + mon[d.getMonth()] + '-' + two(d.getFullYear() % 100);
  };
  if (clock) { tick(); setInterval(tick, 10000); }

  // mark the tmux window of the section in view
  const wins = [...document.querySelectorAll('.win[data-w]')];
  const secs = [...document.querySelectorAll('main [data-w]')];
  const mark = w => wins.forEach(a => a.dataset.w === w ? a.setAttribute('aria-current', 'true') : a.removeAttribute('aria-current'));
  if (secs.length && 'IntersectionObserver' in window) {
    const seen = new IntersectionObserver(es => es.forEach(e => e.isIntersecting && mark(e.target.dataset.w)), { rootMargin: '-45% 0px -50% 0px' });
    secs.forEach(s => seen.observe(s));
  }

  // copy button on the GPG page
  const copy = document.querySelector('[data-copy]');
  if (copy) copy.addEventListener('click', async () => {
    const text = document.getElementById(copy.dataset.copy).textContent;
    try { await navigator.clipboard.writeText(text); copy.textContent = 'Copied'; }
    catch { copy.textContent = 'Copy failed. Select the text manually.'; }
    setTimeout(() => { copy.textContent = 'Copy key'; }, 2500);
  });
}
