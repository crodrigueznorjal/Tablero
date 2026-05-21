<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Explorador de Datos · Dashboard</title>
  <link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@400;500;600;700&display=swap" rel="stylesheet">
  <style>
    :root {
      --bg:    #0f1117;  --surface: #1a1d27;  --surface2: #13151e;
      --bd:    #2a2d3e;  --bd2: #1e2132;
      --tx:    #e2e8f0;  --t2: #94a3b8;  --t3: #64748b;
      --ac:    #6C2BD9;  --a2: #a855f7;
      --dim:   #10B981;  --fact: #3B82F6;  --der: #F59E0B;
      --sh:    0 4px 20px rgba(0,0,0,0.35);
    }
    *{box-sizing:border-box;margin:0;padding:0}
    html,body{font-family:'Montserrat',sans-serif;background:var(--bg);color:var(--tx);min-height:100vh}

    /* ── Header ─────────────────────────────── */
    .hdr{display:flex;align-items:center;justify-content:space-between;padding:14px 24px;
         background:var(--surface);border-bottom:1px solid var(--bd);position:sticky;top:0;z-index:100}
    .hdr-left{display:flex;align-items:center;gap:10px}
    .hdr h1{font-size:15px;font-weight:700}
    .hdr-back{font-size:11px;color:var(--t3);text-decoration:none;padding:5px 10px;border:1px solid var(--bd);
              border-radius:6px;transition:color .15s,border-color .15s}
    .hdr-back:hover{color:var(--tx);border-color:var(--ac)}

    /* ── ERD Section ─────────────────────────── */
    .erd-sec{padding:20px 24px 0}
    .sec-label{font-size:10px;font-weight:700;color:var(--t3);text-transform:uppercase;letter-spacing:.08em;margin-bottom:12px}
    .erd-wrap{position:relative;background:var(--surface);border:1px solid var(--bd);border-radius:12px;
              overflow:auto;box-shadow:var(--sh)}
    .erd-canvas{position:relative;width:1060px;height:560px;margin:0 auto}
    .erd-svg{position:absolute;top:0;left:0;width:100%;height:100%;pointer-events:none;overflow:visible}

    /* Table boxes */
    .tbl-box{position:absolute;width:185px;background:var(--surface2);border:2px solid var(--bd);
             border-radius:9px;overflow:hidden;cursor:pointer;
             transition:border-color .18s,box-shadow .18s,transform .18s;user-select:none}
    .tbl-box:hover{transform:translateY(-2px);box-shadow:0 6px 20px rgba(0,0,0,0.4)}
    .tbl-box.sel{border-color:var(--ac)!important;box-shadow:0 0 0 4px rgba(108,43,217,.22),0 6px 20px rgba(0,0,0,0.4)}
    .box-hdr{padding:8px 10px;font-size:10px;font-weight:700;display:flex;align-items:center;gap:6px;letter-spacing:.02em}
    .box-dot{width:8px;height:8px;border-radius:50%;flex-shrink:0}
    .box-cnt{font-size:8px;font-weight:400;color:rgba(255,255,255,.5);margin-left:auto;white-space:nowrap}
    .box-cols{border-top:1px solid rgba(255,255,255,.06);padding:3px 0}
    .col-row{padding:3px 10px;font-size:8.5px;color:var(--t2);display:flex;align-items:center;
             gap:4px;white-space:nowrap;overflow:hidden}
    .col-name{flex:1;overflow:hidden;text-overflow:ellipsis}
    .col-dtype{font-size:7.5px;color:var(--t3);flex-shrink:0}
    .col-row.fk{color:var(--a2)}
    .col-row.pk{color:var(--dim)}
    .col-more{padding:4px 10px 5px;font-size:8px;color:var(--t3);font-style:italic}

    /* Legend */
    .erd-leg{display:flex;gap:18px;align-items:center;padding:10px 16px;font-size:10px;color:var(--t3);
             flex-wrap:wrap}
    .leg-item{display:flex;align-items:center;gap:5px}
    .leg-dot{width:9px;height:9px;border-radius:3px;flex-shrink:0}

    /* ── Matrix Section ──────────────────────── */
    .mat-sec{padding:16px 24px 24px}
    .mat-hdr{display:flex;align-items:flex-start;justify-content:space-between;margin-bottom:12px;gap:12px;flex-wrap:wrap}
    .mat-title{font-size:15px;font-weight:700}
    .mat-meta{font-size:10px;color:var(--t3);margin-top:3px}
    .mat-ctrl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
    .search{background:var(--surface);border:1px solid var(--bd);border-radius:7px;padding:7px 12px;
            font-size:11px;color:var(--tx);font-family:'Montserrat',sans-serif;outline:none;width:220px;transition:border-color .15s}
    .search:focus{border-color:var(--ac)}
    .search::placeholder{color:var(--t3)}
    .btn{background:var(--surface);border:1px solid var(--bd);border-radius:7px;padding:7px 14px;
         font-size:10px;font-weight:600;color:var(--t2);cursor:pointer;font-family:'Montserrat',sans-serif;
         transition:border-color .15s,color .15s;white-space:nowrap}
    .btn:hover{border-color:var(--ac);color:var(--tx)}

    .mat-wrap{background:var(--surface);border:1px solid var(--bd);border-radius:10px;overflow:auto;max-height:460px}
    table{width:100%;border-collapse:collapse;font-size:11px}
    thead th{position:sticky;top:0;background:var(--surface2);border-bottom:1px solid var(--bd);
             padding:8px 12px;text-align:left;font-size:9px;font-weight:700;color:var(--t2);
             text-transform:uppercase;letter-spacing:.06em;white-space:nowrap;cursor:pointer;user-select:none}
    thead th:hover{color:var(--a2)}
    thead th.asc::after{content:" ▲"}
    thead th.desc::after{content:" ▼"}
    tbody td{padding:5px 12px;border-bottom:1px solid rgba(42,45,62,.5);color:var(--tx);
             white-space:nowrap;max-width:220px;overflow:hidden;text-overflow:ellipsis}
    tbody tr:hover td{background:rgba(108,43,217,.04)}
    tbody tr:last-child td{border-bottom:none}
    .null{color:var(--t3);font-style:italic;font-size:9px}
    .num{font-family:monospace;color:var(--a2)}

    /* Pagination */
    .pag{display:flex;align-items:center;gap:8px;margin-top:10px;font-size:10px;color:var(--t3)}
    .pg-btn{background:var(--surface);border:1px solid var(--bd);border-radius:5px;padding:4px 10px;
            font-size:10px;color:var(--t2);cursor:pointer;font-family:'Montserrat',sans-serif;transition:border-color .15s}
    .pg-btn:hover:not(:disabled){border-color:var(--ac);color:var(--tx)}
    .pg-btn:disabled{opacity:.3;cursor:default}
    .pg-info{flex:1;text-align:center}

    /* Loading / Empty */
    .empty{display:flex;align-items:center;justify-content:center;padding:60px;color:var(--t3);
           font-size:12px;gap:10px;flex-direction:column}
    @keyframes spin{to{transform:rotate(360deg)}}
    .spin{width:18px;height:18px;border:2px solid var(--bd);border-top-color:var(--ac);
          border-radius:50%;animation:spin .7s linear infinite}

    /* Responsive */
    @media(max-width:700px){.erd-wrap{overflow:auto}.mat-ctrl{flex-direction:column;align-items:stretch}.search{width:100%}}
  </style>
