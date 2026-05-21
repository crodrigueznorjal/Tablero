    /* ================================================================
     * MÓDULO: budget
     * Sección Budget vs Sell IN — comparación histórica, por producto,
     * por cliente y cruce producto × cliente.
     * Componentes: BudgetSection · BudgetKR · BudgetTimeline · BudgetTable · BudgetCruce
     * ================================================================ */

    /* ── helpers ──────────────────────────────────────────────────────────── */
    const ACH_C  = p => p>=95?"#10B981":p>=80?"#F59E0B":"#EF4444";
    const ACH_BG = p => p>=95?"rgba(16,185,129,0.12)":p>=80?"rgba(245,158,11,0.12)":"rgba(239,68,68,0.12)";
    const ACH_BD = p => p>=95?"rgba(16,185,129,0.3)":p>=80?"rgba(245,158,11,0.3)":"rgba(239,68,68,0.3)";
    const MOS_S  = ["","ene","feb","mar","abr","may","jun","jul","ago","sep","oct","nov","dic"];
    const fmtDate= d=>{if(!d)return"—";const p=d.split("-");return`${parseInt(p[2])} ${MOS_S[parseInt(p[1])]} '${p[0].slice(2)}`;};
    const DIAS_C = n=>n==null?"#6B7280":n<0?"#8B5CF6":n<=14?"#10B981":n<=45?"#F59E0B":n<=90?"#F97316":"#EF4444";
    const DIAS_BG= n=>n==null?"transparent":n<0?"rgba(139,92,246,0.1)":n<=14?"rgba(16,185,129,0.1)":n<=45?"rgba(245,158,11,0.1)":n<=90?"rgba(249,115,22,0.1)":"rgba(239,68,68,0.1)";

    /* ── BudgetKR ─────────────────────────────────────────────────────────── */
    function BudgetKR({bud,siFP,t,cdStyle}){
      const bFP=bud?.kpis?.total_fp||0;
      const gap=siFP-bFP;
      const ach=bFP>0?Math.round((siFP/bFP)*100):null;
      const aC=bud?.kpis?.avg_dias_cli;
      const aP=bud?.kpis?.avg_dias_prod;
      const aCr=bud?.kpis?.avg_dias_cruce;
      const numStyle={fontFamily:"'Montserrat',sans-serif",fontWeight:400,letterSpacing:"-0.4px",fontVariantNumeric:"tabular-nums"};
      const cards=[
        {label:"Budget Objetivo",   sv:F$(bFP),              pct:100,                               subLb:"Cajas · Unidades",          subVal:FN(bud?.kpis?.total_cajas||0)+" · "+FN(bud?.kpis?.total_unidades||0)},
        {label:"Sell IN Real",      sv:F$(siFP),             pct:bFP>0?Math.min(siFP/bFP*100,100):0,subLb:"Solo prods presupuestados",  subVal:ach!=null?ach+"% cumpl.":"—"},
        {label:"Cumplimiento",      sv:ach!=null?ach+"%":"—",pct:ach!=null?Math.min(ach,100):0,     subLb:"Gap vs objetivo",           subVal:(gap>=0?"+":"")+F$(gap)},
        {label:"Días · Clientes",   sv:aC!=null?aC+"d":"—",  pct:aC!=null?Math.min(aC/90*100,100):0,subLb:"Prom. primera venta",       subVal:aC!=null?(aC<=14?"Rápido":aC<=45?"Normal":"Lento"):"Sin datos"},
        {label:"Días · Productos",  sv:aP!=null?aP+"d":"—",  pct:aP!=null?Math.min(aP/90*100,100):0,subLb:"Prom. primera venta",       subVal:aP!=null?(aP<=14?"Rápido":aP<=45?"Normal":"Lento"):"Sin datos"},
        {label:"Días · Prod×Cli",   sv:aCr!=null?aCr+"d":"—",pct:aCr!=null?Math.min(aCr/90*100,100):0,subLb:"Prom. primera venta",    subVal:aCr!=null?(aCr<=14?"Rápido":aCr<=45?"Normal":"Lento"):"Sin datos"},
      ];
      return<div style={{display:"flex",gap:10,marginBottom:12,flexWrap:"wrap"}}>
        {cards.map((c,i)=>{
          const fs=c.sv.length>13?11:c.sv.length>10?13:c.sv.length>8?15:18;
          return<div key={i} className="kpi-card" style={{background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,borderRadius:16,padding:"12px 16px",boxShadow:t.sh,border:"1px solid "+t.bd,flex:1,minWidth:160}}>
            <div style={{fontSize:9.5,color:t.t3,marginBottom:6,fontWeight:400,textTransform:"uppercase",letterSpacing:"0.12em"}}>{c.label}</div>
            <div style={{...numStyle,fontSize:fs,color:t.tx,lineHeight:1.05,marginBottom:2}}>{c.sv}</div>
            <div style={{height:3,borderRadius:4,background:t.bs,margin:"8px 0 6px",overflow:"hidden"}}>
              <div style={{height:"100%",borderRadius:4,width:c.pct+"%",background:"linear-gradient(to right,#FF8A1F,#E94A0E 55%,#5C1A00)",transition:"width 0.7s cubic-bezier(0.4,0,0.2,1)"}}/>
            </div>
            <div style={{fontSize:9,color:t.t3,marginBottom:2,textTransform:"uppercase",letterSpacing:"0.6px",fontWeight:400}}>{c.subLb}</div>
            <div style={{...numStyle,fontSize:12,color:t.t2,fontWeight:400}}>{c.subVal}</div>
          </div>;
        })}
      </div>;
    }

    /* ── BudgetTimeline ───────────────────────────────────────────────────── */
    function BudgetTimeline({budTS,siTS,t,cdStyle}){
      const[tp,stp]=useState(null);
      const[vw,svw]=useState("compare");
      const[hovYr,sHovYr]=useState(null);
      const bgUid=React.useId();
      const gBD=`bgD-${bgUid}`,gBH=`bgH-${bgUid}`;

      const bud=useMemo(()=>Array.isArray(budTS)?budTS:[],[budTS]);
      const si=useMemo(()=>Array.isArray(siTS)?siTS:[],[siTS]);

      const budYear=useMemo(()=>{const yrs=[...new Set(bud.map(r=>r.Ano))].sort((a,b)=>b-a);return yrs[0]||null;},[bud]);
      const siYears=useMemo(()=>[...new Set(si.map(r=>r.Ano))].sort((a,b)=>a-b),[si]);
      const yrColors=useMemo(()=>{const m={};siYears.forEach((y,i)=>{const tt=siYears.length===1?1:i/(siYears.length-1);const lo=[40,40,42],hi=[233,74,14];m[y]="rgb("+Math.round(lo[0]+(hi[0]-lo[0])*tt)+","+Math.round(lo[1]+(hi[1]-lo[1])*tt)+","+Math.round(lo[2]+(hi[2]-lo[2])*tt)+")";});return m;},[siYears]);

      const W=540,H=147,P={t:13,r:42,b:29,l:42};
      const iW=W-P.l-P.r,iH=H-P.t-P.b;
      const fmtV=v=>v>=1e9?(v/1e9).toFixed(1)+"B":v>=1e6?(v/1e6).toFixed(1)+"M":v>=1e3?(v/1e3).toFixed(0)+"K":FN(v);

      /* Distribuye presupuesto mensual → semanal usando los semanas del SI del mismo año */
      const budWeekly=year=>{
        const byMo={};
        bud.filter(r=>r.Ano===year).forEach(r=>{byMo[r.Mes]=(byMo[r.Mes]||0)+(r.FP||0);});
        const siWks=[...new Set(si.filter(r=>r.Ano===year).map(r=>r.Sem||1))].sort((a,b)=>a-b);
        const wks=siWks.length?siWks:Array.from({length:52},(_,i)=>i+1);
        const cntMo={};wks.forEach(w=>{const mo=new Date(year,0,1+(w-1)*7).getMonth()+1;cntMo[mo]=(cntMo[mo]||0)+1;});
        return wks.map(w=>{const mo=new Date(year,0,1+(w-1)*7).getMonth()+1;return{k:w,fp:(byMo[mo]||0)/(cntMo[mo]||4)};});
      };
      const buildP=(g,year,data)=>{const map={};data.filter(r=>r.Ano===year).forEach(r=>{const k=g==="week"?(r.Sem||1):r.Mes;if(!map[k])map[k]={k,fp:0};map[k].fp+=(r.FP||0);});return Object.values(map).sort((a,b)=>a.k-b.k);};

      const tabs=[{id:"compare",label:"Comparativa"},{id:"historic",label:"Histórico"},{id:"bars",label:"Barras"}];
      const hdr=<div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
        <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Budget vs Sell IN</div><div style={{fontSize:11,color:t.t2}}>Facturación semanal</div></div>
        <div style={{display:"flex",gap:6,alignItems:"center"}}>
          <div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>
            {tabs.map(tb=><button key={tb.id} onClick={()=>svw(tb.id)} style={{padding:"6px 14px",fontSize:11,fontWeight:vw===tb.id?700:500,background:vw===tb.id?t.ac:"transparent",color:vw===tb.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{tb.label}</button>)}
          </div>
          <DlBtn getData={()=>[...bud.map(r=>({Tipo:"Budget",Ano:r.Ano,Mes:r.Mes,Semana:r.Sem||"",FP:r.FP})),...si.map(r=>({Tipo:"SellIN",Ano:r.Ano,Mes:r.Mes,Semana:r.Sem||"",FP:r.FP}))]} name="budget-vs-si" t={t}/>
        </div>
      </div>;

      const smoothLine=arr=>{let path="",started=false;for(let i=0;i<arr.length;i++){const v=arr[i];if(!v||v===0){started=false;continue;}const x=xS(i),y=yS(v);if(!started){path+=`M${x},${y}`;started=true;}else{const cx=(xS(i-1)+x)/2;path+=` Q${cx},${yS(arr[i-1]||v)} ${x},${y}`;}}return path;};
      const areaPath=arr=>{let fi=-1,li=-1;for(let i=0;i<arr.length;i++){if(arr[i]){if(fi===-1)fi=i;li=i;}}if(fi===-1)return"";const b=P.t+iH;let p=`M${xS(fi)},${b} L${xS(fi)},${yS(arr[fi])}`;for(let i=fi+1;i<=li;i++){if(!arr[i])continue;const cx=(xS(i-1)+xS(i))/2;p+=` Q${cx},${yS(arr[i-1]||arr[i])} ${xS(i)},${yS(arr[i])}`;}p+=` L${xS(li)},${b} Z`;return p;};

      /* xS/yS se definen en cada view porque dependen de los datos — dummy aquí para smoothLine/areaPath */
      let xS=i=>i,yS=v=>v;

      /* ── COMPARATIVA (semanal, mismo año del budget) ── */
      if(vw==="compare"){
        if(!bud.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;
        const dataBud=budYear?budWeekly(budYear):[];
        const dataSI=budYear?buildP("week",budYear,si):[];
        const allKeys=[...new Set([...dataBud.map(d=>d.k),...dataSI.map(d=>d.k)])].sort((a,b)=>a-b);
        const gs=data=>{const m={};data.forEach(d=>m[d.k]=d.fp);return allKeys.map(k=>m[k]||0);};
        const sBud=gs(dataBud),sSI=gs(dataSI);
        const max=Math.max(...sBud,...sSI,1);
        xS=i=>P.l+(i/(allKeys.length-1||1))*iW;
        yS=v=>P.t+iH-((v/max)*iH);
        let pm=-1;
        const xLbls=allKeys.map((k,i)=>{const mo=new Date(budYear||2026,0,1+(k-1)*7).getMonth();if(mo!==pm){pm=mo;return{i,label:MO[mo]};}return null;}).filter(Boolean);
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={`0 0 ${W} ${H}`}style={{overflow:"visible"}}>
            <defs>
              <linearGradient id={`bgBud-${bgUid}`} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F" stopOpacity={0.55}/><stop offset="55%" stopColor="#E94A0E" stopOpacity={0.22}/><stop offset="100%" stopColor="#5C1A00" stopOpacity={0}/></linearGradient>
              <linearGradient id={`bgSI-${bgUid}`} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#4a4a4e" stopOpacity={0.35}/><stop offset="60%" stopColor="#2a2a2e" stopOpacity={0.12}/><stop offset="100%" stopColor="#2a2a2e" stopOpacity={0}/></linearGradient>
            </defs>
            {Array.from({length:4},(_,i)=>{const v=max/3*i;return<g key={i}><line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={0.5}strokeDasharray="3,3"opacity={0.4}/><text x={P.l-8}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmtV(v)}</text></g>;})}
            <path d={areaPath(sBud)}fill={`url(#bgSI-${bgUid})`}/>
            <path d={areaPath(sSI)}fill={`url(#bgBud-${bgUid})`}/>
            <path d={smoothLine(sBud)}fill="none"stroke="#4a4a4e"strokeWidth={1.6}opacity={0.85}strokeLinecap="round"strokeLinejoin="round"/>
            <path d={smoothLine(sSI)}fill="none"stroke="#FF8A1F"strokeWidth={2}strokeLinecap="round"strokeLinejoin="round"/>
            {allKeys.map((k,i)=><rect key={i}x={xS(i)-6}y={P.t}width={12}height={iH}fill="transparent"style={{cursor:"pointer"}}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,k,bud:sBud[i],si:sSI[i]})}onMouseLeave={()=>stp(null)}/>)}
            {xLbls.map(({i,label})=><text key={i}x={xS(i)}y={H-6}fontSize={9}textAnchor="middle"fill={t.t3}>{label}</text>)}
          </svg>
          {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>S{tp.k} {budYear}</b><br/>Budget: {F$(tp.bud)}<br/>Sell IN: {tp.si>0?F$(tp.si):"Sin datos"}{tp.bud>0&&tp.si>0&&<><br/>Cumpl: {Math.round(tp.si/tp.bud*100)}%</>}</>}/>}
          <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
            <div style={{display:"flex",alignItems:"center",gap:5,fontSize:11,color:t.t2}}><div style={{width:18,height:8,background:"#FF8A1F",borderRadius:2}}/>{budYear} Sell IN</div>
            <div style={{display:"flex",alignItems:"center",gap:5,fontSize:11,color:t.t2}}><div style={{width:18,height:8,background:"#4a4a4e",borderRadius:2}}/>{budYear} Budget</div>
          </div>
        </div>;
      }

      /* ── HISTÓRICO — overlaid year lines, X = semanas 1-52 ── */
      if(vw==="historic"){
        if(!si.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos históricos de Sell IN</div></div>;
        /* Agrupar SI por año → semana */
        const byYr={};
        si.forEach(r=>{const y=r.Ano,w=r.Sem||1;if(!byYr[y])byYr[y]={};byYr[y][w]=(byYr[y][w]||0)+(r.FP||0);});
        const maxWk=Math.min(Math.max(...Object.values(byYr).flatMap(d=>Object.keys(d).map(Number)),1),52);
        /* Budget semanal distribuido */
        const budWkArr=budYear?budWeekly(budYear):[];
        const budWkMap={};budWkArr.forEach(d=>budWkMap[d.k]=d.fp);
        /* Y scale unificada */
        const allVals=[...Object.values(byYr).flatMap(d=>Object.values(d)),...budWkArr.map(d=>d.fp)];
        const mx=Math.max(...allVals,1);
        xS=i=>P.l+(i/(maxWk-1||1))*iW;
        yS=v=>P.t+iH-(v/(mx*1.1))*iH;
        const yT=Array.from({length:4},(_,j)=>(mx*1.1)/3*j);
        /* Etiquetas de mes en eje X */
        let prevMo=-1;
        const xLbls=Array.from({length:maxWk},(_,i)=>{const mo=new Date(2024,0,1+i*7).getMonth();if(mo!==prevMo){prevMo=mo;return{i,label:MO[mo]};}return null;}).filter(Boolean);
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={"0 0 "+W+" "+H}style={{overflow:"visible"}}>
            {yT.map((v,j)=><g key={j}><line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={0.5}strokeDasharray="3,3"opacity={0.4}/><text x={P.l-8}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmtV(v)}</text></g>)}
            {siYears.map(y=>{
              const wd=byYr[y]||{};
              const pts=Array.from({length:maxWk},(_,i)=>{const v=wd[i+1]??null;return v!==null?{i,v}:null;}).filter(Boolean);
              if(!pts.length)return null;
              const c=yrColors[y]||"#888";
              let lp="";
              pts.forEach((p,j)=>{if(j===0){lp=`M${xS(p.i)},${yS(p.v)}`;return;}const prev=pts[j-1];const cx=(xS(prev.i)+xS(p.i))/2;lp+=` Q${cx},${yS(prev.v)} ${xS(p.i)},${yS(p.v)}`;});
              const f=pts[0],l=pts[pts.length-1];
              const ap=lp+` L${xS(l.i)},${P.t+iH} L${xS(f.i)},${P.t+iH} Z`;
              return<g key={y}><path d={ap}fill={c}opacity={0.15}/><path d={lp}fill="none"stroke={c}strokeWidth={2}strokeLinejoin="round"opacity={0.85}/></g>;
            })}
            {budYear&&budWkArr.length>0&&(()=>{const bpts=budWkArr.filter(d=>d.k<=maxWk);if(!bpts.length)return null;let bp="";bpts.forEach((d,j)=>{const x=xS(d.k-1),y2=yS(d.fp);if(j===0)bp=`M${x},${y2}`;else bp+=` L${x},${y2}`;});return<path d={bp}fill="none"stroke={t.ac}strokeWidth={1.1}strokeDasharray="5,3"strokeLinecap="round"opacity={0.9}/>;})()}
            {xLbls.map(({i,label})=><text key={i}x={xS(i)}y={H-6}fontSize={9}textAnchor="middle"fill={t.t3}>{label}</text>)}
            {Array.from({length:maxWk},(_,i)=>{const w=i+1;const yd=siYears.map(y=>({y,v:(byYr[y]||{})[w]??null})).filter(d=>d.v!==null);const budV=budWkMap[w]??null;if(!yd.length&&budV===null)return null;return<rect key={i}x={xS(i)-6}y={P.t}width={12}height={iH}fill="transparent"style={{cursor:"pointer"}}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,w,yd,budV})}onMouseLeave={()=>stp(null)}/>;} )}
          </svg>
          <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
            {siYears.map(y=><div key={y}style={{display:"flex",alignItems:"center",gap:5,fontSize:11,color:t.t2}}><div style={{width:18,height:8,borderRadius:2,background:yrColors[y]||"#888"}}/>{y}</div>)}
            {budYear&&<div style={{display:"flex",alignItems:"center",gap:5,fontSize:11,color:t.t2}}><svg width={18}height={8}><line x1={0}y1={4}x2={18}y2={4}stroke={t.ac}strokeWidth={2}strokeDasharray="4,2"/></svg>{budYear} Budget</div>}
          </div>
          {tp&&tp.w!=null&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>Sem {tp.w}</b>{tp.yd.map(d=><span key={d.y}><br/>{d.y}: {F$(d.v)}</span>)}{tp.budV!==null&&<><br/>Budget: {F$(tp.budV)}</>}</>}/>}
        </div>;
      }

      /* ── BARRAS ── */
      if(vw==="bars"){
        const curY=new Date().getFullYear();
        const fpYears=siYears.filter(y=>y<curY);
        const siTotals=fpYears.map(y=>({year:y,value:si.filter(r=>r.Ano===y).reduce((s,r)=>s+(r.FP||0),0),isBud:false}));
        const budTotal=budYear?{year:budYear,value:bud.reduce((s,r)=>s+(r.FP||0),0),isBud:true}:null;
        const allBars=[...siTotals,...(budTotal?[budTotal]:[])].sort((a,b)=>a.year-b.year);
        if(!allBars.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;
        const mx=allBars.reduce((a,b)=>b.value>a?b.value:a,1);
        const yN=0,yX=mx*1.1;
        yS=v=>P.t+iH-((v-yN)/(yX-yN))*iH;
        const yT=Array.from({length:5},(_,i)=>yN+(yX-yN)/4*i);
        const barWidth=iW/allBars.length*0.5;
        const siBarMax=siTotals.length?siTotals.reduce((mx,y)=>y.value>mx.value?y:mx,siTotals[0]).year:null;
        const hotYr=hovYr!=null?hovYr:(siBarMax||allBars[allBars.length-1]?.year);
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={`0 0 ${W} ${H}`}style={{overflow:"visible"}}>
            <defs><linearGradient id={gBD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gBH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
            {yT.map((v,i)=><g key={i}><line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={0.5}strokeDasharray="3,3"opacity={0.6}/><text x={P.l-8}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmtV(v)}</text></g>)}
            {allBars.map((b,i)=>{const x=P.l+(i/allBars.length)*iW+(iW/allBars.length-barWidth)/2;const by=yS(b.value);const bh=P.t+iH-by;const isHot=b.year===hotYr;const rxv=Math.min(4,barWidth/2,bh/2);return<g key={b.year+(b.isBud?"b":"s")}><rect x={x}y={by}width={barWidth}height={bh}rx={rxv}ry={rxv}fill={isHot?`url(#${gBH})`:`url(#${gBD})`}opacity={isHot?1:0.95}style={{cursor:"pointer",transition:"opacity 0.2s"}}onMouseEnter={e=>{sHovYr(b.year);stp({x:e.clientX,y:e.clientY,yr:b.year,v:b.value,isBud:b.isBud});}}onMouseLeave={()=>{sHovYr(null);stp(null);}}/>{isHot&&bh>14&&<text x={x+barWidth/2}y={by-6}textAnchor="middle"fontSize={12}fontWeight={700}fill={t.tx}>{fmtV(b.value)}</text>}<text x={x+barWidth/2}y={H-6}textAnchor="middle"fontSize={11}fill={t.t3}>{b.year}{b.isBud?" (B)":""}</text></g>;})}
          </svg>
          <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
            {allBars.map(b=><div key={b.year+(b.isBud?"b":"s")}style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",opacity:hovYr?(hovYr===b.year?1:0.4):0.85,color:t.t2,fontWeight:hovYr===b.year?700:400,transition:"all 0.2s"}}onMouseEnter={()=>sHovYr(b.year)}onMouseLeave={()=>sHovYr(null)}><div style={{width:18,height:8,borderRadius:2,background:b.year===hotYr?(b.isBud?"#E94A0E":"#E94A0E"):"#3d3d3d"}}/>{b.year}{b.isBud?" (B)":""}</div>)}
          </div>
          {tp&&tp.v!==undefined&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.yr}{tp.isBud?" (Budget)":""}</b><br/>{F$(tp.v)}</>}/>}
        </div>;
      }
    }

    /* ── BudgetTable ──────────────────────────────────────────────────────── */
    function BudgetTable({rows,siMap,siQtyMap,showStatus=false,t,cdStyle}){
      const[sort,setSort]=useState("budget");
      const[dir,setDir]=useState(-1);

      const data=useMemo(()=>(rows||[]).map(r=>{
        const bFP=r.FP||0;
        const sFP=siMap?.[r.n]||0;
        const siQty=siQtyMap?.[r.n]||0;
        const gap=sFP-bFP;
        const ach=bFP>0?Math.round((sFP/bFP)*100):null;
        return{...r,siFP:sFP,siQty,gap,ach};
      }).sort((a,b)=>{
        const f=sort==="budget"?"FP":sort==="si"?"siFP":sort==="gap"?"gap":sort==="dias"?"dias":"ach";
        return((a[f]??-Infinity)-(b[f]??-Infinity))*dir;
      }),[rows,siMap,siQtyMap,sort,dir]);

      const Th=({f,label,sub})=><div onClick={()=>{sort===f?setDir(d=>d*-1):(setSort(f),setDir(-1));}} style={{fontSize:9,fontWeight:700,color:sort===f?t.ac:t.t3,textTransform:"uppercase",letterSpacing:0.5,cursor:"pointer",userSelect:"none",display:"flex",flexDirection:"column",gap:1,alignItems:"flex-end"}}><span style={{display:"flex",alignItems:"center",gap:3}}>{label}{sort===f&&<span style={{fontSize:8}}>{dir<0?"↓":"↑"}</span>}</span>{sub&&<span style={{fontSize:7.5,color:t.t3,fontWeight:400,textTransform:"none",letterSpacing:0}}>{sub}</span>}</div>;

      const cols="1fr 130px 130px 90px 65px 90px 60px"+(showStatus?" 90px":"");
      return<div style={{...cdStyle,overflow:"hidden"}}>
        <div style={{display:"flex",justifyContent:"flex-end",padding:"8px 14px",borderBottom:"1px solid "+t.bd}}>
          <DlBtn getData={()=>data.map(r=>({Nombre:r.n,Budget:r.FP,SellIN:r.siFP,Gap:r.gap,Cumpl:r.ach!=null?r.ach+"%":"—",PrimeraVenta:fmtDate(r.first_si),Dias:r.dias!=null?r.dias+"d":"—"}))} name="budget-tabla" t={t}/>
        </div>
        <div style={{display:"grid",gridTemplateColumns:cols,gap:8,padding:"10px 16px",background:t.bs,borderBottom:"1px solid "+t.bd}}>
          <div style={{fontSize:9,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.5}}>Nombre</div>
          <Th f="budget" label="Budget" sub="$ · cajas"/>
          <Th f="si"     label="Sell IN" sub="$ · cajas"/>
          <Th f="gap"    label="Gap $"/>
          <Th f="ach"    label="Cumpl."/>
          <Th f="first"  label="1ª Venta"/>
          <Th f="dias"   label="Días"/>
          {showStatus&&<div style={{fontSize:9,fontWeight:700,color:t.t3,textTransform:"uppercase",letterSpacing:0.5}}>Tipo</div>}
        </div>
        <div style={{maxHeight:396,overflowY:"auto"}}>
          {data.map((r,i)=><div key={i} style={{display:"grid",gridTemplateColumns:cols,gap:8,padding:"9px 16px",borderBottom:"1px solid "+t.bd+"33",alignItems:"center",background:i%2===0?"transparent":t.bs+"44"}}>
            <div style={{fontSize:11,color:r.n==="Sin informacion"?t.t3:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",fontStyle:r.n==="Sin informacion"?"italic":"normal"}} title={r.n==="Sin informacion"?"Código del forecast sin match en SAP HANA":r.n}>{r.n==="Sin informacion"?"⚠ Código sin SAP":r.n}</div>
            <div style={{textAlign:"right"}}>
              <div style={{fontSize:11,color:t.t2}}>{F$(r.FP)}</div>
              {r.Cantidad>0&&<div style={{fontSize:9,color:t.t3,marginTop:1}}>{FN(r.Cantidad)} cajas</div>}
            </div>
            {r.siFP>0
              ?<div style={{textAlign:"right"}}>
                <div style={{fontSize:11,color:"#6C2BD9",fontWeight:500}}>{F$(r.siFP)}</div>
                {r.siQty>0&&<div style={{fontSize:9,color:t.t3,marginTop:1}}>{FN(r.siQty)} cajas</div>}
              </div>
              :<div style={{textAlign:"right",color:t.t3,fontSize:11}}>—</div>}
            <div style={{fontSize:11,fontWeight:700,color:r.gap>=0?"#10B981":"#EF4444",textAlign:"right"}}>{r.siFP>0?((r.gap>=0?"+":"")+F$(r.gap)):<span style={{color:t.t3,fontWeight:400}}>—</span>}</div>
            <div style={{textAlign:"center"}}>
              {r.ach!==null&&r.siFP>0
                ?<span style={{fontSize:10,fontWeight:700,color:ACH_C(r.ach),background:ACH_BG(r.ach),borderRadius:6,padding:"2px 7px",border:"1px solid "+ACH_BD(r.ach)}}>{r.ach}%</span>
                :<span style={{fontSize:10,color:t.t3}}>—</span>}
            </div>
            <div style={{textAlign:"right",fontSize:10,color:t.t2}}>{fmtDate(r.first_si)}</div>
            <div style={{textAlign:"center"}}>
              {r.dias!=null
                ?<span style={{fontSize:10,fontWeight:700,color:DIAS_C(r.dias),background:DIAS_BG(r.dias),borderRadius:6,padding:"2px 6px"}}>{r.dias}d</span>
                :<span style={{fontSize:10,color:t.t3}}>—</span>}
            </div>
            {showStatus&&<div>
              {r.status&&<span style={{fontSize:8,fontWeight:700,color:r.status==="registrado"?"#10B981":"#A78BFA",background:r.status==="registrado"?"rgba(16,185,129,0.1)":"rgba(167,139,250,0.1)",borderRadius:5,padding:"2px 6px",border:"1px solid "+(r.status==="registrado"?"rgba(16,185,129,0.3)":"rgba(167,139,250,0.3)"),textTransform:"uppercase",letterSpacing:0.3}}>{r.status==="registrado"?"Registrado":"Pronosticado"}</span>}
            </div>}
          </div>)}
        </div>
      </div>;
    }

    /* ── BudgetCruce ──────────────────────────────────────────────────────── */
    function BudgetCruce({rows,siMap,siQtyMap,t,cdStyle}){
      const[sort,setSort]=useState("FP");
      const[dir,setDir]=useState(-1);
      const[search,setSearch]=useState("");

      const data=useMemo(()=>{
        let d=(rows||[]);
        if(search){const q=search.toLowerCase();d=d.filter(r=>r.prod?.toLowerCase().includes(q)||r.cli?.toLowerCase().includes(q));}
        return[...d].sort((a,b)=>((a[sort]??0)-(b[sort]??0))*dir);
      },[rows,sort,dir,search]);

      const total=useMemo(()=>data.reduce((s,r)=>s+(r.FP||0),0),[data]);
      const Th=({f,label,sub,right=true})=><div onClick={()=>{sort===f?setDir(d=>d*-1):(setSort(f),setDir(-1));}} style={{fontSize:9,fontWeight:700,color:sort===f?t.ac:t.t3,textTransform:"uppercase",letterSpacing:0.5,cursor:"pointer",userSelect:"none",display:"flex",flexDirection:"column",gap:1,alignItems:right?"flex-end":"flex-start"}}><span style={{display:"flex",alignItems:"center",gap:3}}>{label}{sort===f&&<span style={{fontSize:8}}>{dir<0?"↓":"↑"}</span>}</span>{sub&&<span style={{fontSize:7.5,color:t.t3,fontWeight:400,textTransform:"none"}}>{sub}</span>}</div>;

      const gridCols="1fr 1fr 130px 130px 90px 60px";
      return<div style={{...cdStyle,overflow:"hidden"}}>
        <div style={{padding:"14px 16px",borderBottom:"1px solid "+t.bd,display:"flex",alignItems:"center",gap:12}}>
          <input value={search} onChange={e=>setSearch(e.target.value)} placeholder="Buscar producto o cliente..." style={{flex:1,background:t.bs,border:"1px solid "+t.bd,borderRadius:8,padding:"7px 12px",fontSize:11,color:t.tx,fontFamily:"'Montserrat',sans-serif",outline:"none"}}/>
          <div style={{fontSize:11,color:t.t3,flexShrink:0}}>{data.length} combinaciones · {F$(total)}</div>
          <DlBtn getData={()=>data.map(r=>({Producto:r.prod,Cliente:r.cli,Budget:r.FP,SellIN:r.siFP||0,Gap:(r.siFP||0)-r.FP,PrimeraVenta:fmtDate(r.first_si),Dias:r.dias!=null?r.dias:"—"}))} name="budget-cruce" t={t}/>
        </div>
        <div style={{display:"grid",gridTemplateColumns:gridCols,gap:8,padding:"10px 16px",background:t.bs,borderBottom:"1px solid "+t.bd}}>
          <Th f="prod"     label="Producto"  right={false}/>
          <Th f="cli"      label="Cliente"   right={false}/>
          <Th f="FP"       label="Budget"    sub="$ · uds"/>
          <Th f="siFP"     label="Sell IN"   sub="$ · cajas (prod.)"/>
          <Th f="first_si" label="1ª Venta"/>
          <Th f="dias"     label="Días"/>
        </div>
        <div style={{maxHeight:414,overflowY:"auto"}}>
          {data.map((r,i)=>{
            const sFP=siMap?.[r.prod]||0;
            const sQty=siQtyMap?.[r.prod]||0;
            return<div key={i} style={{display:"grid",gridTemplateColumns:gridCols,gap:8,padding:"8px 16px",borderBottom:"1px solid "+t.bd+"33",alignItems:"center",background:i%2===0?"transparent":t.bs+"44"}}>
              <div style={{fontSize:11,color:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}} title={r.prod}>{r.prod}</div>
              <div style={{fontSize:11,color:t.t2,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}} title={r.cli}>{r.cli}</div>
              <div style={{textAlign:"right"}}>
                <div style={{fontSize:11,color:t.t2}}>{F$(r.FP)}</div>
                {r.Unidades>0&&<div style={{fontSize:9,color:t.t3,marginTop:1}}>{FN(r.Unidades)} uds</div>}
              </div>
              {sFP>0
                ?<div style={{textAlign:"right"}}>
                  <div style={{fontSize:11,color:"#6C2BD9",fontWeight:500}}>{F$(sFP)}</div>
                  {sQty>0&&<div style={{fontSize:9,color:t.t3,marginTop:1}}>{FN(sQty)} cajas</div>}
                </div>
                :<div style={{textAlign:"right",color:t.t3,fontSize:11}}>—</div>}
              <div style={{textAlign:"right",fontSize:10,color:t.t2}}>{fmtDate(r.first_si)}</div>
              <div style={{textAlign:"center"}}>
                {r.dias!=null
                  ?<span style={{fontSize:10,fontWeight:700,color:DIAS_C(r.dias),background:DIAS_BG(r.dias),borderRadius:6,padding:"2px 6px"}}>{r.dias}d</span>
                  :<span style={{fontSize:10,color:t.t3}}>—</span>}
              </div>
            </div>;
          })}
        </div>
      </div>;
    }

    /* ── BudgetSection ────────────────────────────────────────────────────── */
    function BudgetSection({t,cdStyle,siApiAgg}){
      const[tab,setTab]=useState("historico");
      const[bud,setBud]=useState(null);
      const[budLoading,setBudLoading]=useState(true);
      const[budError,setBudError]=useState(null);

      // Fetch budget aggregate
      useEffect(()=>{
        setBudLoading(true);setBudError(null);
        const load=()=>{
          fetch("/api/budget/aggregate")
            .then(r=>r.json())
            .then(d=>{
              if(d.loading){setTimeout(load,2000);return;}
              if(d.error){setBudError(d.error);setBudLoading(false);return;}
              setBud(d);setBudLoading(false);
            })
            .catch(e=>{setBudError(e.message);setBudLoading(false);});
        };
        load();
      },[]);

      // SI acotado: solo productos del presupuesto × períodos del presupuesto
      const siFP=useMemo(()=>{
        if(!bud||!siApiAgg)return 0;
        const budPeriods=new Set((bud.timeseries||[]).map(r=>`${r.Ano}-${r.Mes}`));
        const budProds=new Set((bud.by_producto||[]).map(r=>r.n).filter(n=>n&&n!=="Sin informacion"));
        if(!budPeriods.size||!budProds.size)return(siApiAgg.timeseries||[]).reduce((s,r)=>s+(r.FP||0),0);
        return(siApiAgg.products||[]).filter(r=>r.ItemName&&budProds.has(r.ItemName)&&budPeriods.has(`${r.Ano}-${r.Mes}`)).reduce((s,r)=>s+(r.FP||0),0);
      },[bud,siApiAgg]);

      // SI por producto: FP y QTY acotados a productos × períodos del presupuesto
      const siByProd=useMemo(()=>{
        if(!bud||!siApiAgg)return {};
        const budPeriods=new Set((bud.timeseries||[]).map(r=>`${r.Ano}-${r.Mes}`));
        const budProds=new Set((bud.by_producto||[]).map(r=>r.n).filter(n=>n&&n!=="Sin informacion"));
        const m={};
        (siApiAgg.products||[]).filter(r=>r.ItemName&&budProds.has(r.ItemName)&&budPeriods.has(`${r.Ano}-${r.Mes}`)).forEach(r=>{m[r.ItemName]=(m[r.ItemName]||0)+(r.FP||0);});
        return m;
      },[bud,siApiAgg]);
      const siQtyByProd=useMemo(()=>{
        if(!bud||!siApiAgg)return {};
        const budPeriods=new Set((bud.timeseries||[]).map(r=>`${r.Ano}-${r.Mes}`));
        const budProds=new Set((bud.by_producto||[]).map(r=>r.n).filter(n=>n&&n!=="Sin informacion"));
        const m={};
        (siApiAgg.products||[]).filter(r=>r.ItemName&&budProds.has(r.ItemName)&&budPeriods.has(`${r.Ano}-${r.Mes}`)).forEach(r=>{m[r.ItemName]=(m[r.ItemName]||0)+(r.QTY||0);});
        return m;
      },[bud,siApiAgg]);

      // SI por cliente: FP acotado a clientes × períodos del presupuesto (customers no tiene QTY)
      const siByCli=useMemo(()=>{
        if(!bud||!siApiAgg)return {};
        const budPeriods=new Set((bud.timeseries||[]).map(r=>`${r.Ano}-${r.Mes}`));
        const budClis=new Set((bud.by_cliente||[]).map(r=>r.n).filter(n=>n&&n!=="Sin informacion"));
        const m={};
        (siApiAgg.customers||[]).filter(r=>{const k=r.CardFName||r.Card;return k&&budClis.has(k)&&budPeriods.has(`${r.Ano}-${r.Mes}`);}).forEach(r=>{const k=r.CardFName||r.Card;m[k]=(m[k]||0)+(r.FP||0);});
        return m;
      },[bud,siApiAgg]);

      if(budLoading)return<div style={{display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",gap:16,padding:80}}><div style={{width:40,height:40,border:"4px solid rgba(200,169,110,0.18)",borderTop:"4px solid #c8a96e",borderRadius:"50%",animation:"spin 1s linear infinite"}}/><div style={{color:t.t2,fontSize:13,fontWeight:300,letterSpacing:"0.06em"}}>Cargando Budget...</div></div>;
      if(budError)return<div style={{...cdStyle,textAlign:"center",padding:60}}><div style={{fontSize:32,marginBottom:12}}>⚠️</div><div style={{color:"#f87171",fontSize:13,marginBottom:8}}>{budError}</div><button onClick={()=>{setBudLoading(true);setBudError(null);}} style={{background:"rgba(200,169,110,0.1)",color:"#c8a96e",border:"1px solid rgba(200,169,110,0.25)",borderRadius:10,padding:"8px 20px",fontSize:12,cursor:"pointer"}}>Reintentar</button></div>;

      const TABS=[
        {id:"historico",     label:"Histórico"},
        {id:"cruce",         label:"Prod × Cliente"},
        {id:"clientes",      label:"Clientes"},
        {id:"productos",     label:"Productos"},
      ];

      return<>
        {/* KPIs */}
        <BudgetKR bud={bud} siFP={siFP} t={t} cdStyle={cdStyle}/>

        {/* Status summary */}
        {bud?.status&&<div style={{display:"flex",gap:10,marginBottom:18,flexWrap:"wrap"}}>
          {[
            {label:"Productos registrados",  val:bud.status.productos_registrados,  c:"#10B981"},
            {label:"Productos pronosticados", val:bud.status.productos_pronosticados, c:"#A78BFA"},
            {label:"Clientes registrados",   val:bud.status.clientes_registrados,   c:"#10B981"},
            {label:"Clientes pronosticados",  val:bud.status.clientes_pronosticados,  c:"#A78BFA"},
          ].filter(x=>x.val!=null&&x.val>0).map((x,i)=><div key={i} style={{display:"flex",alignItems:"center",gap:6,background:cdStyle.background,border:"1px solid "+cdStyle.border||"rgba(255,255,255,0.06)",borderRadius:10,padding:"7px 14px"}}>
            <div style={{width:7,height:7,borderRadius:"50%",background:x.c}}/>
            <span style={{fontSize:11,color:t.t2}}>{x.label}:</span>
            <span style={{fontSize:11,fontWeight:700,color:x.c}}>{FN(x.val)}</span>
          </div>)}
        </div>}

        {/* Tabs */}
        <div style={{display:"flex",gap:6,marginBottom:18,borderBottom:"1px solid "+t.bd,paddingBottom:0}}>
          {TABS.map(tb=><button key={tb.id} onClick={()=>setTab(tb.id)} style={{padding:"9px 18px",fontSize:12,fontWeight:tb.id===tab?700:400,borderRadius:"10px 10px 0 0",background:tb.id===tab?t.cd:"transparent",color:tb.id===tab?t.ac:t.t3,border:"1px solid "+(tb.id===tab?t.bd:"transparent"),borderBottom:"1px solid "+(tb.id===tab?t.cd:"transparent"),cursor:"pointer",fontFamily:"'Montserrat',sans-serif",marginBottom:"-1px",letterSpacing:"0.04em"}}>{tb.label}</button>)}
        </div>

        <div style={{minHeight:300}}>
          {tab==="historico"&&<FullscreenWrapper t={t} cdStyle={cdStyle}><BudgetTimeline budTS={bud?.timeseries} siTS={siApiAgg?.timeseries} t={t} cdStyle={cdStyle}/></FullscreenWrapper>}
          {tab==="cruce"&&    <FullscreenWrapper t={t} cdStyle={cdStyle}><BudgetCruce   rows={bud?.by_cruce} siMap={siByProd} siQtyMap={siQtyByProd} t={t} cdStyle={cdStyle}/></FullscreenWrapper>}
          {tab==="clientes"&&<FullscreenWrapper t={t} cdStyle={cdStyle}><BudgetTable   rows={bud?.by_cliente}  siMap={siByCli}  siQtyMap={{}}  showStatus={true} t={t} cdStyle={cdStyle}/></FullscreenWrapper>}
          {tab==="productos"&&<FullscreenWrapper t={t} cdStyle={cdStyle}><BudgetTable  rows={bud?.by_producto} siMap={siByProd} siQtyMap={siQtyByProd} showStatus={true} t={t} cdStyle={cdStyle}/></FullscreenWrapper>}
        </div>
      </>;
    }
