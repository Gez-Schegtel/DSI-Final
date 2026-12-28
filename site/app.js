{
const D = JSON.parse(document.getElementById('datos').textContent);
const $ = (s, r = document) => r.querySelector(s);
const $$ = (s, r = document) => [...r.querySelectorAll(s)];
const porId = l => Object.fromEntries(l.map(x => [x.id, x]));
const PAG = porId(D.paginas), ORAL = porId(D.oral), PREG = porId(D.preguntas), TARJ = porId(D.tarjetas), EXAM = porId(D.examenes.teoricos);
const FUERA = new Set(D.fuera);  // temas que ya no son del programa: solo aparecen en los exámenes viejos
const UNIDADES = Object.keys(D.unidades).filter(u => !FUERA.has(u)).sort();  // un objeto pone el 7 antes que el 1.1
const VIGENTES = D.preguntas.filter(q => !FUERA.has(q.u));
const REPETIDAS = VIGENTES.filter(q => new Set(q.ex.map(([e]) => e)).size > 1);
const EN_BLOQUE = new Set(D.plan.flatMap(b => b.preguntas));  // las demás se guardan para el examen en que salieron
const vista = $('#vista'), cuerpo = $('#cuerpo');
const esc = s => String(s).replace(/[&<>"']/g, c => `&#${c.charCodeAt(0)};`);
const plural = (n, uno, varios) => `${n} ${n === 1 ? uno : varios}`;

const ICO = {
  final: '<circle cx="12" cy="12" r="9.5"/><circle cx="12" cy="12" r="5" fill="currentColor"/>',
  nota: '<path d="M4 3h11l5 5v13H4zM15 3v5h5M8 12h8M8 16h8"/>',
  actor: '<circle cx="12" cy="5" r="3"/><path d="M12 8v7M6 11h12M12 15l-5 6M12 15l5 6"/>',
  decision: '<path d="M12 2.5 21.5 12 12 21.5 2.5 12z"/><path d="M9.8 9.8c.2-3 4.6-2.7 4.4.2-.1 1.5-2.2 1.6-2.2 3.4M12 16.3v.2"/>',
  examen: '<path d="M5 3h14v18H5zM8.5 8.5l1.5 1.5 2.5-3M14.5 8.5h1.5M8.5 15l1.5 1.5 2.5-3M14.5 15h1.5"/>',
  clases: '<path d="M3 8h13v13H3zM3 12.5h13M7 8V3h14v13h-5"/>',
};
const icono = n => `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" stroke-linecap="round" aria-hidden="true">${ICO[n]}</svg>`;

/* ---------- Fechas ---------- */
const dos = n => String(n).padStart(2, '0');
const iso = d => `${d.getFullYear()}-${dos(d.getMonth() + 1)}-${dos(d.getDate())}`;
const hoy = () => iso(new Date());
const fecha = f => { const [a, m, d] = f.split('-').map(Number); return new Date(a, m - 1, d); };
const sumar = (f, n) => { const d = fecha(f); d.setDate(d.getDate() + n); return iso(d); };
const enPalabras = (f, largo) => new Intl.DateTimeFormat('es-AR', largo ? { weekday: 'long', day: 'numeric', month: 'long' } : { weekday: 'short', day: 'numeric', month: 'short' }).format(fecha(f));
const mmss = s => `${Math.floor(s / 60)}:${dos(Math.floor(s % 60))}`;

/* ---------- Lo que se guarda ----------
   o: preguntas orales, d: dibujos, t: tarjetas → {n: nivel, u: última vez bien (1) o mal (0), p: próximo repaso, d: día, e: instante}
   q: opción múltiple → {b, m, u, e}    l: páginas leídas → fecha, o 0    c: casillas y tareas → 1 o 0
   s: simulacros y exámenes → [{f, n, ok: puntos, e, x: id del examen}]
   m: cuándo cambió cada cosa de l y c    z: cuándo se borró todo por última vez
   ses: práctica en curso; es de este dispositivo */
const CLAVE = 'final-dsi';
const VACIO = () => ({ v: 1, o: {}, d: {}, t: {}, q: {}, l: {}, c: {}, s: [], m: {}, z: 0, ses: null });
let st = VACIO(), seGuarda = true;
const leerGuardado = () => { try { return JSON.parse(localStorage.getItem(CLAVE)) || {}; } catch { return {}; } };
const guardarAca = () => { try { localStorage.setItem(CLAVE, JSON.stringify(st)); } catch { seGuarda = false; } };
const guardar = () => { guardarAca(); programar(2500); };
const poner = (tipo, id, valor) => { st[tipo][id] = valor; st.m[`${tipo}:${id}`] = Date.now(); guardar(); };

/* Junta dos progresos: de cada cosa queda lo más nuevo, y lo anterior al último borrado no vuelve. Da lo mismo
   en qué orden se junten, así que dos dispositivos terminan siempre iguales. */
const mezclar = (a, b) => {
  const r = { ...VACIO(), ses: a.ses || b?.ses || null }, los = [a, b].filter(p => p && typeof p === 'object');
  const z = r.z = Math.max(...los.map(p => p.z || 0)), hora = (p, c) => p.m?.[c] || 0;
  const gana = (x, tx, y, ty) => ty > tx || (ty === tx && JSON.stringify(y) > JSON.stringify(x));
  for (const p of los) {
    for (const k of ['o', 'd', 't', 'q']) for (const [id, x] of Object.entries(p[k] || {}))
      if (x && typeof x === 'object' && (x.e || 0) >= z && (!r[k][id] || gana(r[k][id], r[k][id].e || 0, x, x.e || 0))) r[k][id] = x;
    for (const k of ['l', 'c']) for (const [id, x] of Object.entries(p[k] || {})) {
      const c = `${k}:${id}`, t = hora(p, c);
      if (t >= z && (!(id in r[k]) || gana(r[k][id], r.m[c] || 0, x, t))) { r[k][id] = x; if (t) r.m[c] = t; }
    }
  }
  const s = los.flatMap(p => Array.isArray(p.s) ? p.s : []).filter(x => x && (x.e || 0) >= z);
  r.s = [...new Map(s.map(x => [x.e, x])).values()].sort((x, y) => x.e - y.e);
  return r;
};
/* Lo que se trae a mano vale aunque sea anterior al último borrado. */
const revivir = (x, z) => {
  const r = JSON.parse(JSON.stringify({ ...VACIO(), ...x, ses: null, z: 0 })), t = e => Math.max(e || 0, z);
  for (const k of ['o', 'd', 't', 'q']) for (const i of Object.values(r[k])) if (i && typeof i === 'object') i.e = t(i.e);
  for (const k of ['l', 'c']) for (const id of Object.keys(r[k])) r.m[`${k}:${id}`] = t(r.m[`${k}:${id}`]);
  if (Array.isArray(r.s)) r.s.forEach((i, n) => { i.e = Math.max(i.e || 0, z && z + n); });
  return r;
};

/* ---------- Entre dispositivos ----------
   Abierto desde claude.ai, el progreso se guarda además en una ficha privada de la cuenta y se junta con el de los
   otros dispositivos. Abierto como archivo no hay cuenta: queda copiar y pegar. */
let ficha = null, nube = '', remota = null, enviada = '', cuando = 0, enviando = false, espera = 0;
const ordenar = x => Array.isArray(x) ? x.map(ordenar) : x && typeof x === 'object' ? Object.fromEntries(Object.keys(x).sort().map(k => [k, ordenar(x[k])])) : x;
const firma = ({ ses, ...x }) => JSON.stringify(ordenar(x));
const programar = ms => { if (ficha) { clearTimeout(espera); espera = setTimeout(enviar, ms); } };
const enviar = async () => {
  const f = firma(st);
  if (!ficha || remota === null || enviando || f === remota || (remota === '{}' && f === firma(VACIO()))) return;
  if (f === enviada && Date.now() - cuando < 6e4) return programar(6e4);
  enviando = true;
  let otra = 2500;
  try { await ficha.set(JSON.parse(f)); remota = enviada = f; cuando = Date.now(); cambiarNube('ok'); }
  catch (e) { cambiarNube('mal'); otra = 3e4; if (!/^(unavailable|resource_exhausted)$/.test(e?.code)) ficha = null; }
  enviando = false;
  if (firma(st) !== remota) programar(otra);
};
const recibir = s => {
  if (s.metadata.fromCache || s.metadata.hasPendingWrites) return;
  const r = s.exists ? s.data() : {}, antes = firma(st);
  remota = firma(r);
  st = mezclar(st, r);
  cambiarNube('ok');
  if (firma(st) !== antes) { guardarAca(); refrescar(); }
  programar(500);
};
const conectar = async () => {
  try {
    const [db, user] = await Promise.all([window.claude.use('db'), window.claude.use('user')]), id = await user?.id();
    if (!db || !id) return;
    ficha = db.doc(`data/users/${id}/progreso`);
    cambiarNube('esperando');
    ficha.onSnapshot(recibir, () => { ficha = null; cambiarNube('mal'); });
  } catch { /* sin cuenta: queda en este navegador */ }
};
const dondeGuarda = () => nube === 'ok' ? 'Tu progreso se guarda en tu cuenta de Claude. Abrí este mismo enlace en otro dispositivo y seguís donde quedaste. Si antes estudiaste con el archivo de la computadora, copiá ahí tu progreso y pegalo acá: se suma.' :
  (nube === 'esperando' ? 'Estoy buscando tu progreso en tu cuenta de Claude. Mientras tanto se guarda en este navegador.' :
    nube === 'mal' ? '<b>No pude guardar en tu cuenta de Claude.</b> Tu progreso sigue en este navegador.' :
      seGuarda ? 'Tu progreso se guarda solo en este navegador.' : '<b>Este navegador no deja guardar.</b> Copiá tu progreso antes de cerrar.') +
  ' Para seguir en otro, copialo acá y pegalo allá. Al traerlo se suma a lo que ya tengas, no lo pisa.';
const cambiarNube = e => { nube = e; const p = $('#donde-guarda'); if (p) p.innerHTML = dondeGuarda(); };
/* Llegó algo de otro dispositivo: se vuelve a dibujar, salvo que haya algo a medio hacer en la pantalla. */
const refrescar = () => {
  const base = actual.split('--')[0];
  if (base === 'practicar' || vista.contains(document.activeElement) || $('details[open]', vista)) return;
  if (PAG[base]) { $$(`#pag-${base} [data-casilla]`).forEach(c => { c.checked = !!st.c[c.id]; }); verPagina(base); } else mostrar();
};

const PASOS_T = [1, 3, 7, 15, 30], PASOS_O = [2, 5, 10, 20];
const anotar = (tipo, id, bien) => {
  const antes = st[tipo][id] || { n: 0 }, tabla = tipo === 't' ? PASOS_T : PASOS_O;
  const yaHoy = antes.d === hoy() && antes.u === 1;
  const n = bien ? Math.min(yaHoy ? antes.n : antes.n + 1, tabla.length) : 0;
  st[tipo][id] = { n, u: +bien, d: hoy(), p: bien ? sumar(hoy(), tabla[Math.max(0, n - 1)]) : tipo === 't' ? hoy() : sumar(hoy(), 1), e: Date.now() };
  guardar();
};
const anotarQ = (id, bien) => {
  const a = st.q[id] || { b: 0, m: 0 };
  st.q[id] = { b: a.b + (bien ? 1 : 0), m: a.m + (bien ? 0 : 1), u: +bien, e: Date.now() };
  guardar();
};
const vence = (tipo, id) => st[tipo][id] && st[tipo][id].p <= hoy();
const clase = x => !x ? '' : x.u ? 'listo' : 'flojo';
const NOMBRE_ESTADO = { '': 'sin practicar', flojo: 'floja', listo: 'lista' };
const disco = (x, nombres) => `<span class="disco ${clase(x)}" role="img" aria-label="${{ ...NOMBRE_ESTADO, ...nombres }[clase(x)]}"></span>`;

/* ---------- Avance ---------- */
const APRUEBA = 60;
const bienQ = ids => ids.filter(q => st.q[q]?.u === 1).length;
const aprobadas = ids => bienQ(ids) >= Math.ceil(ids.length * .7);
const pct = x => Math.round(x.ok / x.n * 100);
const veces = id => st.s.filter(x => x.x === id);
const mejor = id => Math.max(-1, ...veces(id).map(pct));  // -1: todavía no se rindió
const deExamen = t => t[2].startsWith('examen-') ? EXAM[t[2].slice(7)] : null;
const partes = n => {
  const b = D.plan[n - 1];
  return [...b.leer.map(p => !!st.l[p]), ...b.decir.map(o => st.o[o]?.u === 1), ...(b.preguntas.length ? [aprobadas(b.preguntas)] : []),
    ...b.tareas.map(t => deExamen(t) ? mejor(deExamen(t).id) >= APRUEBA : !!st.c['b-' + t[0]])];
};
const hechas = n => partes(n).filter(Boolean).length;
const blListo = n => partes(n).every(Boolean);
const siguiente = () => D.plan.findIndex((_, i) => !blListo(i + 1)) + 1;
/* Qué conviene tener antes de presentarse. Sale de los relatos y de los exámenes: no es un requisito de la cátedra. */
const metas = () => {
  const alta = D.oral.filter(o => o.fr === 'alta'), dib = alta.filter(o => o.dibujo), s = siguiente();
  return [
    ['Bloques terminados', D.plan.filter((_, i) => blListo(i + 1)).length, D.plan.length, s ? 'bloque-' + s : 'plan'],
    ['Orales más preguntados, listos', alta.filter(o => st.o[o.id]?.u === 1).length, alta.length, 'oral--decir'],
    ['Sus dibujos, de memoria', dib.filter(o => st.d[o.id]?.u === 1).length, dib.length, 'oral--dibujar'],
    ['Finales prácticos resueltos', D.examenes.finales.filter(([p]) => st.l[p]).length, 3, 'examenes--finales'],
    [`Exámenes de teoría con ${APRUEBA} % o más`, D.examenes.teoricos.filter(e => mejor(e.id) >= APRUEBA).length, 3, 'examenes--teoria'],
  ].map(([t, v, de, h]) => ({ t, v: Math.min(v, de), de, h }));
};
/* ---------- Utilidades de pantalla ---------- */
let tic = 0, avisoT = 0;
const avisar = t => { const a = $('#aviso'); a.textContent = t; a.classList.add('ver'); clearTimeout(avisoT); avisoT = setTimeout(() => a.classList.remove('ver'), 3600); };
const hidratar = r => $$('img[data-d]:not([src])', r).forEach(i => { i.src = svgUrl(i.dataset.d); });
const svgUrl = n => 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(D.diagramas[n].s);
const pintar = (html, foco) => {
  vista.innerHTML = html; hidratar(vista);
  if (foco) enfocar(foco === true ? 'h1' : foco);
};
const enfocar = s => { const e = $(s, vista); if (e) { if (/^H\d$/.test(e.tagName)) e.tabIndex = -1; e.focus({ preventScroll: true }); } };
const ir = h => { if (location.hash === '#' + h) mostrar(); else { clic = true; location.hash = h; } };
const mezclarLista = l => { const r = [...l]; for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; } return r; };

/* ---------- Portada ---------- */
const paraHoy = () => {
  const leidas = new Set(D.paginas.filter(p => p.de && st.l[p.id]).map(p => p.de));
  return {
    tarjetas: D.tarjetas.filter(t => vence('t', t.id)).map(t => t.id),
    nuevas: D.tarjetas.filter(t => !st.t[t.id] && leidas.has(t.u)).map(t => t.id),
    orales: D.oral.filter(o => vence('o', o.id)).map(o => o.id),
    falladas: VIGENTES.filter(q => st.q[q.id]?.u === 0).map(q => q.id),
  };
};
const estasParaRendir = () => {
  const l = metas(), ok = l.filter(m => m.v >= m.de).length, faltan = l[0].de - l[0].v, sem = Math.ceil(faltan * 2 / 7);
  return `<p class="chico" style="margin:8px 0 0">${ok === l.length ? '<b>Cumplís las cinco: presentate.</b>' : 'Cinco cosas que conviene tener antes de presentarte. Salen de los relatos y de los exámenes, no son un requisito de la cátedra.'}</p>
    <ul class="metas">${l.map(m => `<li><a href="#${m.h}" ${m.v >= m.de ? 'class="cumplida"' : ''}><span>${m.t}</span><b>${m.v} de ${m.de}</b><span class="riel" aria-hidden="true"><i style="width:${m.v / m.de * 100}%"></i></span></a></li>`).join('')}</ul>
    <p class="chico" style="margin-top:14px">${faltan ? `A un bloque cada dos días, ${faltan === 1 ? 'el que falta sale esta semana' : `los ${faltan} que faltan llevan ${plural(sem, 'semana', 'semanas')}`}.` : 'Lo que sigue es resolver exámenes y repetir lo flojo.'} <a href="#plan">El plan, semana por semana</a></p>`;
};
const verInicio = () => {
  const s = siguiente(), h = paraHoy(), alta = D.oral.filter(o => o.fr === 'alta'), listas = alta.filter(o => st.o[o.id]?.u === 1).length;
  const nT = h.tarjetas.length, empezo = D.plan.some((_, i) => hechas(i + 1));
  const ses = st.ses && st.ses.ids.length > 1 && st.ses.i < st.ses.ids.length;
  pintar(`
  <header class="portada">
    <h1>Tu camino hasta el final</h1>
    <p>Diseño de Sistemas de Información, UTN FRRe, programa 2026. ${s ? (empezo ? `Vas por el bloque <b>${s} de ${D.plan.length}</b>. Están en el orden que más conviene.` :
      `Son <b>${D.plan.length} bloques</b> de unas dos horas, en el orden que más conviene. Primero, lo que más se pregunta en el oral.`) :
      `Cerraste los <b>${D.plan.length} bloques</b>. Ahora, exámenes y lo que tengas flojo.`}</p>
    <div class="botones">
      ${s ? `<a class="b fuerte" href="#bloque-${s}">${empezo ? 'Seguir' : 'Empezar'} con ${D.plan[s - 1].titulo}</a>` : `<button class="b fuerte" data-a="simulacro-oral">Hacer un simulacro oral</button>`}
      <button class="b" data-a="bolilla">Sacar una bolilla</button>
    </div>
    <ol class="camino">
      <li class="punta"><svg viewBox="0 0 42 42" aria-hidden="true"><circle cx="21" cy="21" r="13" fill="#fff"/></svg></li>
      ${D.plan.map((b, i) => { const n = i + 1, t = partes(n).length, k = hechas(n);
        return `<li><a class="estado ${k === t ? 'listo' : n === s ? 'sigue' : ''}" href="#bloque-${n}"><span>${b.titulo}</span><small>${k === t ? 'listo' : k ? `${k} de ${t}` : n === s ? 'sigue este' : `bloque ${n}`}</small></a></li>`; }).join('')}
      <li class="punta"><svg viewBox="0 0 42 42" aria-hidden="true"><circle cx="21" cy="21" r="18" fill="none" stroke="#fff" stroke-width="2.5"/><circle cx="21" cy="21" r="11" fill="#fff"/></svg><b>Final</b></li>
    </ol>
  </header>
  <div class="ancho dos">
    <section>
      <h2>Para hoy</h2>
      <ul class="filas">
        ${ses ? `<li><div><b>Dejaste algo a medias</b><small>${esc(st.ses.titulo)}, ${st.ses.i + 1} de ${st.ses.ids.length}</small></div><a class="b fuerte" href="#practicar">Seguir</a></li>` : ''}
        <li><span class="num ${h.orales.length ? '' : 'cero'}">${h.orales.length}</span><div><b>orales para repetir</b><small>${h.orales.length ? 'Los que marcaste flojos o ya toca repasar' : 'Los que practiques vuelven acá a los días'}</small></div>${h.orales.length ? '<button class="b" data-a="orales-hoy">Practicar</button>' : ''}</li>
        <li><span class="num ${nT ? '' : 'cero'}">${nT}</span><div><b>tarjetas para repasar</b><small>${h.nuevas.length ? `y ${plural(h.nuevas.length, 'nueva', 'nuevas')} de lo que ya leíste` : nT ? 'De las que ya viste' : 'Leé una unidad y acá aparecen las suyas'}</small></div>${nT + h.nuevas.length ? '<button class="b" data-a="tarjetas-hoy">Repasar</button>' : ''}</li>
        <li><span class="num ${h.falladas.length ? '' : 'cero'}">${h.falladas.length}</span><div><b>preguntas falladas</b><small>${h.falladas.length ? 'Salen de acá cuando las contestás bien' : 'Las que falles quedan acá'}</small></div>${h.falladas.length ? '<button class="b" data-a="falladas">Repetir</button>' : ''}</li>
      </ul>
    </section>
    <section>
      <h2>¿Estás para rendir?</h2>
      ${estasParaRendir()}
    </section>
  </div>
  <section class="ancho">
    <h2>Lo que más se pregunta en el oral</h2>
    <p class="chico" style="margin:8px 0 0;max-width:70ch">Sale de los relatos de quienes rindieron, cuatro de ellos de 2026. Antes de ir, estas ${alta.length} tienen que estar listas. Llevás ${listas}.</p>
    <ul class="lista-oral">${alta.map(filaOral).join('')}</ul>
    <p style="margin-top:16px"><a href="#el-final">Cómo es el final</a>, parte por parte, con los relatos completos.</p>
  </section>
  <section class="ancho" style="max-width:760px">
    <details class="plegable" id="progreso"><summary>Llevar tu progreso a otro dispositivo</summary><div>
      <p id="donde-guarda">${dondeGuarda()}</p>
      <div class="botones" style="margin:12px 0 18px"><button class="b" data-a="copiar">Copiar mi progreso</button></div>
      <label for="traer">Pegá acá el progreso del otro dispositivo</label>
      <textarea id="traer" spellcheck="false" style="margin:6px 0 10px"></textarea>
      <div class="botones"><button class="b" data-a="traer">Sumar este progreso</button><button class="texto" data-a="borrar">Borrar todo y empezar de cero</button></div>
    </div></details>
    <p style="margin-top:20px"><a href="#sobre-este-sitio">De dónde sale todo esto</a>, cuánto podés confiar y cómo corregirlo.</p>
  </section>`);
  dibujarCamino();
};
const dibujarCamino = () => {
  const ol = $('.camino', vista);
  if (!ol) return;
  const li = $$('li', ol), cols = Math.max(2, Math.min(6, Math.floor((ol.clientWidth + 30) / 178)));
  ol.style.setProperty('--c', cols);
  li.forEach((x, i) => { const f = Math.floor(i / cols), c = i % cols; x.style.gridRow = f + 1; x.style.gridColumn = f % 2 ? cols - c : c + 1; });
  const r = ol.getBoundingClientRect();
  const caja = x => { const punta = x.classList.contains('punta'), b = (punta ? $('svg', x) : x.firstElementChild).getBoundingClientRect(); return { x: b.left - r.left, y: b.top - r.top, w: b.width, h: b.height, p: punta }; };
  const c = li.map(caja);
  const lineas = c.slice(1).map((b, i) => {
    const a = c[i], hecho = i > 0 && blListo(i), m = o => (o.p ? 5 : 0);
    let x1, y1, x2, y2;
    if (Math.floor(i / cols) === Math.floor((i + 1) / cols)) {
      const der = b.x > a.x; y1 = y2 = a.y + a.h / 2;
      if (a.p) y1 = y2 = b.y + b.h / 2;
      if (b.p) y2 = b.y + b.h / 2, y1 = y2;
      x1 = der ? a.x + a.w - m(a) : a.x + m(a); x2 = der ? b.x + m(b) * .4 : b.x + b.w - m(b) * .4;
    } else { x1 = x2 = a.p ? a.x + a.w / 2 : b.p ? b.x + b.w / 2 : a.x + a.w / 2; y1 = a.y + a.h; y2 = b.y + m(b) * .4; }
    const g = Math.atan2(y2 - y1, x2 - x1), p = s => `${(x2 - 9 * Math.cos(g + s)).toFixed(1)},${(y2 - 9 * Math.sin(g + s)).toFixed(1)}`;
    return `<path d="M${x1.toFixed(1)},${y1.toFixed(1)}L${x2.toFixed(1)},${y2.toFixed(1)}M${p(.5)}L${x2.toFixed(1)},${y2.toFixed(1)}L${p(-.5)}" fill="none" stroke="${hecho || i === 0 ? '#ffffff' : '#f3b9c9'}" stroke-width="1.8" stroke-linecap="round"/>`;
  });
  $(':scope > svg', ol)?.remove();
  ol.insertAdjacentHTML('beforeend', `<svg aria-hidden="true">${lineas.join('')}</svg>`);
};
const filaOral = o => `<li><button type="button" data-a="oral" data-id="${o.id}">${disco(st.o[o.id])}<span class="t">${o.q}</span><span class="nota-der">${o.min} min</span></button></li>`;

/* ---------- Un bloque ---------- */
const verBloque = n => {
  const b = D.plan[n - 1];
  if (!b) return ir('inicio');
  const h = paraHoy(), k = hechas(n), t = partes(n).length;
  const paginas = b.leer.map(p => `<li><a href="#${p}">${disco(st.l[p] ? { u: 1 } : null)}<span class="t">${PAG[p].unidad ? PAG[p].unidad + ' ' : ''}${PAG[p].titulo}</span><span class="nota-der">${PAG[p].minutos} min</span></a></li>`).join('');
  const pasos = [];
  if (h.orales.length || h.tarjetas.length) pasos.push(`<li><h2>Repasá lo de antes</h2><p>Diez minutos. Es lo que hace que no se borre.</p><div class="botones">
    ${h.orales.length ? `<button class="b" data-a="orales-hoy">${plural(h.orales.length, 'oral', 'orales')} para repetir</button>` : ''}${h.tarjetas.length ? `<button class="b" data-a="tarjetas-hoy">${plural(h.tarjetas.length, 'tarjeta', 'tarjetas')}</button>` : ''}</div></li>`);
  if (paginas) pasos.push(`<li><h2>Leé</h2><p>Empezá por el recuadro amarillo. Si el tiempo no alcanza, quedate con eso.</p><ul class="lista-oral">${paginas}</ul></li>`);
  if (b.decir.length) pasos.push(`<li><h2>Cerrá todo y decilo en voz alta</h2><p>Con papel a mano para dibujar.</p><div class="botones"><button class="b fuerte" data-a="orales-bloque" data-n="${n}">Practicar ${b.decir.length === 1 ? 'la pregunta' : `las ${b.decir.length}`}</button></div>
    <ul class="lista-oral" style="margin-top:14px">${b.decir.map(o => filaOral(ORAL[o])).join('')}</ul></li>`);
  if (b.preguntas.length) { const ok = bienQ(b.preguntas), v = b.preguntas.filter(q => st.q[q]).length;
    pasos.push(`<li><h2>Respondé las preguntas</h2><p>${v ? `Llevás <b>${ok} bien</b> de ${b.preguntas.length}.` : `Son ${b.preguntas.length}.`} Con el 70 % el bloque se da por aprobado.</p><div class="botones"><button class="b" data-a="preguntas-bloque" data-n="${n}">${v ? (v < b.preguntas.length ? 'Seguir con las que faltan' : ok < b.preguntas.length ? 'Repetir las falladas' : 'Hacerlas de nuevo') : 'Responder'}</button></div></li>`); }
  const rendir = b.tareas.filter(deExamen), papel = b.tareas.filter(x => !deExamen(x));
  if (papel.length) pasos.push(`<li><h2>${!papel.every(x => x[2].startsWith('practico-')) ? 'Practicalo' : b.leer.length ? 'Después, en papel' : 'Hacelo en papel'}</h2><p>Marcá cada parte cuando la termines.</p>${papel.map(([id, tx, donde]) =>
    `<label class="tilde"><input type="checkbox" data-c="b-${id}" ${st.c['b-' + id] ? 'checked' : ''}><span>${esc(tx)}. <a href="#${donde}">Abrir</a></span></label>`).join('')}</li>`);
  if (rendir.length) pasos.push(`<li><h2>Rendí un examen de teoría</h2><p>Con reloj, como en el parcial. Queda hecho cuando llegás al ${APRUEBA} %.</p><ul class="lista-oral examenes">${rendir.map(x => filaExamen(deExamen(x), x[1])).join('')}</ul></li>`);
  if (b.decir.length) pasos.push(`<li><h2>Cerrá con una relación</h2><p>Releé solo lo que te faltó y pensá cómo se conecta con otro tema. En <a href="#relaciones">relaciones</a> están las que ya preguntaron.</p></li>`);
  pintar(`<div class="ancho" style="max-width:860px">
    <p class="chico"><a href="#inicio">Inicio</a></p>
    <h1 style="margin-top:8px">${b.titulo}</h1>
    <p class="chico" style="margin-top:10px">Bloque ${n} de ${D.plan.length}. ${k === t ? 'Está listo.' : k ? `Hiciste ${k} de ${t} cosas.` : b.tareas.some(deExamen) ? 'Unas dos horas y media.' : 'Unas dos horas.'}</p>
    <ol class="pasos">${pasos.join('')}</ol>
    <div class="botones">${n > 1 ? `<a class="b" href="#bloque-${n - 1}">Bloque anterior</a>` : ''}${n < D.plan.length ? `<a class="b" href="#bloque-${n + 1}">Bloque siguiente</a>` : ''}</div>
  </div>`);
};

/* ---------- Exámenes ---------- */
const CLAVE_DE = { oficial: 'Clave de la cátedra', estudiantes: 'Respuestas de estudiantes, revisadas', propia: 'Respuestas propias' };
const CUADERNILLO = { oral: 'las preguntas orales', repaso: 'lo mínimo de cada unidad' };
const imprimir = (...cuales) => { const l = cuales.filter(c => D.cuadernillos.includes(c)); return l.length ? `<p class="chico" style="margin-top:14px">Para imprimir: ${l.map(c => `<a href="pdf/${c}.pdf">${CUADERNILLO[c]}</a>`).join(', ')}.</p>` : ''; };
let sinViejas = true;  // rendir los exámenes viejos sin los temas que ya no son del programa
const idsDe = e => e.qs.map(([, q]) => q).filter(q => !sinViejas || !FUERA.has(PREG[q].u));
const tiempoDe = e => Math.max(1, Math.round((e.minutos || e.qs.length * 2) * idsDe(e).length / e.qs.length));
const numeros = e => new Set(e.qs.map(([n]) => parseInt(n))).size;
const cuandoFue = e => e.titulo.toLowerCase().includes(e.cuando.toLowerCase()) ? '' : `${esc(e.cuando)}. `;
const filaExamen = (e, texto) => {
  const m = mejor(e.id), ids = idsDe(e), b = bienQ(ids), x = e.reloj ? (m < 0 ? null : { u: +(m >= APRUEBA) }) : b ? { u: +aprobadas(ids) } : null;
  return `<li><a href="#examen-${e.id}">${disco(x, { '': 'sin rendir', flojo: 'para repetir', listo: 'aprobado' })}<span class="t"><b>${esc(e.titulo)}</b><small>${texto ? esc(texto) + '.' : `${cuandoFue(e)}${plural(numeros(e), 'pregunta', 'preguntas')}. ${CLAVE_DE[e.clave]}.`}</small></span><span class="nota-der">${e.reloj ? (m < 0 ? '' : `${m} %`) : b ? `${b} bien de ${ids.length}` : ''}</span></a></li>`;
};
const filaCaso = ([id, nombre, cuando, pide]) => `<li><a href="#${id}">${disco(st.l[id] ? { u: 1 } : null, { '': 'sin resolver', listo: 'resuelto' })}<span class="t"><b>${esc(nombre)}</b><small>${esc(pide)}</small></span><span class="nota-der">${esc(cuando)}</span></a></li>`;
const filaOtra = ([h, titulo, texto]) => `<li><a href="#${h}"><span class="t"><b>${esc(titulo)}</b><small>${esc(texto)}</small></span></a></li>`;
const verExamenes = () => {
  const { finales, parciales, otros, teoricos } = D.examenes, reloj = teoricos.filter(e => e.reloj);
  const sig = reloj.find(e => e.clave === 'oficial' && mejor(e.id) < 0) || reloj.find(e => mejor(e.id) < APRUEBA) || reloj[0];
  const orales = [['el-final--finales-de-2026', 'Los relatos de 2026', 'Cuatro finales de este programa, y qué se repite'], ...['examenes-orales', 'examenes-preguntas-guia-gaona'].map(id => [id, PAG[id].titulo, PAG[id].bajada])];
  const grupos = [
    ['finales', 'Finales prácticos', finales.length, 'Un escenario, un caso de uso llevado hasta la secuencia y una pantalla. Resolvelos en papel: la solución está tapada hasta que la pidas.', finales.map(filaCaso)],
    ['teoria', 'Exámenes de teoría', teoricos.length, 'Con reloj y con el puntaje de Moodle. <a href="#examenes-teoricos">Cómo puntúan, qué se repite y qué claves están mal</a>.', teoricos.map(e => filaExamen(e))],
    ['oral', 'El oral', '', 'Lo que preguntaron, contado por quienes rindieron. Para practicarlo, <a href="#oral">sacá una bolilla</a>.', orales.map(filaOtra)],
    ['parciales', 'Parciales prácticos', parciales.length, 'Se arman con las mismas partes que el final.', parciales.map(filaCaso)],
    ['otros', 'Más casos y enunciados', otros.length, 'Ejercicios de la cátedra y exámenes de programas anteriores.', otros.map(filaCaso)],
  ];
  pintar(`<div class="ancho"><h1>Exámenes</h1>
    <p style="margin:12px 0 18px;max-width:62ch">Están todos los que se conservan, con su solución o su clave. Antes del primero, leé <a href="#examenes-que-descuentan">por qué bajaron puntos</a>: son correcciones reales.</p>
    <div class="botones"><a class="b fuerte" href="#examen-${sig.id}">Rendir un examen de teoría</a><button class="b" data-a="repetidas">Practicar las ${REPETIDAS.length} preguntas que se repiten</button></div>
    <nav class="saltos" aria-label="En esta página">${grupos.map(([id, titulo, n]) => `<a href="#examenes--${id}">${titulo}${n ? ` (${n})` : ''}</a>`).join('')}</nav>
    ${grupos.map(([id, titulo, , texto, filas]) => `<section class="grupo" id="examenes--${id}"><h2>${titulo}</h2><p class="chico" style="margin-top:6px;max-width:70ch">${texto}</p><ul class="lista-oral examenes">${filas.join('')}</ul></section>`).join('')}
    <p style="margin-top:34px;max-width:62ch">Faltan los parciales de teoría que se tomaron en 2026 y algún otro. <a href="#sobre-este-sitio--los-que-faltan">Si tenés uno, sumalo</a>.</p></div>`);
};
const verExamen = e => {
  const ids = idsDe(e), viejas = e.qs.filter(([, q]) => FUERA.has(PREG[q].u)).length, v = veces(e.id), n = numeros(e), sigue = st.ses?.x === e.id;
  const vistas = ids.filter(q => st.q[q]).length, faltan = ids.length - vistas, mal = vistas - bienQ(ids), fuerte = sigue ? '' : 'fuerte';
  pintar(`<div class="ancho" style="max-width:860px">
    <p class="chico"><a href="#examenes--teoria">Exámenes</a></p>
    <h1 style="margin-top:8px">${esc(e.titulo)}</h1>
    <p class="chico" style="margin:10px 0 14px">${cuandoFue(e)}${plural(n, 'pregunta', 'preguntas')}${e.qs.length > n ? `, que son ${e.qs.length} con sus partes` : ''}. ${CLAVE_DE[e.clave]}.</p>
    <p style="max-width:62ch">${esc(e.nota)}</p>
    ${viejas ? `<label class="tilde" style="margin-top:8px"><input type="checkbox" id="sin-viejas" ${sinViejas ? 'checked' : ''}><span>Dejar afuera ${viejas === 1 ? 'la pregunta que ya no es' : `las ${viejas} que ya no son`} del programa</span></label>` : ''}
    <div class="botones" style="margin-top:18px">${sigue ? '<a class="b fuerte" href="#practicar">Seguir donde quedaste</a>' : ''}${e.reloj ?
      `<button class="b ${fuerte}" data-a="rendir" data-id="${e.id}">Rendir: ${plural(ids.length, 'pregunta', 'preguntas')} en ${tiempoDe(e)} minutos</button><button class="b" data-a="hacer-examen" data-id="${e.id}">Hacerlo viendo cada respuesta</button>` :
      `<button class="b ${fuerte}" data-a="hacer-examen" data-id="${e.id}">${!vistas ? 'Responder y ver cada respuesta' : faltan ? `Responder las ${faltan} que faltan` : mal ? `Repetir ${mal === 1 ? 'la fallada' : `las ${mal} falladas`}` : 'Hacerlas de nuevo'}</button>`}${e.pdf ? `<a class="b" href="${e.pdf}">Bajarlo para rendir en papel</a>` : ''}</div>
    ${v.length ? `<p class="chico" style="margin-top:16px">Tus intentos: ${v.slice(-6).map(x => `${esc(enPalabras(x.f))}, <b>${pct(x)} %</b>`).join('; ')}.</p>` : ''}
    <details class="plegable" id="con-clave" style="margin-top:26px"><summary>Ver las ${e.qs.length} con su respuesta</summary><div></div></details></div>`);
};
const conClave = e => e.qs.map(([n, id]) => { const q = PREG[id]; return `<div class="con-clave"><h3>${n}. ${q.q}</h3>${casoHtml(q)}${opcionesHtml(q, ordenOpciones(q), null, 'clave')}${explicar(q, e.id)}</div>`; }).join('');

/* ---------- Oral ---------- */
let filtroOral = 'decir';
const verOral = ancla => {
  if (ancla === 'decir' || ancla === 'dibujar') filtroOral = ancla;
  const dib = filtroOral === 'dibujar', l = dib ? D.oral.filter(o => o.dibujo) : D.oral, tipo = dib ? 'd' : 'o';
  const listas = l.filter(o => st[tipo][o.id]?.u === 1).length, unidades = [...new Set(l.map(o => o.u))];
  pintar(`<div class="ancho">
    <h1>Oral</h1>
    <p style="margin:12px 0 18px;max-width:62ch">Te hace la pregunta, vos contestás en voz alta con reloj y después comparás. Sacar una bolilla elige al azar, con más peso en lo que más se pregunta y en lo que tenés flojo.</p>
    <div class="botones"><button class="b fuerte" data-a="bolilla">Sacar una bolilla</button><button class="b" data-a="simulacro-oral">Simulacro de tres preguntas</button></div>
    ${imprimir('oral')}
    <div class="pestanas"><button type="button" data-a="filtro-oral" data-f="decir" aria-pressed="${!dib}">Decir (${D.oral.length})</button><button type="button" data-a="filtro-oral" data-f="dibujar" aria-pressed="${dib}">Dibujar (${D.oral.filter(o => o.dibujo).length})</button></div>
    <p class="leyenda" style="margin:14px 0 0"><span>${disco()} sin practicar</span><span>${disco({ u: 0 })} floja</span><span>${disco({ u: 1 })} lista</span><span>Llevás ${listas} de ${l.length}</span></p>
    ${unidades.map(u => `<section class="grupo"><h3>${u} ${D.unidades[u]}</h3><ul class="lista-oral">${l.filter(o => o.u === u).map(o =>
      `<li><button type="button" data-a="${dib ? 'dibujo' : 'oral'}" data-id="${o.id}">${disco(st[tipo][o.id])}<span class="t">${o.q}</span><span class="nota-der">${o.fr === 'alta' ? 'muy preguntada' : ''}</span></button></li>`).join('')}</ul></section>`).join('')}
  </div>`);
};
const azar = (l, peso) => { const p = l.map(peso), t = p.reduce((a, b) => a + b, 0); let r = Math.random() * t; return l[Math.max(0, p.findIndex(x => (r -= x) < 0))]; };
const pesoOral = o => ({ alta: 5, media: 2, baja: 1 })[o.fr] * (!st.o[o.id] ? 2 : st.o[o.id].u === 0 ? 3 : vence('o', o.id) ? 1.5 : .3);
let ultima = '';
const bolilla = (l = D.oral) => { const o = azar(l.filter(x => x.id !== ultima), pesoOral); ultima = o.id; return o.id; };
const REL = ['grasp-y-gof', 'state', 'arquitectura-y-puds', 'puds-y-practico', 'analisis-y-diseno', 'factory-method'];

const nuevaSesion = (tipo, ids, titulo, extra = {}) => { st.ses = { tipo, ids: [...ids], i: 0, titulo, fase: 'pregunta', res: {}, ...extra }; guardar(); };
const empezar = (...x) => { if (x[1].length) { nuevaSesion(...x); ir('practicar'); } };
const terminar = () => { st.ses = null; guardar(); };
const cab = s => `<div class="avance"><a href="#${s.vuelve || { oral: 'oral', dibujo: 'oral', tarjetas: 'tarjetas', preguntas: 'preguntas' }[s.tipo]}">Salir</a><span>${s.ids.length > 1 ? `${Math.min(s.i + 1, s.ids.length)} de ${s.ids.length}` : ''}</span></div>
  ${s.ids.length > 1 ? `<div class="riel" aria-hidden="true"><i style="width:${s.i / s.ids.length * 100}%"></i></div>` : '<div style="height:22px"></div>'}`;
const verSesion = foco => {
  const s = st.ses;
  clearInterval(tic);
  if (!s) return ir('oral');
  ({ oral: sesOral, dibujo: sesDibujo, tarjetas: sesTarjetas, preguntas: sesPreguntas })[s.tipo](s, foco);
};

const sesOral = (s, foco) => {
  if (s.i >= s.ids.length) return finOral(s);
  const o = ORAL[s.ids[s.i]], alta = { alta: 'Es de las más preguntadas.', media: '', baja: '' }[o.fr];
  const dato = `<p class="dato">Unidad ${o.u}. ${alta} Apuntá a ${plural(o.min, 'minuto', 'minutos')}${o.dibujo ? ', con dibujo' : ''}.</p>`;
  if (s.fase === 'pregunta') {
    pintar(`<div class="sesion">${cab(s)}<h1>${o.q}</h1>${dato}
      <p>Contestá en voz alta, como si tuvieras a Gaona enfrente${o.dibujo ? '. Tené papel y lápiz a mano' : ''}.</p>
      <ol class="guion" aria-label="Orden sugerido"><li><span>definición</span></li><li><span>para qué sirve</span></li>${o.dibujo ? '<li><span>dibujo</span></li>' : ''}<li><span>ejemplo</span></li><li><span>relación con otro tema</span></li></ol>
      <div class="botones"><button class="b fuerte" data-a="hablar">Empezar a hablar</button><button class="texto" data-a="ver-oral">Ver la respuesta sin practicar</button></div></div>`, foco);
  } else if (s.fase === 'hablando') {
    pintar(`<div class="sesion">${cab(s)}<h1>${o.q}</h1>
      <div class="reloj" id="reloj" role="timer">0:00</div><div class="riel" aria-hidden="true"><i id="riel-t"></i></div>
      <ol class="guion" aria-label="Orden sugerido"><li><span>definición</span></li><li><span>para qué sirve</span></li>${o.dibujo ? '<li><span>dibujo</span></li>' : ''}<li><span>ejemplo</span></li><li><span>relación con otro tema</span></li></ol>
      <div class="botones"><button class="b fuerte" data-a="termine">Terminé, comparar</button></div></div>`, foco && '[data-a=termine]');
    const paso = () => { const t = (Date.now() - s.t0) / 1000, r = $('#reloj'); if (!r) return clearInterval(tic); r.textContent = mmss(t); r.classList.toggle('pasado', t > o.min * 60); $('#riel-t').style.width = Math.min(100, t / o.min / .6) + '%'; };
    paso(); tic = setInterval(paso, 500);
  } else {
    pintar(`<div class="sesion">${cab(s)}<h1>${o.q}</h1>
      <p class="dato">${s.hablado ? `Hablaste <b>${mmss(s.hablado)}</b> y la meta eran ${plural(o.min, 'minuto', 'minutos')}.` : `Unidad ${o.u}. La meta son ${plural(o.min, 'minuto', 'minutos')}.`}</p>
      <h2>¿Qué dijiste?</h2><p class="chico">Marcá solo lo que dijiste de verdad.</p>
      <div style="margin-top:6px">${o.lista.map((x, i) => `<label class="tilde"><input type="checkbox" class="dije" id="dije-${i}"><span>${x}</span></label>`).join('')}</div>
      ${o.dibujo ? `<h2>El dibujo</h2><div class="modelo" style="background:none;padding:0">${o.dibujo}</div>` : ''}
      <h2>Respuesta modelo</h2><div class="modelo">${o.modelo}</div>
      <h2>Te puede repreguntar</h2><p class="chico">Contestá cada una antes de abrirla.</p>${o.rep.map(([p, r]) => `<details class="plegable"><summary>${p}</summary><div>${r}</div></details>`).join('')}
      <h2>Lo que baja la nota</h2><ul>${o.errores.map(e => `<li>${e}</li>`).join('')}</ul>
      <p style="margin-top:18px">Para volver a leerlo: ${paginasDe(o).map(p => `<a href="#${p.id}">${p.titulo}</a>`).join(', ')}.</p>
      ${calificar('¿Cómo te salió?', 'oral')}</div>`, foco);
  }
};
const paginasDe = o => { const l = D.paginas.filter(p => p.de === o.u); if (l.length < 2) return l; const b = D.plan.find(x => x.decir.includes(o.id)); return l.filter(p => b?.leer.includes(p.id)); };
const calificar = t => `<div class="califica"><p id="califica-t">${t}</p><div class="botones"><button class="b" data-a="nota" data-v="0">Lo repito mañana</button><button class="b" data-a="nota" data-v="1">Me salió</button></div></div>`;
const sesDibujo = (s, foco) => {
  if (s.i >= s.ids.length) return finOral(s);
  const o = ORAL[s.ids[s.i]];
  if (s.fase === 'pregunta') pintar(`<div class="sesion">${cab(s)}<h1>${o.q}</h1><p class="dato">Unidad ${o.u}. Solo el dibujo: en papel y de memoria.</p>
    <p>Hacelo como en la mesa: nombrá en voz alta cada parte mientras la trazás.</p><div class="botones" style="margin-top:20px"><button class="b fuerte" data-a="ver-oral">Ya lo dibujé, comparar</button></div></div>`, foco);
  else pintar(`<div class="sesion">${cab(s)}<h1>${o.q}</h1><div class="modelo" style="background:none;padding:0;margin-top:20px">${o.dibujo}</div>
    <p class="chico">Fijate en los nombres, las puntas de flecha, las multiplicidades y los estereotipos.</p>${calificar('¿Te salió de memoria?')}</div>`, foco);
};
const finOral = s => {
  const v = Object.entries(s.res), bien = v.filter(([, x]) => x).length;
  terminar();
  pintar(`<div class="sesion"><h1>${v.length === 1 ? (bien ? 'Una lista más' : 'Mañana vuelve') : `${bien} de ${v.length} te salieron`}</h1>
    <p class="dato">${bien === v.length ? 'Vuelven en unos días para que no se borren.' : 'Las flojas vuelven mañana. Leé la respuesta modelo una vez más antes de seguir.'}</p>
    <ul class="lista-oral">${v.map(([id]) => `<li><button type="button" data-a="${s.tipo}" data-id="${id}">${disco(st[s.tipo === 'dibujo' ? 'd' : 'o'][id])}<span class="t">${ORAL[id].q}</span></button></li>`).join('')}</ul>
    <div class="botones" style="margin-top:22px">${s.vuelve ? `<a class="b fuerte" href="#${s.vuelve}">Volver al bloque</a>` : ''}<button class="b ${s.vuelve ? '' : 'fuerte'}" data-a="bolilla">Sacar otra bolilla</button><a class="b" href="#oral">Ver todas</a></div></div>`, true);
};

/* ---------- Tarjetas ---------- */
const verTarjetas = () => {
  const h = paraHoy(), us = UNIDADES;
  pintar(`<div class="ancho"><h1>Tarjetas</h1>
    <p style="margin:12px 0 18px;max-width:62ch">Definiciones y listas que hay que saber de memoria. Las que sabés tardan cada vez más en volver; las que no, vuelven enseguida.</p>
    <div class="botones">${h.tarjetas.length + h.nuevas.length ? `<button class="b fuerte" data-a="tarjetas-hoy">Repasar ${h.tarjetas.length + Math.min(20, h.nuevas.length)} para hoy</button>` : ''}<button class="b" data-a="tarjetas-todas">20 al azar</button></div>
    <ul class="lista-oral" style="margin-top:24px">${us.map(u => { const l = D.tarjetas.filter(t => t.u === u), s = l.filter(t => st.t[t.id]?.u === 1).length;
      return `<li><button type="button" data-a="tarjetas-u" data-u="${u}"><span class="n">${u}</span><span class="t">${D.unidades[u]}</span><span class="nota-der">${s ? `${s} de ${l.length}` : l.length}</span></button></li>`; }).join('')}</ul></div>`);
};
const sesTarjetas = (s, foco) => {
  if (s.i >= s.ids.length) {
    const v = Object.values(s.res), bien = v.filter(Boolean).length; terminar();
    return pintar(`<div class="sesion"><h1>Repaso terminado</h1><p class="dato">Sabías <b>${bien} de ${v.length}</b> a la primera.</p>
      <div class="botones"><a class="b fuerte" href="#inicio">Volver al inicio</a><a class="b" href="#tarjetas">Otra unidad</a></div></div>`, true);
  }
  const t = TARJ[s.ids[s.i]], ver = s.fase === 'ver';
  pintar(`<div class="sesion">${cab(s)}<div class="carta"><p class="chico">${FUERA.has(t.u) ? 'Fuera del programa 2026' : `Unidad ${t.u}`}</p><h1 style="margin-top:8px">${t.a}</h1>${ver ? `<div class="dorso">${t.b}</div>` : ''}</div>
    <div class="botones">${ver ? '<button class="b" data-a="tarjeta" data-v="0">No la sabía</button><button class="b fuerte" data-a="tarjeta" data-v="1">La sabía</button>' : '<button class="b fuerte" data-a="dar-vuelta">Mostrar la respuesta</button>'}</div>
    <p class="chico" style="margin-top:16px">${ver ? 'En el teclado: 1 no la sabía, 2 la sabía.' : 'Decila en voz alta antes de darla vuelta. En el teclado: espacio.'}</p></div>`, foco && (ver ? '[data-v="1"]' : 'h1'));
};

/* ---------- Opción múltiple ---------- */
const TIPO_Q = { unica: 'Una sola es correcta.', multiple: 'Puede haber más de una correcta.', vf: 'Verdadero o falso.', emparejar: 'Elegí la pareja de cada una.' };
const verPreguntas = () => {
  const mal = paraHoy().falladas;
  pintar(`<div class="ancho"><h1>Preguntas</h1>
    <p style="margin:12px 0 18px;max-width:62ch">De las ${VIGENTES.length} del programa, ${VIGENTES.filter(q => q.ex.length).length} salieron en exámenes y cuestionarios. El resto se armó con la bibliografía, las guías y los apuntes. Todas dicen por qué y de dónde. El simulacro tiene el formato de los parciales de 2026: 18 al azar, 35 minutos y sin volver atrás.</p>
    <div class="botones"><button class="b fuerte" data-a="simulacro">Hacer un simulacro</button>${mal.length ? `<button class="b" data-a="falladas">Repetir ${mal.length === 1 ? 'la fallada' : `las ${mal.length} falladas`}</button>` : ''}<a class="b" href="#examenes--teoria">Rendir un examen real</a></div>
    ${st.s.length ? `<p class="chico" style="margin-top:16px">Tus últimos resultados: ${st.s.slice(-6).map(x => `${EXAM[x.x]?.corto || 'al azar'}, <b>${pct(x)} %</b>`).join('; ')}.</p>` : ''}
    <ul class="lista-oral" style="margin-top:24px">${[...UNIDADES, ...D.fuera].map(u => { const l = D.preguntas.filter(q => q.u === u), v = l.filter(q => st.q[q.id]).length;
      return `<li><button type="button" data-a="preguntas-u" data-u="${u}"><span class="n">${FUERA.has(u) ? '' : u}</span><span class="t">${D.unidades[u]}</span><span class="nota-der">${v ? `${bienQ(l.map(q => q.id))} bien de ${l.length}` : l.length}</span></button></li>`; }).join('')}</ul></div>`);
};
/* Se mezclan las opciones, salvo verdadero y falso, y «Ambas» o «Ninguna» quedan al final. */
const AL_FINAL = /^(ambas|ambos|ambas cosas|las dos cosas|todas|todas las anteriores|ninguna|ninguna es correcta|ninguna de las (dos|anteriores))$/i;
const ordenOpciones = q => { const l = q.o.map((_, i) => i), fin = l.filter(i => AL_FINAL.test(q.o[i])); return q.tipo === 'vf' || q.o.every(o => /^\d$/.test(o)) ? l : [...mezclarLista(l.filter(i => !fin.includes(i))), ...fin]; };
const empezarPreguntas = (ids, titulo, extra = {}) => empezar('preguntas', ids, titulo, {
  orden: Object.fromEntries(ids.map(q => [q, ordenOpciones(PREG[q])])), resp: {}, ...extra });
/* En las de emparejar, fi son los elementos; ok y la respuesta dicen, en ese orden, qué opción le toca a cada uno (-1, ninguna). */
const acerto = (q, r) => r?.length === q.ok.length && q.ok.every((i, n) => q.fi ? r[n] === i : r.includes(i));
/* Como puntuó la cátedra en 2024 y 2026: en las de varias respuestas cada marca bien suma su parte y cada una mal resta media pregunta, sin bajar de cero. En las de emparejar solo suma. */
const puntos = (q, r = []) => q.fi ? q.ok.filter((i, n) => r[n] === i).length / q.ok.length :
  q.tipo === 'multiple' ? acerto(q, r) ? 1 : Math.max(0, r.reduce((a, i) => a + (q.ok.includes(i) ? 1 / q.ok.length : -.5), 0)) : +acerto(q, r);
const casoHtml = q => q.x && `<div class="caso">${q.x}</div>`;  // la figura, el código o el resto del enunciado
const enteraSi = t => t.length > 34 ? esc(t) : '';  // la lista cerrada corta los textos largos
const parejasHtml = (q, orden, r, corregida) => `<ul class="parejas ${corregida ? 'corregida' : ''} ${q.fi.some(f => f.length > 90) ? 'largas' : ''}">${q.fi.map((f, n) => {
  const id = `op-${q.id}-${n}`, m = r?.[n] ?? -1, bien = m === q.ok[n];
  return corregida ? `<li class="${corregida === 'clave' ? '' : bien ? 'si' : 'no'}"><span>${f}</span><span><b>${q.o[q.ok[n]]}</b>${corregida === 'clave' ? '' : `<em class="fallo">${bien ? 'Bien' : m < 0 ? 'Quedó sin elegir' : `Elegiste «${q.o[m]}»`}</em>`}</span></li>` :
    `<li><label for="${id}">${f}</label><select id="${id}"><option value="-1">Elegir</option>${orden.map(i => `<option value="${i}" ${m === i ? 'selected' : ''}>${esc(soloTexto(q.o[i]))}</option>`).join('')}</select><small aria-hidden="true">${m < 0 ? '' : enteraSi(soloTexto(q.o[m]))}</small></li>`; }).join('')}</ul>`;
const opcionesHtml = (q, orden, r, corregida) => q.fi ? parejasHtml(q, orden, r, corregida) : `<ul class="opciones ${corregida ? 'corregida' : ''}">${orden.map(i => {
  const si = q.ok.includes(i), m = r?.includes(i), t = !corregida ? '' : corregida === 'clave' ? (si ? 'Correcta' : '') : si ? (m ? 'Bien' : q.tipo === 'multiple' ? 'También era correcta' : 'Era esta') : m ? 'No era' : '';
  return `<li><label class="opcion ${corregida ? (si ? 'si' : m ? 'no' : '') : ''}"><input type="${q.tipo === 'multiple' ? 'checkbox' : 'radio'}" name="op-${q.id}" id="op-${q.id}-${i}" value="${i}" ${m ? 'checked' : ''} ${corregida ? 'disabled' : ''}><span>${q.o[i]}${t ? `<em class="fallo">${t}</em>` : ''}</span></label></li>`; }).join('')}</ul>`;
const salioEn = (q, menos) => { const l = [...new Set(q.ex.map(([x]) => x))].filter(x => x !== menos); return l.length ? `${menos ? 'También salió en' : 'Salió en'}: ${l.map(x => `<a href="#examen-${x}">${EXAM[x].corto}</a>`).join(', ')}. ` : ''; };
const explicar = (q, menos) => `<div class="explica">${q.e}</div><p class="fuentes">${FUERA.has(q.u) ? 'Fuera del programa 2026. ' : ''}${salioEn(q, menos)}Fuente: ${esc(q.f)}.</p>`;
const sesPreguntas = (s, foco) => {
  if (s.i >= s.ids.length) return finPreguntas(s);
  const q = PREG[s.ids[s.i]], sim = s.modo === 'simulacro', ver = s.fase === 'ver', r = s.resp[q.id], ultimaQ = s.i === s.ids.length - 1;
  pintar(`<div class="sesion">${cab(s)}${sim ? '<p class="chico" style="margin-bottom:12px">Te quedan <b id="resta" role="timer"></b></p>' : ''}
    <h1 class="enunciado ${soloTexto(q.q).length > 130 ? 'largo' : ''}">${q.q}</h1>${casoHtml(q)}
    <p class="dato" style="margin:10px 0 0">${TIPO_Q[q.tipo]}${s.x ? ` Es la ${EXAM[s.x].qs.find(([, x]) => x === q.id)?.[0]} del examen.` : sim ? '' : FUERA.has(q.u) ? ' Fuera del programa 2026.' : ` Unidad ${q.u}.`}</p>
    <form id="form-q">${opcionesHtml(q, s.orden[q.id], r, ver)}</form>
    ${ver ? `<p class="veredicto">${acerto(q, r) ? 'Bien.' : puntos(q, r) ? 'En parte.' : 'No era.'}</p>${explicar(q, s.x)}` : ''}
    <div class="botones" style="margin-top:18px">${ver ? `<button class="b fuerte" data-a="sig-q">${ultimaQ ? 'Terminar' : 'Siguiente'}</button>` :
      sim ? `<button class="b fuerte" data-a="sig-q">${ultimaQ ? 'Entregar' : 'Siguiente'}</button>` : `<button class="b fuerte" data-a="comprobar" ${r?.length ? '' : 'disabled'}>Comprobar</button><button class="texto" data-a="no-se">No la sé</button>`}</div></div>`, foco && (ver ? '[data-a=sig-q]' : 'h1'));
  if (sim) {
    const paso = () => { const e = $('#resta'); if (!e) return clearInterval(tic); const t = Math.max(0, (s.fin - Date.now()) / 1000); e.textContent = mmss(t); if (!t) { clearInterval(tic); s.i = s.ids.length; guardar(); avisar('Se terminó el tiempo'); verSesion(true); } };
    paso(); tic = setInterval(paso, 500);
  }
};
const paginaDe = u => D.paginas.find(p => p.de === u).id;
const finPreguntas = s => {
  const sim = s.modo === 'simulacro', mal = s.ids.filter(q => !acerto(PREG[q], s.resp[q])), bien = s.ids.length - mal.length;
  const ok = sim ? Math.round(s.ids.reduce((a, q) => a + puntos(PREG[q], s.resp[q]), 0) * 100) / 100 : bien, nota = pct({ ok, n: s.ids.length });
  if (sim) { s.ids.forEach(q => anotarQ(q, acerto(PREG[q], s.resp[q]))); st.s.push({ f: hoy(), n: s.ids.length, ok, e: Date.now(), ...(s.x ? { x: s.x } : {}) }); }
  terminar();
  const us = [...new Set(mal.map(q => PREG[q].u))].sort(), volver = s.vuelve || 'preguntas';
  pintar(`<div class="sesion"><h1>${!sim ? 'Terminaste' : s.x ? esc(EXAM[s.x].titulo) : 'Simulacro terminado'}</h1><p class="nota-final">${nota} %</p>
    <p class="dato">${sim ? `${String(ok).replace('.', ',')} puntos de ${s.ids.length}. Como en Moodle, las de varias respuestas y las de emparejar suman por partes, y en las primeras cada marca equivocada resta media pregunta. ${nota >= APRUEBA ? 'Con esto aprobás.' : `Se aprueba con ${APRUEBA} %.`}` : `${bien} bien de ${s.ids.length}.`}</p>
    ${us.length ? `<p>Para repasar: ${us.map(u => `<a href="#${paginaDe(u)}">${FUERA.has(u) ? 'Diseño estructurado' : `${u} ${D.unidades[u]}`}</a>`).join(', ')}.</p>` : ''}
    <div class="botones" style="margin:18px 0 6px">${mal.length ? `<button class="b fuerte" data-a="repetir-mal" data-ids="${mal.join(' ')}">Repetir las falladas</button>` : ''}<a class="b" href="#${volver}">Volver ${{ preguntas: 'a preguntas', examenes: 'a exámenes' }[volver] || (volver.startsWith('examen-') ? 'al examen' : 'al bloque')}</a></div>
    ${mal.length ? `<h2>${mal.length === 1 ? 'La que fallaste' : 'Las que fallaste'}</h2>${mal.map(id => `<div style="margin-top:26px"><h3>${PREG[id].q}</h3>${casoHtml(PREG[id])}${opcionesHtml(PREG[id], s.orden[id], s.resp[id], true)}${explicar(PREG[id], s.x)}</div>`).join('')}` : ''}</div>`, true);
};
/* ---------- Leer y buscar ---------- */
const plano = s => s.normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase();
const soloTexto = h => { const t = document.createElement('template'); t.innerHTML = h; return t.content.textContent.replace(/\s+/g, ' ').trim(); };
let indice = null, busca = '';
const armarIndice = () => {
  if (indice) return indice;
  indice = [];
  const sumarI = (tipo, titulo, texto, h, dato) => indice.push({ tipo, titulo, texto, h, dato, pt: plano(titulo), px: plano(texto) });
  for (const p of D.paginas) {
    const nombre = `${p.unidad ? p.unidad + ' ' : ''}${p.titulo}`;
    let tit = nombre, h = p.id, tx = [];
    const cerrarI = () => { const t = tx.join(' ').replace(/\s+/g, ' ').trim(); if (t || h === p.id) sumarI(nombre, tit, t, h); tx = []; };
    const de = `#pag-${p.id} >`, hijos = $$(`${de} *:not(.solucion):not(.resolucion):not(.pie):not(.tapa), ${de} .solucion > *, ${de} .resolucion > summary > h3, ${de} .resolucion > .solucion > *`);
    let sec = '';
    for (const e of hijos) {
      if (!/^H[23]$/.test(e.tagName)) { tx.push(e.innerText || e.textContent); continue; }
      cerrarI(); h = e.id; tit = e.closest('.resolucion') && sec ? `${sec}: resolución` : e.textContent;
      if (e.tagName === 'H2') sec = e.textContent;
    }
    cerrarI();
  }
  for (const o of D.oral) sumarI('Pregunta oral', soloTexto(o.q), soloTexto(o.lista.join('. ') + ' ' + o.modelo + ' ' + o.rep.flat().join(' ')), '', ['oral', o.id]);
  for (const e of D.examenes.teoricos) sumarI('Examen de teoría', e.titulo, `${e.cuando}. ${e.nota}`, 'examen-' + e.id);
  for (const t of D.tarjetas) sumarI('Tarjeta', soloTexto(t.a), soloTexto(t.b), '', ['tarjeta-una', t.id]);
  for (const q of D.preguntas) sumarI('Pregunta', soloTexto(q.q), soloTexto([...(q.fi || []), ...q.o].join('. ') + ' ' + q.e), '', ['pregunta-una', q.id]);
  return indice;
};
const buscar = txt => {
  const w = plano(txt).split(/\s+/).filter(x => x.length > 1);
  if (!w.length) return null;
  return armarIndice().map(x => {
    if (!w.every(p => x.pt.includes(p) || x.px.includes(p))) return null;
    const enTit = w.filter(p => x.pt.includes(p)).length;
    return { x, v: enTit * 10 + (enTit === w.length ? 20 : 0) + (x.h ? 5 : 0) + Math.min(4, x.px.split(w[0]).length - 1) };
  }).filter(Boolean).sort((a, b) => b.v - a.v).slice(0, 40).map(r => r.x);
};
const recorte = (x, txt) => {
  const w = plano(txt).split(/\s+/).filter(p => p.length > 1), i = Math.max(0, Math.min(...w.map(p => x.px.indexOf(p)).filter(n => n >= 0)));
  const a = Number.isFinite(i) ? Math.max(0, i - 70) : 0, corte = x.texto.slice(a, a + 210), pc = plano(corte);
  const marcas = [];
  for (const p of w) for (let k = pc.indexOf(p); k >= 0; k = pc.indexOf(p, k + p.length)) marcas.push([k, k + p.length]);
  marcas.sort((m, n) => m[0] - n[0]);
  let s = '', u = 0;
  for (const [m, n] of marcas) { if (m < u) continue; s += esc(corte.slice(u, m)) + `<mark>${esc(corte.slice(m, n))}</mark>`; u = n; }
  return (a ? '… ' : '') + s + esc(corte.slice(u)) + (a + 210 < x.texto.length ? ' …' : '');
};
const esCaso = id => id.startsWith('practico-') && id !== 'practico-guia', esGuia = id => id.startsWith('guias-');
const alHacerla = id => esCaso(id) ? 'resuelto' : esGuia(id) ? 'resuelta' : 'leída';
const cap = t => t[0].toUpperCase() + t.slice(1);
const verLeer = () => {
  pintar(`<div class="ancho"><h1>Leer</h1>
    <p style="margin:18px 0 6px"><label for="buscar">Buscar en todo el material</label></p><input type="search" id="buscar" value="${esc(busca)}" placeholder="Por ejemplo, polimorfismo" autocomplete="off" style="max-width:560px">
    ${imprimir('repaso', 'oral')}
    <div id="resultados" style="margin-top:8px"></div>
    <div id="indice-p">${[...new Set(D.paginas.map(p => p.grupo))].map(g => `<section class="grupo"><h2>${g}</h2><ul class="lista-oral">${D.paginas.filter(p => p.grupo === g).map(p =>
      `<li><a href="#${p.id}">${disco(st.l[p.id] ? { u: 1 } : null, { '': p.ejercicios || esCaso(p.id) ? 'sin resolver' : 'sin leer', listo: alHacerla(p.id) })}${p.unidad ? `<span class="n">${p.unidad}</span>` : ''}<span class="t">${p.titulo}</span><span class="nota-der">${p.ejercicios ? plural(p.ejercicios, 'ejercicio', 'ejercicios') : `${p.minutos} min`}</span></a></li>`).join('')}</ul></section>`).join('')}</div></div>`);
  pintarResultados();
};
const pintarResultados = () => {
  const r = buscar(busca), c = $('#resultados');
  $('#indice-p').hidden = !!r;
  c.innerHTML = !r ? '' : !r.length ? `<p style="padding:14px 0">No hay nada con «${esc(busca)}». Probá con menos palabras.</p>` :
    `<p class="chico" style="padding-top:8px">${r.length === 40 ? 'Los primeros 40 resultados' : plural(r.length, 'resultado', 'resultados')}</p>` + r.map(x => `<div class="resultado">${x.h ? `<a href="#${x.h}">${esc(x.titulo)}</a>` : `<button type="button" data-a="${x.dato[0]}" data-id="${x.dato[1]}">${esc(x.titulo)}</button>`}
      <p>${x.tipo === x.titulo ? '' : `<b>${esc(x.tipo)}.</b> `}${recorte(x, busca)}</p></div>`).join('');
};

/* ---------- Una página ---------- */
const deLaPagina = (p, l, clave) => {
  if (!p.de) return [];
  const deU = l.filter(x => x.u === p.de && (clave !== 'preguntas' || EN_BLOQUE.has(x.id) || FUERA.has(x.u)));
  if (D.paginas.filter(x => x.de === p.de).length < 2) return deU;
  const b = new Set(D.plan.filter(x => x.leer.includes(p.id)).flatMap(x => x[clave]));
  return deU.filter(x => b.has(x.id));
};
const deExamenes = id => esCaso(id) || id.startsWith('examenes-');
const pieDe = p => {
  const l = [p.pdf && `<a href="${p.pdf}">Bajarla en PDF</a>`, ...(D.repo ? [`<a href="${D.repo.url}/edit/${D.repo.rama}/${p.md}" target="_blank" rel="noopener">Corregir esta página</a>`,
    `<a href="${D.repo.url}/issues/new?title=${encodeURIComponent('Error en «' + p.titulo + '»')}" target="_blank" rel="noopener">Avisar de un error</a>`] : [])].filter(Boolean);
  return l.length ? `<p class="saltos">${l.join('')}</p>` : '';
};
const verPagina = (id, ancla) => {
  const p = PAG[id], art = $('#pag-' + id), caso = esCaso(id), leida = st.l[id];
  if (vista.dataset.pagina !== id) {
    pintar(`<div class="pagina encabezado"><h1>${p.unidad ? `<span class="n">${p.unidad}</span>` : ''}${p.titulo}</h1>
      <p class="bajada">${p.unidad || caso || id === 'practico-guia' ? '' : esc(p.bajada) + '. '}${caso ? 'Primero resolvelo en papel.' : esGuia(id) ? 'Hacé cada ejercicio en papel antes de abrir su resolución.' : `${p.minutos} minutos de lectura.`}</p>
      <details class="en-esta"><summary>En esta página</summary><ul>${p.indice.map(([h, t]) => `<li><a href="#${h}">${esc(t)}</a></li>`).join('')}</ul></details></div>`);
    vista.dataset.pagina = id;
    hidratar(art);
    $$('[data-casilla]', art).forEach(c => { c.checked = !!st.c[c.id]; });
    $('.tapa', art)?.remove();
    const sol = caso && $('.solucion', art);
    if (sol) {
      sol.hidden = !leida;
      if (!leida) sol.insertAdjacentHTML('beforebegin', `<div class="tapa"><h2 style="margin:0">Resolvelo antes de mirar</h2><p>Hacé cada punto en papel. Aunque te trabes, el intento es lo que te enseña.</p><button class="b" data-a="destapar">Ya lo intenté, mostrar la solución</button></div>`);
    }
  }
  $('.pie', art)?.remove();
  const o = deLaPagina(p, D.oral, 'decir'), qs = deLaPagina(p, D.preguntas, 'preguntas'), t = p.de ? D.tarjetas.filter(x => x.u === p.de) : [];
  const b = D.plan.findIndex(x => x.leer.includes(id)) + 1;
  art.insertAdjacentHTML('beforeend', `<div class="pie">
    <div class="botones" style="margin:0">${leida ? `<span>${cap(alHacerla(id))} el ${esc(enPalabras(leida, true))}</span><button class="texto" data-a="leida" data-id="${id}">Desmarcar</button>` : `<button class="b fuerte" data-a="leida" data-id="${id}">Marcar como ${alHacerla(id)}</button>`}${b ? `<a class="b" href="#bloque-${b}">Volver al bloque ${b}</a>` : ''}${deExamenes(id) ? '<a class="b" href="#examenes">Ver los demás exámenes</a>' : ''}</div>
    ${pieDe(p)}
    ${o.length || qs.length ? `<h2>Ahora, sin mirar</h2>${o.length ? `<ul class="lista-oral">${o.map(filaOral).join('')}</ul>` : ''}
    <div class="botones">${qs.length ? `<button class="b" data-a="preguntas-p" data-id="${id}">Responder ${plural(qs.length, 'pregunta', 'preguntas')}</button>` : ''}${t.length ? `<button class="b" data-a="tarjetas-u" data-u="${t[0].u}">Repasar ${plural(t.length, 'tarjeta', 'tarjetas')}</button>` : ''}</div>` : ''}</div>`);
  if (ancla) {
    const h = document.getElementById(ancla);
    if (h?.closest('.solucion')?.hidden) destapar(art);
    if (h?.closest('.resolucion')) h.closest('.resolucion').open = true;
    if (h) requestAnimationFrame(() => h.scrollIntoView());
  }
};
const destapar = art => { $('.tapa', art)?.remove(); $('.solucion', art).hidden = false; };

/* ---------- Navegación ---------- */
const VISTAS = { inicio: verInicio, leer: verLeer, examenes: verExamenes, oral: verOral, preguntas: verPreguntas, tarjetas: verTarjetas, practicar: () => verSesion(false) };
const TABS = [['inicio', 'Inicio', 'final'], ['leer', 'Leer', 'nota'], ['examenes', 'Exámenes', 'examen'], ['oral', 'Oral', 'actor'], ['preguntas', 'Preguntas', 'decision'], ['tarjetas', 'Tarjetas', 'clases']];
const armarLateral = (act, pag) => {
  const li = (h, t, n) => `<li><a href="#${h}" ${h === act ? 'aria-current="page"' : ''}>${n ? `<span class="n">${n}</span>` : ''}<span>${t}</span></a>${pag && h === pag.id ? `<div class="secciones">${pag.indice.map(([x, s]) => `<a href="#${x}" style="display:block;text-decoration:none">${esc(s)}</a>`).join('')}</div>` : ''}</li>`;
  const grupos = [...new Set(D.paginas.map(p => p.grupo))];
  const l = $('#lateral'), y = l.scrollTop;
  l.innerHTML = `<a class="marca" href="#inicio">${icono('final')}<span>Final de Diseño</span></a><ul>${TABS.map(([h, t]) => li(h, h === 'leer' ? 'Leer y buscar' : t)).join('')}</ul>` +
    grupos.map(g => `<h2>${g}</h2><ul>${D.paginas.filter(p => p.grupo === g).map(p => li(p.id, p.corto || p.titulo, p.unidad)).join('')}</ul>`).join('');
  l.scrollTop = y;
  const a = $('[aria-current]', l);
  if (a && l.clientHeight && (a.offsetTop < l.scrollTop || a.offsetTop > l.scrollTop + l.clientHeight - 80)) l.scrollTop = a.offsetTop - 140;
};
let clic = false, actual = '';
const alturas = {};
const mostrar = primera => {
  const r = location.hash.slice(1) || 'inicio', base = r.split('--')[0], mismaPag = PAG[base] && vista.dataset.pagina === base;
  clearInterval(tic);
  $$('.pagina[id]').forEach(a => { a.hidden = a.dataset.pagina !== base; });
  if (!PAG[base]) delete vista.dataset.pagina;
  let act = base;
  if (PAG[base]) verPagina(base, r === base ? '' : r);
  else if (/^bloque-\d+$/.test(base)) { verBloque(+base.slice(7)); act = 'inicio'; }
  else if (base.startsWith('oral-') && ORAL[base.slice(5)]) { nuevaSesion('oral', [base.slice(5)], 'Pregunta oral'); location.replace('#practicar'); return; }
  else if (base.startsWith('examen-') && EXAM[base.slice(7)]) { verExamen(EXAM[base.slice(7)]); act = 'examenes'; }
  else { if (!VISTAS[base]) act = 'inicio'; (VISTAS[base] || verInicio)(r.slice(base.length + 2)); }
  if (base === 'practicar') act = !st.ses ? act : st.ses.x ? 'examenes' : { dibujo: 'oral' }[st.ses.tipo] || st.ses.tipo;
  armarLateral(act, PAG[base]);
  const tab = PAG[act] ? (deExamenes(act) ? 'examenes' : 'leer') : act;
  $('#barra').innerHTML = TABS.map(([h, t, i]) => `<a href="#${h}" ${h === tab ? 'aria-current="page"' : ''}>${icono(i)}<span>${t}</span></a>`).join('');
  const nombre = PAG[base]?.titulo || EXAM[base.slice(7)]?.titulo;
  document.title = nombre ? `${nombre}, final de Diseño` : 'Final de Diseño de Sistemas';
  if (r === base && !(mismaPag && !clic)) scrollTo(0, clic || primera ? 0 : alturas[r] || 0);
  else if (r !== base && VISTAS[base]) { const e = document.getElementById(r); if (e) requestAnimationFrame(() => e.scrollIntoView()); else scrollTo(0, 0); }
  if (!primera && clic && r === base) enfocar('h1');
  clic = false; actual = r;
};
if ('scrollRestoration' in history) history.scrollRestoration = 'manual';
addEventListener('scroll', () => { alturas[actual] = scrollY; }, { passive: true });
addEventListener('hashchange', () => mostrar());
addEventListener('visibilitychange', () => { if (document.visibilityState === 'hidden') enviar(); });
let anchoAntes = 0;
new ResizeObserver(() => { if (vista.clientWidth !== anchoAntes) { anchoAntes = vista.clientWidth; dibujarCamino(); } }).observe(vista);
document.fonts?.ready.then(dibujarCamino);

/* ---------- Visor de diagramas ---------- */
let zoom = 1, enVisor = null;
const ajustarVisor = () => { $('#visor-img').style.width = Math.round(enVisor.w * zoom) + 'px'; };
const abrirVisor = img => {
  enVisor = D.diagramas[img.dataset.d];
  zoom = Math.max(.75, Math.min(2, (innerWidth - 40) / enVisor.w, (innerHeight - 110) / enVisor.h));
  const v = $('#visor-img'); v.src = img.src; v.alt = img.alt; ajustarVisor(); $('#visor').showModal();
};

/* ---------- Acciones ---------- */
const avanzar = foco => { st.ses.i++; st.ses.fase = 'pregunta'; delete st.ses.hablado; guardar(); scrollTo(0, 0); verSesion(foco); };
const vuelveDe = () => { const r = location.hash.slice(1); return /^bloque-\d+$/.test(r) ? { vuelve: r } : {}; };
const elegidas = () => { const l = $$('#form-q select').map(e => +e.value); return l.length ? (l.some(i => i >= 0) ? l : []) : $$('#form-q input:checked').map(i => +i.value); };
const A = {
  saltar: () => enfocar('h1') || cuerpo.focus(),
  bolilla: () => empezar('oral', [bolilla()], 'Bolilla'),
  'simulacro-oral': () => { const a = bolilla(D.oral.filter(o => o.fr === 'alta')), b = bolilla(D.oral.filter(o => o.id !== a)), c = mezclarLista(REL.filter(x => x !== a && x !== b))[0]; empezar('oral', [a, b, c], 'Simulacro oral'); },
  oral: e => empezar('oral', [e.dataset.id], 'Pregunta oral', vuelveDe()),
  dibujo: e => empezar('dibujo', [e.dataset.id], 'Dibujo'),
  'orales-hoy': () => empezar('oral', paraHoy().orales, 'Orales para repetir', vuelveDe()),
  'orales-bloque': e => empezar('oral', D.plan[e.dataset.n - 1].decir, D.plan[e.dataset.n - 1].titulo, { vuelve: 'bloque-' + e.dataset.n }),
  'filtro-oral': e => { filtroOral = e.dataset.f; verOral(); enfocar(`[data-f=${filtroOral}]`); },
  hablar: () => { st.ses.fase = 'hablando'; st.ses.t0 = Date.now(); guardar(); scrollTo(0, 0); verSesion(true); },
  termine: () => { st.ses.fase = 'ver'; st.ses.hablado = Math.round((Date.now() - st.ses.t0) / 1000); guardar(); scrollTo(0, 0); verSesion(true); },
  'ver-oral': () => { st.ses.fase = 'ver'; guardar(); scrollTo(0, 0); verSesion(true); },
  nota: e => { const s = st.ses, id = s.ids[s.i], bien = e.dataset.v === '1', tipo = s.tipo === 'dibujo' ? 'd' : 'o'; anotar(tipo, id, bien); s.res[id] = +bien; avisar(`Guardado. Vuelve el ${enPalabras(st[tipo][id].p, true)}.`); avanzar(true); },
  'tarjetas-hoy': () => { const h = paraHoy(); empezar('tarjetas', [...mezclarLista(h.tarjetas), ...h.nuevas.slice(0, 20)], 'Tarjetas de hoy', vuelveDe()); },
  'tarjetas-todas': () => empezar('tarjetas', mezclarLista(D.tarjetas.filter(t => !FUERA.has(t.u)).map(t => t.id)).slice(0, 20), 'Tarjetas al azar'),
  'tarjetas-u': e => empezar('tarjetas', mezclarLista(D.tarjetas.filter(t => t.u === e.dataset.u).map(t => t.id)), `Tarjetas de ${FUERA.has(e.dataset.u) ? 'diseño estructurado' : e.dataset.u}`),
  'tarjeta-una': e => empezar('tarjetas', [e.dataset.id], 'Tarjeta'),
  'dar-vuelta': () => { st.ses.fase = 'ver'; guardar(); verSesion(true); },
  tarjeta: e => { const s = st.ses, id = s.ids[s.i], bien = e.dataset.v === '1'; anotar('t', id, bien); if (!(id in s.res)) s.res[id] = +bien; if (!bien) s.ids.push(id); avanzar(true); },
  simulacro: () => empezarPreguntas(mezclarLista(VIGENTES.map(q => q.id)).slice(0, 18), 'Simulacro de 18 preguntas', { modo: 'simulacro', fin: Date.now() + 35 * 6e4 }),
  falladas: () => empezarPreguntas(mezclarLista(paraHoy().falladas), 'Preguntas falladas'),
  'preguntas-u': e => empezarPreguntas(mezclarLista(D.preguntas.filter(q => q.u === e.dataset.u).map(q => q.id)), `Preguntas de ${e.dataset.u}`),
  'preguntas-p': e => empezarPreguntas(mezclarLista(deLaPagina(PAG[e.dataset.id], D.preguntas, 'preguntas').map(q => q.id)), `Preguntas de ${PAG[e.dataset.id].titulo}`),
  'preguntas-bloque': e => { const l = D.plan[e.dataset.n - 1].preguntas, faltan = l.filter(q => !st.q[q]), mal = l.filter(q => st.q[q]?.u === 0); empezarPreguntas(mezclarLista(faltan.length ? faltan : mal.length ? mal : l), D.plan[e.dataset.n - 1].titulo, { vuelve: 'bloque-' + e.dataset.n }); },
  rendir: e => { const x = EXAM[e.dataset.id]; empezarPreguntas(idsDe(x), x.titulo, { modo: 'simulacro', fin: Date.now() + tiempoDe(x) * 6e4, x: x.id, vuelve: 'examen-' + x.id }); },
  'hacer-examen': e => { const x = EXAM[e.dataset.id], l = idsDe(x), faltan = l.filter(q => !st.q[q]), mal = l.filter(q => st.q[q]?.u === 0); empezarPreguntas(x.reloj ? l : faltan.length ? faltan : mal.length ? mal : l, x.titulo, { x: x.id, vuelve: 'examen-' + x.id }); },
  repetidas: () => { const l = REPETIDAS.map(q => q.id), pend = l.filter(q => st.q[q]?.u !== 1); empezarPreguntas(mezclarLista(pend.length ? pend : l), 'Preguntas que se repiten', { vuelve: 'examenes' }); },
  'pregunta-una': e => empezarPreguntas([e.dataset.id], 'Pregunta'),
  'repetir-mal': e => empezarPreguntas(mezclarLista(e.dataset.ids.split(' ')), 'Preguntas falladas'),
  comprobar: () => { const s = st.ses, q = s.ids[s.i]; s.resp[q] = elegidas(); if (!s.resp[q].length) return; s.fase = 'ver'; anotarQ(q, acerto(PREG[q], s.resp[q])); verSesion(true); },
  'no-se': () => { const s = st.ses, q = s.ids[s.i]; s.resp[q] = []; s.fase = 'ver'; anotarQ(q, false); verSesion(true); },
  'sig-q': () => { const s = st.ses; if (s.modo === 'simulacro') s.resp[s.ids[s.i]] = elegidas(); avanzar(true); },
  leida: e => { const id = e.dataset.id; poner('l', id, st.l[id] ? 0 : hoy()); verPagina(id); if (st.l[id]) avisar('Anotado'); },
  destapar: e => { destapar(e.closest('.pagina')); },
  copiar: async () => { const t = JSON.stringify({ ...st, ses: null }); try { await navigator.clipboard.writeText(t); avisar('Copiado. Pegalo en el otro dispositivo.'); } catch { const c = $('#traer'); c.value = t; c.select(); avisar('Seleccionado: copialo con Ctrl+C.'); } },
  traer: () => { let x; try { x = JSON.parse($('#traer').value); } catch { x = null; } if (!x || x.v !== 1) return avisar('Ese texto no es un progreso de este sitio. Copialo entero desde el otro.'); st = mezclar(st, revivir(x, st.z)); guardar(); verInicio(); avisar('Progreso sumado'); },
  borrar: e => { const c = e.parentElement; c.innerHTML = `<span>${nube === 'ok' ? 'Se borra todo, también en tus otros dispositivos.' : 'Se borra todo lo guardado en este navegador.'}</span><button class="b" data-a="borrar-si">Sí, borrar</button><button class="b" data-a="borrar-no">No, dejarlo</button>`; $('button', c).focus(); },
  'borrar-si': () => { st = { ...VACIO(), z: Date.now() }; guardar(); verInicio(); scrollTo(0, 0); avisar('Listo, de cero'); },
  'borrar-no': () => { verInicio(); $('#progreso').open = true; },
  zoom: e => { zoom = Math.max(.3, Math.min(4, zoom * (e.dataset.z === '1' ? 1.25 : .8))); ajustarVisor(); },
  'cerrar-visor': () => $('#visor').close(),
};
document.addEventListener('click', ev => {
  if (ev.target.closest('a[href^="#"]')) clic = true;
  const amp = ev.target.closest('.ampliar');
  if (amp) return abrirVisor($('img', amp));
  const e = ev.target.closest('[data-a]');
  if (e && A[e.dataset.a]) { if (e.tagName === 'A') ev.preventDefault(); A[e.dataset.a](e); }
});
document.addEventListener('change', ev => {
  const e = ev.target;
  if (e.dataset.casilla) poner('c', e.id, +e.checked);
  else if (e.dataset.c) poner('c', e.dataset.c, +e.checked);
  else if (e.id === 'sin-viejas') { sinViejas = e.checked; verExamen(EXAM[actual.slice(7)]); enfocar('#sin-viejas'); }
  else if (e.closest('#form-q')) { st.ses.resp[st.ses.ids[st.ses.i]] = elegidas(); guardar(); const c = $('[data-a=comprobar]'); if (c) c.disabled = !elegidas().length;
    if (e.matches('select')) e.nextElementSibling.innerHTML = +e.value < 0 ? '' : enteraSi(e.selectedOptions[0].text); }
  else if (e.classList.contains('dije')) { const l = $$('.dije'), n = l.filter(x => x.checked).length, v = n >= l.length * .6; $('#califica-t').textContent = `Dijiste ${n} de ${l.length}. ¿Cómo te salió?`; $$('[data-a=nota]').forEach(b => b.classList.toggle('fuerte', (b.dataset.v === '1') === v)); }
});
document.addEventListener('toggle', ev => {  // las preguntas con su clave se arman recién cuando se piden
  const e = ev.target, x = EXAM[actual.slice(7)];
  if (e.id === 'con-clave' && e.open && x && !e.lastElementChild.firstChild) { e.lastElementChild.innerHTML = conClave(x); hidratar(e); }
}, true);
document.addEventListener('input', ev => { if (ev.target.id === 'buscar') { busca = ev.target.value; pintarResultados(); } });
document.addEventListener('submit', ev => { ev.preventDefault(); ($('[data-a=comprobar]:not([disabled])') || $('[data-a=sig-q]'))?.click(); });
document.addEventListener('keydown', ev => {
  if (ev.ctrlKey || ev.metaKey || ev.altKey || $('#visor').open || /^(INPUT|TEXTAREA|SELECT)$/.test(ev.target.tagName) && !/checkbox|radio/.test(ev.target.type)) return;
  if (ev.key === '/') { ev.preventDefault(); ir('leer'); setTimeout(() => $('#buscar')?.focus()); return; }
  if (location.hash !== '#practicar' || !st.ses) return;
  const t = st.ses.tipo, n = +ev.key;
  if (t === 'tarjetas') {
    if (st.ses.fase === 'pregunta' && (ev.key === ' ' || ev.key === 'Enter')) { ev.preventDefault(); A['dar-vuelta'](); }
    else if (st.ses.fase === 'ver' && (n === 1 || n === 2)) $(`[data-a=tarjeta][data-v="${n - 1}"]`)?.click();
  } else if (t === 'preguntas') {
    if (n && st.ses.fase === 'pregunta') $$('#form-q input')[n - 1]?.click();
    else if (ev.key === 'Enter' && ev.target.tagName !== 'BUTTON' && ev.target.tagName !== 'A') { ev.preventDefault(); ($('[data-a=comprobar]:not([disabled])') || $('[data-a=sig-q]'))?.click(); }
  }
});

/* ---------- Arranque ---------- */
const arrancar = previo => {
  const g = leerGuardado();
  st = mezclar({ ...VACIO(), ...g }, previo?.st);
  if (st.ses && !st.ses.ids?.every(i => ({ oral: ORAL, dibujo: ORAL, tarjetas: TARJ, preguntas: PREG })[st.ses.tipo]?.[i])) st.ses = null;
  guardar(); mostrar(true); conectar();
};
window.claude?.hot?.snapshot?.(() => ({ st }));
window.claude?.hot?.ready ? window.claude.hot.ready(arrancar) : arrancar(window.claude?.hot?.data);
}