</head>
<body>

<div class="hdr">
  <div class="hdr-left">
    <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
      <rect x="1" y="1" width="8" height="8" rx="2" fill="#6C2BD9" opacity=".85"/>
      <rect x="11" y="1" width="8" height="8" rx="2" fill="#a855f7" opacity=".6"/>
      <rect x="1" y="11" width="8" height="8" rx="2" fill="#a855f7" opacity=".6"/>
      <rect x="11" y="11" width="8" height="8" rx="2" fill="#6C2BD9" opacity=".35"/>
    </svg>
    <h1>Explorador de Datos</h1>
  </div>
  <a class="hdr-back" href="/">← Dashboard</a>
</div>

<!-- ERD -->
<div class="erd-sec">
  <div class="sec-label">Diagrama Entidad–Relación · Hacé clic en una tabla para ver los datos</div>
  <div class="erd-wrap">
    <div class="erd-canvas" id="erdCanvas">
      <svg class="erd-svg" id="erdSvg">
        <defs>
          <marker id="arr" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
            <polygon points="0 1, 6 3.5, 0 6" fill="#3f4a60"/>
          </marker>
          <marker id="arrHov" markerWidth="7" markerHeight="7" refX="5" refY="3.5" orient="auto">
            <polygon points="0 1, 6 3.5, 0 6" fill="#6C2BD9"/>
          </marker>
        </defs>
      </svg>
      <div id="erdBoxes"></div>
    </div>
    <div class="erd-leg">
      <div class="leg-item"><div class="leg-dot" style="background:var(--dim)"></div>Dimensión</div>
      <div class="leg-item"><div class="leg-dot" style="background:var(--fact)"></div>Hecho / Operacional</div>
      <div class="leg-item"><div class="leg-dot" style="background:var(--der)"></div>Derivada / Enriquecida</div>
      <div class="leg-item" style="margin-left:auto">
        <svg width="34" height="12"><line x1="0" y1="6" x2="26" y2="6" stroke="#3f4a60" stroke-width="1.5" stroke-dasharray="4 2"/><polygon points="26,3.5 32,6 26,8.5" fill="#3f4a60"/></svg>
        FK → PK
      </div>
    </div>
  </div>
