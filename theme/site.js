(() => {
  const menu = document.querySelector('.chapter-menu');
  const mobile = matchMedia('(max-width:760px)');
  const syncMenu = () => { if (menu) menu.open = !mobile.matches; };
  syncMenu(); mobile.addEventListener('change', syncMenu);
  window.addEventListener('message', event => {
    const frame = document.querySelector('.demo-frame');
    if (!frame || event.source !== frame.contentWindow || event.origin !== location.origin) return;
    if (event.data?.type === 'playbook-demo-height' && Number.isFinite(event.data.height)) {
      frame.style.height = Math.max(500, Math.min(8000, event.data.height)) + 'px';
    }
  });
  const input = document.querySelector('#glossary-filter');
  if (input) {
    const rows = [...document.querySelectorAll('article tbody tr')];
    const count = document.querySelector('#glossary-count');
    const filter = () => {
      const query = input.value.trim().toLocaleLowerCase();
      let visible = 0;
      rows.forEach(row => { row.hidden = !row.textContent.toLocaleLowerCase().includes(query); if (!row.hidden) visible++; });
      count.textContent = document.documentElement.lang === 'es'
        ? `${visible} de ${rows.length} términos`
        : `${visible} of ${rows.length} terms shown`;
    };
    input.addEventListener('input', filter); filter();
  }
})();
