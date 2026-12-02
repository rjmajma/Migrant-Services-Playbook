(() => {
  'use strict';
  const months = ['2025-01','2025-02','2025-03'];
  const cities = ['Curitiba','Londrina','Maringá'];
  const countries = ['Argentina','Haiti','Paraguay','Venezuela'];
  // Synthetic aggregate rows. No personal data or Plataforma dataset is included.
  const data = [];
  months.forEach((month,m) => cities.forEach((city,c) => countries.forEach((country,k) => {
    if (m === 2 && c === 1 && k === 0) return; // An intentional no-data scenario.
    const hires = 15 + ((m * 17 + c * 11 + k * 7) % 37);
    const separations = 12 + ((m * 13 + c * 19 + k * 5) % 35);
    data.push({month,city,country,hires,separations,net:hires-separations});
  })));
  const $ = id => document.getElementById(id);
  // Interface text in English and Spanish; the page's lang attribute selects one.
  const STRINGS = {
    en: {
      locale:'en-US', names:{net:'Net change',hires:'Hires',separations:'Job separations'}, labels:{},
      total:'Maringá has a net increase of 48 over three months, from 404 hires and 356 separations. What does the net figure leave out? Next, check February.',
      month:'February has a net decrease of 32: 110 hires and 142 separations. The three-month increase does not describe every month. The figures alone cannot explain why.',
      missing:'This combination has no sample rows. In a real dataset, check coverage before reporting zero activity. Missing records and a verified zero are different findings.',
      start:'Start with the three-month view for Maringá. Compare hires and job separations with their net change.',
      custom:'Custom view. Check the period, the measures, and the available records before drawing a conclusion.',
      rows:'sample rows', row:'sample row', filters:'current filters',
      scaleNet:'The center line marks zero. Bar lengths are scaled separately in each chart.',
      scale:'Bars start at zero. Bar lengths are scaled separately in each chart.',
      csvType:'SYNTHETIC DEMO', csvFile:'playbook-synthetic-demo.csv'
    },
    es: {
      locale:'es-MX', names:{net:'Cambio neto',hires:'Contrataciones',separations:'Bajas'}, labels:{Haiti:'Haití'},
      total:'Maringá tiene un aumento neto de 48 en tres meses, con 404 contrataciones y 356 bajas. ¿Qué deja fuera la cifra neta? Después, revisa febrero.',
      month:'Febrero tiene una caída neta de 32: 110 contrataciones y 142 bajas. El aumento de tres meses no describe todos los meses. Las cifras por sí solas no explican por qué.',
      missing:'Esta combinación no tiene filas de muestra. En datos reales, revisa la cobertura antes de reportar actividad en cero. Un registro faltante y un cero verificado son hallazgos distintos.',
      start:'Empieza con la vista de tres meses de Maringá. Compara las contrataciones y las bajas con su cambio neto.',
      custom:'Vista personalizada. Revisa el periodo, los indicadores y los registros disponibles antes de sacar una conclusión.',
      rows:'filas de muestra', row:'fila de muestra', filters:'filtros actuales',
      scaleNet:'La línea central marca el cero. La longitud de las barras se escala por separado en cada gráfica.',
      scale:'Las barras empiezan en cero. La longitud de las barras se escala por separado en cada gráfica.',
      csvType:'DEMO SINTETICA', csvFile:'guia-demo-sintetica.csv'
    }
  };
  const T = STRINGS[document.documentElement.lang === 'es' ? 'es' : 'en'];
  const names = T.names;
  const label = v => T.labels[v] || v;
  const views = {
    total: {month:'all',city:'Maringá',country:'all',prompt:T.total},
    month: {month:'2025-02',city:'Maringá',country:'all',prompt:T.month},
    missing: {month:'2025-03',city:'Londrina',country:'Argentina',prompt:T.missing}
  };
  let metric = 'net', current = [];
  const sum = (rows,key) => rows.reduce((a,r) => a+r[key],0);
  const format = n => new Intl.NumberFormat(T.locale).format(n);
  const signed = n => n > 0 ? '+' + format(n) : format(n);
  function group(rows, key) {
    const result = new Map();
    rows.forEach(r => {
      const label = typeof key === 'function' ? key(r) : r[key];
      if (!result.has(label)) result.set(label,{label,hires:0,separations:0,net:0});
      const item = result.get(label);
      ['hires','separations','net'].forEach(k => item[k] += r[k]);
    });
    return [...result.values()];
  }
  function chart(id, values) {
    const root = $(id); root.replaceChildren();
    const max = Math.max(1,...values.map(v => Math.abs(v[metric])));
    values.sort((a,b) => b[metric]-a[metric]).forEach(v => {
      const row = document.createElement('div'); row.className = 'bar-row';
      const text = document.createElement('div'); text.className = 'bar-text';
      const name = document.createElement('span'); name.textContent = label(v.label);
      const value = document.createElement('strong'); value.textContent = metric === 'net' ? signed(v[metric]) : format(v[metric]);
      text.append(name,value);
      const track = document.createElement('div'); track.className = 'track'+(metric==='net'?' signed':'');
      track.setAttribute('aria-hidden','true');
      const bar = document.createElement('div'); bar.className='bar'+(v[metric]<0?' negative':'');
      const width = Math.abs(v[metric])/max*(metric==='net'?50:100);
      bar.style.width = width+'%';
      bar.style.left = metric==='net' ? (v[metric]<0?50-width:50)+'%' : '0';
      track.append(bar);row.append(text,track);root.append(row);
    });
  }
  function update() {
    current = data.filter(r => ['month','city','country'].every(k => $(k).value==='all' || $(k).value===r[k]));
    ['hires','separations','net'].forEach(k => $(k).textContent = !current.length ? '—' : k==='net'?signed(sum(current,k)):format(sum(current,k)));
    const selection = ['month','city','country'].map(k => $(k).selectedOptions[0].textContent).join(' · ');
    $('selection').textContent = `${selection} · ${current.length} ${current.length === 1 ? T.row : T.rows}`;
    $('empty').hidden = current.length !== 0;
    $('charts').hidden = current.length === 0;
    $('scale-note').hidden = current.length === 0;
    $('scale-note').textContent = metric === 'net' ? T.scaleNet : T.scale;
    $('city-subtitle').textContent = $('country-subtitle').textContent = names[metric]+' · '+T.filters;
    chart('city-chart',group(current,'city'));chart('country-chart',group(current,'country'));
    const body = $('data-rows');body.replaceChildren();
    group(current,r => r.city+'|'+r.country).forEach(r => {
      const tr = document.createElement('tr');
      [...r.label.split('|').map(label),format(r.hires),format(r.separations),signed(r.net)].forEach(v => {
        const td = document.createElement('td'); td.textContent=v;tr.append(td);
      });body.append(tr);
    });
    $('download').disabled = !current.length;
    resize();
  }
  function resize() {
    requestAnimationFrame(() => {
      if (window.parent !== window) parent.postMessage({type:'playbook-demo-height',height:document.querySelector('main').getBoundingClientRect().height+4},location.origin==='null'?'*':location.origin);
    });
  }
  function clearGuide() {
    document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed','false'));
    $('view-prompt').textContent=T.custom;
  }
  document.querySelectorAll('[data-view]').forEach(button=>button.addEventListener('click',()=>{
    const view=views[button.dataset.view];
    ['month','city','country'].forEach(k=>$(k).value=view[k]);
    metric='net';
    document.querySelectorAll('[data-metric]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.metric===metric));
    document.querySelectorAll('[data-view]').forEach(b=>b.setAttribute('aria-pressed',b===button));
    $('view-prompt').textContent=view.prompt;
    update();
  }));
  $('filters').addEventListener('change',()=>{clearGuide();update();});
  $('filters').addEventListener('submit',e=>e.preventDefault());
  $('filters').addEventListener('reset',()=>setTimeout(()=>{
    clearGuide();
    $('view-prompt').textContent=T.start;
    metric='net';document.querySelectorAll('[data-metric]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.metric===metric));update();
  },0));
  $('empty-reset').addEventListener('click',()=>$('filters').reset());
  document.querySelectorAll('[data-metric]').forEach(button=>button.addEventListener('click',()=>{
    metric=button.dataset.metric;
    document.querySelectorAll('[data-metric]').forEach(b=>b.setAttribute('aria-pressed',b===button));update();
  }));
  $('download').addEventListener('click',()=>{
    const keys=['month','city','country','hires','separations','net'];
    const csv=['data_type,'+keys.join(','),...current.map(r=>T.csvType+','+keys.map(k=>r[k]).join(','))].join('\r\n');
    const url=URL.createObjectURL(new Blob(['\uFEFF'+csv],{type:'text/csv;charset=utf-8'}));
    const a=document.createElement('a');a.href=url;a.download=T.csvFile;a.click();
    setTimeout(()=>URL.revokeObjectURL(url),1000);
  });
  $('data-details').addEventListener('toggle',resize);
  new ResizeObserver(resize).observe(document.querySelector('main'));
  update();
})();