</div>

<!-- Matrix -->
<div class="mat-sec" id="matSec" style="display:none">
  <div class="mat-hdr">
    <div>
      <div class="mat-title" id="matTitle">—</div>
      <div class="mat-meta" id="matMeta">—</div>
    </div>
    <div class="mat-ctrl">
      <input class="search" id="searchIn" type="text" placeholder="Buscar en cualquier columna…">
      <button class="btn" id="csvBtn">↓ Exportar CSV</button>
    </div>
  </div>
  <div class="mat-wrap" id="matWrap"><div class="empty"><div class="spin"></div></div></div>
  <div class="pag" id="pag"></div>
</div>

<script>
// ── Config ───────────────────────────────────────────────────────────────────
const BOX_W = 185;
const MAX_COLS = 9;  // max column rows shown per box before "… N más"
const PAGE = 100;

// Tipos de tabla (para color del encabezado)
const TABLE_TYPE = {
  dim_products: 'dim', dim_customers: 'dim',
  Inventario: 'fact', InventarioPorArticulo: 'fact',
  VentasUnidadesPorArticulo: 'fact', PrecioCajas: 'fact',
  InventarioVsVentas: 'derived', PrecioVsInventario: 'derived',
};
const TYPE_COLOR = { dim:'#10B981', fact:'#3B82F6', derived:'#F59E0B' };

// Posiciones fijas en el canvas (left-top de cada caja)
const LAYOUT = {
  dim_products:               { x: 126, y: 20 },
  Inventario:                 { x: 437, y: 20 },
  dim_customers:              { x: 748, y: 20 },
  InventarioPorArticulo:      { x: 20,  y: 330 },
  InventarioVsVentas:         { x: 228, y: 330 },
  VentasUnidadesPorArticulo:  { x: 436, y: 330 },
  PrecioVsInventario:         { x: 644, y: 330 },
  PrecioCajas:                { x: 852, y: 330 },
};

// Columnas que son FK o PK
const PK_COLS  = new Set(['ItemCode','CardCode']);
const PROD_FK  = new Set(['CodArticulo','CodigoArticulo','codigoSap','codigo_sap','ItemCode']);
const CUST_FK  = new Set(['CodCliente','CodigoCliente','CardCode']);

// ── State ────────────────────────────────────────────────────────────────────
let tables = {};       // {tableName: {columns:[{name,dtype}], rows:N}}
let selTable = null;
let rawData = null;    // {columns:[], rows:[[]]}
let filtered = [];     // rows after search
let sortCol = -1, sortAsc = true;
let page = 0;

