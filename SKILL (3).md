    /* ================================================================
     * MÓDULO: control
     * Vista de datos crudos — todos los registros, virtual scrolling,
     * sort, búsqueda y filtros por columna (estilo Excel). CSV download.
     * Componente: ControlSection
     * ================================================================ */

    const ITEM_COLS_CF=["ItemCode","codigoSap","CodArticulo","CodigoArticulo","Cod. Articulo"];
    const CARD_COLS_CF=["CardCode","cliente","CodCliente","CodigoCliente"];

    const CTRL_COMPUTED={
      inv_vs_ventas:{
        "CantVentaDia":      "SumUnidades / 30  →  velocidad de venta diaria promedio (últimos 30 d)",
        "Dias de Inventario":"Inventario / CantVentaDia  →  días de cobertura al ritmo actual",
        "0 a 6":   "flag 0/1  →  Dias de Inventario ∈ [0, 6]",
        "7 a 13":  "flag 0/1  →  Dias de Inventario ∈ [7, 13]",
        "14 a 27": "flag 0/1  →  Dias de Inventario ∈ [14, 27]",
        "28 a 35": "flag 0/1  →  Dias de Inventario ∈ [28, 35]",
        "36 a 43": "flag 0/1  →  Dias de Inventario ∈ [36, 43]",
        "44 a 51": "flag 0/1  →  Dias de Inventario ∈ [44, 51]",
        "mas 52":  "flag 0/1  →  Dias de Inventario ≥ 52",
      },
      inv_x_articulo:{
        "CantVentaDia":      "SumUnidades / 30  →  velocidad de venta diaria promedio",
        "Dias de Inventario":"SumInventario / CantVentaDia  →  días de cobertura",
      },
    };

    function ControlSection({t,cdStyle}){
      const TBLS=[
        {id:"si",            label:"Sell IN"},
        {id:"so",            label:"Sell OUT"},
        {id:"budget",        label:"Budget"},
        {id:"dim_products",  label:"Dim Productos"},
        {id:"dim_customers", label:"Dim Clientes"},
        {id:"inv_stock",     label:"Inv Stock"},
        {id:"inv_vs_ventas", label:"Inv vs Ventas"},
        {id:"inv_x_articulo",label:"Inv × Artículo"},
        {id:"precios_cajas", label:"Precios Cajas"},
      ];

      const ROW_H = 30;
      const BUFFER = 60;
      const isMob = window.innerWidth <= 768;

      const[tbl,setTbl]                   = useState("si");
      const[tblOpen,setTblOpen]           = useState(false);
      const[sortCol,setSortCol]           = useState(null);
      const[sortDir,setSortDir]           = useState("asc");
      const[qInput,setQInput]             = useState("");
      const[q,setQ]                       = useState("");
      const[allData,setAllData]           = useState(null);

      const userKey=useMemo(()=>{try{const a=JSON.parse(sessionStorage.getItem("auth_account")||"{}");return a.username||a.homeAccountId||"anon";}catch{return"anon";}},[]);
      const sqKey=`ctrl_q_${userKey}`;

      useEffect(()=>{const s=sessionStorage.getItem(sqKey)||"";if(s){setQ(s);setQInput(s);}},[sqKey]);
      useEffect(()=>{sessionStorage.setItem(sqKey,q);},[q,sqKey]);
      const[loading,setLoading]           = useState(false);
      const[err,setErr]                   = useState(null);
      const[scrollTop,setScrollTop]       = useState(0);
      const[tableH,setTableH]             = useState(500);
      const[compTip,setCompTip]           = useState(null);
      const[colFilters,setColFilters]     = useState({});
      const[filterOpen,setFilterOpen]     = useState(null);
      const[filterSearch,setFilterSearch] = useState("");
      const[filterPos,setFilterPos]       = useState({x:0,y:0});
      const[crossFilter,setCrossFilter]   = useState(null);

      const scrollRef   = useRef(null);
      const controlsRef = useRef(null);
      const qTimer      = useRef(null);
      const filterRef   = useRef(null);

      useEffect(()=>{
        const update=()=>{
          if(controlsRef.current){
            const bot=controlsRef.current.getBoundingClientRect().bottom;
            setTableH(Math.max(200, window.innerHeight - bot - 14));
          }
        };
        const tid=setTimeout(update,30);
        window.addEventListener("resize",update);
        return()=>{clearTimeout(tid);window.removeEventListener("resize",update);};
      },[allData,tbl,q,sortCol]);

      useEffect(()=>{
        setSortCol(null);setSortDir("asc");
        setScrollTop(0);setAllData(null);setColFilters({});setFilterOpen(null);setFilterSearch("");
      },[tbl]);

      useEffect(()=>{
        if(!filterOpen)return;
        const h=e=>{if(filterRef.current&&!filterRef.current.contains(e.target)){setFilterOpen(null);setFilterSearch("");}};
        document.addEventListener("mousedown",h);
        return()=>document.removeEventListener("mousedown",h);
      },[filterOpen]);

      useEffect(()=>{
        setLoading(true);setErr(null);
        const p=new URLSearchParams({table:tbl,skip:0,limit:0});
        if(sortCol){p.set("sort_col",sortCol);p.set("sort_dir",sortDir);}
        const isForeignCF=crossFilter&&crossFilter.sourceTable!==tbl;
        if(q&&!isForeignCF)p.set("q",q);
        fetch("/api/control/data?"+p.toString())
          .then(r=>r.json())
          .then(d=>{
            if(d.error){setErr(d.error);setAllData(null);}
            else{setAllData(d);if(scrollRef.current)scrollRef.current.scrollTop=0;setScrollTop(0);}
            setLoading(false);
          })
          .catch(e=>{setErr(e.message);setLoading(false);});
      },[tbl,sortCol,sortDir,q]);

      const onQChange=v=>{setQInput(v);clearTimeout(qTimer.current);qTimer.current=setTimeout(()=>setQ(v),450);};

      const handleSort=col=>{
        if(sortCol===col)setSortDir(d=>d==="asc"?"desc":"asc");
        else{setSortCol(col);setSortDir("asc");}
        setScrollTop(0);
        if(scrollRef.current)scrollRef.current.scrollTop=0;
      };

      const cols  = allData?.columns||[];
      const rows  = allData?.rows||[];
      const total = allData?.total||0;

      const isNum=useMemo(()=>{
        const m={};
        cols.forEach((c,i)=>{const first=rows.find(r=>r[i]!=null);m[c]=first?typeof first[i]==="number":false;});
        return m;
      },[cols,rows]);

      const filteredRows=useMemo(()=>{
        const active=Object.entries(colFilters).filter(([,v])=>v instanceof Set);
        if(active.length===0)return rows;
        return rows.filter(row=>active.every(([col,vals])=>{
          if(vals.size===0)return false;
          const ci=cols.indexOf(col);
          return vals.has(row[ci]==null?"—":String(row[ci]));
        }));
      },[rows,colFilters,cols]);

      const crossFilteredRows=useMemo(()=>{
        if(!crossFilter||crossFilter.sourceTable===tbl)return filteredRows;
        const itemIdx=ITEM_COLS_CF.map(c=>cols.indexOf(c)).find(i=>i>=0)??-1;
        const cardIdx=CARD_COLS_CF.map(c=>cols.indexOf(c)).find(i=>i>=0)??-1;
        if(itemIdx<0&&cardIdx<0)return filteredRows;
        const hasItems=crossFilter.itemCodes.size>0&&itemIdx>=0;
        const hasCards=crossFilter.cardCodes.size>0&&cardIdx>=0;
        if(!hasItems&&!hasCards)return filteredRows;
        return filteredRows.filter(row=>{
          if(hasItems&&crossFilter.itemCodes.has(String(row[itemIdx]??"")))return true;
          if(hasCards&&crossFilter.cardCodes.has(String(row[cardIdx]??"")))return true;
          return false;
        });
      },[filteredRows,crossFilter,tbl,cols]);

      const colUniqueVals=useMemo(()=>{
        // Siempre desde rows completos — si usamos crossFilteredRows como fuente, cuando
        // el usuario desactiva todo (filteredRows=[]) el dropdown queda vacío y no puede restaurarse.
        const m={};
        cols.forEach((col,ci)=>{
          const s=new Set(rows.map(r=>r[ci]==null?"—":String(r[ci])));
          m[col]=[...s].sort((a,b)=>isNum[col]?parseFloat(a)-parseFloat(b):a.localeCompare(b,"es",{sensitivity:"base"}));
        });
        return m;
      },[cols,rows,isNum]);

      const colTotals=useMemo(()=>{
        const m={};
        cols.forEach((c,ci)=>{if(isNum[c])m[c]=crossFilteredRows.reduce((s,row)=>{const v=row[ci];return s+(typeof v==="number"?v:0);},0);});
        return m;
      },[cols,crossFilteredRows,isNum]);

      const hasNumCols=useMemo(()=>cols.some(c=>isNum[c]),[cols,isNum]);

      const visStart = Math.max(0, Math.floor(scrollTop/ROW_H)-BUFFER);
      const visEnd   = Math.min(crossFilteredRows.length, Math.ceil((scrollTop+tableH)/ROW_H)+BUFFER);
      const topPad   = visStart*ROW_H;
      const botPad   = Math.max(0,(crossFilteredRows.length-visEnd)*ROW_H);
      const onScroll = e=>setScrollTop(e.currentTarget.scrollTop);

      const toggleVal=(col,val)=>{
        setColFilters(prev=>{
          const all=colUniqueVals[col]||[];
          const cur=prev[col]?new Set(prev[col]):new Set(all);
          cur.has(val)?cur.delete(val):cur.add(val);
          // size===all.length → sin filtro activo → borrar entrada
          // size===0          → filtro vacío = 0 filas (NO borrar, mantener como Set vacío)
          if(cur.size===all.length){const n={...prev};delete n[col];return n;}
          return{...prev,[col]:cur};
        });
      };

      const clearColFilter=col=>{setColFilters(prev=>{const n={...prev};delete n[col];return n;});};

      const downloadCSV=()=>{
        const esc=v=>{const s=v==null?"":String(v);return(s.includes(",")||s.includes("\n")||s.includes('"'))?'"'+s.replace(/"/g,'""')+'"':s;};
        const csv=[cols.join(","),...filteredRows.map(r=>r.map(esc).join(","))].join("\n");
        const a=Object.assign(document.createElement("a"),{href:URL.createObjectURL(new Blob(["﻿"+csv],{type:"text/csv;charset=utf-8;"})),download:tbl+"_"+new Date().toISOString().slice(0,10)+".csv"});
        document.body.appendChild(a);a.click();document.body.removeChild(a);URL.revokeObjectURL(a.href);
      };

      const tabSt=id=>({
        padding:"9px 18px",fontSize:11,
        fontWeight:id===tbl?700:400,
        borderRadius:"10px 10px 0 0",
        background:id===tbl?cdStyle.background:"transparent",
        color:id===tbl?t.ac:t.t3,
        border:"1px solid "+(id===tbl?t.bd:"transparent"),
        borderBottom:"1px solid "+(id===tbl?cdStyle.background:"transparent"),
        cursor:"pointer",fontFamily:"'Montserrat',sans-serif",
        marginBottom:"-1px",letterSpacing:"0.04em",
      });

      const thSt=col=>({
        padding:"8px 12px",
        background:t.cd,
        fontWeight:700,fontSize:9,textTransform:"uppercase",letterSpacing:0.5,
        color:sortCol===col?t.ac:t.tx,
        cursor:"pointer",whiteSpace:"nowrap",userSelect:"none",
        borderBottom:"2px solid "+t.bd,
        position:"sticky",top:0,zIndex:10,
        textAlign:isNum[col]?"right":"left",
        minWidth:isNum[col]?72:130,
      });

      const tdSt=col=>({
        padding:"0 12px",
        height:ROW_H,
        lineHeight:ROW_H+"px",
        borderBottom:"1px solid "+t.bd+"1A",
        color:t.tx,
        textAlign:isNum[col]?"right":"left",
        whiteSpace:"nowrap",
        overflow:"hidden",textOverflow:"ellipsis",
        fontSize:11,
      });

      const curRow = crossFilteredRows.length>0?Math.min(Math.floor(scrollTop/ROW_H)+1,crossFilteredRows.length):0;
      const cfMap  = CTRL_COMPUTED[tbl]||{};
      const activeFilterCount=Object.keys(colFilters).length;
      const cfActive=crossFilter?.sourceTable===tbl;
      const cfForeign=!!crossFilter&&crossFilter.sourceTable!==tbl;
      const cfItemIdx=ITEM_COLS_CF.map(c=>cols.indexOf(c)).find(i=>i>=0)??-1;
      const cfCardIdx=CARD_COLS_CF.map(c=>cols.indexOf(c)).find(i=>i>=0)??-1;
      const cfSrcLabel=cfForeign?(crossFilter.sourceLabel||TBLS.find(tb=>tb.id===crossFilter.sourceTable)?.label||crossFilter.sourceTable):"";
      const toggleCrossFilter=()=>{
        if(cfActive){setCrossFilter(null);return;}
        const itemCodes=new Set();const cardCodes=new Set();
        // Leer de crossFilteredRows para capturar lo que es visible respetando todos los filtros activos
        crossFilteredRows.forEach(row=>{
          if(cfItemIdx>=0&&row[cfItemIdx])itemCodes.add(String(row[cfItemIdx]));
          if(cfCardIdx>=0&&row[cfCardIdx])cardCodes.add(String(row[cfCardIdx]));
        });
        // Si hay un cross-filter externo activo, acumular sus códigos (products → customers → SO)
        if(cfForeign){
          crossFilter.itemCodes.forEach(c=>itemCodes.add(c));
          crossFilter.cardCodes.forEach(c=>cardCodes.add(c));
        }
        if(itemCodes.size===0&&cardCodes.size===0)return;
        const srcLbl=cfForeign
          ?(crossFilter.sourceLabel||cfSrcLabel)+" + "+(TBLS.find(tb=>tb.id===tbl)?.label||tbl)
          :(TBLS.find(tb=>tb.id===tbl)?.label||tbl);
        setCrossFilter({sourceTable:tbl,itemCodes,cardCodes,sourceLabel:srcLbl});
      };

      return(
        <div style={{display:"flex",flexDirection:"column",gap:0}}>
          <div ref={controlsRef}>
            <div style={{display:"flex",justifyContent:"space-between",alignItems:"flex-end",marginBottom:14}}>
              <div>
                <div style={{fontSize:20,fontWeight:700,color:t.tx,marginBottom:2}}>Control de Datos</div>
                <div style={{fontSize:11,color:t.t3}}>Todos los registros · virtual scroll · sort, búsqueda y filtros por columna</div>
              </div>
              {!loading&&total>0&&(
                <div style={{fontSize:11,color:t.t2,textAlign:"right"}}>
                  <span style={{fontWeight:700,color:t.ac,fontSize:16}}>{FN(crossFilteredRows.length)}</span>
                  {crossFilteredRows.length!==rows.length&&<span style={{color:t.t3,fontSize:12}}> / {FN(total)}</span>}
                  <span style={{marginLeft:5,color:t.t3}}>registros{(q||activeFilterCount>0||cfForeign)?" filtrados":""}</span>
                </div>
              )}
            </div>
            <div style={{borderBottom:"1px solid "+t.bd,marginBottom:12}}>
              {isMob?(
                <>
                  <button onClick={()=>setTblOpen(o=>!o)} style={{display:"flex",alignItems:"center",gap:8,background:"transparent",border:"none",cursor:"pointer",color:t.t2,fontFamily:"'Montserrat',sans-serif",fontSize:11,fontWeight:600,padding:"4px 0 8px",width:"100%",textAlign:"left"}}>
                    <svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"strokeLinejoin="round"style={{transform:tblOpen?"rotate(90deg)":"rotate(0deg)",transition:"transform 0.2s",flexShrink:0}}><polyline points="9 18 15 12 9 6"/></svg>
                    <span style={{color:t.ac,fontWeight:700,letterSpacing:"0.04em"}}>{TBLS.find(tb=>tb.id===tbl)?.label||tbl.toUpperCase()}</span>
                    <span style={{color:t.t3,fontWeight:400}}>— seleccionar tabla</span>
                  </button>
                  {tblOpen&&<div style={{display:"flex",gap:6,flexWrap:"wrap",paddingBottom:10}}>
                    {TBLS.map(tb=><button key={tb.id}onClick={()=>{setTbl(tb.id);setTblOpen(false);}}style={tabSt(tb.id)}>{tb.label}</button>)}
                  </div>}
                </>
              ):(
                <div style={{display:"flex",gap:6,flexWrap:"wrap",paddingBottom:10}}>
                  {TBLS.map(tb=><button key={tb.id}onClick={()=>setTbl(tb.id)}style={tabSt(tb.id)}>{tb.label}</button>)}
                </div>
              )}
            </div>
            <div style={{display:"flex",gap:10,marginBottom:10,alignItems:"center",flexWrap:"wrap"}}>
              <input value={qInput} onChange={e=>onQChange(e.target.value)} placeholder="Buscar en todas las columnas de texto..."
                style={{flex:1,minWidth:200,background:t.cd,border:"1px solid "+t.bd,borderRadius:10,padding:"8px 13px",fontSize:11,color:t.tx,fontFamily:"'Montserrat',sans-serif",outline:"none"}}/>
              {!loading&&rows.length>0&&<button onClick={downloadCSV} style={{background:"transparent",border:"1px solid rgba(200,169,110,0.35)",borderRadius:8,padding:"6px 14px",fontSize:11,color:"#c8a96e",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",whiteSpace:"nowrap",letterSpacing:"0.02em"}}>↓ CSV</button>}
              {!loading&&cols.length>0&&(cfItemIdx>=0||cfCardIdx>=0||cfForeign)&&<button onClick={toggleCrossFilter} title={cfActive?"Desactivar cross-filter":cfForeign?"Cross-filter activo de "+cfSrcLabel:"Activar cross-filter desde esta vista"} style={{background:cfActive||cfForeign?"rgba(59,130,246,0.15)":"transparent",border:"1px solid "+(cfActive||cfForeign?"rgba(59,130,246,0.5)":"rgba(200,169,110,0.35)"),borderRadius:8,padding:"6px 10px",fontSize:11,color:cfActive||cfForeign?"#3B82F6":"#c8a96e",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",whiteSpace:"nowrap",display:"flex",alignItems:"center",gap:5}}><svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.2"strokeLinecap="round"strokeLinejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>{cfActive?"🔗 ON":cfForeign?"🔗 "+cfSrcLabel:"🔗"}</button>}
              {loading&&<div style={{display:"flex",alignItems:"center",gap:8,color:t.t3,fontSize:11}}><div style={{width:14,height:14,border:"2px solid rgba(200,169,110,0.18)",borderTop:"2px solid #c8a96e",borderRadius:"50%",animation:"spin 1s linear infinite",flexShrink:0}}/>Cargando {tbl.toUpperCase()}...</div>}
              {(q||sortCol||activeFilterCount>0)&&!loading&&<button onClick={()=>{setQ("");setQInput("");setSortCol(null);setSortDir("asc");setScrollTop(0);setColFilters({});setFilterOpen(null);sessionStorage.setItem(sqKey,"");}} style={{background:"transparent",border:"1px solid rgba(248,113,113,0.3)",borderRadius:8,padding:"6px 13px",fontSize:11,color:"#f87171",cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>✕ Limpiar</button>}
              {!loading&&total>0&&cols.length>0&&<div style={{fontSize:10,color:t.t3,whiteSpace:"nowrap",marginLeft:"auto"}}>{cols.length} columnas{sortCol&&<span style={{marginLeft:8,color:t.ac}}>↕ {sortCol} {sortDir==="asc"?"↑":"↓"}</span>}{activeFilterCount>0&&<span style={{marginLeft:8,color:"#c8a96e"}}>▼ {activeFilterCount} filtro{activeFilterCount>1?"s":""}</span>}</div>}
            </div>
          </div>

          {cfForeign&&<div style={{display:"flex",alignItems:"center",gap:8,padding:"7px 14px",background:"rgba(59,130,246,0.07)",border:"1px solid rgba(59,130,246,0.2)",borderRadius:10,marginBottom:8,fontSize:10,color:"#3B82F6"}}>
            <svg width="11"height="11"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"strokeLinejoin="round"><path d="M10 13a5 5 0 0 0 7.54.54l3-3a5 5 0 0 0-7.07-7.07l-1.72 1.71"/><path d="M14 11a5 5 0 0 0-7.54-.54l-3 3a5 5 0 0 0 7.07 7.07l1.71-1.71"/></svg>
            <span>Cross-filter desde <b>{cfSrcLabel}</b>{crossFilter.itemCodes.size>0&&<> · {crossFilter.itemCodes.size} artículos</>}{crossFilter.cardCodes.size>0&&<> · {crossFilter.cardCodes.size} clientes</>}</span>
            <button onClick={()=>setCrossFilter(null)} style={{background:"none",border:"none",color:"#3B82F6",cursor:"pointer",fontSize:13,marginLeft:"auto",padding:"0 4px",lineHeight:1}}>✕</button>
          </div>}
          {err
            ?<div style={{...cdStyle,padding:40,textAlign:"center",color:"#f87171",fontSize:13,borderRadius:16}}>{err}</div>
            :<div style={{background:cdStyle.background,border:"1px solid "+t.bd,borderRadius:16,boxShadow:cdStyle.boxShadow||t.sh,overflow:"clip",height:tableH,display:"flex",flexDirection:"column",position:"relative"}}>
              <div ref={scrollRef} onScroll={onScroll} style={{flex:1,overflowY:"auto",overflowX:"auto"}}>
                <table style={{borderCollapse:"collapse",width:"100%",fontSize:11}}>
                  <thead>
                    <tr>
                      <th style={{...thSt("_idx"),minWidth:48,textAlign:"right",position:"sticky",top:0,left:0,zIndex:11,background:t.cd}}>#</th>
                      {cols.map(col=>{
                        const formula=cfMap[col];
                        const hasFilter=!!colFilters[col];
                        return(
                          <th key={col} onClick={()=>handleSort(col)} style={thSt(col)}>
                            <span style={{display:"inline-flex",alignItems:"center",gap:4,width:"100%"}}>
                              <span style={{flex:1}}>{col}{sortCol===col?" "+(sortDir==="asc"?"↑":"↓"):""}</span>
                              {formula&&<span
                                onMouseEnter={e=>{e.stopPropagation();setCompTip({x:e.clientX,y:e.clientY,col,formula});}}
                                onMouseMove={e=>{e.stopPropagation();setCompTip(p=>p?{...p,x:e.clientX,y:e.clientY}:null);}}
                                onMouseLeave={()=>setCompTip(null)}
                                onClick={e=>e.stopPropagation()}
                                style={{cursor:"help",fontSize:8,background:"rgba(200,169,110,0.18)",color:"#c8a96e",border:"1px solid rgba(200,169,110,0.38)",borderRadius:3,padding:"1px 4px",lineHeight:"13px",flexShrink:0,fontWeight:800,userSelect:"none"}}
                              >¿?</span>}
                              <span
                                onClick={e=>{e.stopPropagation();const r=e.currentTarget.getBoundingClientRect();setFilterPos({x:r.left,y:r.bottom+4});setFilterOpen(filterOpen===col?null:col);setFilterSearch("");}}
                                style={{cursor:"pointer",fontSize:8,borderRadius:3,padding:"1px 5px",background:hasFilter?"rgba(200,169,110,0.25)":"transparent",color:hasFilter?"#c8a96e":t.t3,border:"1px solid "+(hasFilter?"rgba(200,169,110,0.5)":"transparent"),lineHeight:"13px",flexShrink:0,userSelect:"none",transition:"all 0.15s"}}
                              >▼</span>
                            </span>
                          </th>
                        );
                      })}
                    </tr>
                  </thead>
                  <tbody>
                    {topPad>0&&<tr style={{height:topPad}}><td colSpan={cols.length+1} style={{padding:0,border:"none"}}/></tr>}
                    {crossFilteredRows.slice(visStart,visEnd).map((row,i)=>{
                      const absIdx=visStart+i;
                      return(
                        <tr key={absIdx} style={{height:ROW_H,background:absIdx%2===0?"transparent":t.bs+"55"}}>
                          <td style={{...tdSt("_idx"),color:t.tx,fontSize:9,minWidth:48,position:"sticky",left:0,background:absIdx%2===0?cdStyle.background:t.bs+"CC",zIndex:1,borderRight:"1px solid "+t.bd+"33"}}>{FN(absIdx+1)}</td>
                          {row.map((val,j)=>(
                            <td key={j} style={tdSt(cols[j])} title={val!=null?String(val):undefined}>
                              {val==null?<span style={{color:t.t3,fontSize:10}}>—</span>:String(val)}
                            </td>
                          ))}
                        </tr>
                      );
                    })}
                    {botPad>0&&<tr style={{height:botPad}}><td colSpan={cols.length+1} style={{padding:0,border:"none"}}/></tr>}
                    {!loading&&crossFilteredRows.length===0&&<tr><td colSpan={cols.length+1||2} style={{textAlign:"center",padding:48,color:t.t3,fontSize:12}}>{cfForeign?"Sin registros relacionados con el cross-filter activo":q?`Sin resultados para "${q}"`:activeFilterCount>0?"Sin filas que coincidan con los filtros activos":"Sin datos"}</td></tr>}
                  </tbody>
                  {hasNumCols&&crossFilteredRows.length>0&&(
                    <tfoot style={{position:"sticky",bottom:0,zIndex:9}}>
                      <tr style={{background:t.cd,borderTop:"2px solid "+t.bd}}>
                        <td style={{...tdSt("_idx"),fontWeight:800,color:t.ac,fontSize:10,position:"sticky",left:0,background:t.cd,zIndex:2,borderRight:"1px solid "+t.bd+"33",borderTop:"2px solid "+t.bd}}>Σ</td>
                        {cols.map((col,j)=>(
                          <td key={j} style={{...tdSt(col),fontWeight:700,color:isNum[col]?"#E94A0E":t.t3,borderTop:"2px solid "+t.bd}}>
                            {isNum[col]?FN(colTotals[col]):""}
                          </td>
                        ))}
                      </tr>
                    </tfoot>
                  )}
                </table>
              </div>

              <div style={{flexShrink:0,padding:"7px 16px",borderTop:"1px solid "+t.bd,background:t.cd,display:"flex",justifyContent:"space-between",alignItems:"center",fontSize:10,color:t.t3}}>
                <span>{crossFilteredRows.length>0?<>fila <span style={{color:t.t2,fontWeight:600}}>{FN(curRow)}</span> de <span style={{color:t.t2,fontWeight:600}}>{FN(crossFilteredRows.length)}</span></>:"—"}</span>
                <span>{FN(crossFilteredRows.length)}{crossFilteredRows.length!==rows.length?<span style={{color:"#c8a96e"}}> de {FN(rows.length)} sin filtro</span>:""} filas · virtual scroll</span>
                <span>{cols.length} columnas · {tbl.toUpperCase()}</span>
              </div>

              {compTip&&<Tp x={compTip.x} y={compTip.y} t={t} c={<><b style={{fontSize:11,display:"block",marginBottom:3}}>{compTip.col}</b><span style={{fontSize:10,fontFamily:"monospace"}}>{compTip.formula}</span></>}/>}
            </div>
          }

          {filterOpen&&(()=>{
            const allVals=colUniqueVals[filterOpen]||[];
            const shown=filterSearch?allVals.filter(v=>v.toLowerCase().includes(filterSearch.toLowerCase())):allVals;
            const curSet=colFilters[filterOpen];
            const isChecked=v=>!curSet||curSet.has(v);
            const allShownChecked=shown.length>0&&shown.every(v=>isChecked(v));
            return(
              <div ref={filterRef} style={{position:"fixed",left:Math.min(filterPos.x,window.innerWidth-260),top:Math.min(filterPos.y,window.innerHeight-340),zIndex:9999,background:t.nb||t.cd,border:"1px solid "+t.bd,borderRadius:12,boxShadow:t.sh,padding:"14px 14px 12px",minWidth:240,maxWidth:300,backdropFilter:"blur(20px)",WebkitBackdropFilter:"blur(20px)"}}>
                <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10}}>
                  <span style={{fontSize:10,fontWeight:700,color:t.t2,textTransform:"uppercase",letterSpacing:"0.5px",overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",maxWidth:160}}>{filterOpen}</span>
                  <button onClick={()=>{clearColFilter(filterOpen);setFilterOpen(null);setFilterSearch("");}} style={{background:"transparent",border:"none",color:"#f87171",fontSize:10,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",flexShrink:0}}>✕ Limpiar</button>
                </div>
                <input value={filterSearch} onChange={e=>setFilterSearch(e.target.value)} placeholder="Buscar valores..." autoFocus
                  style={{width:"100%",background:t.cd,border:"1px solid "+t.bd,borderRadius:8,padding:"6px 10px",fontSize:10,color:t.tx,fontFamily:"'Montserrat',sans-serif",outline:"none",boxSizing:"border-box",marginBottom:8}}/>
                <label style={{display:"flex",alignItems:"center",gap:8,padding:"4px 6px",borderRadius:6,cursor:"pointer",borderBottom:"1px solid "+t.bd+"55",paddingBottom:8,marginBottom:8}}>
                  <input type="checkbox" checked={allShownChecked} onChange={()=>{
                    const all2=colUniqueVals[filterOpen]||[];
                    if(allShownChecked){
                      if(!filterSearch){
                        // Deseleccionar todo sin búsqueda: Set vacío = filtrar a cero filas
                        setColFilters(prev=>({...prev,[filterOpen]:new Set()}));
                      }else{
                        setColFilters(prev=>{
                          const cur=prev[filterOpen]?new Set(prev[filterOpen]):new Set(all2);
                          shown.forEach(v=>cur.delete(v));
                          if(cur.size===all2.length){const n={...prev};delete n[filterOpen];return n;}
                          return{...prev,[filterOpen]:cur};
                        });
                      }
                    }else{
                      if(!filterSearch){
                        // Seleccionar todo sin búsqueda: eliminar filtro = mostrar todos
                        setColFilters(prev=>{const n={...prev};delete n[filterOpen];return n;});
                      }else{
                        setColFilters(prev=>{
                          const cur=prev[filterOpen]?new Set(prev[filterOpen]):new Set();
                          shown.forEach(v=>cur.add(v));
                          if(cur.size===all2.length){const n={...prev};delete n[filterOpen];return n;}
                          return{...prev,[filterOpen]:cur};
                        });
                      }
                    }
                  }} style={{accentColor:t.ac,cursor:"pointer"}}/>
                  <span style={{fontSize:10,fontWeight:600,color:t.t2}}>{allShownChecked?"Deseleccionar todo":"Seleccionar todo"}</span>
                </label>
                <div style={{maxHeight:210,overflowY:"auto",display:"flex",flexDirection:"column",gap:1}}>
                  {shown.slice(0,300).map(val=>{
                    const sel=isChecked(val);
                    return(
                      <label key={val} style={{display:"flex",alignItems:"center",gap:8,padding:"4px 6px",borderRadius:6,cursor:"pointer",background:sel?"rgba(200,169,110,0.06)":"transparent"}}>
                        <input type="checkbox" checked={sel} onChange={()=>toggleVal(filterOpen,val)} style={{accentColor:t.ac,cursor:"pointer"}}/>
                        <span style={{fontSize:10,color:sel?t.tx:t.t3,flex:1,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}} title={val}>{val}</span>
                      </label>
                    );
                  })}
                  {shown.length>300&&<div style={{fontSize:9,color:t.t3,textAlign:"center",padding:"6px 0",borderTop:"1px solid "+t.bd+"44"}}>+{shown.length-300} más — usá la búsqueda para filtrar</div>}
                  {shown.length===0&&<div style={{fontSize:10,color:t.t3,textAlign:"center",padding:"12px 0"}}>Sin resultados</div>}
                </div>
                <div style={{marginTop:8,paddingTop:8,borderTop:"1px solid "+t.bd+"55",fontSize:9,color:t.t3,display:"flex",justifyContent:"space-between"}}>
                  <span>{shown.length} de {allVals.length} valores</span>
                  {curSet&&<span style={{color:"#c8a96e"}}>{curSet.size} seleccionados</span>}
                </div>
              </div>
            );
          })()}
        </div>
      );
    }
