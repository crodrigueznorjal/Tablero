
    // ─────────────────────────────────────────
    // INVENTARIOS — KPIs
    // ─────────────────────────────────────────
    function InvKR({kpis,t,cdStyle}){
      if(!kpis)return null;
      const diasVal=+kpis.dias_inventario;
      const badge=diasVal>=28&&diasVal<=35?"Óptimo":diasVal<28?"Bajo":"Alto";
      const badgeColor=diasVal>=28&&diasVal<=35?"#10B981":diasVal<28?"#EF4444":"#F59E0B";
      const cards=[
        {label:"Inventario Total",   value:FN(kpis.inventario_total), unit:"uds", subLb:"Unidades en stock",     subVal:"—",                  pct:65},
        {label:"Días de Inventario", value:diasVal.toFixed(1),         unit:"días",subLb:"Meta óptima",           subVal:"28 – 35 días",        pct:Math.min((diasVal/35)*100,100), badge, badgeColor},
        {label:"Valor del Inventario",value:F$(kpis.valor_inventario), unit:null,  subLb:"Costo del inventario",  subVal:"—",                  pct:70},
      ];
      const numStyle={fontFamily:"'Montserrat',sans-serif",fontWeight:400,letterSpacing:"-0.4px",fontVariantNumeric:"tabular-nums"};
      return<div style={{display:"flex",gap:10,marginBottom:12,flexWrap:"wrap"}}>
        {cards.map((c,i)=>{
          const svStr=c.value;
          const fs=svStr.length>13?9:svStr.length>10?10:svStr.length>8?12:14;
          return<div key={i}className="kpi-card"style={{background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,borderRadius:13,padding:"6px 10px",boxShadow:t.sh,border:"1px solid "+t.bd,flex:1,minWidth:128}}>
            <div style={{fontSize:8,color:t.t3,marginBottom:3,fontWeight:400,textTransform:"uppercase",letterSpacing:"0.12em"}}>{c.label}</div>
            <div style={{...numStyle,fontSize:fs,color:t.tx,lineHeight:1.05,marginBottom:0}}>
              {svStr}{c.unit&&<span style={{fontSize:9,color:t.t2,fontWeight:400,marginLeft:3}}>{c.unit}</span>}
            </div>
            <div style={{height:2,borderRadius:4,background:t.bs,margin:"4px 0 3px",overflow:"hidden"}}>
              <div style={{height:"100%",borderRadius:4,width:c.pct+"%",background:"linear-gradient(to right,#FF8A1F,#E94A0E 55%,#5C1A00)",transition:"width 0.7s cubic-bezier(0.4,0,0.2,1)"}}/>
            </div>
            <div style={{fontSize:7,color:t.t3,marginBottom:1,textTransform:"uppercase",letterSpacing:"0.6px",fontWeight:400}}>{c.subLb}</div>
            <div style={{...numStyle,fontSize:10,color:t.t2,marginBottom:c.badge?3:0,fontWeight:400}}>{c.subVal}</div>
            {c.badge&&<span style={{fontSize:10,fontWeight:400,fontFamily:"'Montserrat',sans-serif",color:c.badgeColor,background:c.badgeColor+"14",borderRadius:8,padding:"3px 9px",letterSpacing:"0.1px",cursor:"default",border:"1px solid "+c.badgeColor+"22"}}>{c.badge}</span>}
          </div>;
        })}
      </div>;
    }

    // ─────────────────────────────────────────
    // INVENTARIOS — Distribución (anillos concéntricos)
    // ─────────────────────────────────────────
    function _pxy(cx,cy,r,deg){const a=(deg-90)*Math.PI/180;return{x:cx+r*Math.cos(a),y:cy+r*Math.sin(a)};}
    function _dslice(cx,cy,r1,r2,s,e){
      if(e-s>=360)e=s+359.99;
      const p1=_pxy(cx,cy,r1,s),p2=_pxy(cx,cy,r1,e),p3=_pxy(cx,cy,r2,e),p4=_pxy(cx,cy,r2,s);
      const lg=e-s>180?1:0;
      return`M${p1.x.toFixed(2)},${p1.y.toFixed(2)} A${r1},${r1} 0 ${lg} 1 ${p2.x.toFixed(2)},${p2.y.toFixed(2)} L${p3.x.toFixed(2)},${p3.y.toFixed(2)} A${r2},${r2} 0 ${lg} 0 ${p4.x.toFixed(2)},${p4.y.toFixed(2)} Z`;
    }
    function InvDo({data,t}){
      const[hov,setHov]=useState(null);
      const[mp,setMp]=useState({x:0,y:0});
      const RINGS=[
        {key:"marca",     label:"Marca",     r1:108,r2:82},
        {key:"categoria", label:"Categoría", r1:76, r2:50},
        {key:"cadena",    label:"Cadena",    r1:44, r2:18},
      ];
      const cx=115,cy=115,bg=t.nb||"#0f0f1a";
      const tipC=hov?<div>
        <div style={{fontWeight:700,marginBottom:2}}>{hov.n}</div>
        <div style={{fontSize:10,opacity:0.6,marginBottom:3}}>{hov.ring}</div>
        <div>{FN(hov.v)} uds · {hov.pct}%</div>
      </div>:null;
      return<div>
        <div style={{marginBottom:14}}>
          <div style={{fontSize:16,fontWeight:700,color:t.tx}}>Distribución de Inventario</div>
          <div style={{fontSize:10,color:t.t3,marginTop:2}}>Concentración por dimensión · unidades</div>
        </div>
        <div style={{position:"relative"}}onMouseMove={e=>setMp({x:e.clientX,y:e.clientY})}onMouseLeave={()=>setHov(null)}>
          <Tp x={mp.x}y={mp.y}c={tipC}t={t}/>
          <svg viewBox="0 0 230 230"width="230"height="230"style={{display:"block",margin:"0 auto"}}>
            <circle cx={cx}cy={cy}r={14}fill={bg}opacity={0.7}/>
            {RINGS.map(ring=>{
              const items=data?.[ring.key]||[];
              const tot=items.reduce((s,x)=>s+(x.v||0),0)||1;
              let angle=0;
              return items.map((item,i)=>{
                const sweep=(item.v/tot)*360;
                const d=_dslice(cx,cy,ring.r1,ring.r2,angle,angle+sweep);
                const isH=hov?.key===ring.key&&hov?.i===i;
                angle+=sweep;
                return<path key={ring.key+i}d={d}fill={item.c||t.ac}
                  stroke={bg}strokeWidth={1.5}
                  opacity={hov?(isH?1:0.25):0.85}
                  style={{cursor:"pointer",transition:"opacity 0.15s"}}
                  onMouseEnter={()=>setHov({key:ring.key,ring:ring.label,n:item.n,v:item.v,i,pct:(item.v/tot*100).toFixed(1)})}
                />;
              });
            })}
            <text x={cx}y={cy-3}textAnchor="middle"fontSize={7}fill={t.t3}fontFamily="Montserrat,sans-serif">inv.</text>
            <text x={cx}y={cy+9}textAnchor="middle"fontSize={9}fontWeight="700"fill={t.tx}fontFamily="Montserrat,sans-serif">uds</text>
          </svg>
        </div>
      </div>;
    }

    /* ================================================================
     * MÓDULO: inventarios
     * Modificar aquí: termómetro, diagnóstico, donuts, top/bottom, KPIs.
     * Componentes: InvTh · InvTactics · Sparkline · InvDo · InvTop
     *              InvKR · InventarioSection
     * ================================================================ */
    // ─────────────────────────────────────────
    // INVENTARIOS — Días de inventario por rango
    // ─────────────────────────────────────────
    function InvTh({data,prods,t,onSelect=null}){
      const[open,setOpen]=useState(null);
      if(!data||!data.total)return<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div>;
      const RANGES=[
        {key:"0 a 6",  label:"0–6d",   color:"#EF4444"},
        {key:"7 a 13", label:"7–13d",  color:"#F97316"},
        {key:"14 a 27",label:"14–27d", color:"#F59E0B"},
        {key:"28 a 35",label:"28–35d", color:"#10B981",optimal:true},
        {key:"36 a 43",label:"36–43d", color:"#F59E0B"},
        {key:"44 a 51",label:"44–51d", color:"#F97316"},
        {key:"mas 52", label:"+52d",   color:"#EF4444"},
      ];
      const total=data.total||1;
      return<div style={{display:"flex",flexDirection:"column",height:"100%"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:14,flexShrink:0}}>
          <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Días de Inventario por Rango</div><div style={{fontSize:10,color:t.t3,marginTop:2}}>▼ Clic en cada segmento para ver productos</div></div>
          <div style={{display:"flex",alignItems:"center",gap:6}}>
            <span style={{fontSize:10,color:t.t3,fontWeight:600,textTransform:"uppercase",letterSpacing:0.8}}>{FN(total)} artículos</span>
            <DlBtn getData={()=>RANGES.map(r=>({Rango:r.label,Articulos:data[r.key]||0,Pct:+(((data[r.key]||0)/total)*100).toFixed(1)}))} name="inventario-rangos" t={t}/>
          </div>
        </div>

        {/* Barra segmentada */}
        <div style={{display:"flex",height:40,borderRadius:10,overflow:"hidden",flexShrink:0}}>
          {RANGES.map(r=>{
            const cnt=data[r.key]||0;
            const isOpen=open===r.key;
            return<div key={r.key}style={{
              flex:1,background:`linear-gradient(180deg,rgba(255,255,255,0.18) 0%,transparent 48%,rgba(0,0,0,0.28) 100%),${r.color}`,
              display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center",
              overflow:"hidden",cursor:"pointer",
              opacity:open&&!isOpen?0.28:cnt===0?0.18:1,
              transition:"opacity 0.2s",
              boxShadow:isOpen?"inset 0 0 0 2.5px rgba(255,255,255,0.55),inset 0 -4px 0 rgba(0,0,0,0.3)":"none",
              borderRight:"1px solid rgba(0,0,0,0.12)",boxSizing:"border-box",
            }}onClick={()=>{const nxt=isOpen?null:r.key;setOpen(nxt);onSelect&&onSelect(nxt);}}>
              <div style={{fontSize:10,fontWeight:800,color:"#fff",lineHeight:1.2,textAlign:"center",padding:"0 3px",opacity:cnt===0?0.5:1}}>
                {r.label}
                {r.optimal&&<span style={{display:"block",fontSize:7,color:"#fff",background:"rgba(0,0,0,0.2)",borderRadius:3,padding:"0 3px",marginTop:1,lineHeight:1.3}}>OPT</span>}
              </div>
            </div>;
          })}
        </div>

        {/* Etiquetas + flechas */}
        <div style={{display:"flex",marginTop:5,marginBottom:8,flexShrink:0}}>
          {RANGES.map(r=>{
            const cnt=data[r.key]||0;
            const isOpen=open===r.key;
            const hasProd=prods&&(prods[r.key]||[]).length>0;
            return<div key={r.key}style={{
              flex:1,display:"flex",flexDirection:"column",
              alignItems:"center",overflow:"hidden",cursor:hasProd?"pointer":"default",
            }}onClick={()=>{const nxt=isOpen?null:r.key;setOpen(nxt);onSelect&&onSelect(nxt);}}>
              <div style={{display:"flex",flexDirection:"column",alignItems:"center",fontSize:9,fontWeight:600,color:isOpen?r.color:t.t3,whiteSpace:"nowrap",textAlign:"center",lineHeight:1.2}}>
                <span>{FN(cnt)}</span>
                <span style={{fontSize:7,fontWeight:400,opacity:0.72,marginTop:1}}>{cnt===1?"artículo":"artículos"}</span>
              </div>
              {hasProd&&<div style={{fontSize:9,color:isOpen?r.color:t.t3,opacity:isOpen?1:0.55,lineHeight:1}}>{isOpen?"▲":"▼"}</div>}
            </div>;
          })}
        </div>

        {/* Panel de productos — ocupa el espacio restante de la card con scroll interno */}
        {open&&prods&&prods[open]&&(()=>{
          const rng=RANGES.find(r=>r.key===open);
          const items=prods[open];
          const totalHits=items.reduce((s,p)=>s+(+p.count||0),0);
          return<div style={{flex:1,minHeight:0,display:"flex",flexDirection:"column",background:t.nb,borderRadius:10,border:"1px solid "+rng.color+"40",overflow:"hidden"}}>
            <div style={{padding:"9px 14px",background:rng.color+"12",borderBottom:"1px solid "+rng.color+"30",display:"flex",justifyContent:"space-between",alignItems:"center",flexShrink:0}}>
              <div style={{fontSize:11,fontWeight:700,color:rng.color}}>{rng.label.replace("d"," días")} — {FN(totalHits||items.length)} ocurrencias</div>
              <button onClick={()=>setOpen(null)}style={{background:"none",border:"none",cursor:"pointer",color:t.t3,fontSize:14,lineHeight:1,padding:"0 4px"}}>✕</button>
            </div>
            <div style={{padding:"4px 14px 2px",display:"grid",gridTemplateColumns:"24px 1fr 80px",gap:8,background:rng.color+"08",borderBottom:"1px solid "+rng.color+"20",flexShrink:0}}>
              <span style={{fontSize:8,fontWeight:700,color:t.t3,textTransform:"uppercase"}}>#</span>
              <span style={{fontSize:8,fontWeight:700,color:t.t3,textTransform:"uppercase"}}>Artículo</span>
              <span style={{fontSize:8,fontWeight:700,color:t.t3,textTransform:"uppercase"}}>Cadena</span>
            </div>
            <div style={{flex:1,overflowY:"auto",padding:"4px 0",minHeight:0}}>
              {items.map((p,i)=><div key={i}style={{display:"grid",gridTemplateColumns:"24px 1fr 80px",alignItems:"center",gap:8,padding:"5px 14px",borderBottom:"1px solid "+t.bd+"33",fontSize:11}}>
                <span style={{color:t.t3,fontSize:9,fontFamily:"monospace",textAlign:"right"}}>{i+1}</span>
                <span style={{color:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{p.name}</span>
                <span style={{color:t.t2,fontSize:10,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{p.client||"—"}</span>
              </div>)}
            </div>
          </div>;
        })()}
      </div>;
    }

    // ─────────────────────────────────────────
    // INVENTARIOS — Top / Bottom productos
    // ─────────────────────────────────────────
    function InvTop({top,bottom,t,sf=null}){
      const isTab=window.innerWidth<=1024;
      const[hov,setHov]=useState(null);
      const[mp,setMp]=useState({x:0,y:0});
      const mx=(top&&top[0])?top[0].Inventario:1;
      const tipC=hov?<div><div style={{fontWeight:700,marginBottom:2}}>{hov.ItemName}</div><div>Inventario: <b>{FN(hov.Inventario)}</b> uds</div>{sf&&<div style={{fontSize:9,opacity:0.6,marginTop:3}}>Clic para filtrar</div>}</div>:null;
      const col=(items,isTop)=><div style={{flex:1,minWidth:0}}>
        <div style={{fontSize:12,fontWeight:700,color:t.tx,marginBottom:10,display:"flex",alignItems:"center",gap:6}}>
          <span style={{display:"flex",alignItems:"center",justifyContent:"center",width:18,height:18,borderRadius:5,background:isTop?t.ac+"22":"#EF444422",color:isTop?t.ac:"#EF4444",flexShrink:0}}><svg width="10"height="10"viewBox="0 0 10 10"fill="currentColor">{isTop?<polygon points="5,1 9,9 1,9"/>:<polygon points="5,9 9,1 1,1"/>}</svg></span>
          <span>{isTop?"Top 10":"Bottom 10"}</span>
          <span style={{fontSize:10,color:t.t3,fontWeight:400}}>por inventario</span>
        </div>
        <div style={{display:"flex",flexDirection:"column",gap:6}}>
          {(items||[]).map((p,i)=><div key={i}style={{padding:"5px 0",borderBottom:"1px solid "+t.bd+"44",borderRadius:4,background:hov===p?"rgba(108,43,217,0.06)":"transparent",transition:"background 0.15s",cursor:sf?"pointer":"default"}}onMouseEnter={e=>{setHov(p);setMp({x:e.clientX,y:e.clientY});}}onMouseMove={e=>setMp({x:e.clientX,y:e.clientY})}onMouseLeave={()=>setHov(null)}onClick={()=>sf&&sf(prev=>({...prev,Item:prev.Item===p.ItemName?null:p.ItemName}))}>
            <div style={{display:"flex",alignItems:"center",gap:6,marginBottom:3}}>
              <span style={{fontSize:9,color:t.t3,width:14,textAlign:"right",flexShrink:0}}>{i+1}</span>
              <span style={{flex:1,fontSize:10,color:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{p.ItemName}</span>
              <span style={{fontSize:10,fontWeight:700,color:isTop?t.ac:"#EF4444",flexShrink:0}}>{FN(p.Inventario)}</span>
            </div>
            <div style={{height:3,borderRadius:2,background:t.bs,marginLeft:20}}><div style={{height:"100%",borderRadius:2,background:isTop?"linear-gradient(to right,#FF8A1F,#E94A0E 55%,#5C1A00)":"linear-gradient(to right,#3d3d3d,#1c1c1c)",width:(p.Inventario/mx)*100+"%",opacity:0.9}}/></div>
          </div>)}
        </div>
      </div>;
      return<div>
        <Tp x={mp.x}y={mp.y}c={tipC}t={t}/>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:14}}>
          <div style={{fontSize:16,fontWeight:700,color:t.tx}}>Productos</div>
          <DlBtn getData={()=>[...(top||[]).map(p=>({Tipo:"Top",Producto:p.ItemName,Inventario:p.Inventario})),...(bottom||[]).map(p=>({Tipo:"Bottom",Producto:p.ItemName,Inventario:p.Inventario}))]} name="top-bottom-inventario" t={t}/>
        </div>
        <div style={{display:"flex",flexDirection:isTab?"column":"row",gap:isTab?18:28}}>
          {col(top,true)}
          {isTab?<div style={{height:1,background:t.bd}}/>:<div style={{width:1,background:t.bd,flexShrink:0}}/>}
          {col(bottom,false)}
        </div>
      </div>;
    }

    // ─────────────────────────────────────────
    // INVENTARIOS — Diagnóstico de tácticas
    // ─────────────────────────────────────────
    function Sparkline({data,color}){
      if(!data||!data.length)return null;
      const W=52,H=20;
      const max=Math.max(...data,0.01);
      const pts=data.map((v,i)=>[(i/(data.length-1))*W, H-2-(v/max)*(H-6)]);
      const poly=pts.map(p=>p[0].toFixed(1)+","+p[1].toFixed(1)).join(" ");
      const lx=pts[pts.length-1][0],ly=pts[pts.length-1][1];
      return<svg width={W} height={H} style={{display:"block",overflow:"visible"}}>
        <polyline points={poly} fill="none" stroke={color} strokeWidth={1.5} strokeLinejoin="round" strokeLinecap="round" opacity={0.85}/>
        <circle cx={lx} cy={ly} r={2} fill={color}/>
      </svg>;
    }
    const TAG_META={
      "STOCK MUERTO":    {color:"#6B7280",bg:"#6B728018"},
      "VENTA DETENIDA":  {color:"#EF4444",bg:"#EF444418"},
      "CAÍDA DE DEMANDA":{color:"#8B5CF6",bg:"#8B5CF618"},
      "SOBRECOMPRA":     {color:"#F97316",bg:"#F9731618"},
      "VENTA LENTA":     {color:"#F59E0B",bg:"#F59E0B18"},
    };
    function InvTactics({tactics,range,allProds,t}){
      const RANGE_LABELS={"0 a 6":"0–6d","7 a 13":"7–13d","14 a 27":"14–27d","28 a 35":"28–35d","36 a 43":"36–43d","44 a 51":"44–51d","mas 52":"+52d"};
      const RANGE_COLORS={"0 a 6":"#EF4444","7 a 13":"#F97316","14 a 27":"#F59E0B","28 a 35":"#10B981","36 a 43":"#F59E0B","44 a 51":"#F97316","mas 52":"#EF4444"};
      const repeatedRanges=useMemo(()=>{
        if(!allProds)return{};
        const m={};
        Object.entries(allProds).forEach(([rk,items])=>{(items||[]).forEach(it=>{if(!m[it.code])m[it.code]=[];m[it.code].push(rk);});});
        return m;
      },[allProds]);
      if(!range){
        return<div style={{display:"flex",alignItems:"center",justifyContent:"center",height:"100%",flexDirection:"column",gap:10}}>
          <div style={{fontSize:30,opacity:0.15,color:t.tx}}>◎</div>
          <div style={{fontSize:11,color:t.t3,textAlign:"center",lineHeight:1.5}}>Hacé clic en un segmento<br/>para ver el diagnóstico</div>
        </div>;
      }
      const items=(tactics&&tactics[range])||[];
      if(!items.length)return<div style={{display:"flex",alignItems:"center",justifyContent:"center",height:"100%"}}><div style={{fontSize:11,color:t.t3}}>Sin artículos en este rango</div></div>;
      const tagCount={};
      items.forEach(x=>{tagCount[x.tag]=(tagCount[x.tag]||0)+1;});
      const dominantTag=Object.entries(tagCount).sort((a,b)=>b[1]-a[1])[0]?.[0]||"";
      const dominantMeta=TAG_META[dominantTag]||{color:t.ac,bg:t.ac+"18"};
      return<div style={{display:"flex",flexDirection:"column",height:"100%"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"flex-start",marginBottom:8,flexShrink:0}}>
          <div>
            <div style={{fontSize:15,fontWeight:700,color:t.tx}}>Diagnóstico</div>
            <div style={{fontSize:10,color:t.t3,marginTop:1}}>{RANGE_LABELS[range]||range} · {items.length} registros</div>
          </div>
          <div style={{display:"flex",gap:4,flexWrap:"wrap",justifyContent:"flex-end",maxWidth:"55%"}}>
            {Object.entries(tagCount).sort((a,b)=>b[1]-a[1]).map(([tag,cnt])=>{
              const m=TAG_META[tag]||{color:t.ac,bg:t.ac+"18"};
              return<div key={tag}style={{display:"flex",alignItems:"center",gap:3,background:m.bg,border:"1px solid "+m.color+"40",borderRadius:5,padding:"2px 6px"}}>
                <div style={{width:5,height:5,borderRadius:"50%",background:m.color,flexShrink:0}}/>
                <span style={{fontSize:8,fontWeight:700,color:m.color,textTransform:"uppercase",letterSpacing:0.4,whiteSpace:"nowrap"}}>{tag}</span>
                <span style={{fontSize:8,color:t.t3}}>·{cnt}</span>
              </div>;
            })}
          </div>
        </div>
        {dominantTag&&<div style={{background:dominantMeta.bg,border:"1px solid "+dominantMeta.color+"30",borderRadius:8,padding:"7px 10px",marginBottom:8,flexShrink:0}}>
          <div style={{fontSize:9,fontWeight:700,color:dominantMeta.color,textTransform:"uppercase",letterSpacing:0.5,marginBottom:3}}>Táctica recomendada</div>
          <div style={{fontSize:10,color:t.tx,lineHeight:1.4}}>{items.find(x=>x.tag===dominantTag)?.tactic||""}</div>
        </div>}
        <div style={{display:"grid",gridTemplateColumns:"1fr 68px 52px 42px 60px 90px",gap:4,padding:"4px 6px",background:t.bs,borderRadius:5,marginBottom:3,flexShrink:0}}>
          {["Artículo","Cadena","Inv","Días","SO 8s","Etiqueta"].map(h=><div key={h}style={{fontSize:8,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.4,textAlign:(h==="Artículo"||h==="Cadena"||h==="Etiqueta")?"left":"right"}}>{h}</div>)}
        </div>
        <div style={{flex:1,overflowY:"auto",minHeight:0}}>
          {items.map((item,i)=>{
            const m=TAG_META[item.tag]||{color:t.ac,bg:t.ac+"18"};
            const trendColor=item.so_trend==="bajando"?"#EF4444":item.so_trend==="cero"?"#6B7280":"#10B981";
            return<div key={i}style={{display:"grid",gridTemplateColumns:"1fr 68px 52px 42px 60px 90px",gap:4,padding:"4px 6px",borderBottom:"1px solid "+t.bd+"33",alignItems:"center"}}>
              <div style={{overflow:"hidden",minWidth:0}}>
                <div style={{overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",fontSize:10,color:t.tx}}>{item.name}</div>
              </div>
              <div style={{fontSize:9,color:t.t2,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{item.client||"—"}</div>
              <div style={{fontSize:9,color:t.t3,textAlign:"right"}}>{FN(item.inv)}</div>
              <div style={{fontSize:9,fontWeight:700,color:t.ac,textAlign:"right"}}>{item.dias}d</div>
              <div style={{display:"flex",justifyContent:"flex-end",alignItems:"center"}}><Sparkline data={item.so_weekly||[]} color={trendColor}/></div>
              <div style={{display:"flex",alignItems:"center",gap:3,overflow:"hidden"}}>
                <div style={{width:4,height:4,borderRadius:"50%",background:m.color,flexShrink:0}}/>
                <span style={{fontSize:7.5,fontWeight:700,color:m.color,textTransform:"uppercase",letterSpacing:0.3,whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis"}}>{item.tag}</span>
              </div>
            </div>;
          })}
        </div>
      </div>;
    }

    // ─────────────────────────────────────────
    // INVENTARIOS — Gráfico de distribución 3 anillos (Cat → Marca → Cadena)
    // ─────────────────────────────────────────
    function InvCP({data,f,sf,t,metricLabel="UNIDADES"}){
      const[hov,setHov]=useState(null);
      const[tp,stp]=useState(null);
      /* Agrupa y computa relaciones entre los 3 niveles */
      const{rings,rel}=useMemo(()=>{
        const cm={},mm={},ca={};
        const mc={},cc={};
        const deepest=f.Cadena?{fk:"Cadena",val:f.Cadena}:f.Marca?{fk:"Marca",val:f.Marca}:f.Cat?{fk:"Cat",val:f.Cat}:null;
        const fd=deepest?data.filter(r=>{if(deepest.fk==="Cadena")return r.Cadena===deepest.val;if(deepest.fk==="Marca")return r.Marca===deepest.val;return r.Cat===deepest.val;}):data;
        const PAL_CAT=["#3B82F6","#EC4899","#14B8A6","#F97316","#8B5CF6","#06B6D4","#84CC16","#FBBF24","#E879F9","#F87171"];
        const PAL_MAR=["#60A5FA","#F472B6","#2DD4BF","#FB923C","#A78BFA","#22D3EE","#A3E635","#FDE68A","#F0ABFC","#FCA5A5"];
        const PAL_CAD=["#93C5FD","#FBCFE8","#99F6E4","#FED7AA","#DDD6FE","#BAE6FD","#D9F99D","#FEF08A","#F5D0FE","#FECACA"];
        const gc=(n,pal)=>{let h=0;for(let i=0;i<n.length;i++)h=n.charCodeAt(i)+((h<<5)-h);return pal[Math.abs(h)%pal.length];};
        fd.forEach(r=>{
          const cat=r.Cat||"—",mar=r.Marca||"—",cad=r.Cadena||"—";
          if(!cm[cat])cm[cat]={n:cat,v:0,c:gc(cat,PAL_CAT)};cm[cat].v+=r.FP;
          if(!mm[mar])mm[mar]={n:mar,v:0,c:gc(mar,PAL_MAR)};mm[mar].v+=r.FP;
          if(!ca[cad])ca[cad]={n:cad,v:0,c:gc(cad,PAL_CAD)};ca[cad].v+=r.FP;
          mc[mar]=cat; cc[cad]=mar;
        });
        return{
          rings:{Cat:Object.values(cm).sort((a,b)=>b.v-a.v),Marca:Object.values(mm).sort((a,b)=>b.v-a.v),Cadena:Object.values(ca).sort((a,b)=>b.v-a.v)},
          rel:{mc,cc}
        };
      },[data,f.Cat,f.Marca,f.Cadena]);
      const sz=300,cx=sz/2,cy=sz/2;
      const RINGS=[{fk:"Cat",oR:142,iR:108,lbl:"Categoría"},{fk:"Marca",oR:100,iR:66,lbl:"Marca"},{fk:"Cadena",oR:56,iR:22,lbl:"Cadena"}];
      const tot=useMemo(()=>data.filter(r=>{if(f.Cat&&r.Cat!==f.Cat)return false;if(f.Marca&&r.Marca!==f.Marca)return false;if(f.Cadena&&r.Cadena!==f.Cadena)return false;return true;}).reduce((s,r)=>s+r.FP,0),[data,f.Cat,f.Marca,f.Cadena]);
      const applySelection=(fk,val)=>{
        const same=f[fk]===val;
        if(same){sf({Cat:null,Marca:null,Cadena:null});return;}
        if(fk==="Cat")sf({Cat:val,Marca:null,Cadena:null});
        else if(fk==="Marca")sf({Cat:rings.Cat.find(c=>c.n===rel.mc[val])?rel.mc[val]:f.Cat,Marca:val,Cadena:null});
        else sf({Cat:rings.Cat.find(c=>c.n===rel.mc[rel.cc[val]])?rel.mc[rel.cc[val]]:f.Cat,Marca:rel.cc[val]||f.Marca,Cadena:val});
      };
      const getOp=(fk,n)=>{
        const av=f[fk];if(av!==null&&av!==undefined)return av===n?1:0.12;
        if(!hov)return 1;
        if(hov.fk===fk)return hov.n===n?1:0.25;
        if(hov.fk==="Cat"&&fk==="Marca")return rel.mc[n]===hov.n?1:0.2;
        if(hov.fk==="Cat"&&fk==="Cadena")return rel.mc[rel.cc[n]]===hov.n?1:0.2;
        if(hov.fk==="Marca"&&fk==="Cat")return rel.mc[hov.n]===n?1:0.5;
        if(hov.fk==="Marca"&&fk==="Cadena")return rel.cc[n]===hov.n?1:0.2;
        if(hov.fk==="Cadena"&&fk==="Marca")return rel.cc[hov.n]===n?1:0.5;
        if(hov.fk==="Cadena"&&fk==="Cat")return rel.mc[rel.cc[hov.n]]===n?1:0.5;
        return 1;
      };
      const drawRing=(fk,oR,iR,ri)=>{
        const items=[...(rings[fk]||[])].sort((a,b)=>b.v-a.v);const tot2=items.reduce((s,x)=>s+x.v,0);if(!tot2)return null;
        const solo=items.length===1;const n2=items.length;const INVHI=[[255,138,31],[220,95,20],[185,68,12]];const INVLO=[[110,40,5],[90,30,3],[72,22,2]];const hi2=INVHI[ri]||INVHI[0],lo2=INVLO[ri]||INVLO[0];const monoPal2=Array.from({length:n2},(_,i)=>{const tt=n2===1?0:i/(n2-1);return"rgb("+Math.round(hi2[0]+(lo2[0]-hi2[0])*tt)+","+Math.round(hi2[1]+(lo2[1]-hi2[1])*tt)+","+Math.round(hi2[2]+(lo2[2]-hi2[2])*tt)+")";});let cm2=-Math.PI/2;
        return items.map((x,i)=>{
          const a=(x.v/tot2)*Math.PI*2;const s=cm2;cm2+=a;const e=cm2;const la=a>Math.PI?1:0;
          const isAct=!solo&&f[fk]===x.n;const eR=isAct?oR+5:oR;const op=solo?1:getOp(fk,x.n);
          return<path key={fk+i}
            d={"M"+(cx+eR*Math.cos(s))+","+(cy+eR*Math.sin(s))+" A"+eR+","+eR+" 0 "+la+" 1 "+(cx+eR*Math.cos(e))+","+(cy+eR*Math.sin(e))+" L"+(cx+iR*Math.cos(e))+","+(cy+iR*Math.sin(e))+" A"+iR+","+iR+" 0 "+la+" 0 "+(cx+iR*Math.cos(s))+","+(cy+iR*Math.sin(s))+" Z"}
            fill={monoPal2[i]} opacity={op}
            stroke={isAct?"rgba(255,255,255,0.9)":"none"} strokeWidth={isAct?1.5:0}
            style={{cursor:solo?"default":"pointer",transition:"opacity 0.15s"}}
            onClick={()=>{if(!solo)applySelection(fk,x.n);}}
            onMouseEnter={ev=>{if(!solo){setHov({fk,n:x.n});stp({x:ev.clientX,y:ev.clientY,n:x.n,v:x.v,pct:(x.v/tot2*100).toFixed(1),lbl:RINGS.find(r=>r.fk===fk)?.lbl||fk});}}}
            onMouseMove={ev=>{if(!solo)stp(p=>p?{...p,x:ev.clientX,y:ev.clientY}:null);}}
            onMouseLeave={()=>{if(!solo){setHov(null);stp(null);}}}
          />;
        });
      };
      const activeLabel=f.Cadena||f.Marca||f.Cat||null;
      return<div>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:4}}>
          <div style={{fontSize:16,fontWeight:700,color:t.tx}}>Marcas &amp; Categorías</div>
          {activeLabel&&<button onClick={()=>sf({Cat:null,Marca:null,Cadena:null})}style={{fontSize:10,fontWeight:700,color:t.ac,background:t.ac+"12",border:"1px solid "+t.ac+"40",borderRadius:7,padding:"3px 10px",cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>✕ Limpiar filtro</button>}
        </div>
        <div style={{fontSize:11,color:t.t2,marginBottom:12}}>3 niveles · Click para filtrar · Sin período</div>
        <div style={{display:"flex",alignItems:"center",gap:18,flexWrap:"wrap"}}>
          <div style={{position:"relative",flexShrink:0}}>
            <svg width={sz}height={sz}viewBox={"0 0 "+sz+" "+sz}style={{overflow:"visible"}}>
              {RINGS.map(({fk,oR,iR},ri)=>drawRing(fk,oR,iR,ri))}
              <text x={cx}y={cy-7}textAnchor="middle"fontSize={13}fontWeight={800}fill={t.tx}pointerEvents="none">{FN(Math.round(tot))}</text>
            </svg>
            {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><span style={{fontSize:9,opacity:0.65}}>{tp.lbl}</span><br/><b>{tp.n}</b><br/>{metricLabel}: {FN(Math.round(tp.v))}<br/>{tp.pct}%</>}/>}
          </div>
          <div style={{flex:1,minWidth:120}}>
            {RINGS.map(({fk,lbl},ri)=>{
              const rawLeg=rings[fk]||[];const sitems=[...rawLeg].sort((a,b)=>b.v-a.v);const tot2=sitems.reduce((s,x)=>s+x.v,0)||1;
              const INVHI2=[[255,138,31],[220,95,20],[185,68,12]];const INVLO2=[[110,40,5],[90,30,3],[72,22,2]];
              const hi2=INVHI2[ri]||INVHI2[0],lo2=INVLO2[ri]||INVLO2[0];
              const n2=sitems.length;const legPal=Array.from({length:n2},(_,i)=>{const tt=n2===1?0:i/(n2-1);return"rgb("+Math.round(hi2[0]+(lo2[0]-hi2[0])*tt)+","+Math.round(hi2[1]+(lo2[1]-hi2[1])*tt)+","+Math.round(hi2[2]+(lo2[2]-hi2[2])*tt)+")";});
              const top=sitems.slice(0,4);
              return<div key={fk}style={{marginBottom:10}}>
                <div style={{fontSize:9,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.5,marginBottom:4}}>{lbl}</div>
                {top.map((x,i)=><div key={i}style={{display:"flex",alignItems:"center",gap:6,marginBottom:3,cursor:"pointer",opacity:f[fk]&&f[fk]!==x.n?0.35:1}}onClick={()=>applySelection(fk,x.n)}>
                  <div style={{width:8,height:8,borderRadius:2,background:legPal[i],flexShrink:0}}/>
                  <div style={{fontSize:10,color:f[fk]===x.n?t.ac:t.tx,flex:1,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{x.n}</div>
                  <div style={{fontSize:9,color:t.t3,fontWeight:600,flexShrink:0}}>{(x.v/tot2*100).toFixed(0)}%</div>
                </div>)}
                {sitems.length>4&&<div style={{fontSize:9,color:t.t3,marginTop:2}}>+{sitems.length-4} más</div>}
              </div>;
            })}
          </div>
        </div>
      </div>;
    }

    function InventarioSection({t,cdStyle,apiAgg,loading,error,onRetry,noOl=false}){
      const[selRange,setSelRange]=useState(null);
      const cpData=useMemo(()=>apiAgg?.products_flat||[],[apiAgg]);
      const[fCp,setFCp]=useState({Cat:null,Marca:null,Cadena:null});
      const isTab=window.innerWidth<=1024;
      if(loading)return<div style={{display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",gap:16,padding:80}}><div style={{width:40,height:40,border:"4px solid rgba(200,169,110,0.18)",borderTop:"4px solid #c8a96e",borderRadius:"50%",animation:"spin 1s linear infinite"}}/><div style={{color:t.t2,fontSize:13,fontWeight:300,letterSpacing:"0.06em"}}>Cargando Inventarios...</div></div>;
      if(error)return<div style={{...cdStyle,textAlign:"center",padding:60}}><div style={{marginBottom:12,color:"#F59E0B"}}><svg width="40"height="40"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="1.5"strokeLinecap="round"strokeLinejoin="round"><path d="M10.29 3.86L1.82 18a2 2 0 001.71 3h16.94a2 2 0 001.71-3L13.71 3.86a2 2 0 00-3.42 0z"/><line x1="12"y1="9"x2="12"y2="13"/><line x1="12"y1="17"x2="12.01"y2="17"/></svg></div><div style={{color:"#f87171",fontSize:13,fontWeight:300,marginBottom:8}}>{error}</div><button onClick={onRetry}style={{background:"rgba(200,169,110,0.1)",color:"#c8a96e",border:"1px solid rgba(200,169,110,0.25)",borderRadius:10,padding:"8px 20px",fontSize:12,fontWeight:400,cursor:"pointer",letterSpacing:"0.06em"}}>Reintentar</button></div>;
      return<>
        <InvKR kpis={apiAgg?.kpis}t={t}cdStyle={cdStyle}/>
        {/* Termómetro (ancho completo) */}
        <FullscreenWrapper t={t}cdStyle={cdStyle}xStyle={{overflow:"hidden",display:"flex",flexDirection:"column",boxSizing:"border-box",marginBottom:18}}>
          <InvTh data={apiAgg?.termometro} prods={apiAgg?.termometro_products} t={t} onSelect={r=>{setSelRange(r);}}/>
        </FullscreenWrapper>
        {isTab
          ?<div style={{display:"grid",gridTemplateColumns:"1fr 2fr 3fr",gap:18,marginBottom:18,alignItems:"start"}}>
              <FullscreenWrapper t={t}cdStyle={cdStyle}><InvCP data={cpData} f={fCp} sf={setFCp} t={t} metricLabel="UNIDADES"/></FullscreenWrapper>
              <FullscreenWrapper t={t}cdStyle={cdStyle}><InvTop top={apiAgg?.top_products}bottom={apiAgg?.bottom_products}t={t}/></FullscreenWrapper>
              <FullscreenWrapper t={t}cdStyle={cdStyle}xStyle={{height:480,overflow:"hidden",display:"flex",flexDirection:"column",boxSizing:"border-box"}}><InvTactics tactics={apiAgg?.tactics} range={selRange} allProds={apiAgg?.termometro_products} t={t}/></FullscreenWrapper>
            </div>
          :<>
              <FullscreenWrapper t={t}cdStyle={cdStyle}xStyle={{overflow:"hidden",display:"flex",flexDirection:"column",boxSizing:"border-box",marginBottom:18}}><InvTactics tactics={apiAgg?.tactics} range={selRange} allProds={apiAgg?.termometro_products} t={t}/></FullscreenWrapper>
              <div style={{display:"grid",gridTemplateColumns:"1fr 2fr",gap:18,marginBottom:18}}>
                <FullscreenWrapper t={t}cdStyle={cdStyle}><InvCP data={cpData} f={fCp} sf={setFCp} t={t} metricLabel="UNIDADES"/></FullscreenWrapper>
                <FullscreenWrapper t={t}cdStyle={cdStyle}><InvTop top={apiAgg?.top_products}bottom={apiAgg?.bottom_products}t={t}/></FullscreenWrapper>
              </div>
            </>
        }
      </>;
    }

    function Pa({d,dCust,f,sf,t,isCurrency=true,metricLabel="FULLPRICE",noOl=false}){const fmt=isCurrency===false?FN:F$;
      const[vw,svw]=useState("prod");
      const[tp,stp]=useState(null);
      const[hovIdx,sHovIdx]=useState(null);
      const paUid=React.useId();
      const gPaD=`paD-${paUid}`,gPaH=`paH-${paUid}`;
      const frozenRef=useRef(null);
      const selFk=vw==="prod"?"Item":"Card";
      const selVal=f[selFk]||null;
      useEffect(()=>{if(!selVal)frozenRef.current=null;},[selVal]);
      const items=useMemo(()=>{
        const src=vw==="prod"?d:(dCust||d);
        const m={};
        src.forEach(r=>{
          const k=vw==="prod"?r.ItemName:(r.Card||r.CardCode);
          const dn=vw==="prod"?r.ItemName:(r.CardFName||r.Card);
          if(!m[k])m[k]={n:dn,fp:0,k};
          m[k].fp+=r.FP;
        });
        let arr=Object.values(m).sort((a,b)=>b.fp-a.fp);
        if(noOl&&arr.length>=4){const vs=arr.map(x=>x.fp).sort((a,b)=>a-b);const q1=vs[Math.floor(vs.length*0.25)]||0;const q3=vs[Math.floor(vs.length*0.75)]||0;arr=arr.filter(x=>x.fp<=q3+1.5*(q3-q1));}
        return arr;
      },[d,dCust,vw,noOl]);
      const W=540,H=147,P={t:22,r:30,b:29,l:42},iW=W-P.l-P.r,iH=H-P.t-P.b;
      const tot=items.reduce((s,x)=>s+x.fp,0)||1;
      const MAX=20;
      const dispSrc=(frozenRef.current&&selVal)?frozenRef.current:items;
      const disp=dispSrc.slice(0,MAX);
      let cum=0;
      const data=disp.map(x=>{cum+=x.fp;return{...x,pct:(x.fp/tot)*100,cum:(cum/tot)*100};});
      const cutIdx=data.findIndex(x=>x.cum>=80);
      // 80% cutoff calculado sobre TODOS los items (no solo los 20 mostrados)
      let cumAll=0,cutAll=items.length;
      for(let i=0;i<items.length;i++){cumAll+=items[i].fp;if(cumAll/tot*100>=80){cutAll=i+1;break;}}
      const fp80=items.slice(0,cutAll).reduce((s,x)=>s+x.fp,0);
      const entity=vw==="prod"?"producto":"cliente";
      const entityP=vw==="prod"?"productos":"clientes";
      const paNar=items.length
        ?`Top ${cutAll} ${cutAll===1?entity:entityP} generan el 80% del ${metricLabel} (${fmt(fp80)} de ${fmt(tot)}). Los ${items.length-cutAll} ${entityP} restantes concentran solo ${fmt(tot-fp80)}. ${items[0]?`${vw==="prod"?"Producto":"Cliente"} estrella: ${items[0].n} con ${fmt(items[0].fp)} (${(items[0].fp/tot*100).toFixed(1)}%).`:""}`
        :"Sin datos";
      const narIdx=paNar.indexOf('. ');const nar1=narIdx>=0?paNar.slice(0,narIdx+1):paNar;const nar2=narIdx>=0?paNar.slice(narIdx+2):'';
      const n=data.length||1;
      const bW=iW/n;
      const xC=i=>P.l+i*bW+bW/2;
      const mxFP=data[0]?.fp||1;
      const sortV=[...data.map(x=>x.fp)].sort((a,b)=>a-b);
      const p75=sortV[Math.floor(sortV.length*0.75)]||mxFP;
      const hasOutlier=data.length>=3&&mxFP>p75*4;
      const capFP=hasOutlier?p75*3:mxFP;
      const yS=v=>P.t+iH-(Math.min(v,capFP)/capFP)*iH;
      const yP=p=>P.t+iH-(p/100)*iH;
      const curvePath=data.map((x,i)=>(i===0?"M":"L")+xC(i)+","+yP(x.cum)).join(" ");
      const tabs=[{id:"prod",label:"Productos"},{id:"card",label:"Clientes"}];
      return<div style={{position:"relative"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
          <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Análisis 80/20</div><div style={{fontSize:11,color:t.t2}}>Concentración de {metricLabel} · {items.length} {entityP}</div></div>
          <div style={{display:"flex",gap:6,alignItems:"center"}}>
            <div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>
              {tabs.map(tb=><button key={tb.id}onClick={()=>svw(tb.id)}style={{padding:"5px 12px",fontSize:11,fontWeight:vw===tb.id?700:500,background:vw===tb.id?t.ac:"transparent",color:vw===tb.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{tb.label}</button>)}
            </div>
            <DlBtn getData={()=>{let c=0;return items.map((x,i)=>{c+=x.fp;return{Rank:i+1,Nombre:x.n,FP:x.fp,"%_Indiv":+(x.fp/tot*100).toFixed(2),"%_Acum":+(c/tot*100).toFixed(2)};});}} name="pareto-8020" t={t}/>
          </div>
        </div>
        {!data.length?<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div>:
        <svg width="100%"viewBox={"0 0 "+W+" "+H}>
          <defs><linearGradient id={gPaD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gPaH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
          {cutAll>0&&<text x={P.l}y={P.t-10}fontSize={11}fill={t.ac}fontWeight={700}>Top {cutAll} {cutAll===1?entity:entityP} = 80% del {metricLabel}</text>}
          <line x1={P.l}x2={W-P.r}y1={yP(80)}y2={yP(80)}stroke={t.ne}strokeWidth={0.8}strokeDasharray="5,3"opacity={0.7}/>
          <text x={W-P.r+4}y={yP(80)+4}fontSize={11}fill={t.ne}fontWeight={700}>80%</text>
          {[20,40,60,100].map(p=><text key={p}x={W-P.r+4}y={yP(p)+4}fontSize={10}fill={t.t3}fontWeight={600}>{p}%</text>)}
          {hasOutlier&&<text x={W-P.r}y={P.t+8}textAnchor="end"fontSize={10}fill={t.t2}opacity={0.8}>⚡ escala ajustada</text>}
          {data.map((x,i)=>{const bx=P.l+i*bW+1;const bw=Math.max(bW-2,1);const isSelected=selVal?((vw==="prod"?x.n:x.k)===selVal):false;const isAbove80=cutIdx<0||i<=cutIdx;const isHot=selVal?isSelected:(hovIdx!==null?hovIdx===i:i===0);const dimOp=selVal&&!isSelected?0.3:1;const isCapped=x.fp>capFP;const by=yS(x.fp);const bh=P.t+iH-by;const rxv=Math.min(3,bw/2,bh/2);const showVal=i===0||(selVal&&isSelected);return<g key={i}opacity={dimOp}><rect x={bx}y={by}width={bw}height={bh}rx={rxv}ry={rxv}fill={isHot?`url(#${gPaH})`:`url(#${gPaD})`}/>{isCapped&&<><rect x={bx}y={by+2}width={bw}height={3}fill="white"opacity={0.45}/><rect x={bx}y={by+6}width={bw}height={2}fill="white"opacity={0.3}/></>}{showVal&&bh>12&&<text x={bx+bw/2}y={by-4}textAnchor="middle"fontSize={10}fill={t.tx}fontWeight={700}>{fmt(x.fp)}</text>}<rect x={bx}y={P.t}width={bw}height={iH}fill="transparent"style={{cursor:"pointer"}}onMouseEnter={e=>{sHovIdx(i);stp({x:e.clientX,y:e.clientY,item:x,rank:i+1,capped:isCapped});}}onMouseLeave={()=>{sHovIdx(null);stp(null);}}onClick={()=>{const val=vw==="prod"?x.n:x.k;if(f[selFk]===val){frozenRef.current=null;sf(p=>({...p,[selFk]:null}));}else{frozenRef.current=[...items];sf(p=>({...p,[selFk]:val}));}}}/></g>;})}
          <path d={curvePath}fill="none"stroke={t.fa}strokeWidth={2}strokeLinecap="round"/>
          {data.map((x,i)=><circle key={i}cx={xC(i)}cy={yP(x.cum)}r={2.5}fill={t.fa}/>)}
          {data.map((x,i)=>i%Math.ceil(n/8)===0&&<text key={i}x={xC(i)}y={H-4}fontSize={10}fontWeight={600}textAnchor="middle"fill={t.t3}>{i+1}</text>)}
        </svg>}
        <div style={{marginTop:10,padding:"10px 12px",borderRadius:10,background:t.nb,border:"1px solid "+t.bd,fontSize:11,color:t.t2,lineHeight:1.7}}>{nar1}{nar2&&<><br/>{nar2}</>}</div>
        {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>#{tp.rank} {tp.item.n}</b>{tp.capped&&<span style={{color:t.t3,fontSize:9}}> ↑</span>}<br/>{metricLabel}:{fmt(tp.item.fp)}<br/>{tp.item.pct.toFixed(1)}% indiv. · {tp.item.cum.toFixed(1)}% acum.</>}/>}
      </div>;
    }

    function Dn({d,sz,t,lb,fk,f,sf}){const[tp,stp]=useState(null);const[h,sh]=useState(null);const tot=d.reduce((s,x)=>s+x.v,0);if(!tot)return<div style={{textAlign:"center",color:t.t3,padding:20}}>Sin datos</div>;const r=sz/2,ir=r*0.58,cx=r,cy=r;let cm=-PI/2;const sl=d.map((x,i)=>{const a=(x.v/tot)*PI*2;const s=cm;cm+=a;const e=cm;const la=a>PI?1:0;const oR=h===i?r+4:r;const iA=f[fk]===x.n;return{...x,i,iA,p:"M"+(cx+oR*Math.cos(s))+","+(cy+oR*Math.sin(s))+" A"+oR+","+oR+" 0 "+la+" 1 "+(cx+oR*Math.cos(e))+","+(cy+oR*Math.sin(e))+" L"+(cx+ir*Math.cos(e))+","+(cy+ir*Math.sin(e))+" A"+ir+","+ir+" 0 "+la+" 0 "+(cx+ir*Math.cos(s))+","+(cy+ir*Math.sin(s))+" Z"};});return<div style={{display:"flex",flexDirection:"column",alignItems:"center",position:"relative"}}><div style={{fontSize:12,fontWeight:700,color:t.tx,marginBottom:4}}>{lb}</div><svg width={sz+10}height={sz+10}viewBox={"-5 -5 "+(sz+10)+" "+(sz+10)}>{sl.map(s=><path key={s.i}d={s.p}fill={s.c}opacity={1}stroke={s.iA?t.tx:"none"}strokeWidth={s.iA?2:0}style={{cursor:"pointer"}}onClick={()=>sf(p=>({...p,[fk]:p[fk]===s.n?null:s.n}))}onMouseEnter={e=>{sh(s.i);stp({x:e.clientX,y:e.clientY,s});}}onMouseMove={e=>stp(p=>p?{...p,x:e.clientX,y:e.clientY}:null)}onMouseLeave={()=>{sh(null);stp(null);}}/>)}<text x={cx}y={cy-3}textAnchor="middle"fontSize={13}fontWeight={800}fill={t.tx}>{F$(tot)}</text><text x={cx}y={cy+11}textAnchor="middle"fontSize={8}fill={t.t3}>FULLPRICE</text></svg>{tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.s.n}</b><br/>FP:{F$(tp.s.v)}<br/>Ped:{tp.s.pd}<br/>{((tp.s.v/tot)*100).toFixed(1)}%</>}/>}</div>;}

    function Narrative({d,f,t}){
      const lines=React.useMemo(()=>{
        if(!d.length)return[{s:"Sin datos disponibles.",dim:true}];
        const tot=d.reduce((s,r)=>s+r.FP,0);
        if(!tot)return[{s:"Sin datos disponibles.",dim:true}];
        const p=(v,b)=>b?((v/b)*100).toFixed(1):"0.0";
        const Fm=v=>"$"+(v/1000000).toFixed(2)+"M";
        const ag=(arr,key)=>{const m={};arr.forEach(r=>{if(r[key]){m[r[key]]=(m[r[key]]||0)+r.FP;}});return Object.entries(m).sort((a,b)=>b[1]-a[1]);};
        const top3=(ents,base)=>ents.slice(0,3).map(([k,v])=>k+" ("+p(v,base)+"%)").join(" · ");
        const fd=d.filter(r=>{
          if(f.Marca&&r.Marca!==f.Marca)return false;
          if(f.Submarca&&r.Submarca!==f.Submarca)return false;
          if(f.Cat&&r.Cat!==f.Cat)return false;
          if(f.Sub&&r.Sub!==f.Sub)return false;
          return true;
        });
        const fp=fd.reduce((s,r)=>s+r.FP,0);
        const fmarca=f.Marca?d.filter(r=>r.Marca===f.Marca).reduce((s,r)=>s+r.FP,0):0;
        const fcat=f.Cat?d.filter(r=>r.Cat===f.Cat).reduce((s,r)=>s+r.FP,0):0;
        const fsmarca=(f.Marca&&f.Submarca)?d.filter(r=>r.Marca===f.Marca&&r.Submarca===f.Submarca).reduce((s,r)=>s+r.FP,0):0;
        if(f.Marca&&f.Submarca&&f.Cat&&f.Sub){
          return[
            {b:f.Marca+" › "+f.Submarca+" › "+f.Cat+" › "+f.Sub},
            {s:"Facturación: "+Fm(fp)+" · "+p(fp,tot)+"% del total · "+p(fp,fmarca)+"% de la marca"},
            {s:"Todos los filtros activos — detalle máximo.",dim:true},
          ];
        }
        if(f.Marca&&f.Submarca&&f.Cat&&!f.Sub){
          const subs=ag(fd,"Sub");
          return[
            {b:f.Marca+" › "+f.Submarca+" › "+f.Cat},
            {s:"Facturación: "+Fm(fp)+" · "+p(fp,tot)+"% del total · "+p(fp,fsmarca)+"% de la submarca"},
            subs.length?{s:"Subcategorías activas: "+top3(subs,fp)}:{s:"Sin subcategorías.",dim:true},
          ];
        }
        if(f.Marca&&f.Submarca&&!f.Cat){
          const cats=ag(fd,"Cat");const subs=ag(fd,"Sub");
          return[
            {b:f.Marca+" › "+f.Submarca},
            {s:"Facturación: "+Fm(fp)+" · "+p(fp,tot)+"% del total · "+p(fp,fmarca)+"% de la marca"},
            cats.length?{s:"Categorías: "+top3(cats,fp)}:{},
            subs.length?{s:"Subcategorías: "+top3(subs,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        if(f.Marca&&!f.Submarca&&f.Cat){
          const smarcas=ag(fd,"Submarca");const subs=ag(fd,"Sub");
          return[
            {b:"Intersección: "+f.Marca+" × "+f.Cat},
            {s:"Facturación: "+Fm(fp)+" · "+p(fp,fmarca)+"% de la marca · "+p(fp,fcat)+"% de la categoría"},
            smarcas.length?{s:"Submarcas: "+top3(smarcas,fp)}:{},
            subs.length?{s:"Subcategorías: "+top3(subs,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        if(f.Marca&&!f.Submarca&&!f.Cat&&!f.Sub){
          const smarcas=ag(fd,"Submarca");const cats=ag(fd,"Cat");
          return[
            {b:"Marca: "+f.Marca},
            {s:"Aporta "+p(fp,tot)+"% del total ("+Fm(fp)+") · "+smarcas.length+" submarcas · "+cats.length+" categorías"},
            smarcas.length?{s:"Submarcas: "+top3(smarcas,fp)}:{},
            cats.length?{s:"Categorías: "+top3(cats,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        if(!f.Marca&&f.Cat&&f.Sub){
          const marcas=ag(fd,"Marca");const smarcas=ag(fd,"Submarca");
          return[
            {b:f.Cat+" › "+f.Sub},
            {s:"Facturación: "+Fm(fp)+" · "+p(fp,tot)+"% del total · "+p(fp,fcat)+"% de la categoría"},
            marcas.length?{s:"Marcas: "+top3(marcas,fp)}:{},
            smarcas.length?{s:"Submarcas: "+top3(smarcas,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        if(!f.Marca&&f.Cat&&!f.Sub){
          const subs=ag(fd,"Sub");const marcas=ag(fd,"Marca");
          return[
            {b:"Categoría: "+f.Cat},
            {s:"Aporta "+p(fp,tot)+"% del total ("+Fm(fp)+") · "+subs.length+" subcategorías · "+marcas.length+" marcas"},
            subs.length?{s:"Subcategorías: "+top3(subs,fp)}:{},
            marcas.length?{s:"Marcas: "+top3(marcas,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        if(!f.Marca&&!f.Cat&&f.Sub){
          const marcas=ag(fd,"Marca");const cats=ag(fd,"Cat");
          return[
            {b:"Subcategoría: "+f.Sub},
            {s:"Facturación: "+Fm(fp)+" ("+p(fp,tot)+"% del total)"},
            cats.length?{s:"Categoría padre: "+cats[0][0]}:{},
            marcas.length?{s:"Marcas: "+top3(marcas,fp)}:{},
          ].filter(l=>l.b||l.s);
        }
        const marcas=ag(d,"Marca");const cats=ag(d,"Cat");
        return[
          {b:"Resumen general · "+marcas.length+" marcas · "+cats.length+" categorías"},
          marcas.length?{s:"Marcas líderes: "+top3(marcas,tot)}:{},
          cats.length?{s:"Categorías líderes: "+top3(cats,tot)}:{},
          {s:"Total facturado: "+Fm(tot)},
        ].filter(l=>l.b||l.s);
      },[d,f]);
      return(
        <div style={{padding:"10px 12px",borderRadius:10,background:t.nb,border:"1px solid "+t.bd,fontSize:11,color:t.t2,lineHeight:1.8}}>
          <div style={{fontSize:10,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.5,marginBottom:5}}>Narrativa</div>
          {lines.map((l,i)=>l.b?<div key={i} style={{fontWeight:700,color:t.tx,marginBottom:1}}>{l.b}</div>:l.s?<div key={i} style={{color:l.dim?t.t3:t.t2}}>{l.s}</div>:null)}
        </div>
      );
    }

    function CP({d,f,sf,t,gran,tiCurKey,isCurrency=true,metricLabel="FULLPRICE"}){const fmt=isCurrency===false?FN:F$;
      const[tp,stp]=useState(null);
      const[hov,shov]=useState(null);
      const frozenRef=useRef(null);
      const cpActive=f.Cat!==null||f.Sub!==null||f.Marca!==null||f.Submarca!==null;
      const srcD=frozenRef.current||d;
      useEffect(()=>{if(!cpActive&&frozenRef.current)frozenRef.current=null;},[d]);
      const MCA_PAL=["#3B82F6","#EC4899","#14B8A6","#F97316","#8B5CF6","#06B6D4","#84CC16","#E879F9"];
      const SMA_PAL=["#60A5FA","#F472B6","#2DD4BF","#FB923C","#A78BFA","#22D3EE","#A3E635","#F0ABFC"];
      const gc=(n,map,pal)=>{if(map&&map[n])return map[n];let h=0;for(let i=0;i<n.length;i++)h=n.charCodeAt(i)+((h<<5)-h);return pal[Math.abs(h)%pal.length];};

      const { rd, rel } = useMemo(() => {
        const cm = {}, sm = {}, mm = {}, smm = {};
        const sC = {}, mCa = {}, mSu = {}, sCa = {}, sSu = {}, sMa = {};
        const deepest=f.Submarca?{fk:"Submarca",val:f.Submarca}:f.Marca?{fk:"Marca",val:f.Marca}:f.Sub?{fk:"Sub",val:f.Sub}:f.Cat?{fk:"Cat",val:f.Cat}:null;
        const fd=srcD.filter(r=>{
          if(!deepest)return true;
          if(deepest.fk==="Submarca")return r.Submarca===deepest.val;
          if(deepest.fk==="Marca")return r.Marca===deepest.val;
          if(deepest.fk==="Sub")return r.Sub===deepest.val;
          if(deepest.fk==="Cat")return r.Cat===deepest.val;
          return true;
        });
        fd.forEach(r => {
          const cat = r.Cat || "—";
          const sub = r.Sub || "—";
          const mar = r.Marca || "—";
          const smar = r.Submarca || "—";

          if (!cm[cat]) cm[cat] = { n: cat, v: 0, c: gc(cat, CC, CH_COLORS) };
          cm[cat].v += r.FP;

          if (!sm[sub]) sm[sub] = { n: sub, v: 0, c: gc(sub, SC, CH_COLORS) };
          sm[sub].v += r.FP;

          if (!mm[mar]) mm[mar] = { n: mar, v: 0, c: gc(mar, null, MCA_PAL) };
          mm[mar].v += r.FP;

          if (!smm[smar]) smm[smar] = { n: smar, v: 0, c: gc(smar, null, SMA_PAL) };
          smm[smar].v += r.FP;

          sC[sub] = cat;
          mCa[mar] = cat;
          mSu[mar] = sub;
          sCa[smar] = cat;
          sSu[smar] = sub;
          sMa[smar] = mar;
        });

        return {
          rd: {
            Cat: Object.values(cm).sort((a,b)=>b.v-a.v),
            Sub: Object.values(sm).sort((a,b)=>b.v-a.v),
            Marca: Object.values(mm).sort((a,b)=>b.v-a.v),
            Submarca: Object.values(smm).sort((a,b)=>b.v-a.v),
          },
          rel: { sC, mCa, mSu, sCa, sSu, sMa }
        };

      }, [srcD, f.Cat, f.Sub, f.Marca, f.Submarca]);


      const sz=360,cx=sz/2,cy=sz/2;
      const GAP = 10;

      const RINGS=[
        {fk:"Cat",        oR:174, iR:138},
        {fk:"Sub",        oR:126, iR:90},
        {fk:"Marca",      oR:74,  iR:40},
        {fk:"Submarca",   oR:24,  iR:6}
      ];

      const applyCpSelection=(fk,val)=>{
        const next={Cat:null,Sub:null,Marca:null,Submarca:null};
        if(fk==="Cat"){
          next.Cat=val;
        }else if(fk==="Sub"){
          next.Cat=rel.sC[val]||null;
          next.Sub=val;
        }else if(fk==="Marca"){
          next.Cat=rel.mCa[val]||null;
          next.Sub=rel.mSu[val]||null;
          next.Marca=val;
        }else if(fk==="Submarca"){
          next.Cat=rel.sCa[val]||null;
          next.Sub=rel.sSu[val]||null;
          next.Marca=rel.sMa[val]||null;
          next.Submarca=val;
        }
        const same=f[fk]===val;
        if(!same)frozenRef.current=[...d];
        sf(p=>same?({...p,Cat:null,Sub:null,Marca:null,Submarca:null}):({...p,...next}));
      };

      const LBL={Marca:"U_Marca",Submarca:"U_Submarca",Cat:"Categoría",Sub:"Subcategoría"};

      const getOp=(fk,n)=>{
        if(f[fk]!==null&&f[fk]!==undefined)return f[fk]===n?1:0.12;
        if(!hov)return 1;
        if(hov.fk===fk)return hov.n===n?1:0.25;
        if(hov.fk==="Marca"){if(fk==="Cat")return rel.mCa[hov.n]===n?1:0.5;if(fk==="Sub")return rel.mSu[hov.n]===n?1:0.5;if(fk==="Submarca")return rel.sMa[n]===hov.n?1:0.2;}
        if(hov.fk==="Submarca"){if(fk==="Marca")return rel.sMa[hov.n]===n?1:0.5;if(fk==="Sub")return rel.sSu[hov.n]===n?1:0.5;if(fk==="Cat")return rel.sCa[hov.n]===n?1:0.5;}
        if(hov.fk==="Cat"){if(fk==="Sub")return rel.sC[n]===hov.n?1:0.2;if(fk==="Marca")return rel.mCa[n]===hov.n?1:0.2;if(fk==="Submarca")return rel.sCa[n]===hov.n?1:0.2;}
        if(hov.fk==="Sub"){if(fk==="Cat")return rel.sC[hov.n]===n?1:0.5;if(fk==="Marca")return rel.mSu[n]===hov.n?1:0.2;if(fk==="Submarca")return rel.sSu[n]===hov.n?1:0.2;}
        return 1;
      };

      const drawRing=(fk,oR,iR,ri)=>{
        const items=rd[fk];const tot=items.reduce((s,x)=>s+x.v,0);if(!tot)return null;
        const solo=items.length===1;
        const n=items.length;
        const CPHI=[[255,138,31],[220,95,20],[185,68,12],[155,50,8]];
        const CPLO=[[110,40,5],[90,30,3],[72,22,2],[58,16,1]];
        const hi=CPHI[ri]||CPHI[0],lo=CPLO[ri]||CPLO[0];
        const monoPal=Array.from({length:n},(_,i)=>{const tt=n===1?0:i/(n-1);return"rgb("+Math.round(hi[0]+(lo[0]-hi[0])*tt)+","+Math.round(hi[1]+(lo[1]-hi[1])*tt)+","+Math.round(hi[2]+(lo[2]-hi[2])*tt)+")";});
        let cm=-PI/2;
        return items.map((x,i)=>{
          const a=(x.v/tot)*PI*2;const s=cm;cm+=a;const e=cm;const la=a>PI?1:0;
          const isAct=!solo&&f[fk]===x.n;const eR=isAct?oR+5:oR;const op=solo?1:getOp(fk,x.n);
          return<path key={fk+i}
            d={"M"+(cx+eR*Math.cos(s))+","+(cy+eR*Math.sin(s))+" A"+eR+","+eR+" 0 "+la+" 1 "+(cx+eR*Math.cos(e))+","+(cy+eR*Math.sin(e))+" L"+(cx+iR*Math.cos(e))+","+(cy+iR*Math.sin(e))+" A"+iR+","+iR+" 0 "+la+" 0 "+(cx+iR*Math.cos(s))+","+(cy+iR*Math.sin(s))+" Z"}
            fill={monoPal[i]} opacity={op} stroke={isAct?"rgba(255,255,255,0.9)":"none"} strokeWidth={isAct?1.5:0}
            style={{cursor:solo?"default":"pointer",transition:"opacity 0.15s"}}
            onClick={()=>{if(!solo)applyCpSelection(fk,x.n);}}

            onMouseEnter={ev=>{if(!solo){shov({fk,n:x.n});stp({x:ev.clientX,y:ev.clientY,n:x.n,v:x.v,pct:(x.v/tot*100).toFixed(1),lbl:LBL[fk]});}}}
            onMouseMove={ev=>{if(!solo)stp(p=>p?{...p,x:ev.clientX,y:ev.clientY}:null);}}
            onMouseLeave={()=>{if(!solo){shov(null);stp(null);}}}
          />;
        });
      };

      const getActiveLevel = () => {
        if (f.Submarca) return "Submarca";
        if (f.Sub) return "Sub";
        if (f.Marca) return "Marca";
        if (f.Cat) return "Cat";
        return "Cat";
      };

      const tot = useMemo(()=>{
        return d
          .filter(r=>{
            if (f.Marca && r.Marca !== f.Marca) return false;
            if (f.Submarca && r.Submarca !== f.Submarca) return false;
            if (f.Cat && r.Cat !== f.Cat) return false;
            if (f.Sub && r.Sub !== f.Sub) return false;
            return true;
          })
          .reduce((s,r)=>s+r.FP,0);
      },[d,f.Marca,f.Submarca,f.Cat,f.Sub]);

      return<div>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:2}}>
          <div style={{fontSize:16,fontWeight:700,color:t.tx}}>Marcas &amp; Categorías</div>
          <DlBtn getData={()=>{const m={};d.forEach(r=>{const k=(r.Cat||"")+"||"+(r.Sub||"")+"||"+(r.Marca||"")+"||"+(r.Submarca||"");if(!m[k])m[k]={Categoria:r.Cat||"",SubCategoria:r.Sub||"",Marca:r.Marca||"",Submarca:r.Submarca||"",[metricLabel]:0};m[k][metricLabel]+=r.FP;});return Object.values(m).sort((a,b)=>b[metricLabel]-a[metricLabel]);}} name="marcas-categorias" t={t}/>
        </div>
        <div style={{fontSize:11,color:t.t2,marginBottom:12}}>4 niveles · Click para filtrar · {tiCurKey?fmtPK(tiCurKey,gran):"Sin período"}</div>
        <div style={{display:"flex",alignItems:"center",gap:18,flexWrap:"wrap"}}>
          <div style={{position:"relative",flexShrink:0}}>
            <svg width={sz} height={sz} viewBox={"0 0 "+sz+" "+sz} style={{overflow:"visible"}}>
              {RINGS.map(({fk,oR,iR},ri)=>drawRing(fk,oR,iR,ri))}
              <text x={cx} y={cy-7} textAnchor="middle" fontSize={15} fontWeight={800} fill={t.tx} pointerEvents="none">{fmt(tot)}</text>
              <text x={cx} y={cy+11} textAnchor="middle" fontSize={10} fill={t.t3} pointerEvents="none">{metricLabel}</text>
            </svg>
            {tp&&<Tp x={tp.x} y={tp.y} t={t} c={<><span style={{fontSize:9,opacity:0.65}}>{tp.lbl}</span><br/><b>{tp.n}</b><br/>{metricLabel}: {fmt(tp.v)}<br/>{tp.pct}%</>}/>}
          </div>
          <div style={{flex:1,minWidth:200,display:"flex",flexDirection:"column",gap:12}}>
            <Narrative d={d} f={f} t={t}/>
          </div>
        </div>
      </div>;
    }

    /* ---- Targeting Map: árbol jerárquico de productos con clasificación ---- */
    function TargetingMap({d,t,f,sf}){
      const prodMap=useMemo(()=>{
        const m={};
        d.forEach(r=>{
          if(!r.ItemName||r.ItemName==="Sin informacion")return;
          const k=r.ItemName;
          if(!m[k])m[k]={id:k,n:k,code:r.ItemCode||"—",units:0,tiendas:0,
            clasif:r.Clasif&&r.Clasif!=="Sin informacion"?r.Clasif:"—",
            cat:r.Cat||"Sin Categoría",
            sub:r.Sub||"Sin SubCategoría",
            marca:r.Marca||"Sin Marca",
            submarca:r.Submarca||"Sin SubMarca"};
          m[k].units+=r.FP||0;
          m[k].tiendas=Math.max(m[k].tiendas,r.pedidos||0);
        });
        return Object.values(m).filter(p=>p.units>0||p.tiendas>0);
      },[d]);
      const{medT,medU}=useMemo(()=>{
        if(!prodMap.length)return{medT:0,medU:0};
        const st=[...prodMap.map(p=>p.tiendas)].sort((a,b)=>a-b);
        const su=[...prodMap.map(p=>p.units)].sort((a,b)=>a-b);
        return{medT:st[Math.floor(st.length/2)]||0,medU:su[Math.floor(su.length/2)]||0};
      },[prodMap]);
      const getQuad=p=>{const hiT=p.tiendas>=medT,hiU=p.units>=medU;if(hiT&&hiU)return{l:"Éxito",c:"#10B981"};if(!hiT&&hiU)return{l:"Sensación",c:"#3B82F6"};if(hiT&&!hiU)return{l:"Sin rot.",c:"#F59E0B"};return{l:"Sin tracc.",c:t.t3};};
      const sorted=useMemo(()=>[...prodMap].sort((a,b)=>{const qa=getQuad(a).l,qb=getQuad(b).l;const qOrd={"Éxito":0,"Sensación":1,"Sin rot.":2,"Sin tracc.":3};return(qOrd[qa]??9)-(qOrd[qb]??9)||b.units-a.units;}),[prodMap,medT,medU]);
      const tree=useMemo(()=>{
        const root={};
        sorted.forEach(p=>{
          const cl=p.clasif||"—";
          if(!root[cl])root[cl]={};
          if(!root[cl][p.cat])root[cl][p.cat]={};
          if(!root[cl][p.cat][p.sub])root[cl][p.cat][p.sub]={};
          if(!root[cl][p.cat][p.sub][p.marca])root[cl][p.cat][p.sub][p.marca]={};
          if(!root[cl][p.cat][p.sub][p.marca][p.submarca])root[cl][p.cat][p.sub][p.marca][p.submarca]=[];
          root[cl][p.cat][p.sub][p.marca][p.submarca].push(p);
        });
        return root;
      },[sorted]);
      const rows=useMemo(()=>{
        const result=[];
        Object.entries(tree).forEach(([clasif,cats])=>{
          Object.entries(cats).forEach(([cat,subs])=>{
            Object.entries(subs).forEach(([sub,marcas])=>{
              Object.entries(marcas).forEach(([marca,submarcas])=>{
                Object.entries(submarcas).forEach(([sm,prods])=>{
                  prods.forEach(p=>result.push({clasif,cat,sub,marca,submarca:sm,prod:p}));
                });
              });
            });
          });
        });
        return result.filter(row=>row.prod.units>=medU);
      },[tree,medT,medU]);
      if(!prodMap.length)return<div style={{color:t.t3,padding:40,textAlign:"center",fontSize:12}}>Sin datos de productos para este período.</div>;
      const thS={fontSize:9,fontWeight:700,color:t.t2,textTransform:"uppercase",letterSpacing:0.8,padding:"8px 10px",borderBottom:"2px solid "+t.bd,textAlign:"left",whiteSpace:"nowrap",background:t.cd};
      const cellS=(show,bold,color)=>({fontSize:10,fontWeight:bold?700:400,color:color||t.tx,padding:"5px 10px",verticalAlign:"top",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",maxWidth:130,opacity:show?1:0,userSelect:"none"});
      return<div>
        <div style={{overflowX:"auto",borderRadius:8,border:"1px solid "+t.bd}}>
          <table style={{width:"100%",borderCollapse:"collapse",fontFamily:"'Montserrat',sans-serif",tableLayout:"auto"}}>
            <thead>
              <tr>
                <th style={thS}>Clasif.</th>
                <th style={thS}>Categoría</th>
                <th style={thS}>SubCategoría</th>
                <th style={thS}>Marca</th>
                <th style={thS}>SubMarca</th>
                <th style={{...thS,width:"99%"}}>Producto</th>
                <th style={{...thS,textAlign:"right"}}>u/t</th>
                <th style={{...thS,textAlign:"right"}}>Tiendas</th>
                <th style={thS}>Cuadrante</th>
              </tr>
            </thead>
            <tbody>
              {rows.map((row,i)=>{
                const prev=rows[i-1];
                const newClasif=!prev||prev.clasif!==row.clasif;
                const newCat=newClasif||prev.cat!==row.cat;
                const newSub=newCat||prev.sub!==row.sub;
                const newMarca=newSub||prev.marca!==row.marca;
                const newSm=newMarca||prev.submarca!==row.submarca;
                const quad=getQuad(row.prod);
                const isSel=f.Item===row.prod.id;
                const vs=row.prod.tiendas>0?Math.round(row.prod.units/row.prod.tiendas):Math.round(row.prod.units);
                const rowBorderTop=newClasif&&i>0?"2px solid "+t.bd:newCat&&i>0?"1px solid "+t.bd+"80":"none";
                const rowBg=isSel?"#3B82F618":"transparent";
                return<tr key={row.prod.id}style={{borderTop:rowBorderTop,background:rowBg,cursor:"pointer",transition:"background 0.12s"}}onClick={()=>sf(p=>({...p,Item:p.Item===row.prod.id?null:row.prod.id}))}onMouseEnter={e=>{if(!isSel)e.currentTarget.style.background=t.bs+"50";}}onMouseLeave={e=>{if(!isSel)e.currentTarget.style.background=isSel?"#3B82F618":"transparent";}}>
                  <td style={cellS(newClasif,newClasif,t.ac)}>{newClasif?row.clasif:""}</td>
                  <td style={cellS(newCat,false,t.t2)}>{newCat?row.cat:""}</td>
                  <td style={cellS(newSub,false,t.t2)}>{newSub?row.sub:""}</td>
                  <td style={cellS(newMarca,false,t.t2)}>{newMarca?row.marca:""}</td>
                  <td style={cellS(newSm,false,t.t3)}>{newSm?<span style={{fontStyle:"italic"}}>{row.submarca}</span>:""}</td>
                  <td style={{fontSize:10,padding:"5px 10px",color:t.tx,width:"99%"}}><span>{row.prod.n}</span></td>
                  <td style={{fontSize:10,fontWeight:700,color:"#3B82F6",padding:"5px 10px",textAlign:"right",whiteSpace:"nowrap"}}>{FN(vs)}</td>
                  <td style={{fontSize:10,color:t.t3,padding:"5px 10px",textAlign:"right",whiteSpace:"nowrap"}}>{FN(row.prod.tiendas)}</td>
                  <td style={{padding:"5px 10px",whiteSpace:"nowrap"}}><span style={{fontSize:9,fontWeight:700,color:quad.c,background:quad.c+"22",padding:"2px 7px",borderRadius:10}}>{quad.l}</span></td>
                </tr>;
              })}
            </tbody>
          </table>
        </div>
      </div>;
    }

    function Pr({d,f,sf,t,isCurrency=true,metricLabel="FULLPRICE",soMode=false,prodMetrics=null}){const fmt=isCurrency===false?FN:F$;const[tp,stp]=useState(null);const[vw,svw]=useState("tb");const[srt,setSrt]=useState({k:"fp",d:-1});const[showTarget,setShowTarget]=useState(false);const[srch,setSrch]=useState("");
      const frozenRef=useRef(null);
      const prActive=f.Item!==null;
      const srcD=frozenRef.current||d;
      useEffect(()=>{if(!prActive&&frozenRef.current)frozenRef.current=null;},[d]);
      const pr=useMemo(()=>{const m={};srcD.forEach(r=>{if(!m[r.ItemName])m[r.ItemName]={n:r.ItemName,code:r.ItemCode||"—",fp:0,q:0,cat:r.Cat||"",sub:r.Sub||"",marca:r.Marca||"",submarca:r.Submarca||""};m[r.ItemName].fp+=r.FP;m[r.ItemName].q+=r.QTY;});const arr=Object.values(m).sort((a,b)=>b.fp-a.fp);const tot=arr.reduce((s,x)=>s+x.fp,0)||1;const days=new Set(srcD.map(r=>r.Ano*10000+r.Mes*100+r.Dia)).size||1;return arr.map(x=>({...x,pct:x.fp/tot*100,avg:x.fp/days}));},[srcD]);
      const sorted=useMemo(()=>{const s=[...pr];s.sort((a,b)=>srt.k==="n"||srt.k==="code"?(srt.d*(String(a[srt.k])<String(b[srt.k])?-1:String(a[srt.k])>String(b[srt.k])?1:0)):(srt.d*(a[srt.k]-b[srt.k])));return s;},[pr,srt]);
      const filteredSorted=useMemo(()=>{if(!srch.trim())return sorted;const q=srch.toLowerCase();return sorted.filter(p=>p.n.toLowerCase().includes(q)||p.code.toLowerCase().includes(q)||p.cat.toLowerCase().includes(q)||p.sub.toLowerCase().includes(q)||p.marca.toLowerCase().includes(q)||p.submarca.toLowerCase().includes(q));},[sorted,srch]);
      const effVw=pr.length<10?"all":vw;
      const tabs=[{id:"tb",label:"Top & Bottom"},{id:"all",label:"All"}];
      const TargetBtn=<button onClick={()=>setShowTarget(x=>!x)}style={{padding:"5px 11px",fontSize:11,fontWeight:700,borderRadius:8,background:showTarget?"#3B82F6":"#3B82F618",color:showTarget?"#FFF":"#3B82F6",border:"1px solid #3B82F640",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s",display:"flex",alignItems:"center",gap:5}}><svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"><circle cx="12"cy="12"r="10"/><circle cx="12"cy="12"r="6"/><circle cx="12"cy="12"r="2"/></svg>Mapa de Objetivos</button>;
      const hdr=<div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12,flexWrap:"wrap",gap:8}}><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Productos</div><div style={{display:"flex",gap:6,alignItems:"center",flexWrap:"wrap"}}><div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>{tabs.filter(tb=>pr.length>=10||tb.id==="all").map(tb=><button key={tb.id}onClick={()=>svw(tb.id)}style={{padding:"5px 12px",fontSize:11,fontWeight:effVw===tb.id?700:500,background:effVw===tb.id?t.ac:"transparent",color:effVw===tb.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{tb.label}</button>)}</div>{soMode&&TargetBtn}<DlBtn getData={()=>sorted.map(p=>({Producto:p.n,Codigo:p.code,FP:p.fp,Pct_Part:+p.pct.toFixed(2),Prom_Dia:+p.avg.toFixed(2),Cantidad:p.q}))} name="productos" t={t}/></div></div>;
      if(effVw==="tb"){
        const t5=pr.slice(0,5),b5=pr.slice(-5).reverse();const mT=t5[0]?.fp||1,mB=b5[b5.length-1]?.fp||1;
        const rw=(p,i,isT)=><div key={i}style={{display:"flex",alignItems:"center",gap:8,marginBottom:7,cursor:"pointer",padding:"3px 5px",borderRadius:8,background:f.Item===p.n?t.fa+"10":"transparent",border:f.Item===p.n?"1px solid "+t.fa+"30":"1px solid transparent"}}onClick={()=>{if(f.Item!==p.n)frozenRef.current=[...d];sf(q=>({...q,Item:q.Item===p.n?null:p.n}));}}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,p})}onMouseLeave={()=>stp(null)}><div style={{width:20,height:20,borderRadius:5,fontSize:10,fontWeight:700,display:"flex",alignItems:"center",justifyContent:"center",background:isT?(i===0?t.ac:t.ac+"20"):t.ne+"20",color:isT?(i===0?"#FFF":t.ac):t.ne,flexShrink:0}}>{i+1}</div><div style={{flex:1,minWidth:0}}><div style={{fontSize:11,fontWeight:500,color:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{p.n}</div><div style={{height:4,borderRadius:3,background:t.bs,marginTop:2}}><div style={{height:"100%",borderRadius:3,background:isT?"linear-gradient(to right,#FF8A1F,#E94A0E 55%,#5C1A00)":"linear-gradient(to right,#3d3d3d,#1c1c1c)",width:(p.fp/(isT?mT:mB))*100+"%",opacity:0.9}}/></div></div><div style={{fontSize:11,fontWeight:700,color:t.tx,flexShrink:0}}>{fmt(p.fp)}</div></div>;
        if(soMode&&showTarget)return<div style={{position:"relative"}}>{hdr}<div style={{overflowY:"auto",maxHeight:360,borderRadius:8,border:"1px solid "+t.bd}}><TargetingMap d={d}t={t}f={f}sf={sf}/></div></div>;
        return<div style={{position:"relative"}}>{hdr}<div style={{display:"flex",alignItems:"center",gap:5,marginBottom:6}}><span style={{color:t.po}}>▲</span><span style={{fontSize:12,fontWeight:600,color:t.tx}}>Top 5</span></div>{t5.map((p,i)=>rw(p,i,true))}<div style={{height:1,background:t.bd,margin:"8px 0"}}/><div style={{display:"flex",alignItems:"center",gap:5,marginBottom:6}}><span style={{color:t.ne}}>▼</span><span style={{fontSize:12,fontWeight:600,color:t.tx}}>Bottom 5</span></div>{b5.map((p,i)=>rw(p,i,false))}{tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.p.n}</b><br/>{metricLabel}:{fmt(tp.p.fp)}<br/>Part.:{tp.p.pct.toFixed(1)}%<br/>Prom/día:{fmt(tp.p.avg)}<br/>Qty:{tp.p.q.toLocaleString()}</>}/>}</div>;
      }
      /* ALL: matrix table */
      if(soMode&&showTarget)return<div style={{position:"relative"}}>{hdr}<div style={{overflowY:"auto",maxHeight:360,borderRadius:8,border:"1px solid "+t.bd}}><TargetingMap d={d}t={t}f={f}sf={sf}/></div></div>;
      const doSort=k=>setSrt(p=>({k,d:p.k===k?-p.d:-1}));
      const arrow=k=>srt.k===k?(srt.d>0?" ▲":" ▼"):"";
      const thS={fontSize:10,fontWeight:700,color:t.t2,textTransform:"uppercase",letterSpacing:0.5,padding:"8px 6px",cursor:"pointer",userSelect:"none",borderBottom:"2px solid "+t.bd,textAlign:"left",whiteSpace:"nowrap"};
      const tdS={fontSize:11,padding:"7px 6px",borderBottom:"1px solid "+t.bd,color:t.tx};
      return<div style={{position:"relative"}}>{hdr}
        <div style={{marginBottom:8,position:"relative"}}>
          <svg width="13"height="13"viewBox="0 0 24 24"fill="none"stroke={t.t3}strokeWidth="2.5"strokeLinecap="round"style={{position:"absolute",left:9,top:"50%",transform:"translateY(-50%)",pointerEvents:"none"}}><circle cx="11"cy="11"r="8"/><line x1="21"y1="21"x2="16.65"y2="16.65"/></svg>
          <input value={srch} onChange={e=>setSrch(e.target.value)} placeholder="Buscar por nombre, código, categoría, marca…" style={{width:"100%",padding:"7px 10px 7px 28px",fontSize:11,borderRadius:8,border:"1px solid "+(srch?t.ac:t.bd),background:t.bg,color:t.tx,fontFamily:"'Montserrat',sans-serif",outline:"none",transition:"border-color 0.2s"}}/>
          {srch&&<button onClick={()=>setSrch("")}style={{position:"absolute",right:8,top:"50%",transform:"translateY(-50%)",background:"none",border:"none",cursor:"pointer",color:t.t3,fontSize:14,lineHeight:1,padding:2}}>×</button>}
        </div>
        {srch&&<div style={{fontSize:10,color:t.t3,marginBottom:6}}>{filteredSorted.length} de {sorted.length} productos</div>}
        <div style={{maxHeight:320,overflowY:"auto",borderRadius:8,border:"1px solid "+t.bd}}>
          <table style={{width:"100%",borderCollapse:"collapse",fontFamily:"'Montserrat',sans-serif"}}>
            <thead><tr style={{position:"sticky",top:0,background:t.cd,zIndex:2}}>
              <th style={{...thS,width:"22%"}} onClick={()=>doSort("n")}>Producto{arrow("n")}</th>
              <th style={{...thS,width:"10%"}} onClick={()=>doSort("code")}>Código{arrow("code")}</th>
              <th style={{...thS,width:"14%",textAlign:"right"}} onClick={()=>doSort("fp")}>{metricLabel}{arrow("fp")}</th>
              <th style={{...thS,width:"8%",textAlign:"right"}} onClick={()=>doSort("pct")}>%{arrow("pct")}</th>
              <th style={{...thS,width:"12%",textAlign:"right"}} onClick={()=>doSort("avg")}>Prom/Día{arrow("avg")}</th>
              <th style={{...thS,width:"12%",textAlign:"right"}} onClick={()=>doSort("q")}>Cantidad{arrow("q")}</th>
              {prodMetrics&&<th style={{...thS,width:"11%",textAlign:"right",color:"#10B981"}}>Días Inv.</th>}
              {prodMetrics&&<th style={{...thS,width:"11%",textAlign:"right",color:"#F59E0B"}}>PC (SO/SI)</th>}
            </tr></thead>
            <tbody>{filteredSorted.length?filteredSorted.map((p,i)=>{const pm=prodMetrics?prodMetrics[p.code]:null;return<tr key={i} style={{cursor:"pointer",background:f.Item===p.n?t.fa+"10":"transparent"}} onClick={()=>{if(f.Item!==p.n)frozenRef.current=[...d];sf(q=>({...q,Item:q.Item===p.n?null:p.n}));}} onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,p})} onMouseLeave={()=>stp(null)}>
              <td style={{...tdS,fontWeight:500,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",maxWidth:0}}>{p.n}</td>
              <td style={{...tdS,color:t.t2,fontFamily:"monospace",fontSize:10}}>{p.code}</td>
              <td style={{...tdS,textAlign:"right",fontWeight:700}}>{fmt(p.fp)}</td>
              <td style={{...tdS,textAlign:"right",fontWeight:700,color:t.ac}}>{p.pct.toFixed(1)}%</td>
              <td style={{...tdS,textAlign:"right",fontWeight:600,color:t.t2}}>{fmt(p.avg)}</td>
              <td style={{...tdS,textAlign:"right",fontWeight:600,color:t.t2}}>{p.q.toLocaleString()}</td>
              {prodMetrics&&<td style={{...tdS,textAlign:"right",fontWeight:700,color:"#10B981"}}>{pm?.dias_inv!=null?pm.dias_inv+"d":"—"}</td>}
              {prodMetrics&&<td style={{...tdS,textAlign:"right",fontWeight:700,color:"#F59E0B"}}>{pm?.conv_ratio!=null?(pm.conv_ratio*100).toFixed(0)+"%":"—"}</td>}
            </tr>;}):<tr><td colSpan={prodMetrics?8:6}style={{...tdS,textAlign:"center",color:t.t3,padding:"24px 0"}}>Sin resultados para "{srch}"</td></tr>}</tbody>
          </table>
        </div>
        {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.p.n}</b><br/>{metricLabel}:{fmt(tp.p.fp)}<br/>Part.:{tp.p.pct.toFixed(1)}%<br/>Prom/día:{fmt(tp.p.avg)}<br/>Qty:{tp.p.q.toLocaleString()}</>}/>}
      </div>;
    }