// ── ERD Rendering ────────────────────────────────────────────────────────────
function typeColor(name) {
  const t = TABLE_TYPE[name] || 'derived';
  return TYPE_COLOR[t] || TYPE_COLOR.derived;
}

function isFk(colName, tableName) {
  if (tableName === 'dim_products' && PK_COLS.has(colName)) return 'pk';
  if (tableName === 'dim_customers' && PK_COLS.has(colName)) return 'pk';
  if (PROD_FK.has(colName) && tableName !== 'dim_products') return 'fk';
  if (CUST_FK.has(colName) && tableName !== 'dim_customers') return 'fk';
  return '';
}

function renderBoxes() {
  const container = document.getElementById('erdBoxes');
  container.innerHTML = '';

  for (const [name, info] of Object.entries(tables)) {
    const pos = LAYOUT[name];
    if (!pos) continue;  // tabla nueva sin posición definida → se ignora visualmente

    const color = typeColor(name);
    const box = document.createElement('div');
    box.className = 'tbl-box';
    box.id = `tbl-${name}`;
    box.style.cssText = `left:${pos.x}px;top:${pos.y}px;border-color:${color}44`;

    const visibleCols = info.columns.slice(0, MAX_COLS);
    const extra = info.columns.length - visibleCols.length;

    box.innerHTML = `
      <div class="box-hdr" style="background:${color}18">
        <div class="box-dot" style="background:${color}"></div>
        <span style="color:${color};flex:1;overflow:hidden;text-overflow:ellipsis;white-space:nowrap">${name}</span>
        <span class="box-cnt">${info.rows.toLocaleString()} filas</span>
      </div>
      <div class="box-cols">
        ${visibleCols.map(c => {
          const fkType = isFk(c.name, name);
          const icon = fkType === 'pk' ? '🔑' : fkType === 'fk' ? '→' : '';
          return `<div class="col-row ${fkType}">
            ${icon ? `<span style="font-size:8px;flex-shrink:0">${icon}</span>` : ''}
            <span class="col-name">${c.name}</span>
            <span class="col-dtype">${shortType(c.dtype)}</span>
          </div>`;
        }).join('')}
        ${extra > 0 ? `<div class="col-more">…${extra} columna${extra>1?'s':''} más</div>` : ''}
      </div>`;

    box.addEventListener('click', () => selectTable(name));
    container.appendChild(box);
  }
}

function shortType(dtype) {
  if (dtype.startsWith('int'))    return 'int';
  if (dtype.startsWith('float'))  return 'float';
  if (dtype.startsWith('object')) return 'str';
  if (dtype.startsWith('bool'))   return 'bool';
  if (dtype.includes('date') || dtype.includes('time')) return 'date';
  return dtype.slice(0, 5);
}

function detectRelations() {
  const rels = [];
  const hasProd = tables['dim_products'];
  const hasCust = tables['dim_customers'];
  for (const [name, info] of Object.entries(tables)) {
    if (!LAYOUT[name]) continue;
    const colNames = info.columns.map(c => c.name);
    if (hasProd && name !== 'dim_products') {
      const fk = colNames.find(c => PROD_FK.has(c));
      if (fk) rels.push({ from: name, to: 'dim_products' });
    }
    if (hasCust && name !== 'dim_customers') {
      const fk = colNames.find(c => CUST_FK.has(c) && c !== 'ItemCode');
      if (fk) rels.push({ from: name, to: 'dim_customers' });
    }
  }
  return rels;
}

