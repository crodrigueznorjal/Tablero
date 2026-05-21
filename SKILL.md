    /* === MÓDULO: dashboard-root ===*/
    const API_BASE = window.location.port === "5500" ? "http://127.0.0.1:8000" : "";
    const apiFetch = (url, opts={}) => fetch(url, {credentials:"include", ...opts});
    /* ============ MAIN ============ */
    function Dashboard({auth}){
      /* ── Sell IN ── */
      const[apiAgg,setApiAgg]=useState(null);
      const[apiLoading,setApiLoading]=useState(true);
      const[apiFiltering,setApiFiltering]=useState(false);
      const[apiError,setApiError]=useState(null);

      const fetchSI=useCallback((filters={},isFilter=false)=>{
        const p=new URLSearchParams();
        Object.entries(filters).forEach(([k,v])=>{if(v!==null&&v!==undefined)p.set(k,v);});
        const qs=p.toString();
        if(isFilter)setApiFiltering(true);
        const load=()=>{
          apiFetch(API_BASE+"/api/sell-in/aggregate"+(qs?"?"+qs:""))
            .then(r=>r.json())
            .then(j=>{
              if(j.loading){setTimeout(load,2000);return;}
              if(j.error){setApiError(j.error);setApiLoading(false);setApiFiltering(false);return;}
              setApiAgg(j);setApiLoading(false);setApiFiltering(false);
            })
            .catch(e=>{setApiError("No se pudo conectar a la API: "+e.message);setApiLoading(false);setApiFiltering(false);});
        };
        load();
      },[]);

      useEffect(()=>{fetchSI();},[fetchSI]);

      /* Re-fetch al cambiar filtros de dimensión (debounce 500ms) */
      const[f,sf]=useState({...INIT_F});
      const[fSO,sfSO]=useState({...INIT_F});
      const[soFilterOpen,setSoFilterOpen]=useState(false);
      const INIT_F_INV={Marca:null,Cat:null,Cadena:null};
      const[fInv,setFInv]=useState({...INIT_F_INV});
      const[invFilterOpen,setInvFilterOpen]=useState(false);
      const[ti,setTi]=useState({...INIT_TI});
      useEffect(()=>{
        if(apiLoading)return;
        const timer=setTimeout(()=>fetchSI(f,true),500);
        return()=>clearTimeout(timer);
      },[f,apiLoading,fetchSI]);

      /* ── Derivar datos de gráficas desde apiAgg ── */
      const fdBase=useMemo(()=>ti.gran==="day"?apiAgg?.heatmap||[]:apiAgg?.timeseries||[],[apiAgg,ti.gran]);
      const tiPeriods=useMemo(()=>{const src=ti.gran==="day"?fdBase.filter(r=>(r.FP||0)>0):fdBase;return[...new Set(src.map(r=>getPK(r,ti.gran)))].sort((a,b)=>a-b);},[fdBase,ti.gran]);
      const tiCurKey=useMemo(()=>ti.curKey!==null?ti.curKey:(tiPeriods.length?tiPeriods[tiPeriods.length-1]:null),[tiPeriods,ti.curKey]);
      const tiPrevKey=useMemo(()=>{
        if(ti.prevKey!==null)return ti.prevKey;
        if(ti.rangeMode&&tiCurKey!==null){const idx=tiPeriods.indexOf(tiCurKey);return idx>=4?tiPeriods[idx-4]:(idx>0?tiPeriods[0]:null);}
        if(ti.gran==="year"&&tiCurKey!==null){const ci=tiPeriods.indexOf(tiCurKey);return ci>0?tiPeriods[ci-1]:null;}
        if(ti.curKey!==null)return null;
        return tiPeriods.length>=2?tiPeriods[tiPeriods.length-2]:null;
      },[tiPeriods,ti.prevKey,ti.curKey,ti.gran,ti.rangeMode,tiCurKey]);
      const tiCur=useMemo(()=>filterTiCur(fdBase,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[fdBase,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiPrev=useMemo(()=>filterTiPrev(fdBase,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[fdBase,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const customers=useMemo(()=>apiAgg?.customers||[],[apiAgg]);
      const tiCurCust=useMemo(()=>filterTiCur(customers,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,customers),[customers,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiPrevCust=useMemo(()=>filterTiPrev(customers,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[customers,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurKam=useMemo(()=>filterTiCur(apiAgg?.kam||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.kam||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurCanal=useMemo(()=>filterTiCur(apiAgg?.canal||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.canal||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurStatus=useMemo(()=>filterTiCur(apiAgg?.status||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.status||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurProds=useMemo(()=>filterTiCur(apiAgg?.products||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.products||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurProdsFiltered=useMemo(()=>f.Item?tiCurProds.filter(r=>r.ItemName===f.Item):tiCurProds,[tiCurProds,f.Item]);
      const tiCurCustFiltered=useMemo(()=>f.Card?tiCurCust.filter(r=>(r.CardCode||r.Card)===f.Card):tiCurCust,[tiCurCust,f.Card]);
      const fdFiltered=useMemo(()=>{if(f.Item)return(apiAgg?.products||[]).filter(r=>r.ItemName===f.Item);return fdBase;},[fdBase,f.Item,apiAgg]);
      const tiCurFd=useMemo(()=>(f.Item||f.Card)?filterTiCur(fdFiltered,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode):tiCur,[fdFiltered,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode,f.Item,f.Card,tiCur]);
      const tiPrevFd=useMemo(()=>(f.Item||f.Card)?filterTiPrev(fdFiltered,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode):tiPrev,[fdFiltered,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode,f.Item,f.Card,tiPrev]);

      /* ── Sell OUT ── */
      const[soApiAgg,setSoApiAgg]=useState(null);
      const[soApiLoading,setSoApiLoading]=useState(true);
      const[soApiFiltering,setSoApiFiltering]=useState(false);
      const[soApiError,setSoApiError]=useState(null);
      const[tiSO,setTiSO]=useState({...INIT_TI});

      const fetchSO=useCallback((filters={},isFilter=false)=>{
        const p=new URLSearchParams();
        Object.entries(filters).forEach(([k,v])=>{if(v!==null&&v!==undefined)p.set(k,v);});
        const qs=p.toString();
        if(isFilter)setSoApiFiltering(true);
        const load=()=>{
          apiFetch(API_BASE+"/api/sell-out/aggregate"+(qs?"?"+qs:""))
            .then(r=>r.json())
            .then(j=>{
              if(j.loading){setTimeout(load,2000);return;}
              if(j.error){setSoApiError(j.error);setSoApiLoading(false);setSoApiFiltering(false);return;}
              setSoApiAgg(j);setSoApiLoading(false);setSoApiFiltering(false);
            })
            .catch(e=>{setSoApiError("No se pudo conectar a la API: "+e.message);setSoApiLoading(false);setSoApiFiltering(false);});
        };
        load();
      },[]);

      useEffect(()=>{fetchSO();},[fetchSO]);
      useEffect(()=>{
        if(soApiLoading)return;
        const timer=setTimeout(()=>fetchSO(fSO,true),500);
        return()=>clearTimeout(timer);
      },[fSO,soApiLoading,fetchSO]);

      const soFdBase=useMemo(()=>tiSO.gran==="day"?soApiAgg?.heatmap||[]:soApiAgg?.timeseries||[],[soApiAgg,tiSO.gran]);
      const soTiPeriods=useMemo(()=>{const src=tiSO.gran==="day"?soFdBase.filter(r=>(r.FP||0)>0):soFdBase;return[...new Set(src.map(r=>getPK(r,tiSO.gran)))].sort((a,b)=>a-b);},[soFdBase,tiSO.gran]);
      const soTiCurKey=useMemo(()=>tiSO.curKey!==null?tiSO.curKey:(soTiPeriods.length?soTiPeriods[soTiPeriods.length-1]:null),[soTiPeriods,tiSO.curKey]);
      const soTiPrevKey=useMemo(()=>{
        if(tiSO.prevKey!==null)return tiSO.prevKey;
        if(tiSO.rangeMode&&soTiCurKey!==null){const idx=soTiPeriods.indexOf(soTiCurKey);return idx>=4?soTiPeriods[idx-4]:(idx>0?soTiPeriods[0]:null);}
        if(tiSO.gran==="year"&&soTiCurKey!==null){const idx=soTiPeriods.indexOf(soTiCurKey);return idx>0?soTiPeriods[idx-1]:null;}
        if(tiSO.curKey!==null)return null;
        return soTiPeriods.length>=2?soTiPeriods[soTiPeriods.length-2]:null;
      },[soTiPeriods,tiSO.prevKey,tiSO.curKey,tiSO.gran,tiSO.rangeMode,soTiCurKey]);

      const soTiCurProds=useMemo(()=>filterTiCur(soApiAgg?.products||[],tiSO.gran,soTiCurKey,soTiPrevKey,tiSO.rangeMode,soApiAgg?.products||[]),[soApiAgg,soTiCurKey,soTiPrevKey,tiSO.gran,tiSO.rangeMode]);
      const soTiPrevProds=useMemo(()=>filterTiPrev(soApiAgg?.products||[],tiSO.gran,soTiCurKey,soTiPrevKey,tiSO.rangeMode),[soApiAgg,soTiCurKey,soTiPrevKey,tiSO.gran,tiSO.rangeMode]);

      /* ── Inventarios ── */
      const[invApiAgg,setInvApiAgg]=useState(null);
      const[invLoading,setInvLoading]=useState(true);
      const[invError,setInvError]=useState(null);
      const[tiInv,setTiInv]=useState({...INIT_TI});
      const fetchINV=useCallback((tI,fI={})=>{
        const p=new URLSearchParams();
        if(tI&&tI.curKey!==null){
          if(tI.gran==="year"){p.set("ano",tI.curKey);}
          else if(tI.gran==="month"){p.set("ano",Math.floor(tI.curKey/100));p.set("mes",tI.curKey%100);}
          else{p.set("ano",Math.floor(tI.curKey/100));p.set("sem",tI.curKey%100);}
        }
        if(fI.Marca)p.set("marca",fI.Marca);
        if(fI.Cat)p.set("cat",fI.Cat);
        if(fI.Cadena)p.set("cadena",fI.Cadena);
        setInvLoading(true);
        apiFetch(API_BASE+"/api/inventario/aggregate"+(p.toString()?"?"+p:""))
          .then(r=>r.json())
          .then(d=>{if(d.loading){setTimeout(()=>fetchINV(tI,fI),2000);return;}if(d.error){setInvError(d.error);setInvLoading(false);return;}setInvApiAgg(d);setInvLoading(false);})
          .catch(e=>{setInvError(e.message);setInvLoading(false);});
      },[]);
      useEffect(()=>{fetchINV(tiInv,fInv);},[fetchINV]);
      useEffect(()=>{fetchINV(tiInv,fInv);},[tiInv,fInv]);
      const invFdBase=useMemo(()=>invApiAgg?.timeseries||[],[invApiAgg]);
      const invTiPeriods=useMemo(()=>[...new Set(invFdBase.map(r=>getPK(r,tiInv.gran)))].sort((a,b)=>a-b),[invFdBase,tiInv.gran]);
      const invTiCurKey=useMemo(()=>tiInv.curKey!==null?tiInv.curKey:(invTiPeriods.length?invTiPeriods[invTiPeriods.length-1]:null),[invTiPeriods,tiInv.curKey]);
      const invTiPrevKey=useMemo(()=>{if(invTiCurKey===null)return null;const i=invTiPeriods.indexOf(invTiCurKey);return i>0?invTiPeriods[i-1]:null;},[invTiPeriods,invTiCurKey]);

      /* ── Product & weekly metrics (Inventarios) ── */
      const[invProdMetrics,setInvProdMetrics]=useState(null);
      const[invWeeklyMetrics,setInvWeeklyMetrics]=useState(null);
      const[invCoverage,setInvCoverage]=useState({products:{},clients:{}});
      useEffect(()=>{
        apiFetch(API_BASE+"/api/inventario/product-metrics")
          .then(r=>r.json()).then(d=>{if(!d.loading)setInvProdMetrics(d);}).catch(()=>{});
        apiFetch(API_BASE+"/api/inventario/weekly-metrics")
          .then(r=>r.json()).then(d=>{if(!d.loading)setInvWeeklyMetrics(d);}).catch(()=>{});
        apiFetch(API_BASE+"/api/inventario/coverage")
          .then(r=>r.json()).then(d=>{if(!d.loading)setInvCoverage(d);}).catch(()=>{});
      },[]);

      /* ── Growth Notifications (Sell IN only) ── */
      const growthNotifs=useMemo(()=>{
        if(!tiCur.length||!tiPrev.length)return[];
        const aggBy=(data,key)=>{const m={};data.forEach(r=>{if(!r[key])return;m[r[key]]=(m[r[key]]||0)+(r.FP||0);});return m;};
        const growth=(cur,prev)=>prev>0?(cur-prev)/prev:null;
        const curMarca=aggBy(tiCur,"Marca");const prevMarca=aggBy(tiPrev,"Marca");
        const curSubM=aggBy(tiCur,"Submarca");const prevSubM=aggBy(tiPrev,"Submarca");
        const curCat=aggBy(tiCur,"Cat");const prevCat=aggBy(tiPrev,"Cat");
        const curSubC=aggBy(tiCur,"Sub");const prevSubC=aggBy(tiPrev,"Sub");
        const totalCur=Object.values(curMarca).reduce((s,v)=>s+v,0)||1;
        const parentMap=(data,child,parent)=>{const m={};data.forEach(r=>{if(r[child]&&r[parent]&&!m[r[child]])m[r[child]]=r[parent];});return m;};
        const subMarcaParent=parentMap(tiCur,"Submarca","Marca");
        const subCatParent=parentMap(tiCur,"Sub","Cat");
        const notifs=[];
        Object.entries(curSubM).forEach(([sm,curFP])=>{
          const prevFP=prevSubM[sm]||0;
          const gSub=growth(curFP,prevFP);
          if(gSub===null)return;
          const pb=subMarcaParent[sm];
          if(!pb)return;
          const gBrand=growth(curMarca[pb]||0,prevMarca[pb]||0);
          if(gBrand===null)return;
          const pct=curFP/totalCur;
          if(gSub>gBrand&&pct>0.01)notifs.push({type:"submarca",name:sm,parent:pb,growth:gSub,parentGrowth:gBrand,fp:curFP,pct,diff:gSub-gBrand});
        });
        Object.entries(curSubC).forEach(([sc,curFP])=>{
          const prevFP=prevSubC[sc]||0;
          const gSub=growth(curFP,prevFP);
          if(gSub===null)return;
          const pc=subCatParent[sc];
          if(!pc)return;
          const gCat=growth(curCat[pc]||0,prevCat[pc]||0);
          if(gCat===null)return;
          const pct=curFP/totalCur;
          if(gSub>gCat&&pct>0.01)notifs.push({type:"subcategoria",name:sc,parent:pc,growth:gSub,parentGrowth:gCat,fp:curFP,pct,diff:gSub-gCat});
        });
        return notifs.sort((a,b)=>b.diff-a.diff);
      },[tiCur,tiPrev]);

      const growthNotifsSO=useMemo(()=>{
        if(!soTiCurProds.length||!soTiPrevProds.length)return[];
        const aggBy=(data,key)=>{const m={};data.forEach(r=>{if(!r[key])return;m[r[key]]=(m[r[key]]||0)+(r.FP||0);});return m;};
        const growth=(cur,prev)=>prev>0?(cur-prev)/prev:null;
        const curMarca=aggBy(soTiCurProds,"Marca");const prevMarca=aggBy(soTiPrevProds,"Marca");
        const curSubM=aggBy(soTiCurProds,"Submarca");const prevSubM=aggBy(soTiPrevProds,"Submarca");
        const curCat=aggBy(soTiCurProds,"Cat");const prevCat=aggBy(soTiPrevProds,"Cat");
        const curSubC=aggBy(soTiCurProds,"Sub");const prevSubC=aggBy(soTiPrevProds,"Sub");
        const totalCur=Object.values(curMarca).reduce((s,v)=>s+v,0)||1;
        const parentMap=(data,child,parent)=>{const m={};data.forEach(r=>{if(r[child]&&r[parent]&&!m[r[child]])m[r[child]]=r[parent];});return m;};
        const subMarcaParent=parentMap(soTiCurProds,"Submarca","Marca");
        const subCatParent=parentMap(soTiCurProds,"Sub","Cat");
        const notifs=[];
        Object.entries(curSubM).forEach(([sm,curFP])=>{const prevFP=prevSubM[sm]||0;const gSub=growth(curFP,prevFP);if(gSub===null)return;const pb=subMarcaParent[sm];if(!pb)return;const gBrand=growth(curMarca[pb]||0,prevMarca[pb]||0);if(gBrand===null)return;const pct=curFP/totalCur;if(gSub>gBrand&&pct>0.01)notifs.push({type:"submarca",name:sm,parent:pb,growth:gSub,parentGrowth:gBrand,fp:curFP,pct,diff:gSub-gBrand});});
        Object.entries(curSubC).forEach(([sc,curFP])=>{const prevFP=prevSubC[sc]||0;const gSub=growth(curFP,prevFP);if(gSub===null)return;const pc=subCatParent[sc];if(!pc)return;const gCat=growth(curCat[pc]||0,prevCat[pc]||0);if(gCat===null)return;const pct=curFP/totalCur;if(gSub>gCat&&pct>0.01)notifs.push({type:"subcategoria",name:sc,parent:pc,growth:gSub,parentGrowth:gCat,fp:curFP,pct,diff:gSub-gCat});});
        return notifs.sort((a,b)=>b.diff-a.diff);
      },[soTiCurProds,soTiPrevProds]);

      const correctionNotifs=useMemo(()=>soApiAgg?.corrections||[],[soApiAgg]);
      const retroactiveAdds=useMemo(()=>soApiAgg?.retroactive_adds||[],[soApiAgg]);

      const TAG_PRIORITY={"STOCK MUERTO":0,"VENTA DETENIDA":1,"CAÍDA DE DEMANDA":2};
      const growthNotifsInv=useMemo(()=>{
        if(!invApiAgg?.tactics)return[];
        const notifs=[];
        Object.entries(invApiAgg.tactics).forEach(([range,items])=>{
          (items||[]).filter(x=>x.tag in TAG_PRIORITY).forEach(item=>{
            notifs.push({type:item.tag,name:item.name||item.ItemName,range,tag:item.tag,tactic:item.tactic,dias:item.dias});
          });
        });
        return notifs.sort((a,b)=>(TAG_PRIORITY[a.tag]??9)-(TAG_PRIORITY[b.tag]??9));
      },[invApiAgg]);

      /* ── Historial persistente de notificaciones ── */
      const[siNotifHistory,setSiNotifHistory]=useState(()=>{try{return JSON.parse(localStorage.getItem(NOTIF_LS_KEY)||"[]");}catch{return[];}});
      const[soNotifHistory,setSoNotifHistory]=useState(()=>{try{return JSON.parse(localStorage.getItem(NOTIF_LS_KEY_SO)||"[]");}catch{return[];}});
      const[invNotifHistory,setInvNotifHistory]=useState(()=>{try{return JSON.parse(localStorage.getItem(NOTIF_LS_KEY_INV)||"[]");}catch{return[];}});

      /* ── Notificaciones: estado de leídas por sección ── */
      const[siSeenSet,setSiSeenSet]=useState(()=>{try{return new Set(JSON.parse(localStorage.getItem("si_seen_notifs")||"[]"));}catch{return new Set();}});
      const[soSeenSet,setSoSeenSet]=useState(()=>{try{return new Set(JSON.parse(localStorage.getItem("so_seen_notifs")||"[]"));}catch{return new Set();}});
      const[invSeenSet,setInvSeenSet]=useState(()=>{try{return new Set(JSON.parse(localStorage.getItem("inv_seen_notifs")||"[]"));}catch{return new Set();}});
      const siUnread=useMemo(()=>growthNotifs.filter(n=>!siSeenSet.has(n.type+"|"+n.name)).length,[growthNotifs,siSeenSet]);
      const soUnread=useMemo(()=>growthNotifsSO.filter(n=>!soSeenSet.has(n.type+"|"+n.name)).length+correctionNotifs.filter(c=>!soSeenSet.has("corr|"+c.cliente+"|"+c.codigoSap+"|"+c.fecha)).length+retroactiveAdds.filter(a=>!soSeenSet.has("add|"+a.cliente+"|"+a.codigoSap+"|"+a.fechaVenta)).length,[growthNotifsSO,correctionNotifs,retroactiveAdds,soSeenSet]);
      const invUnread=useMemo(()=>growthNotifsInv.filter(n=>!invSeenSet.has(n.tag+"|"+n.name+"|"+n.range)).length,[growthNotifsInv,invSeenSet]);
      const markSiRead=()=>{const s=new Set(growthNotifs.map(n=>n.type+"|"+n.name));setSiSeenSet(s);try{localStorage.setItem("si_seen_notifs",JSON.stringify([...s]));}catch{}};
      const markSoRead=()=>{const s=new Set([...growthNotifsSO.map(n=>n.type+"|"+n.name),...correctionNotifs.map(c=>"corr|"+c.cliente+"|"+c.codigoSap+"|"+c.fecha),...retroactiveAdds.map(a=>"add|"+a.cliente+"|"+a.codigoSap+"|"+a.fechaVenta)]);setSoSeenSet(s);try{localStorage.setItem("so_seen_notifs",JSON.stringify([...s]));}catch{}};
      const markInvRead=()=>{const s=new Set(growthNotifsInv.map(n=>n.tag+"|"+n.name+"|"+n.range));setInvSeenSet(s);try{localStorage.setItem("inv_seen_notifs",JSON.stringify([...s]));}catch{}};

      /* ── Persistir historial INV en localStorage ── */
      useEffect(()=>{
        if(!growthNotifsInv.length)return;
        const now=Date.now();
        setInvNotifHistory(prev=>{
          let updated=[...prev];
          growthNotifsInv.forEach(n=>{
            const key=n.tag+"|"+n.name+"|"+n.range;
            const idx=updated.findIndex(h=>h.key===key);
            if(idx>=0){updated[idx]={...updated[idx],lastSeen:now};}
            else{updated.push({key,type:n.tag,name:n.name,range:n.range,tag:n.tag,tactic:n.tactic,dias:n.dias,firstSeen:now,lastSeen:now});}
          });
          try{localStorage.setItem(NOTIF_LS_KEY_INV,JSON.stringify(updated));}catch{}
          return updated;
        });
      },[growthNotifsInv]);
      const _persistNotifs=(setHist,lsKey,notifs,curKey,prevKey,gran)=>{
        if(!notifs.length)return;
        const now=Date.now();
        setHist(prev=>{
          const updated=[...prev];
          notifs.forEach(n=>{
            const key=n.type+":"+n.name+":"+n.parent;
            const idx=updated.findIndex(e=>e.key===key);
            const occ={ts:now,growth:n.growth,parentGrowth:n.parentGrowth,pct:n.pct,fp:n.fp,diff:n.diff,curKey,prevKey,gran};
            if(idx>=0){
              const alreadyThisPeriod=updated[idx].occurrences.some(o=>o.curKey===curKey&&o.prevKey===prevKey);
              if(!alreadyThisPeriod)updated[idx]={...updated[idx],lastSeen:now,occurrences:[...updated[idx].occurrences,occ]};
            }else{
              updated.push({key,type:n.type,name:n.name,parent:n.parent,firstSeen:now,lastSeen:now,occurrences:[occ]});
            }
          });
          try{localStorage.setItem(lsKey,JSON.stringify(updated));}catch{}
          return updated;
        });
      };
      useEffect(()=>{if(tiCurKey==null||tiPrevKey==null)return;_persistNotifs(setSiNotifHistory,NOTIF_LS_KEY,growthNotifs,tiCurKey,tiPrevKey,ti.gran);},[growthNotifs,tiCurKey,tiPrevKey]);
      useEffect(()=>{if(soTiCurKey==null||soTiPrevKey==null)return;_persistNotifs(setSoNotifHistory,NOTIF_LS_KEY_SO,growthNotifsSO,soTiCurKey,soTiPrevKey,tiSO.gran);},[growthNotifsSO,soTiCurKey,soTiPrevKey]);

      const[mode,setMode]=useState("dark");
      const[section,setSection]=useState("sell-in");
      const[navCollapsed,setNavCollapsed]=useState(false);
      const[filterOpen,setFilterOpen]=useState(false);
      const[siNotifOpen,setSiNotifOpen]=useState(false);
      const[soNotifOpen,setSoNotifOpen]=useState(false);
      const[invNotifOpen,setInvNotifOpen]=useState(false);
      const[noOl,setNoOl]=useState(false);
      const[noOlSO,setNoOlSO]=useState(false);
      const t=TH[mode];
      useEffect(()=>{document.body.style.background=t.bg;document.documentElement.style.background=t.bg;},[t.bg]);

      const af=Object.entries(f).filter(([,v])=>v!==null);
      const soAf=Object.entries(fSO).filter(([,v])=>v!==null);
      const invAf=Object.entries(fInv).filter(([,v])=>v!==null);
      const fL={Cat:"Categoría",Sub:"Subcategoría",Card:"Cliente",KAM:"Vendedor",Item:"Producto",Ano:"Año",Mes:"Mes",Dia:"Día",Dow:"Día sem.",Wom:"Semana mes",Sem:"Semana",Canal:"Canal",Negocio:"Negocio",Giro:"Giro",Marca:"Marca",Submarca:"Submarca",ProdStatus:"Estatus",Ciudad:"Ciudad"};
      const cd={background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,borderRadius:18,padding:22,boxShadow:t.sh,border:"1px solid "+t.bd};
      const sT=window.innerWidth<=768?{"sell-in":"Sell IN","sell-out":"Sell OUT","inventarios":"Inventarios","budget":"Budget","control":"Control"}:{"sell-in":"Sell IN Dashboard","sell-out":"Sell OUT Dashboard","inventarios":"Inventarios Dashboard","budget":"Budget Dashboard","control":"Control de Datos"};
      const periodActive=ti.curKey!==null;
      const soPeriodActive=tiSO.curKey!==null;
      const ac=af.length+(periodActive?1:0);
      const soAc=soAf.length+(soPeriodActive?1:0);
      const invAc=invAf.length;

      if(apiLoading)return<div style={{fontFamily:"'Montserrat',sans-serif",background:"#080809",minHeight:"100vh",display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",gap:16}}><div style={{width:48,height:48,border:"4px solid rgba(200,169,110,0.18)",borderTop:"4px solid #c8a96e",borderRadius:"50%",animation:"spin 1s linear infinite"}}/><div style={{color:"#c8a96e",fontSize:14,fontWeight:300,letterSpacing:"0.06em"}}>Cargando datos desde SAP HANA...</div><style>{"@keyframes spin{to{transform:rotate(360deg)}}"}</style></div>;
      if(apiError)return<div style={{fontFamily:"'Montserrat',sans-serif",background:"#080809",minHeight:"100vh",display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",gap:16}}><div style={{fontSize:40}}>⚠️</div><div style={{color:"#f87171",fontSize:14,fontWeight:300,maxWidth:400,textAlign:"center"}}>{apiError}</div><div style={{color:"rgba(255,255,255,0.35)",fontSize:12,fontWeight:300}}>Asegurate de que el backend está corriendo en localhost:8000</div><button onClick={()=>{setApiError(null);setApiLoading(true);fetchSI();}} style={{marginTop:8,background:"rgba(200,169,110,0.12)",color:"#c8a96e",border:"1px solid rgba(200,169,110,0.3)",borderRadius:10,padding:"10px 24px",fontSize:13,fontWeight:400,cursor:"pointer",letterSpacing:"0.06em"}}>Reintentar</button></div>;
      const isDark=mode==="dark";
      const orb1=isDark?"transparent":"rgba(91,33,182,0.055)";
      const orb2=isDark?"transparent":"rgba(124,58,237,0.035)";
      const orb3=isDark?"transparent":"rgba(91,33,182,0.025)";
      return <div style={{fontFamily:"'Montserrat',sans-serif",background:t.bg,position:"fixed",top:0,right:0,bottom:0,left:0,overflowX:"clip",display:"flex"}}>
        {!isDark&&<>
          <div className="dash-orb" style={{top:"-18%",right:"8%",width:"48vw",height:"48vh",background:"radial-gradient(ellipse at center,"+orb1+",transparent 70%)",animation:"ambOrb 24s ease-in-out infinite"}}/>
          <div className="dash-orb" style={{bottom:"-12%",left:"18%",width:"38vw",height:"38vh",background:"radial-gradient(ellipse at center,"+orb2+",transparent 70%)",animation:"ambOrb2 30s ease-in-out infinite"}}/>
          <div className="dash-orb" style={{top:"40%",right:"35%",width:"25vw",height:"25vh",background:"radial-gradient(ellipse at center,"+orb3+",transparent 70%)",animation:"ambOrb 38s ease-in-out infinite reverse"}}/>
        </>}
        <NavSidebar section={section} setSection={setSection} mode={mode} collapsed={navCollapsed} setCollapsed={setNavCollapsed}/>
        <div style={{marginLeft:window.innerWidth<=768?0:(navCollapsed?0:220),flex:1,padding:22,height:"100%",overflowY:"auto",overflowX:"hidden",transition:"margin-left 0.25s cubic-bezier(0.4,0,0.2,1)"}}>
          <div style={{maxWidth:1580,margin:"0 auto"}}>
            {/* TOP BAR */}
            <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12,flexWrap:"wrap",gap:12,position:"sticky",top:0,zIndex:165,background:t.bg,paddingTop:8,paddingBottom:6}}>
              <div style={{display:"flex",alignItems:"center",gap:10}}>
                {navCollapsed&&<button onClick={()=>setNavCollapsed(false)} aria-label="Abrir navegación" title="Abrir navegación" style={{background:"transparent",border:"1px solid "+t.bd,borderRadius:10,width:40,height:40,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:t.t2,flexShrink:0}}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2"><line x1="3" y1="6" x2="21" y2="6"/><line x1="3" y1="12" x2="21" y2="12"/><line x1="3" y1="18" x2="21" y2="18"/></svg>
                </button>}
                <div>
                  <div style={{fontSize:20,fontWeight:200,color:t.tx,letterSpacing:"0.06em"}}>{sT[section]}</div>
                  <div style={{fontSize:7,color:t.t3,marginTop:3,fontWeight:300,letterSpacing:"0.06em"}}>Click en cualquier elemento para filtrar</div>
                </div>
              </div>
              <div style={{display:"flex",alignItems:"center",gap:8}}>
                {(apiFiltering||soApiFiltering)&&<div style={{position:"fixed",inset:0,display:"flex",alignItems:"center",justifyContent:"center",zIndex:9000,background:"rgba(0,0,0,0.12)",backdropFilter:"blur(3px)"}}><div style={{background:t.cd,border:"1px solid "+t.bd,borderRadius:18,padding:"22px 36px",display:"flex",alignItems:"center",gap:14,boxShadow:"0 12px 40px rgba(0,0,0,0.25)",backdropFilter:"blur(20px)"}}><div style={{width:22,height:22,border:"3px solid "+t.ac+"40",borderTop:"3px solid "+t.ac,borderRadius:"50%",animation:"spin 0.8s linear infinite",flexShrink:0}}/><div style={{fontSize:14,fontWeight:700,color:t.tx,letterSpacing:"0.01em"}}>Aplicando filtros...</div></div></div>}
                {(section==="sell-in"||section==="sell-out")&&window.innerWidth<=1024&&<TimeBar ti={section==="sell-in"?ti:tiSO} setTi={section==="sell-in"?setTi:setTiSO} tiPeriods={section==="sell-in"?tiPeriods:soTiPeriods} tiCurKey={section==="sell-in"?tiCurKey:soTiCurKey} tiPrevKey={section==="sell-in"?tiPrevKey:soTiPrevKey} t={t} embedded={true}/>}
                {section!=="budget"&&(()=>{const mob768=window.innerWidth<=768;const curAc=section==="sell-out"?soAc:section==="inventarios"?invAc:ac;const openFn=section==="sell-out"?()=>setSoFilterOpen(true):section==="inventarios"?()=>setInvFilterOpen(true):()=>setFilterOpen(true);return<button onClick={openFn} style={{background:curAc>0?t.ac+"18":t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,color:curAc>0?t.ac:t.t2,border:"1px solid "+(curAc>0?t.ac+"40":t.bd),borderRadius:12,padding:mob768?"10px":"10px 16px",width:mob768?42:undefined,height:mob768?42:undefined,justifyContent:"center",fontSize:12,fontWeight:400,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",gap:8,boxShadow:t.sh,letterSpacing:"0.06em"}}><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/></svg>{!mob768&&"Filtros"}{!mob768&&curAc>0&&<span style={{background:"rgba(255,255,255,0.12)",color:t.ac,borderRadius:8,padding:"1px 7px",fontSize:9.5,fontWeight:400,border:"1px solid "+t.ac+"30"}}>{curAc}</span>}</button>;})()}
                {window.innerWidth<=768&&(section==="sell-in"||section==="sell-out")&&<button onClick={section==="sell-in"?()=>setNoOl(p=>!p):()=>setNoOlSO(p=>!p)} title="Sin Outliers" style={{background:(section==="sell-in"?noOl:noOlSO)?"#F59E0B":"#F59E0B18",color:(section==="sell-in"?noOl:noOlSO)?"#FFF":"#F59E0B",border:"1px solid #F59E0B40",borderRadius:12,width:42,height:42,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",boxShadow:t.sh,flexShrink:0,transition:"all 0.2s"}}><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg></button>}
                <button onClick={()=>setMode(mode==="light"?"dark":"light")} style={{background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,color:t.t2,border:"1px solid "+t.bd,borderRadius:12,width:42,height:42,fontSize:16,fontWeight:400,cursor:"pointer",display:"flex",alignItems:"center",justifyContent:"center",boxShadow:t.sh,flexShrink:0}}>{mode==="light"?"🌙":"☀️"}</button>
                {(()=>{
                  if(section==="budget")return null;
                  const notifOpen=section==="sell-in"?siNotifOpen:section==="sell-out"?soNotifOpen:invNotifOpen;
                  const handleOpen=section==="sell-in"?()=>{markSiRead();setSiNotifOpen(true);}:section==="sell-out"?()=>{markSoRead();setSoNotifOpen(true);}:()=>{markInvRead();setInvNotifOpen(true);};
                  const notifCount=section==="sell-in"?siUnread:section==="sell-out"?soUnread:invUnread;
                  return<div style={{position:"relative"}}>
                    <button onClick={handleOpen} style={{background:notifOpen?t.ac+"20":t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,color:notifOpen?t.ac:t.t2,border:"1px solid "+(notifOpen?t.ac+"50":t.bd),borderRadius:12,width:42,height:42,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",boxShadow:t.sh,flexShrink:0}}>
                      <svg width="17" height="17" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M18 8A6 6 0 006 8c0 7-3 9-3 9h18s-3-2-3-9"/><path d="M13.73 21a2 2 0 01-3.46 0"/></svg>
                    </button>
                    {notifCount>0&&<div style={{position:"absolute",top:-4,right:-4,width:17,height:17,borderRadius:"50%",background:t.ne,border:"2px solid "+t.bg,fontSize:8.5,fontWeight:500,color:"#FFF",display:"flex",alignItems:"center",justifyContent:"center",zIndex:2}}>{notifCount}</div>}
                  </div>;
                })()}
              </div>
            </div>
            {/* STICKY TOP CONTROLS */}
            <div style={{position:"sticky",top:55,zIndex:150,display:"flex",flexDirection:"column",gap:10,marginBottom:14,background:t.bg,paddingBottom:4}}>
              {section==="sell-in"&&(()=>{const mob=window.innerWidth<=768;const isTab=window.innerWidth<=1024;const noOlBtn=<button onClick={()=>setNoOl(p=>!p)} title="Sin Outliers" style={{flexShrink:0,padding:mob?"7px":"7px 14px",fontSize:11,fontWeight:700,borderRadius:10,background:noOl?"#F59E0B":"#F59E0B18",color:noOl?"#FFF":"#F59E0B",border:"1px solid #F59E0B40",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s",display:"flex",alignItems:"center",gap:6,whiteSpace:"nowrap"}}><svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"><circle cx="12"cy="12"r="10"/><line x1="12"y1="8"x2="12"y2="12"/><line x1="12"y1="16"x2="12.01"y2="16"/></svg>{!mob&&(noOl?"Sin Outliers ✓":"Sin Outliers")}</button>;if(mob)return null;if(isTab)return<div style={{display:"flex",justifyContent:"flex-end"}}>{noOlBtn}</div>;return<div style={{display:"flex",alignItems:"center",gap:8}}><div style={{flex:1}}><TimeBar ti={ti} setTi={setTi} tiPeriods={tiPeriods} tiCurKey={tiCurKey} tiPrevKey={tiPrevKey} t={t}/></div>{noOlBtn}</div>;})()}
              {section==="sell-out"&&(()=>{const mob=window.innerWidth<=768;const isTab=window.innerWidth<=1024;const noOlBtn=<button onClick={()=>setNoOlSO(p=>!p)} title="Sin Outliers" style={{flexShrink:0,padding:mob?"7px":"7px 14px",fontSize:11,fontWeight:700,borderRadius:10,background:noOlSO?"#F59E0B":"#F59E0B18",color:noOlSO?"#FFF":"#F59E0B",border:"1px solid #F59E0B40",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s",display:"flex",alignItems:"center",gap:6,whiteSpace:"nowrap"}}><svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"><circle cx="12"cy="12"r="10"/><line x1="12"y1="8"x2="12"y2="12"/><line x1="12"y1="16"x2="12.01"y2="16"/></svg>{!mob&&(noOlSO?"Sin Outliers ✓":"Sin Outliers")}</button>;if(mob)return null;if(isTab)return<div style={{display:"flex",justifyContent:"flex-end"}}>{noOlBtn}</div>;return<div style={{display:"flex",alignItems:"center",gap:8}}><div style={{flex:1}}><TimeBar ti={tiSO} setTi={setTiSO} tiPeriods={soTiPeriods} tiCurKey={soTiCurKey} tiPrevKey={soTiPrevKey} t={t}/></div>{noOlBtn}</div>;})()}
              {section==="sell-in"&&(af.length>0||periodActive)&&(
                <div style={{display:"flex",alignItems:"center",gap:6,flexWrap:"wrap",padding:"8px 14px",background:t.cd,borderRadius:12,border:"1px solid "+t.bd,boxShadow:"0 4px 16px rgba(0,0,0,0.1)",backdropFilter:"blur(6px)"}}>
                  <span style={{fontSize:10,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.8,marginRight:2}}>Filtros activos:</span>
                  {periodActive&&<span style={{display:"inline-flex",alignItems:"center",gap:4,background:"rgba(139,92,246,0.15)",color:"#A78BFA",fontSize:11,fontWeight:700,padding:"3px 10px",borderRadius:20,border:"1px solid rgba(139,92,246,0.35)"}}>🗓 {fmtPK(tiCurKey,ti.gran)}<span onClick={()=>setTi(p=>({...p,curKey:null,prevKey:null}))} style={{cursor:"pointer",fontSize:13,marginLeft:2,lineHeight:1,opacity:0.8}}>×</span></span>}
                  {af.map(([k,v])=><span key={k} style={{display:"inline-flex",alignItems:"center",gap:4,background:t.ac+"18",color:t.ac,fontSize:11,fontWeight:700,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ac+"40"}}>{fL[k]}: {k==="Mes"?MOF[v-1]:k==="Dow"?DOW_FULL[v]:k==="Wom"?"Sem "+v:v}<span onClick={()=>sf(p=>({...p,[k]:null}))} style={{cursor:"pointer",fontSize:13,marginLeft:2,lineHeight:1,opacity:0.8}}>×</span></span>)}
                  <span onClick={()=>{sf({...INIT_F});setTi(p=>({...p,curKey:null,prevKey:null}));}} style={{fontSize:11,color:t.ne,cursor:"pointer",fontWeight:700,marginLeft:6,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ne+"40",background:t.ne+"12"}}>Limpiar todo ✕</span>
                </div>
              )}
              {section==="sell-out"&&(soAf.length>0||soPeriodActive)&&(
                <div style={{display:"flex",alignItems:"center",gap:6,flexWrap:"wrap",padding:"8px 14px",background:t.cd,borderRadius:12,border:"1px solid "+t.bd,boxShadow:"0 4px 16px rgba(0,0,0,0.1)",backdropFilter:"blur(6px)"}}>
                  <span style={{fontSize:10,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.8,marginRight:2}}>Filtros activos:</span>
                  {soPeriodActive&&<span style={{display:"inline-flex",alignItems:"center",gap:4,background:"rgba(139,92,246,0.15)",color:"#A78BFA",fontSize:11,fontWeight:700,padding:"3px 10px",borderRadius:20,border:"1px solid rgba(139,92,246,0.35)"}}>🗓 {fmtPK(soTiCurKey,tiSO.gran)}<span onClick={()=>setTiSO(p=>({...p,curKey:null,prevKey:null}))} style={{cursor:"pointer",fontSize:13,marginLeft:2,lineHeight:1,opacity:0.8}}>×</span></span>}
                  {soAf.map(([k,v])=><span key={k} style={{display:"inline-flex",alignItems:"center",gap:4,background:t.ac+"18",color:t.ac,fontSize:11,fontWeight:700,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ac+"40"}}>{fL[k]}: {k==="Mes"?MOF[v-1]:k==="Dow"?DOW_FULL[v]:k==="Wom"?"Sem "+v:v}<span onClick={()=>sfSO(p=>({...p,[k]:null}))} style={{cursor:"pointer",fontSize:13,marginLeft:2,lineHeight:1,opacity:0.8}}>×</span></span>)}
                  <span onClick={()=>{sfSO({...INIT_F});setTiSO(p=>({...p,curKey:null,prevKey:null}));}} style={{fontSize:11,color:t.ne,cursor:"pointer",fontWeight:700,marginLeft:6,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ne+"40",background:t.ne+"12"}}>Limpiar todo ✕</span>
                </div>
              )}
              {section==="inventarios"&&invAf.length>0&&(
                <div style={{display:"flex",alignItems:"center",gap:6,flexWrap:"wrap",padding:"8px 14px",background:t.cd,borderRadius:12,border:"1px solid "+t.bd,boxShadow:"0 4px 16px rgba(0,0,0,0.1)",backdropFilter:"blur(6px)"}}>
                  <span style={{fontSize:10,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.8,marginRight:2}}>Filtros activos:</span>
                  {invAf.map(([k,v])=><span key={k} style={{display:"inline-flex",alignItems:"center",gap:4,background:t.ac+"18",color:t.ac,fontSize:11,fontWeight:700,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ac+"40"}}>{fL[k]||k}: {v}<span onClick={()=>setFInv(p=>({...p,[k]:null}))} style={{cursor:"pointer",fontSize:13,marginLeft:2,lineHeight:1,opacity:0.8}}>×</span></span>)}
                  <span onClick={()=>setFInv({...INIT_F_INV})} style={{fontSize:11,color:t.ne,cursor:"pointer",fontWeight:700,marginLeft:6,padding:"3px 10px",borderRadius:20,border:"1px solid "+t.ne+"40",background:t.ne+"12"}}>Limpiar todo ✕</span>
                </div>
              )}
            </div>
            {/* SECTIONS */}
            {section==="sell-in"&&<>
              {tiCurKey!==null&&tiCur.length===0&&<div style={{padding:"14px 20px",borderRadius:12,border:"1px solid "+t.bd,background:t.cd,marginBottom:16,display:"flex",alignItems:"center",gap:10}}><span style={{fontSize:18,opacity:0.5}}>📭</span><span style={{fontSize:12,color:t.t3}}>Sin datos registrados {{"day":"el día","week":"la semana","month":"el mes","quarter":"el trimestre","year":"el año"}[ti.gran]||"en el período"} seleccionado.</span></div>}
              <KR tiCur={tiCurFd} tiPrev={tiPrevFd} tiAll={fdFiltered} gran={ti.gran} tiPrevKey={tiPrevKey} rangeMode={ti.rangeMode} t={t}/>
              <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18,marginBottom:18}}><FullscreenWrapper t={t} cdStyle={cd}><Ar f={f} sf={sf}t={t} d={fdFiltered} ti={ti} setTi={setTi} tiPrevKey={tiPrevKey}/></FullscreenWrapper><FullscreenWrapper t={t} cdStyle={cd}><Sc tiCur={tiCurCust} tiPrev={tiPrevCust} tiCurKey={tiCurKey} tiPrevKey={tiPrevKey} gran={ti.gran} f={f} sf={sf}t={t} dAll={customers} setTi={setTi} noOl={noOl}/></FullscreenWrapper></div>
              <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18,marginBottom:18}}><FullscreenWrapper t={t} cdStyle={cd}><De d={apiAgg?.heatmap||[]} dProds={tiCurProds} f={f} sf={sf}t={t} setTi={setTi} ti={ti} tiPeriods={tiPeriods} gran={ti.gran} tiCurKey={tiCurKey}/></FullscreenWrapper><FullscreenWrapper t={t} cdStyle={cd}><Km d={tiCurKam} dDim={tiCurCanal} dAll={apiAgg?.kam||[]} dCust={tiCurCustFiltered} dStatus={tiCurStatus} f={f} sf={sf}t={t} kamMode={true} noOl={noOl}/></FullscreenWrapper><FullscreenWrapper t={t} cdStyle={cd}><Pa d={tiCurProds} dCust={tiCurCust} f={f} sf={sf}t={t} noOl={noOl}/></FullscreenWrapper></div>
              <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18}}><FullscreenWrapper t={t} cdStyle={cd}><CP d={tiCurProdsFiltered} gran={ti.gran} tiCurKey={tiCurKey} f={f} sf={sf}t={t}/></FullscreenWrapper><FullscreenWrapper t={t} cdStyle={cd}><Pr d={tiCurProdsFiltered} f={f} sf={sf}t={t} prodMetrics={invProdMetrics}/></FullscreenWrapper></div>
            </>}
            {section==="sell-out"&&(
              soApiLoading
                ?<div style={{display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",gap:16,padding:80}}><div style={{width:40,height:40,border:"4px solid rgba(200,169,110,0.18)",borderTop:"4px solid #c8a96e",borderRadius:"50%",animation:"spin 1s linear infinite"}}/><div style={{color:t.t2,fontSize:13,fontWeight:300,letterSpacing:"0.06em"}}>Cargando Sell OUT...</div></div>
                :soApiError
                  ?<div style={{...cd,textAlign:"center",padding:60}}><div style={{fontSize:32,marginBottom:12}}>⚠️</div><div style={{color:"#f87171",fontSize:13,fontWeight:300,marginBottom:8}}>{soApiError}</div><button onClick={()=>{setSoApiError(null);setSoApiLoading(true);fetchSO();}} style={{background:"rgba(200,169,110,0.1)",color:"#c8a96e",border:"1px solid rgba(200,169,110,0.25)",borderRadius:10,padding:"8px 20px",fontSize:12,fontWeight:400,cursor:"pointer",letterSpacing:"0.06em"}}>Reintentar</button></div>
                  :<SellOutSection apiAgg={soApiAgg} t={t} cdStyle={cd} f={fSO} sf={sfSO} filterOpen={soFilterOpen} setFilterOpen={setSoFilterOpen} ti={tiSO} setTi={setTiSO} tiPeriods={soTiPeriods} tiCurKey={soTiCurKey} tiPrevKey={soTiPrevKey} noOl={noOlSO} invCoverage={invCoverage} prodMetrics={invProdMetrics}/>
            )}
            {section==="inventarios"&&<InventarioSection t={t} cdStyle={cd} apiAgg={invApiAgg} loading={invLoading} error={invError} onRetry={()=>{setInvError(null);setInvLoading(true);fetchINV(tiInv,fInv);}}/>}
            {section==="budget"&&<BudgetSection t={t} cdStyle={cd} siApiAgg={apiAgg}/>}
            {section==="control"&&<ControlSection t={t} cdStyle={cd}/>}
          </div>
        </div>
        <FilterSidebar open={filterOpen} onClose={()=>setFilterOpen(false)} f={f} sf={sf} d={[]} filters={apiAgg?.filters||{}} ti={ti} setTi={setTi} tiPeriods={tiPeriods}/>
        <FilterSidebar open={invFilterOpen} onClose={()=>setInvFilterOpen(false)} f={fInv} sf={setFInv} d={[]} filters={invApiAgg?.filters||{}} ti={tiInv} setTi={setTiInv} tiPeriods={invTiPeriods}/>
        <NotificationSidebar open={siNotifOpen} onClose={()=>setSiNotifOpen(false)} notifs={growthNotifs} notifHistory={siNotifHistory} onClearHistory={()=>{setSiNotifHistory([]);try{localStorage.removeItem(NOTIF_LS_KEY);}catch{}}} t={t} tiCurKey={tiCurKey} tiPrevKey={tiPrevKey} gran={ti.gran} sectionMode="si"/>
        <NotificationSidebar open={soNotifOpen} onClose={()=>setSoNotifOpen(false)} notifs={growthNotifsSO} notifHistory={soNotifHistory} onClearHistory={()=>{setSoNotifHistory([]);try{localStorage.removeItem(NOTIF_LS_KEY_SO);}catch{}}} t={t} tiCurKey={soTiCurKey} tiPrevKey={soTiPrevKey} gran={tiSO.gran} sectionMode="so" corrections={correctionNotifs} retroactiveAdds={retroactiveAdds} soSeenSet={soSeenSet}/>
        <NotificationSidebar open={invNotifOpen} onClose={()=>{markInvRead();setInvNotifOpen(false);}} notifs={growthNotifsInv} notifHistory={invNotifHistory} onClearHistory={()=>{setInvNotifHistory([]);setInvSeenSet(new Set());try{localStorage.removeItem(NOTIF_LS_KEY_INV);localStorage.removeItem("inv_seen_notifs");}catch{}}} t={t} tiCurKey={null} tiPrevKey={null} gran="week" sectionMode="inv"/>
        {CONFIG.showBot&&<ChatWidget f={f} t={t}/>}
      </div>;
    }

    const _auth=(()=>{try{return JSON.parse(sessionStorage.getItem("auth_account")||"null");}catch{return null;}})();
    if(!_auth){window.location.replace("login.html");}
    else{const root=ReactDOM.createRoot(document.getElementById("root"));root.render(<Dashboard auth={_auth}/>);}