function drawLines(relations, highlight) {
  const svg = document.getElementById('erdSvg');
  // Remove old paths (keep defs)
  [...svg.querySelectorAll('path,line')].forEach(el => el.remove());

  const canvas = document.getElementById('erdCanvas');
  const cr = canvas.getBoundingClientRect();

  for (const rel of relations) {
    const fe = document.getElementById(`tbl-${rel.from}`);
    const te = document.getElementById(`tbl-${rel.to}`);
    if (!fe || !te) continue;

    const fr = fe.getBoundingClientRect();
    const tr = te.getBoundingClientRect();
    const fx = fr.left - cr.left, fy = fr.top - cr.top, fw = fr.width, fh = fr.height;
    const tx = tr.left - cr.left, ty = tr.top - cr.top, tw = tr.width, th = tr.height;
    const fcx = fx + fw/2, fcy = fy + fh/2;
    const tcx = tx + tw/2, tcy = ty + th/2;

    let x1, y1, x2, y2;
    if (Math.abs(fcy - tcy) >= Math.abs(fcx - tcx)) {
      // Primarily vertical
      if (fcy < tcy) { x1=fcx; y1=fy+fh; x2=tcx; y2=ty; }
      else           { x1=fcx; y1=fy;    x2=tcx; y2=ty+th; }
    } else {
      // Primarily horizontal
      if (fcx < tcx) { x1=fx+fw; y1=fcy; x2=tx;    y2=tcy; }
      else           { x1=fx;    y1=fcy; x2=tx+tw;  y2=tcy; }
    }

    const dy = Math.abs(y2-y1), dx = Math.abs(x2-x1);
    const cp = dy > 30 ? dy * 0.45 : dx * 0.35;
    let d;
    if (dy > dx) {
      d = `M${x1},${y1} C${x1},${y1+(y2>y1?cp:-cp)} ${x2},${y2-(y2>y1?cp:-cp)} ${x2},${y2}`;
    } else {
      d = `M${x1},${y1} C${(x1+x2)/2},${y1} ${(x1+x2)/2},${y2} ${x2},${y2}`;
    }

    const isHL = highlight && (rel.from === highlight || rel.to === highlight);
    const path = document.createElementNS('http://www.w3.org/2000/svg','path');
    path.setAttribute('d', d);
    path.setAttribute('stroke', isHL ? '#6C2BD9' : '#3f4a60');
    path.setAttribute('stroke-width', isHL ? '2' : '1.5');
    path.setAttribute('fill', 'none');
    path.setAttribute('stroke-dasharray', isHL ? 'none' : '5 3');
    path.setAttribute('marker-end', isHL ? 'url(#arrHov)' : 'url(#arr)');
    path.setAttribute('opacity', isHL ? '1' : '0.6');
    svg.appendChild(path);
  }
}

// ── Table selection ───────────────────────────────────────────────────────────
let cachedRels = [];

function selectTable(name) {
  selTable = name;
  document.querySelectorAll('.tbl-box').forEach(b => b.classList.remove('sel'));
  const box = document.getElementById(`tbl-${name}`);
  if (box) box.classList.add('sel');
  drawLines(cachedRels, name);

  document.getElementById('matSec').style.display = '';
  document.getElementById('matTitle').textContent = name;
  document.getElementById('matMeta').textContent = 'Cargando…';
  document.getElementById('matWrap').innerHTML = '<div class="empty"><div class="spin"></div></div>';
  document.getElementById('pag').innerHTML = '';
  document.getElementById('searchIn').value = '';

  fetch(`/api/raw/data/${name}`)
    .then(r => r.json())
    .then(data => {
      rawData = data;
      filtered = data.rows.slice();
      sortCol = -1; sortAsc = true; page = 0;
      document.getElementById('matMeta').textContent =
        `${data.columns.length} columnas · ${data.rows.length.toLocaleString()} filas`;
      renderMatrix();
    })
    .catch(() => {
      document.getElementById('matWrap').innerHTML =
        '<div class="empty">Error al cargar los datos</div>';
    });

  document.getElementById('matSec').scrollIntoView({ behavior: 'smooth', block: 'start' });
}

// ── Matrix rendering ──────────────────────────────────────────────────────────
function renderMatrix() {
  const wrap = document.getElementById('matWrap');
  if (!rawData || !filtered.length) {
    wrap.innerHTML = '<div class="empty">Sin filas que coincidan</div>';
    document.getElementById('pag').innerHTML = '';
    return;
  }

  const cols = rawData.columns;
  const start = page * PAGE;
  const slice = filtered.slice(start, start + PAGE);

  const thead = `<thead><tr>${cols.map((c,i) => {
    const cls = sortCol===i ? (sortAsc?'asc':'desc') : '';
    return `<th class="${cls}" data-i="${i}">${c}</th>`;
  }).join('')}</tr></thead>`;

  const tbody = `<tbody>${slice.map(row =>
    `<tr>${row.map(v => {
      if (v === null || v === undefined || v === '') return `<td><span class="null">null</span></td>`;
      const isNum = typeof v === 'number';
      return `<td${isNum?' class="num"':''}>${isNum ? v.toLocaleString('es-MX',{maximumFractionDigits:4}) : v}</td>`;
    }).join('')}</tr>`
  ).join('')}</tbody>`;

  wrap.innerHTML = `<table>${thead}${tbody}</table>`;

  // Sort on header click
  wrap.querySelectorAll('thead th').forEach(th => {
    th.addEventListener('click', () => {
      const i = +th.dataset.i;
      if (sortCol === i) sortAsc = !sortAsc;
      else { sortCol = i; sortAsc = true; }
      page = 0;
      filtered.sort((a,b) => {
        const av = a[i], bv = b[i];
        if (av === null && bv === null) return 0;
        if (av === null) return 1;
        if (bv === null) return -1;
        if (typeof av === 'number' && typeof bv === 'number') return sortAsc ? av-bv : bv-av;
        return sortAsc ? String(av).localeCompare(String(bv)) : String(bv).localeCompare(String(av));
      });
      renderMatrix();
    });
  });

  // Pagination
  const totalPages = Math.ceil(filtered.length / PAGE);
  const pag = document.getElementById('pag');
  if (totalPages <= 1) { pag.innerHTML = ''; return; }
  pag.innerHTML = `
    <button class="pg-btn" id="pgPrev" ${page===0?'disabled':''}>← Anterior</button>
    <span class="pg-info">Página ${page+1} de ${totalPages} · ${filtered.length.toLocaleString()} filas</span>
    <button class="pg-btn" id="pgNext" ${page>=totalPages-1?'disabled':''}>Siguiente →</button>`;
  document.getElementById('pgPrev').onclick = () => { page--; renderMatrix(); };
  document.getElementById('pgNext').onclick = () => { page++; renderMatrix(); };
}

// ── Search ────────────────────────────────────────────────────────────────────
document.getElementById('searchIn').addEventListener('input', e => {
  if (!rawData) return;
  const q = e.target.value.trim().toLowerCase();
  filtered = q
    ? rawData.rows.filter(row => row.some(v => v !== null && String(v).toLowerCase().includes(q)))
    : rawData.rows.slice();
  sortCol = -1; sortAsc = true; page = 0;
  renderMatrix();
});

// ── CSV export ────────────────────────────────────────────────────────────────
document.getElementById('csvBtn').addEventListener('click', () => {
  if (!rawData) return;
  const cols = rawData.columns;
  const lines = [cols.join(',')];
  for (const row of filtered) {
    lines.push(row.map(v => {
      if (v === null || v === undefined) return '';
      const s = String(v);
      return s.includes(',') || s.includes('"') || s.includes('\n') ? `"${s.replace(/"/g,'""')}"` : s;
    }).join(','));
  }
  const blob = new Blob([lines.join('\n')], { type: 'text/csv;charset=utf-8;' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url; a.download = `${selTable}.csv`; a.click();
  URL.revokeObjectURL(url);
});

// ── Init ──────────────────────────────────────────────────────────────────────
fetch('/api/raw/tables')
  .then(r => r.json())
  .then(data => {
    tables = data;
    renderBoxes();
    cachedRels = detectRelations();
    // Allow DOM to paint before measuring positions
    requestAnimationFrame(() => {
      requestAnimationFrame(() => drawLines(cachedRels, null));
    });
  })
  .catch(() => {
    document.getElementById('erdBoxes').innerHTML =
      '<div style="padding:40px;color:#64748b;font-size:12px">No se pudo conectar con la API. Asegurate de que uvicorn esté corriendo.</div>';
  });

// Redraw lines on resize
window.addEventListener('resize', () => { if (cachedRels.length) drawLines(cachedRels, selTable); });
</script>
</body>
</html>
