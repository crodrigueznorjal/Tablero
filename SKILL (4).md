    const { useState, useMemo, useRef, useEffect, useCallback } = React;

    const PI=Math.PI;
    const LOGO_URL="assets/Norjal Negro.png";
    const IMGS={"Refresco Cola 600ml":"https://images.unsplash.com/photo-1629203851122-3726ecdf080e?w=100&h=100&fit=crop","Agua Natural 1L":"https://images.unsplash.com/photo-1560023907-5f339617ea30?w=100&h=100&fit=crop","Papas Clasicas 150g":"https://images.unsplash.com/photo-1566478989037-eec170784d0b?w=100&h=100&fit=crop","Leche Entera 1L":"https://images.unsplash.com/photo-1563636619-e9143da7973b?w=100&h=100&fit=crop","Yogurt Natural 1kg":"https://images.unsplash.com/photo-1488477181946-6428a0291777?w=100&h=100&fit=crop","Galletas Choco 200g":"https://images.unsplash.com/photo-1558961363-fa8fdf82db35?w=100&h=100&fit=crop","Detergente Liq 1L":"https://images.unsplash.com/photo-1585441695325-21557ef83e68?w=100&h=100&fit=crop","Jugo Naranja 500ml":"https://images.unsplash.com/photo-1621506289937-a8e4df240d0b?w=100&h=100&fit=crop","Salsa Habanero 90ml":"https://images.unsplash.com/photo-1472476443507-c7a5948772fc?w=100&h=100&fit=crop","Cereal Fibra 200g":"https://images.unsplash.com/photo-1517456793572-1d8efd6dc135?w=100&h=100&fit=crop"};
    const ITEMS=Object.keys(IMGS);
    const ICAT={"Refresco Cola 600ml":"Bebidas","Agua Natural 1L":"Bebidas","Jugo Naranja 500ml":"Bebidas","Papas Clasicas 150g":"Snacks","Galletas Choco 200g":"Snacks","Leche Entera 1L":"Lacteos","Yogurt Natural 1kg":"Lacteos","Detergente Liq 1L":"Limpieza","Salsa Habanero 90ml":"Snacks","Cereal Fibra 200g":"Snacks"};
    const ISUB={"Refresco Cola 600ml":"Refrescos","Agua Natural 1L":"Agua","Jugo Naranja 500ml":"Jugos","Papas Clasicas 150g":"Papas","Galletas Choco 200g":"Galletas","Leche Entera 1L":"Leche","Yogurt Natural 1kg":"Yogurt","Detergente Liq 1L":"Detergente","Salsa Habanero 90ml":"Papas","Cereal Fibra 200g":"Galletas"};
    const CLS=["Dist Norte","Com Sur","Grp Pacifico","Cadena Central","May Express","Retail Pon","Super Abastos","Mega Dist"];
    const KMS=["Carlos Mendoza","Ana Garcia","Roberto Diaz","Laura Sanchez","Miguel Torres"];
    const CK={};CLS.forEach((c,i)=>CK[c]=KMS[i%KMS.length]);
    const rng=s=>{let x=Math.sin(s*9301+49297)*49297;return x-Math.floor(x);};
    const CC={Bebidas:"#6C2BD9",Snacks:"#F59E0B",Lacteos:"#10B981",Limpieza:"#EF4444"};
    const SC={Refrescos:"#8B5CF6",Jugos:"#A78BFA",Agua:"#C4B5FD",Papas:"#FBBF24",Galletas:"#F87171",Leche:"#34D399",Yogurt:"#6EE7B7",Detergente:"#FB923C"};
    const CHANNELS=["Moderno","Tradicional","Exportación"];
    const BUSINESSES=["Alimentos","Bebidas","Cuidado Personal","Limpieza"];
    const GIROS=["Abarrotes","Farmacia","Tienda Depto","Convenience","Club"];
    const MARCAS=["Marca A","Marca B","Marca C"];
    const SUBMARCAS=["Sub 1","Sub 2","Sub 3"];
    const PROD_STATUS=["Línea","Nuevo"];

    const ICODES={};ITEMS.forEach((it,i)=>ICODES[it]="SKU-"+String(1001+i));

    /* ======= CONFIGURACIÓN GLOBAL ======= */
    const CONFIG={
      showBot:       false,   // false → oculta el chat assistant
      showMonthly:   true,    // false → oculta granularidad Mensual
      showQuarterly: true,    // false → oculta granularidad Trimestral
    };

    /* DATA cargada desde API */
    const _fmt=new Intl.NumberFormat("es-MX",{minimumFractionDigits:0,maximumFractionDigits:0});
    const F$=v=>(v<0?"-$":"$")+_fmt.format(Math.abs(Math.round(v)));
    const FN=v=>_fmt.format(Math.round(v));
    const FP=v=>(v*100).toFixed(1)+"%";
    const MO=["Ene","Feb","Mar","Abr","May","Jun","Jul","Ago","Sep","Oct","Nov","Dic"];
    const MOF=["Enero","Febrero","Marzo","Abril","Mayo","Junio","Julio","Agosto","Septiembre","Octubre","Noviembre","Diciembre"];
    const DOW_SHORT=["Lun","Mar","Mié","Jue","Vie","Sáb","Dom"];
    const DOW_FULL=["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"];
    const getDowIdx=r=>(new Date(r.Ano,r.Mes-1,r.Dia).getDay()+6)%7;
    const getWomIdx=r=>Math.min(5,Math.floor((r.Dia-1)/7)+1);
    const TH={
      light:{
        bg:"#ECEDF7",
        cd:"rgba(255,255,255,0.97)",
        tx:"#0C0E1D",
        t2:"#4A5070",
        t3:"#8A93B8",
        bd:"rgba(170,178,215,0.52)",
        ac:"#EA580C",
        a2:"#F97316",
        po:"#047857",
        ne:"#B91C1C",
        l1:"#EA580C",
        f1:"rgba(234,88,12,0.09)",
        l2:"#B45309",
        f2:"rgba(180,83,9,0.07)",
        hL:"rgba(234,88,12,0.08)",
        hH:"#EA580C",
        bs:"rgba(234,88,12,0.08)",
        sh:"0 1px 2px rgba(12,14,29,0.04), 0 4px 20px rgba(234,88,12,0.07), 0 8px 32px rgba(12,14,29,0.03)",
        tb:"#0C0E1D",tt:"#FFF",
        db:"rgba(255,255,255,0.97)",
        dd:"rgba(170,178,215,0.48)",
        fa:"#EA580C",
        nb:"rgba(255,255,255,0.97)",
        bf:"none",
      },
      dark:{
        bg:"#080809",
        cd:"#0f0f11",
        tx:"#ffffff",
        t2:"rgba(255,255,255,0.7)",
        t3:"rgba(255,255,255,0.45)",
        bd:"rgba(255,255,255,0.06)",
        ac:"#FF8A1F",
        a2:"#E94A0E",
        po:"#4ade80",
        ne:"#f87171",
        l1:"#FF8A1F",
        f1:"rgba(255,138,31,0.10)",
        l2:"#E94A0E",
        f2:"rgba(255,138,31,0.06)",
        hL:"rgba(255,138,31,0.08)",
        hH:"#FF8A1F",
        bs:"rgba(255,255,255,0.06)",
        sh:"0 1px 40px rgba(0,0,0,0.4)",
        tb:"#ffffff",tt:"#080809",
        db:"#0f0f11",
        dd:"rgba(255,255,255,0.06)",
        fa:"#FF8A1F",
        nb:"#060607",
        bf:"none",
      },
    };

    const INIT_F={Cat:null,Sub:null,Card:null,KAM:null,Item:null,Dia:null,Dow:null,Wom:null,Canal:null,Negocio:null,Giro:null,Marca:null,Submarca:null,ProdStatus:null,Ciudad:null};
    const INIT_TI={gran:"week",curKey:null,prevKey:null,rangeMode:false};
    const getPK=(r,g)=>g==="year"?r.Ano:g==="month"?r.Ano*100+r.Mes:g==="quarter"?r.Ano*10+Math.ceil(r.Mes/3):g==="day"?r.Ano*10000+r.Mes*100+(r.Dia||1):r.Ano*100+r.Sem;
    const fmtPK=(k,g)=>{if(k===null||k===undefined)return"—";if(g==="year")return String(k);if(g==="month"){const m=k%100,y=Math.floor(k/100);return(MOF[m-1]||"Mes "+m)+" "+y;}if(g==="quarter"){const q=k%10,y=Math.floor(k/10);return"Q"+q+" "+y;}if(g==="day"){const dd=k%100,m=Math.floor(k/100)%100,y=Math.floor(k/10000);return dd+" "+(MOF[m-1]||"Mes "+m)+" "+y;}const s=k%100,y=Math.floor(k/100);return"Sem "+s+", "+y;};
    const filterTiCur=(data,gran,curKey,prevKey,rangeMode,fallback)=>{if(rangeMode&&curKey&&prevKey){const lo=Math.min(curKey,prevKey),hi=Math.max(curKey,prevKey);return data.filter(r=>{const pk=getPK(r,gran);return pk>=lo&&pk<=hi;});}return curKey!==null?data.filter(r=>getPK(r,gran)===curKey):(fallback!==undefined?fallback:[]);};
    const filterTiPrev=(data,gran,curKey,prevKey,rangeMode)=>{if(rangeMode&&curKey&&prevKey){const lo=Math.min(curKey,prevKey),hi=Math.max(curKey,prevKey);const shiftYr=k=>gran==="year"?k-1:gran==="quarter"?(Math.floor(k/10)-1)*10+(k%10):(Math.floor(k/100)-1)*100+(k%100);return data.filter(r=>{const pk=getPK(r,gran);return pk>=shiftYr(lo)&&pk<=shiftYr(hi);});}return prevKey!==null?data.filter(r=>getPK(r,gran)===prevKey):[];};
    const GEO_MEX_PATH="M39,19 L71,16 L135,35 L179,35 L206,28 L235,65 L287,54 L313,82 L342,98 L350,107 L355,130 L344,153 L351,170 L372,193 L397,206 L426,200 L461,185 L508,164 L520,167 L509,202 L496,202 L482,235 L461,242 L434,241 L405,231 L366,239 L358,234 L312,224 L281,213 L251,206 L227,188 L224,176 L208,141 L166,117 L158,88 L136,64 L95,45 L74,25 Z";
    const GEO_BAJA_PATH="M39,19 L31,52 L47,78 L63,98 L79,111 L111,117 L143,130 L160,145 L154,130 L138,98 L119,78 L87,48 L74,26 L71,19 Z";
    const GEO_CITIES_LL={"ciudad de mexico":[-99.1,19.4],"mexico":[-99.1,19.4],"df":[-99.1,19.4],"cdmx":[-99.1,19.4],"guadalajara":[-103.3,20.7],"monterrey":[-100.3,25.7],"puebla":[-98.2,19.0],"tijuana":[-117.1,32.5],"leon":[-101.7,21.1],"ciudad juarez":[-106.5,31.7],"zapopan":[-103.4,20.7],"merida":[-89.6,20.9],"cancun":[-86.8,21.2],"torreon":[-103.4,25.5],"san luis potosi":[-101.0,22.2],"hermosillo":[-110.9,29.1],"culiacan":[-107.4,24.8],"aguascalientes":[-102.3,21.9],"morelia":[-101.2,19.7],"queretaro":[-100.4,20.6],"mexicali":[-115.5,32.6],"chihuahua":[-106.1,28.6],"veracruz":[-96.1,19.2],"acapulco":[-99.9,16.9],"durango":[-104.7,24.0],"mazatlan":[-106.4,23.2],"tampico":[-97.9,22.3],"saltillo":[-101.0,25.4],"toluca":[-99.7,19.3],"manzanillo":[-104.3,19.1],"oaxaca":[-96.7,17.1],"tuxtla gutierrez":[-93.1,16.8],"tepic":[-104.9,21.5],"villahermosa":[-92.9,17.9],"ensenada":[-116.6,31.9],"los mochis":[-109.1,25.8],"la paz":[-110.3,24.1],"campeche":[-90.5,19.8],"colima":[-103.7,19.2],"zacatecas":[-102.6,22.8],"pachuca":[-98.7,20.1],"cuernavaca":[-99.2,18.9],"xalapa":[-96.9,19.5],"celaya":[-100.8,20.5],"irapuato":[-101.4,20.7],"ciudad obregon":[-109.9,27.5],"nogales":[-110.9,31.3],"uruapan":[-102.1,19.4],"chetumal":[-88.3,18.5],"playa del carmen":[-87.1,20.6],"coatzacoalcos":[-94.5,18.2],"poza rica":[-97.5,20.5],"navojoa":[-109.4,27.1],"guaymas":[-110.9,27.9],"nuevo laredo":[-99.5,27.5],"matamoros":[-97.5,25.8],"reynosa":[-98.3,26.1],"piedras negras":[-100.5,28.7],"monclova":[-101.4,26.9],"guadalupe":[-100.2,25.7],"apodaca":[-100.2,25.8],"tlaquepaque":[-103.4,20.6],"tonala":[-103.2,20.6],"puerto vallarta":[-105.2,20.6],"ciudad victoria":[-99.1,23.7],"fresnillo":[-102.9,23.2],"silao":[-101.5,20.9],"guanajuato":[-101.3,21.0],"tuxtepec":[-96.1,18.1],"tehuacan":[-97.4,18.5],"orizaba":[-97.1,18.8],"cordoba":[-94.9,18.9],"tapachula":[-92.3,14.9],"lazaro cardenas":[-102.2,18.0],"ciudad del carmen":[-91.8,18.7],"delicias":[-105.5,28.2],"san nicolas":[-100.3,25.7]};

    /* ============ NAV SIDEBAR ============ */
    const NAV=[
      {id:"sell-in",label:"Sell IN",svg:<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M12 2L2 7l10 5 10-5-10-5z"/><path d="M2 17l10 5 10-5"/><path d="M2 12l10 5 10-5"/></svg>},
      {id:"sell-out",label:"Sell OUT",svg:<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M21 12V7H5a2 2 0 010-4h14v4"/><path d="M3 5v14a2 2 0 002 2h16v-5"/><path d="M18 12a2 2 0 000 4h4v-4h-4z"/></svg>},
      {id:"inventarios",label:"Inventarios",svg:<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 00-2-2h-4a2 2 0 00-2 2v16"/></svg>},
      {id:"budget",label:"Budget",svg:<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>},
      {id:"control",label:"Control",svg:<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><ellipse cx="12" cy="5" rx="9" ry="3"/><path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/><path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/></svg>},
    ];

    function NavSidebar({section,setSection,mode,collapsed,setCollapsed}){
      const auth=(()=>{try{return JSON.parse(sessionStorage.getItem("auth_account")||"null");}catch{return null;}})();
      const dk=mode==="dark";
      const navBg=dk?"#060607":"linear-gradient(180deg,#08091A 0%,#060912 60%,#080B1E 100%)";
      const navBr=dk?"1px solid rgba(255,255,255,0.05)":"1px solid rgba(124,58,237,0.1)";
      const logoBr=dk?"1.5px solid rgba(255,138,31,0.4)":"1.5px solid rgba(234,88,12,0.35)";
      const logoSh=dk?"none":"0 0 18px rgba(234,88,12,0.25), inset 0 1px 0 rgba(255,255,255,0.08)";
      const itemBgA=dk?"transparent":"rgba(234,88,12,0.12)";
      const itemBdA=dk?"1px solid transparent":"1px solid rgba(234,88,12,0.35)";
      const itemShA=dk?"none":"0 0 20px rgba(234,88,12,0.18), inset 0 1px 0 rgba(255,255,255,0.07)";
      const itemClA=dk?"#FF8A1F":"#EA580C";
      const itemClI=dk?"rgba(255,255,255,0.3)":"rgba(255,255,255,0.35)";

      const [winW,setWinW]=React.useState(window.innerWidth);
      React.useEffect(()=>{
        const h=()=>setWinW(window.innerWidth);
        window.addEventListener("resize",h);
        return()=>window.removeEventListener("resize",h);
      },[]);
      const isMobile=winW<=768;

      // Bloqueo de scroll en mobile cuando nav está abierto
      React.useEffect(()=>{
        if(isMobile&&!collapsed){document.body.style.overflow="hidden";}
        else{document.body.style.overflow="";}
        return()=>{document.body.style.overflow="";};
      },[isMobile,collapsed]);

      // En desktop y mobile: collapsed=true → menú oculto por completo
      // En mobile abierto: ocupa toda la pantalla; en desktop: mantiene 220px
      const W=isMobile?"100vw":220;
      const navTransform=collapsed?"translateX(-100%)":"translateX(0)";
      const showIconMode=false;

      return <>
        {isMobile&&!collapsed&&<div onClick={()=>setCollapsed(true)} style={{position:"fixed",inset:0,background:"rgba(0,0,0,0.7)",zIndex:199,backdropFilter:"blur(2px)"}}/>}
        <div style={{width:W,bottom:0,background:navBg,display:"flex",flexDirection:"column",alignItems:showIconMode?"center":"stretch",paddingTop:8,gap:2,position:"fixed",left:0,top:0,zIndex:200,borderRight:navBr,transition:"width 0.25s cubic-bezier(0.4,0,0.2,1), transform 0.3s cubic-bezier(0.4,0,0.2,1)",overflow:"hidden",transform:navTransform}}>
          <div style={{display:"flex",alignItems:"center",gap:10,justifyContent:showIconMode?"center":"space-between",padding:showIconMode?"0":"0 14px",marginBottom:8,flexShrink:0}}>
            <div style={{display:"flex",alignItems:"center",gap:10}}>
              <div style={{width:44,height:44,borderRadius:12,overflow:"hidden",border:logoBr,flexShrink:0,boxShadow:logoSh}}>
                <img src={LOGO_URL} alt="Norjal" style={{width:"100%",height:"100%",objectFit:"contain",filter:"brightness(0) invert(1)"}} onError={e=>{e.target.style.display="none";}}/>
              </div>
              {!showIconMode&&<span style={{fontSize:11,fontWeight:700,color:"rgba(255,255,255,0.7)",letterSpacing:"0.12em",textTransform:"uppercase",whiteSpace:"nowrap"}}>Norjal</span>}
            </div>
            {isMobile&&!collapsed&&<button onClick={()=>setCollapsed(true)} aria-label="Cerrar navegación" title="Cerrar navegación" style={{background:"rgba(255,255,255,0.06)",border:"1px solid rgba(255,255,255,0.1)",borderRadius:8,width:32,height:32,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:"rgba(255,255,255,0.5)",fontSize:18,fontFamily:"sans-serif",flexShrink:0,marginRight:8}}>&times;</button>}
          </div>
          {NAV.map(s=>{const a=s.id===section;return <div key={s.id} className="nav-item" onClick={()=>{setSection(s.id);if(isMobile)setCollapsed(true);}} style={{...(showIconMode?{width:54}:{margin:"0 8px"}),padding:showIconMode?"10px 0":"10px 12px",display:"flex",flexDirection:showIconMode?"column":"row",alignItems:"center",gap:showIconMode?4:10,cursor:"pointer",borderRadius:12,background:dk?(a?"rgba(255,138,31,0.06)":"transparent"):a?itemBgA:"transparent",borderTop:dk?(a?"1px solid rgba(255,138,31,0.18)":"1px solid transparent"):a?itemBdA:"1px solid transparent",borderRight:dk?(a?"1px solid rgba(255,138,31,0.18)":"1px solid transparent"):a?itemBdA:"1px solid transparent",borderBottom:dk?(a?"1px solid rgba(255,138,31,0.18)":"1px solid transparent"):a?itemBdA:"1px solid transparent",borderLeft:dk&&a&&showIconMode?"2px solid #FF8A1F":(dk?(a?"1px solid rgba(255,138,31,0.18)":"1px solid transparent"):a?itemBdA:"1px solid transparent"),boxShadow:a?itemShA:"none",color:a?itemClA:itemClI,transition:"background 0.2s ease,color 0.2s ease,border-color 0.2s ease"}}><div style={{opacity:a?1:0.65,flexShrink:0}}>{s.svg}</div><span style={{fontSize:showIconMode?7.5:12,fontWeight:showIconMode?400:(a?700:400),textTransform:showIconMode?"uppercase":"none",letterSpacing:showIconMode?0.8:0.4,textAlign:showIconMode?"center":"left",lineHeight:showIconMode?1.2:1,whiteSpace:"nowrap"}}>{s.label}</span></div>;})}
          <div style={{flex:1}}/>
          {!isMobile&&<button onClick={()=>setCollapsed(c=>!c)} style={{...(showIconMode?{width:54,alignSelf:"center"}:{marginLeft:8,marginRight:8}),padding:"8px 10px",display:"flex",alignItems:"center",justifyContent:showIconMode?"center":"flex-start",gap:8,background:"transparent",border:"1px solid rgba(255,255,255,0.06)",borderRadius:10,color:"rgba(255,255,255,0.28)",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",fontSize:10,marginBottom:6,flexShrink:0,letterSpacing:0.4,transition:"color 0.2s ease"}}>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><polyline points={showIconMode?"9 18 15 12 9 6":"15 18 9 12 15 6"}/></svg>
            {!showIconMode&&<span>Ocultar menú</span>}
          </button>}
          <div style={{padding:"10px 14px 8px",borderTop:"1px solid rgba(255,255,255,0.06)",display:"flex",alignItems:"center",gap:8,marginTop:4}}>
            <svg width="26" height="26" viewBox="0 0 24 24" fill="none" stroke="rgba(255,255,255,0.35)" strokeWidth="1.5" strokeLinecap="round" strokeLinejoin="round" style={{flexShrink:0}}><circle cx="12" cy="8" r="4"/><path d="M4 20c0-4 3.58-7 8-7s8 3 8 7"/></svg>
            {!showIconMode&&<div style={{flex:1,overflow:"hidden"}}>
              <div style={{fontSize:11,fontWeight:600,color:"rgba(255,255,255,0.7)",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis"}}>{auth?.name||"Usuario"}</div>
              <div style={{fontSize:9,color:"rgba(255,255,255,0.3)",whiteSpace:"nowrap",overflow:"hidden",textOverflow:"ellipsis",textTransform:"uppercase",letterSpacing:"0.05em"}}>{auth?.puesto||""}</div>
            </div>}
            <button onClick={()=>{sessionStorage.removeItem("auth_account");window.location.replace("/login");}} title="Cerrar sesión" style={{background:"transparent",border:"1px solid rgba(248,113,113,0.2)",borderRadius:8,width:30,height:30,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:"rgba(248,113,113,0.6)",flexShrink:0,padding:0,transition:"all 0.2s"}} onMouseEnter={e=>{e.currentTarget.style.color="#f87171";e.currentTarget.style.borderColor="rgba(248,113,113,0.5)";e.currentTarget.style.background="rgba(248,113,113,0.08)";}} onMouseLeave={e=>{e.currentTarget.style.color="rgba(248,113,113,0.6)";e.currentTarget.style.borderColor="rgba(248,113,113,0.2)";e.currentTarget.style.background="transparent";}}>
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M9 21H5a2 2 0 01-2-2V5a2 2 0 012-2h4"/><polyline points="16 17 21 12 16 7"/><line x1="21" y1="12" x2="9" y2="12"/></svg>
            </button>
          </div>
          <div style={{fontSize:7.5,color:"rgba(255,255,255,0.12)",marginBottom:12,letterSpacing:0.5,fontWeight:300,textAlign:"center"}}>v2.0</div>
        </div>
      </>;
    }

    /* ============ FILTER SELECT ============ */
    function FS({label,value,options,onChange,renderOpt}){
      return <div style={{marginBottom:14}}>
        <label style={{fontSize:10,fontWeight:400,color:"rgba(255,255,255,0.45)",marginBottom:5,display:"block",textTransform:"uppercase",letterSpacing:"0.1em"}}>{label}</label>
        <select className="filter-select" value={value||""} onChange={e=>onChange(e.target.value||null)} style={{background:"#0f0f11",border:"1px solid rgba(255,255,255,0.08)",color:value?"rgba(255,255,255,0.85)":"rgba(255,255,255,0.3)"}}>
          <option value="">Todas</option>
          {options.map(o=><option key={renderOpt?renderOpt(o):o} value={renderOpt?renderOpt(o):o}>{renderOpt?renderOpt(o):o}</option>)}
        </select>
      </div>;
    }

    /* ============ FILTER SIDEBAR ============ */
    function FilterSidebar({open,onClose,f,sf,d,filters,ti,setTi,tiPeriods}){
      const ref=useRef(null);
      const closeCb=useCallback(()=>onClose(),[onClose]);
      const [selYr,setSelYr]=useState(null);

      useEffect(()=>{
        if(!open)return;
        const h=e=>{if(ref.current&&!ref.current.contains(e.target))closeCb();};
        const t=setTimeout(()=>document.addEventListener("mousedown",h),80);
        return()=>{clearTimeout(t);document.removeEventListener("mousedown",h);};
      },[open,closeCb]);
      useEffect(()=>{setSelYr(null);},[ti.gran]);
      useEffect(()=>{
        if(open)document.body.style.overflow="hidden";
        else document.body.style.overflow="";
        return()=>{document.body.style.overflow="";};
      },[open]);

      const gran=ti.gran;
      const pkYr=pk=>gran==="year"?pk:gran==="quarter"?Math.floor(pk/10):Math.floor(pk/100);
      const allYears=[...new Set((tiPeriods||[]).map(pkYr))].sort((a,b)=>a-b);
      const effYr=selYr!==null?selYr:(ti.curKey!==null?pkYr(ti.curKey):(allYears[allYears.length-1]||null));
      const subPKs=effYr!==null?(tiPeriods||[]).filter(pk=>pkYr(pk)===effYr):[];
      const subLabel=gran==="month"?"Mes":gran==="quarter"?"Trimestre":gran==="week"?"Semana":null;
      const subFmt=pk=>gran==="month"?(MOF[(pk%100)-1]||"Mes "+(pk%100)):gran==="quarter"?"Q"+(pk%10):"Semana "+(pk%100);
      const curSubVal=ti.curKey!==null&&effYr!==null&&pkYr(ti.curKey)===effYr?ti.curKey:"";
      const pickPK=pk=>{const idx=(tiPeriods||[]).indexOf(pk);setTi(p=>({...p,curKey:pk,prevKey:idx>0?tiPeriods[idx-1]:null}));};
      const pickYear=yr=>{const ny=yr?+yr:null;setSelYr(ny);if(gran==="year"&&ny){const idx=(tiPeriods||[]).indexOf(ny);setTi(p=>({...p,curKey:ny,prevKey:idx>0?tiPeriods[idx-1]:null}));}else if(!yr){setTi(p=>({...p,curKey:null,prevKey:null}));}};
      const uv=key=>(filters&&filters[key])||[...new Set((d||[]).map(r=>r[key]).filter(Boolean))].sort();
      const ac=Object.values(f).filter(v=>v!==null).length;

      return <>
        {open&&<div style={{position:"fixed",inset:0,background:"rgba(0,0,0,0.55)",zIndex:290}} onClick={closeCb}/>}
        <div ref={ref} style={{position:"fixed",top:0,right:0,bottom:0,width:window.innerWidth<=768?"100vw":340,background:"#0a0a0c",borderLeft:"1px solid rgba(255,255,255,0.06)",zIndex:300,transform:open?"translateX(0)":"translateX(100%)",transition:"transform 0.3s cubic-bezier(0.4,0,0.2,1)",display:"flex",flexDirection:"column",boxShadow:open?"-2px 0 40px rgba(0,0,0,0.7)":"none"}}>
          {/* Header */}
          <div style={{padding:"20px 22px 16px",borderBottom:"1px solid rgba(255,255,255,0.06)",flexShrink:0}}>
            <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:4}}>
              <div style={{display:"flex",alignItems:"center",gap:10}}>
                <div style={{fontSize:16,fontWeight:300,letterSpacing:"0.06em",color:"#ffffff"}}>Filtros</div>
                {ac>0&&<span style={{background:"rgba(255,138,31,0.15)",color:"#FF8A1F",borderRadius:10,padding:"2px 8px",fontSize:10,fontWeight:400,border:"1px solid rgba(255,138,31,0.25)",letterSpacing:"0.08em"}}>{ac} activos</span>}
              </div>
              <button onClick={closeCb} style={{background:"rgba(255,255,255,0.05)",border:"1px solid rgba(255,255,255,0.08)",borderRadius:8,width:32,height:32,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:"rgba(255,255,255,0.45)",fontSize:18,fontFamily:"sans-serif"}}>&times;</button>
            </div>
            <div style={{fontSize:11,fontWeight:300,color:"rgba(255,255,255,0.35)"}}>Selecciona filtros para explorar los datos</div>
          </div>

          {/* Body */}
          <div className="sidebar-scroll" style={{flex:1,overflowY:"auto",padding:"18px 22px"}}>
            {/* PERIODO */}
            <div style={{marginBottom:20}}>
              <div style={{display:"flex",alignItems:"center",gap:8,marginBottom:14}}>
                <div style={{background:"rgba(255,138,31,0.08)",borderRadius:6,padding:"5px 10px",fontSize:10,fontWeight:400,color:"#FF8A1F",letterSpacing:"0.1em",border:"1px solid rgba(255,138,31,0.2)",textTransform:"uppercase"}}>Período</div>
                <div style={{flex:1,height:1,background:"rgba(255,255,255,0.06)"}}/>
              </div>
              <div style={{marginBottom:14}}>
                <label style={{fontSize:10,fontWeight:400,color:"rgba(255,255,255,0.45)",marginBottom:5,display:"block",textTransform:"uppercase",letterSpacing:"0.1em"}}>Año</label>
                <select className="filter-select" value={effYr||""} onChange={e=>pickYear(e.target.value)} style={{background:"#0f0f11",border:"1px solid rgba(255,255,255,0.08)",color:effYr?"rgba(255,255,255,0.85)":"rgba(255,255,255,0.3)"}}>
                  <option value="">Todos</option>
                  {allYears.map(y=><option key={y} value={y}>{y}</option>)}
                </select>
              </div>
              {subLabel&&<div style={{marginBottom:14}}>
                <label style={{fontSize:10,fontWeight:400,color:"rgba(255,255,255,0.45)",marginBottom:5,display:"block",textTransform:"uppercase",letterSpacing:"0.1em"}}>{subLabel}</label>
                <select className="filter-select" value={curSubVal} onChange={e=>e.target.value?pickPK(+e.target.value):setTi(p=>({...p,curKey:null,prevKey:null}))} style={{background:"#0f0f11",border:"1px solid rgba(255,255,255,0.08)",color:curSubVal?"rgba(255,255,255,0.85)":"rgba(255,255,255,0.3)"}}>
                  <option value="">Todos</option>
                  {subPKs.map(pk=><option key={pk} value={pk}>{subFmt(pk)}</option>)}
                </select>
              </div>}
            </div>
            {/* CANAL - CADENA */}
            <div style={{marginBottom:20}}>
              <div style={{display:"flex",alignItems:"center",gap:8,marginBottom:14}}>
                <div style={{background:"rgba(255,138,31,0.08)",borderRadius:6,padding:"5px 10px",fontSize:10,fontWeight:400,color:"#FF8A1F",letterSpacing:"0.1em",border:"1px solid rgba(255,138,31,0.2)",textTransform:"uppercase"}}>Canal — Cadena</div>
                <div style={{flex:1,height:1,background:"rgba(255,255,255,0.06)"}}/>
              </div>
              <FS label="Cliente" value={f.Card} options={uv("Card").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Card:v}))}/>
              <FS label="KAM" value={f.KAM} options={uv("KAM").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,KAM:v}))}/>
              <FS label="Canal de Venta" value={f.Canal} options={uv("Canal").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Canal:v}))}/>
              <FS label="Negocio" value={f.Negocio} options={uv("Negocio").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Negocio:v}))}/>
              <FS label="Giro" value={f.Giro} options={uv("Giro").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Giro:v}))}/>
            </div>
            {/* PRODUCTO - CATEGORIAS */}
            <div style={{marginBottom:20}}>
              <div style={{display:"flex",alignItems:"center",gap:8,marginBottom:14}}>
                <div style={{background:"rgba(255,138,31,0.08)",borderRadius:6,padding:"5px 10px",fontSize:10,fontWeight:400,color:"#FF8A1F",letterSpacing:"0.1em",border:"1px solid rgba(255,138,31,0.2)",textTransform:"uppercase"}}>Producto — Categorías</div>
                <div style={{flex:1,height:1,background:"rgba(255,255,255,0.06)"}}/>
              </div>
              <FS label="Categoría" value={f.Cat} options={uv("Cat").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Cat:v}))}/>
              <FS label="Subcategoría" value={f.Sub} options={uv("Sub").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Sub:v}))}/>
              <FS label="Marca" value={f.Marca} options={uv("Marca").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Marca:v}))}/>
              <FS label="Submarca" value={f.Submarca} options={uv("Submarca").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Submarca:v}))}/>
              <FS label="Nombre del Artículo" value={f.Item} options={uv("ItemName").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,Item:v}))}/>
              <FS label="Estatus Producto" value={f.ProdStatus} options={uv("ProdStatus").filter(v=>v&&v!=="Sin informacion")} onChange={v=>sf(p=>({...p,ProdStatus:v}))}/>
            </div>
          </div>

          {/* Footer */}
          <div style={{padding:"14px 22px",borderTop:"1px solid rgba(255,255,255,0.06)",flexShrink:0,display:"flex",gap:10}}>
            <button onClick={()=>sf(()=>({...INIT_F}))} style={{flex:1,padding:"10px 0",borderRadius:8,border:"1px solid rgba(248,113,113,0.2)",background:"rgba(248,113,113,0.06)",color:"#f87171",fontSize:12,fontWeight:400,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",letterSpacing:"0.04em"}}>Borrar Filtros</button>
            <button onClick={closeCb} style={{flex:1,padding:"10px 0",borderRadius:8,border:"1px solid rgba(255,138,31,0.3)",background:"rgba(255,138,31,0.1)",color:"#FF8A1F",fontSize:12,fontWeight:400,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",letterSpacing:"0.04em"}}>Aplicar</button>
          </div>
        </div>
      </>;
    }



    /* ================================================================
     * MÓDULO: shared-ui
     * Componentes genéricos reutilizables en todos los módulos.
     * Modificar aquí para cambiar: KPI cards, barra temporal, tooltip,
     * gráficas de área (Ar), scatter (Sc/ScSO), pareto (Pa), CP.
     * ================================================================ */
    function Tp({x,y,c,t}){
      const z=parseFloat(getComputedStyle(document.documentElement).zoom)||1;
      return c?<div style={{position:"fixed",left:x/z+8,top:y/z-10,background:t.tb,color:t.tt,padding:"6px 10px",borderRadius:7,fontSize:11.5,fontWeight:500,pointerEvents:"none",zIndex:9999,boxShadow:"0 4px 12px rgba(0,0,0,0.18)",maxWidth:240,lineHeight:1.5}}>{c}</div>:null;
    }

    function Kpi({tl,sv,pv,fn,t,prevLb,wow,vsp,popLb,hasPrev}){
      const barPct=pv>0?Math.min(sv/pv,2):1;
      const svStr=fn(sv),pvStr=fn(pv);
      const fs=svStr.length>13?9:svStr.length>10?10:svStr.length>8?12:14;
      const numStyle={fontFamily:"'Montserrat',sans-serif",fontWeight:400,letterSpacing:"-0.4px",fontVariantNumeric:"tabular-nums"};
      return<div className="kpi-card" style={{background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,borderRadius:13,padding:"10px 13px",boxShadow:t.sh,border:"1px solid "+t.bd,flex:1,minWidth:128}}>
        <div style={{fontSize:8,color:t.t3,marginBottom:5,fontWeight:400,textTransform:"uppercase",letterSpacing:"0.12em"}}>{tl}</div>
        <div style={{...numStyle,fontSize:fs,color:t.tx,lineHeight:1.05,marginBottom:2}}>{svStr}</div>
        <div style={{height:2,borderRadius:4,background:t.bs,margin:"6px 0 5px",overflow:"hidden"}}>
          <div style={{height:"100%",borderRadius:4,width:Math.min(barPct*100,100)+"%",background:"linear-gradient(to right,#FF8A1F,#E94A0E 55%,#5C1A00)",transition:"width 0.7s cubic-bezier(0.4,0,0.2,1)"}}/>
        </div>
        <div style={{fontSize:7,color:t.t3,marginBottom:2,textTransform:"uppercase",letterSpacing:"0.6px",fontWeight:400}}>{prevLb||"Período anterior"}</div>
        <div style={{...numStyle,fontSize:10,color:t.t2,fontWeight:400}}>{pvStr}</div>
        {hasPrev&&wow!=null&&<div style={{display:"flex",gap:4,marginTop:3,flexWrap:"wrap"}}>
          <span style={{fontSize:7,color:wow>=0?"#10B981":"#EF4444",background:wow>=0?"rgba(16,185,129,0.08)":"rgba(239,68,68,0.08)",borderRadius:5,padding:"2px 5px",border:"1px solid "+(wow>=0?"rgba(16,185,129,0.2)":"rgba(239,68,68,0.2)")}}>{popLb}: {wow>=0?"+":""}{(wow*100).toFixed(1)}%</span>
          {vsp!=null&&<span style={{fontSize:7,color:vsp>=0?"#10B981":"#EF4444",background:vsp>=0?"rgba(16,185,129,0.08)":"rgba(239,68,68,0.08)",borderRadius:5,padding:"2px 5px",border:"1px solid "+(vsp>=0?"rgba(16,185,129,0.2)":"rgba(239,68,68,0.2)")}}> vs prom: {vsp>=0?"+":""}{(vsp*100).toFixed(1)}%</span>}
        </div>}
      </div>;}

    function KpiEnProceso({tl,t}){
      return<div className="kpi-card" style={{background:t.cd,backdropFilter:t.bf,WebkitBackdropFilter:t.bf,borderRadius:16,padding:"18px 20px",boxShadow:t.sh,border:"1px solid rgba(180,83,9,0.22)",flex:1,minWidth:160}}>
        <div style={{fontSize:10,color:t.t3,marginBottom:10,fontWeight:600,textTransform:"uppercase",letterSpacing:"0.9px"}}>{tl}</div>
        <div style={{display:"flex",alignItems:"center",gap:8,marginBottom:2}}>
          <span style={{fontSize:20,fontWeight:800,color:"#D97706",letterSpacing:"-0.6px"}}>—</span>
          <span style={{fontSize:10,fontWeight:600,color:"#D97706",background:"rgba(217,119,6,0.1)",borderRadius:8,padding:"3px 9px",border:"1px solid rgba(217,119,6,0.2)"}}>En proceso</span>
        </div>
        <div style={{height:3,borderRadius:4,background:t.bs,margin:"12px 0 10px",overflow:"hidden"}}>
          <div style={{height:"100%",borderRadius:4,width:"38%",background:"linear-gradient(90deg,#B45309,#D97706)"}}/>
        </div>
        <div style={{fontSize:9.5,color:t.t3,fontWeight:500}}>Próximamente disponible</div>
      </div>;}

    const FsCtx=React.createContext(null);
    function FullscreenWrapper({children,t,cdStyle,xStyle={}}){
      const[fs,setFs]=useState(false);
      useEffect(()=>{document.body.style.overflow=fs?"hidden":"";return()=>{document.body.style.overflow="";};},[fs]);
      const closeSvg=<svg width="12"height="12"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"><line x1="18"y1="6"x2="6"y2="18"/><line x1="6"y1="6"x2="18"y2="18"/></svg>;
      const btnB={border:"1px solid "+t.bd,borderRadius:6,cursor:"pointer",display:"flex",alignItems:"center",justifyContent:"center",padding:0,fontFamily:"inherit"};
      if(fs)return<FsCtx.Provider value={setFs}>
        <div style={{...cdStyle,...xStyle,opacity:0.25,pointerEvents:"none",minHeight:160}}/>
        <div style={{position:"fixed",inset:0,zIndex:5000,background:"rgba(0,0,0,0.82)",backdropFilter:"blur(4px)",display:"flex",alignItems:"center",justifyContent:"center",padding:20}}onClick={e=>{if(e.target===e.currentTarget)setFs(false);}}>
          <div style={{background:t.cd,borderRadius:18,padding:30,border:"1px solid "+t.bd,width:"94vw",maxWidth:1500,maxHeight:"94vh",overflowY:"auto",position:"relative",boxShadow:"0 24px 80px rgba(0,0,0,0.5)"}}>
            <button onClick={()=>setFs(false)}style={{...btnB,position:"absolute",top:10,right:10,width:28,height:28,background:t.nb,color:t.t2}}>{closeSvg}</button>
            {children}
          </div>
        </div>
      </FsCtx.Provider>;
      return<FsCtx.Provider value={setFs}><div style={{...cdStyle,...xStyle,position:"relative"}}>{children}</div></FsCtx.Provider>;
    }

    function KR({tiCur,tiPrev,tiAll,gran,tiPrevKey,rangeMode,t,metricLabel,isCurrency,soMode,cliPeriod}){
      const k=useMemo(()=>{
        /* calc ahora soporta tanto registros crudos como registros pre-agregados del backend */
        const cpLookup=(recs)=>{if(!soMode||!cliPeriod||!recs.length)return null;const r0=recs[0];const px=gran==='week'?'w_':gran==='month'?'m_':gran==='quarter'?'q_':'y_';const key=gran==='week'?r0.Ano*100+r0.Sem:gran==='month'?r0.Ano*100+r0.Mes:gran==='quarter'?r0.Ano*10+Math.ceil(r0.Mes/3):r0.Ano;const v=cliPeriod[px+key];return v!=null?v:null;};
        const calc=recs=>({
          fp:recs.reduce((s,r)=>s+r.FP,0),
          doc:recs.reduce((s,r)=>s+(r.pedidos!=null?r.pedidos:(r.Doc?1:0)),0),
          cli:(()=>{const v=cpLookup(recs);if(v!=null)return v;return new Set(recs.map(r=>r.Card||r.CardCode).filter(Boolean)).size||recs.reduce((s,r)=>s+(r.clientes!=null?r.clientes:1),0);})(),
          pr:recs.reduce((s,r)=>s+(r.productos!=null?r.productos:1),0)
        });
        const cur=calc(tiCur),prv=calc(tiPrev);
        cur.tkt=cur.doc?cur.fp/cur.doc:0;prv.tkt=prv.doc?prv.fp/prv.doc:0;
        const curPK=tiCur.length?getPK(tiCur[0],gran):null;
        const pm={};
        /* vs Prom = promedio de todos los períodos ANTERIORES al actual (no futuros) */
        tiAll.forEach(r=>{const pk=getPK(r,gran);if(curPK!==null&&pk>=curPK)return;if(!pm[pk])pm[pk]={fp:0,doc:0,cli:0,pr:0,_cs:new Set()};pm[pk].fp+=r.FP;pm[pk].doc+=(r.pedidos!=null?r.pedidos:(r.Doc?1:0));if(r.Card||r.CardCode)pm[pk]._cs.add(r.Card||r.CardCode);else pm[pk].cli+=(r.clientes!=null?r.clientes:1);pm[pk].pr+=(r.productos!=null?r.productos:1);});
        const cpPx=soMode&&cliPeriod?(gran==='week'?'w_':gran==='month'?'m_':gran==='quarter'?'q_':'y_'):null;
        Object.entries(pm).forEach(([pk,p])=>{if(cpPx){const v=cliPeriod[cpPx+pk];if(v!=null){p.cli=v;return;}}if(p._cs.size>0)p.cli=p._cs.size;});
        const pv=Object.values(pm),nP=pv.length;
        const avg=nP>0?{fp:pv.reduce((s,v)=>s+v.fp,0)/nP,doc:pv.reduce((s,v)=>s+v.doc,0)/nP,cli:pv.reduce((s,v)=>s+v.cli,0)/nP,pr:pv.reduce((s,v)=>s+v.pr,0)/nP}:{fp:0,doc:0,cli:0,pr:0};
        avg.tkt=avg.doc?avg.fp/avg.doc:0;
        const wd=(a,b)=>b?(a-b)/b:0;
        const gT=rangeMode?"Período":gran==="week"?"Semanal":gran==="month"?"Mensual":gran==="quarter"?"Trimestral":"Anual";
        const popLb=rangeMode?"vs Año Ant.":gran==="week"?"WoW":gran==="month"?"MoM":gran==="quarter"?"QoQ":"YoY";
        const prevLb=fmtPK(tiPrevKey,gran);
        const prevMes=tiPrev.length?tiPrev[0].Mes:null;
        const wowDetail=rangeMode?"mismo período año anterior":(tiPrevKey!==null?(gran==="year"?"Año "+tiPrevKey:gran==="month"?(MOF[(tiPrevKey%100)-1]||"Mes "+(tiPrevKey%100))+" "+Math.floor(tiPrevKey/100):gran==="quarter"?"Q"+(tiPrevKey%10)+" "+Math.floor(tiPrevKey/10):"Sem "+(tiPrevKey%100)+(prevMes?" del Mes "+prevMes:"")+" del "+Math.floor(tiPrevKey/100)):"período anterior");
        /* hasPrev: solo hay comparativo si existe período anterior Y hay datos históricos anteriores */
        const hasPrev=tiPrevKey!==null&&nP>0;
        return[
          {k:"f",tl:(metricLabel||"Facturación")+" "+gT,sv:cur.fp,pv:prv.fp,wow:wd(cur.fp,prv.fp),vsp:wd(cur.fp,avg.fp),fn:isCurrency===false?FN:F$,popLb,prevLb,wowDetail,hasPrev},
          {k:"p",tl:(soMode?"Tiendas":"Pedidos")+" "+gT,sv:cur.doc,pv:prv.doc,wow:wd(cur.doc,prv.doc),vsp:wd(cur.doc,avg.doc),fn:FN,popLb,prevLb,wowDetail,hasPrev},
          {k:"c",tl:(soMode?"Clientes que nos reportan":"Clientes")+" "+gT,sv:cur.cli,pv:prv.cli,wow:wd(cur.cli,prv.cli),vsp:wd(cur.cli,avg.cli),fn:FN,popLb,prevLb,wowDetail,hasPrev},
          {k:"t",tl:soMode?"Unidades Corregidas":(isCurrency===false?"Und. por Cliente":"Ticket promedio"),sv:cur.tkt,pv:prv.tkt,wow:wd(cur.tkt,prv.tkt),vsp:wd(cur.tkt,avg.tkt),fn:isCurrency===false?FN:F$,popLb,prevLb,wowDetail,hasPrev},
          {k:"r",tl:(soMode?"Cant. Productos Únicos":"Productos")+" "+gT,sv:cur.pr,pv:prv.pr,wow:wd(cur.pr,prv.pr),vsp:wd(cur.pr,avg.pr),fn:FN,popLb,prevLb,wowDetail,hasPrev},
        ];
      },[tiCur,tiPrev,tiAll,gran,tiPrevKey]);
      return<div style={{display:"flex",gap:10,marginBottom:12,flexWrap:"wrap"}}>{k.map(i=>i.k==="t"&&soMode?null:<Kpi key={i.k}{...i}t={t}/>)}</div>;}

    function TimeBar({ti,setTi,tiPeriods,tiCurKey,tiPrevKey,t,embedded=false}){
      const grans=[{id:"week",lb:"Semanal"},{id:"month",lb:"Mensual",cfg:"showMonthly"},{id:"quarter",lb:"Trimestral",cfg:"showQuarterly"},{id:"year",lb:"Anual"}].filter(g=>!g.cfg||CONFIG[g.cfg]);
      const isRange=ti.rangeMode;
      const mob=window.innerWidth<=768;
      const[calOpen,setCalOpen]=useState(false);
      const[granOpen,setGranOpen]=useState(false);
      const calRef=useRef(null);
      const granRef=useRef(null);
      const setGran=g=>setTi({gran:g,curKey:null,prevKey:null,rangeMode:false});
      const toggleRange=()=>setTi(p=>({...p,rangeMode:!p.rangeMode}));
      const n=tiPeriods.length;
      const maxIdx=n-1;
      const curIdx=tiPeriods.indexOf(tiCurKey);
      const prevIdx=tiPeriods.indexOf(tiPrevKey);
      const sMax=curIdx>=0?curIdx:maxIdx;
      const sMin=prevIdx>=0&&prevIdx<sMax?prevIdx:Math.max(0,sMax-1);
      const canPrev=sMax>0;
      const canNext=sMax<maxIdx;
      const go=d=>{const ni=sMax+d;if(ni<0||ni>maxIdx)return;setTi(p=>({...p,curKey:tiPeriods[ni],prevKey:ni>0?tiPeriods[ni-1]:null}));};
      const onMax=v=>{const i=+v;if(i>sMin&&i<=maxIdx)setTi(p=>({...p,curKey:tiPeriods[i]}));else if(i===sMin&&i>=0)setTi(p=>({...p,curKey:tiPeriods[i],prevKey:i>0?tiPeriods[i-1]:null}));};
      const onMin=v=>{const i=+v;if(i>=0&&i<sMax)setTi(p=>({...p,prevKey:tiPeriods[i],rangeMode:true}));};
      const pct=v=>maxIdx>0?(v/maxIdx)*100:0;
      const curLb=fmtPK(tiCurKey,ti.gran);
      const prevLb=fmtPK(tiPrevKey,ti.gran);
      const firstLb=n>1?fmtPK(tiPeriods[1],ti.gran):"";
      const lastLb=n>1?fmtPK(tiPeriods[maxIdx],ti.gran):"";
      const isoWeek=(y,m,d)=>{const dt=new Date(y,m-1,d);dt.setDate(dt.getDate()+4-(dt.getDay()||7));const jan1=new Date(dt.getFullYear(),0,1);return{w:Math.ceil((((dt-jan1)/86400000)+1)/7),y:dt.getFullYear()};};
      const dateToKey=(ds)=>{if(!ds)return null;const[y,m,d]=ds.split('-').map(Number);if(ti.gran==='year')return y;if(ti.gran==='month')return y*100+m;if(ti.gran==='quarter')return y*10+Math.ceil(m/3);const{w,y:wy}=isoWeek(y,m,d);return wy*100+w;};
      const findClosest=(key)=>tiPeriods.slice(1).reduce((c,p)=>Math.abs(p-key)<Math.abs(c-key)?p:c,tiPeriods[1]||tiPeriods[0]);
      const[calFrom,setCalFrom]=useState("");
      const[calTo,setCalTo]=useState("");
      const onCalApply=()=>{const kFrom=dateToKey(calFrom);const kTo=dateToKey(calTo);if(!kFrom||!kTo)return;const cFrom=findClosest(kFrom);const cTo=findClosest(kTo);const iFrom=tiPeriods.indexOf(cFrom);const iTo=tiPeriods.indexOf(cTo);if(iFrom<0||iTo<0)return;const[lo,hi]=iFrom<=iTo?[iFrom,iTo]:[iTo,iFrom];setTi(p=>({...p,prevKey:tiPeriods[lo],curKey:tiPeriods[hi],rangeMode:true}));setCalOpen(false);};
      const onCalReset=()=>{setTi(p=>({...p,curKey:null,prevKey:null,rangeMode:false}));setCalFrom("");setCalTo("");setCalOpen(false);};
      useEffect(()=>{if(!calOpen&&!granOpen)return;const h=e=>{if(calRef.current&&!calRef.current.contains(e.target))setCalOpen(false);if(granRef.current&&!granRef.current.contains(e.target))setGranOpen(false);};document.addEventListener('mousedown',h);return()=>document.removeEventListener('mousedown',h);},[calOpen,granOpen]);
      const calSvg=<svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"><rect x="3" y="4" width="18" height="18" rx="2"/><line x1="16" y1="2" x2="16" y2="6"/><line x1="8" y1="2" x2="8" y2="6"/><line x1="3" y1="10" x2="21" y2="10"/></svg>;
      const btn=(dis,fn,ch)=><button onClick={fn}disabled={dis}style={{background:"none",border:"1px solid "+t.bd,borderRadius:6,cursor:dis?"default":"pointer",color:dis?t.t3:t.tx,fontSize:16,width:28,height:28,display:"flex",alignItems:"center",justifyContent:"center",opacity:dis?0.35:1,flexShrink:0,padding:0,fontFamily:"inherit"}}>{ch}</button>;
      return<div style={embedded?{display:"flex",alignItems:"center",gap:8}:{display:"flex",alignItems:"center",gap:10,padding:"8px 14px",background:t.nb,borderRadius:12,border:"1px solid "+t.bd,boxShadow:"0 4px 16px rgba(0,0,0,0.08)",position:"sticky",top:8,zIndex:220,backdropFilter:"blur(10px)"}}>
        {(embedded||mob)
          ?<div style={{display:"flex",gap:6,flexShrink:0}}>
              <div ref={granRef} style={{position:"relative"}}>
                <button onClick={()=>setGranOpen(o=>!o)} title="Período" style={{background:!isRange?t.ac+"18":"transparent",border:"1px solid "+(isRange?t.bd:t.ac+"40"),borderRadius:8,width:32,height:32,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:isRange?t.t2:t.ac,flexShrink:0,padding:0}}>
                  {calSvg}
                </button>
                {granOpen&&<div style={{position:"absolute",top:"calc(100% + 4px)",left:0,background:t.cd,border:"1px solid "+t.bd,borderRadius:10,padding:"4px",zIndex:999,boxShadow:t.sh,minWidth:120}}>
                  {grans.map(g=><button key={g.id}onClick={()=>{setGran(g.id);setGranOpen(false);}}style={{display:"block",width:"100%",textAlign:"left",padding:"7px 12px",fontSize:11,fontWeight:ti.gran===g.id&&!isRange?700:400,background:ti.gran===g.id&&!isRange?t.ac+"18":"transparent",color:ti.gran===g.id&&!isRange?t.ac:t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",borderRadius:7}}>{g.lb}</button>)}
                  <button onClick={()=>{setTi(p=>({...p,rangeMode:true}));setCalOpen(true);setGranOpen(false);}}style={{display:"block",width:"100%",textAlign:"left",padding:"7px 12px",fontSize:11,fontWeight:isRange?700:400,background:isRange?t.ac+"18":"transparent",color:isRange?t.ac:t.t2,border:"none",borderTop:"1px solid "+t.bd,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",borderRadius:7,marginTop:2}}>Rango</button>
                </div>}
              </div>
            </div>
          :<div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd,flexShrink:0}}>
              {grans.map(g=><button key={g.id}onClick={()=>setGran(g.id)}style={{padding:"5px 12px",fontSize:11,fontWeight:ti.gran===g.id&&!isRange?700:500,background:ti.gran===g.id&&!isRange?t.ac:"transparent",color:ti.gran===g.id&&!isRange?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{g.lb}</button>)}
              <button onClick={toggleRange} style={{padding:"5px 12px",fontSize:11,fontWeight:isRange?700:500,background:isRange?t.ac:"transparent",color:isRange?"#FFF":t.t2,border:"none",borderLeft:"1px solid "+t.bd,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>Rango</button>
            </div>
        }
        <div style={{display:"flex",alignItems:"center",gap:6,flexShrink:0}}>
          {!isRange&&btn(!canPrev,()=>go(-1),"‹")}
          <div style={{textAlign:"center",minWidth:isRange?180:100,position:"relative"}}>
            {isRange
              ?(embedded||mob)
                ?<div style={{fontSize:10,fontWeight:700,color:t.ac,background:t.ac+"18",padding:"3px 10px",borderRadius:6,border:"1px solid "+t.ac+"30",whiteSpace:"nowrap"}}>{prevLb||"—"} → {curLb}</div>
                :<div style={{display:"flex",alignItems:"center",gap:6,justifyContent:"center"}}><div style={{fontSize:11,fontWeight:700,color:t.ac,background:t.ac+"18",padding:"3px 10px",borderRadius:6,border:"1px solid "+t.ac+"30",whiteSpace:"nowrap"}}>{prevLb||"—"} → {curLb}</div><button onClick={()=>setCalOpen(o=>!o)} style={{background:"none",border:"1px solid "+t.bd,borderRadius:5,cursor:"pointer",color:calOpen?t.ac:t.t2,width:22,height:22,display:"flex",alignItems:"center",justifyContent:"center",padding:0,flexShrink:0}}>{calSvg}</button></div>
              :<>
                <div style={{fontSize:8,color:t.t3,marginBottom:1}}>vs {prevLb}</div>
                <div style={{display:"flex",alignItems:"center",justifyContent:"center",gap:5}}>
                  <div style={{fontSize:10,fontWeight:700,color:t.tx,background:t.ac+"18",padding:"2px 10px",borderRadius:6,border:"1px solid "+t.ac+"30",whiteSpace:"nowrap"}}>{curLb}</div>
                </div>
              </>
            }
            {isRange&&calOpen&&<div ref={calRef} style={{position:"absolute",top:"calc(100% + 6px)",left:"50%",transform:"translateX(-50%)",background:t.cd,border:"1px solid "+t.bd,borderRadius:10,padding:"12px 14px",zIndex:999,boxShadow:t.sh,minWidth:200}}>
              <div style={{fontSize:10,fontWeight:700,color:t.t3,marginBottom:8,textTransform:"uppercase"}}>Definir Rango</div>
              <div style={{display:"flex",flexDirection:"column",gap:6}}>
                <div><div style={{fontSize:9,color:t.t3,marginBottom:2}}>INICIO</div><input type="date" value={calFrom} onChange={e=>setCalFrom(e.target.value)} style={{width:"100%",padding:"5px 8px",borderRadius:6,border:"1px solid "+t.bd,background:t.nb,color:t.tx,fontSize:12,fontFamily:"'Montserrat',sans-serif",outline:"none",boxSizing:"border-box"}}/></div>
                <div><div style={{fontSize:9,color:t.t3,marginBottom:2}}>FIN</div><input type="date" value={calTo} onChange={e=>setCalTo(e.target.value)} style={{width:"100%",padding:"5px 8px",borderRadius:6,border:"1px solid "+t.bd,background:t.nb,color:t.tx,fontSize:12,fontFamily:"'Montserrat',sans-serif",outline:"none",boxSizing:"border-box"}}/></div>
                <button onClick={onCalApply} disabled={!calFrom||!calTo} style={{marginTop:4,padding:"6px 0",background:calFrom&&calTo?t.ac:t.bd,color:calFrom&&calTo?"#FFF":t.t3,border:"none",borderRadius:7,fontSize:12,fontWeight:700,fontFamily:"'Montserrat',sans-serif",cursor:calFrom&&calTo?"pointer":"default",width:"100%"}}>Aplicar</button>
                <button onClick={onCalReset} style={{padding:"5px 0",background:"transparent",color:t.t2,border:"1px solid "+t.bd,borderRadius:7,fontSize:11,fontWeight:600,fontFamily:"'Montserrat',sans-serif",cursor:"pointer",width:"100%"}}>Restablecer</button>
              </div>
            </div>}
          </div>
          {!isRange&&btn(!canNext,()=>go(1),"›")}
        </div>
        {!embedded&&!mob&&<div style={{flex:1,display:"flex",flexDirection:"column",gap:2,minWidth:120}}>
          <div style={{position:"relative",height:24,display:"flex",alignItems:"center"}}>
            <div style={{position:"absolute",left:0,right:0,height:4,background:t.bd,borderRadius:2,pointerEvents:"none"}}/>
            <div style={{position:"absolute",left:pct(sMin)+"%",right:(100-pct(sMax))+"%",height:4,background:t.ac,borderRadius:2,pointerEvents:"none"}}/>
            <input type="range" min={0} max={Math.max(2,maxIdx)} value={sMin} onChange={e=>onMin(e.target.value)}
              className="ti-thumb" style={{zIndex:sMin>=sMax-1?5:3,accentColor:t.t3}}/>
            <input type="range" min={1} max={Math.max(2,maxIdx)} value={sMax} onChange={e=>onMax(e.target.value)}
              className="ti-thumb" style={{zIndex:4,accentColor:t.ac}}/>
          </div>
          <div style={{display:"flex",justifyContent:"space-between"}}>
            <span style={{fontSize:9,color:t.t3,whiteSpace:"nowrap"}}>{firstLb}</span>
            <span style={{fontSize:9,color:t.t3,whiteSpace:"nowrap"}}>{lastLb}</span>
          </div>
        </div>}
      </div>;
    }

    const YR_PAL=["#6C2BD9","#F59E0B","#10B981","#EF4444","#3B82F6","#EC4899","#14B8A6","#F97316"];
    const YR_PAL_D=["#A78BFA","#FBBF24","#34D399","#F87171","#60A5FA","#F472B6","#2DD4BF","#FB923C"];

    function dlCSV(rows,name){if(!rows||!rows.length)return;const cols=Object.keys(rows[0]);const esc=v=>{if(v===null||v===undefined)return"";const s=String(v);return s.includes(",")||s.includes('"')||s.includes('\n')?'"'+s.replace(/"/g,'""')+'"':s;};const csv=[cols.join(","),...rows.map(r=>cols.map(k=>esc(r[k])).join(","))].join("\n");const a=document.createElement("a");a.href="data:text/csv;charset=utf-8,"+encodeURIComponent(csv);a.download=(name||"export")+".csv";document.body.appendChild(a);a.click();document.body.removeChild(a);}
    function DlBtn({getData,name,t}){
      const[hov,sh]=useState(false);
      const[hovExp,shExp]=useState(false);
      const setFs=React.useContext(FsCtx);
      const expSvg=<svg width="11"height="11"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"strokeLinecap="round"><polyline points="15 3 21 3 21 9"/><polyline points="9 21 3 21 3 15"/><line x1="21"y1="3"x2="14"y2="10"/><line x1="3"y1="21"x2="10"y2="14"/></svg>;
      return<>
        {setFs&&<button title="Pantalla completa"onClick={()=>setFs(true)}onMouseEnter={()=>shExp(true)}onMouseLeave={()=>shExp(false)}style={{background:"transparent",border:"none",cursor:"pointer",padding:"5px 6px",borderRadius:7,color:hovExp?t.ac:t.t3,display:"flex",alignItems:"center",flexShrink:0,transition:"color 0.18s ease"}}>{expSvg}</button>}
        <button title="Descargar CSV"onClick={()=>{const r=getData();if(r&&r.length)dlCSV(r,name);}}onMouseEnter={()=>sh(true)}onMouseLeave={()=>sh(false)}style={{background:"transparent",border:"none",cursor:"pointer",padding:"5px 6px",borderRadius:7,color:hov?t.ac:t.t3,display:"flex",alignItems:"center",flexShrink:0,transition:"color 0.18s ease"}}><svg width="14"height="14"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2"strokeLinecap="round"strokeLinejoin="round"><path d="M21 15v4a2 2 0 01-2 2H5a2 2 0 01-2-2v-4"/><polyline points="7 10 12 15 17 10"/><line x1="12"y1="15"x2="12"y2="3"/></svg></button>
      </>;
    }

    function Ar({f,sf,t,d,ti,setTi,tiPrevKey,isCurrency=true,metricLabel="FULLPRICE",showOrders=true}){
      const fmt=isCurrency===false?FN:F$;
      const[tp,stp]=useState(null);
      const[vw,svw]=useState("compare");
      const[hovYr,sHovYr]=useState(null);
      const[arZoom,setArZoom]=useState(null);
      const[arBrush,setArBrush]=useState(null);
      const arSvgRef=useRef(null);
      const arDrag=useRef(0);
      const arUid=React.useId();
      const gArD=`arD-${arUid}`,gArH=`arH-${arUid}`;
      const BarDefs=()=><defs><linearGradient id={gArD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gArH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>;
      const cd=useMemo(()=>Array.isArray(d)?d:[],[d]);

      const years=useMemo(()=>[...new Set(cd.map(r=>r.Ano))].sort((a,b)=>a-b),[cd]);
      const yrC=useMemo(()=>{const m={};years.forEach((y,i)=>{const tt=years.length===1?1:i/(years.length-1);const lo=[40,40,42],hi=[233,74,14];m[y]="rgb("+Math.round(lo[0]+(hi[0]-lo[0])*tt)+","+Math.round(lo[1]+(hi[1]-lo[1])*tt)+","+Math.round(lo[2]+(hi[2]-lo[2])*tt)+")";});return m;},[years]);
      const yrCD=useMemo(()=>yrC,[yrC]);

      // Click en un año → cambia todo el dashboard a granularidad anual para ese año
      const handleYearClick=y=>{
        const prevY=years.filter(yr=>yr<y).slice(-1)[0]||null;
        if(ti.gran==="year"&&ti.curKey===y)setTi({...INIT_TI});
        else setTi({gran:"year",curKey:y,prevKey:prevY||undefined});
      };
      const selY=ti.gran==="year"?ti.curKey:null;

      const mo=useMemo(()=>{const r={};years.forEach(y=>r[y]=Array(12).fill(0));cd.forEach(row=>{if(r[row.Ano])r[row.Ano][row.Mes-1]+=row.FP;});return r;},[cd,years]);
      const ordCol="#6B7280";

      /* --- Datos historico semanal --- */
      const hist=useMemo(()=>{const wk={};cd.forEach(r=>{const w=r.Sem;const key=r.Ano+"-"+String(w).padStart(2,"0");if(!wk[key])wk[key]={w:key,fp:0,ped:0,ano:r.Ano,sem:w};wk[key].fp+=r.FP;wk[key].ped+=(r.pedidos||0);});return Object.values(wk).sort((a,b)=>a.w<b.w?-1:1);},[cd]);

      const W=540,H=147,P={t:13,r:42,b:29,l:42},iW=W-P.l-P.r,iH=H-P.t-P.b;

      /* --- Header con botones --- */
      const isCatFiltered=Object.values(f).some(v=>v!==null);
      const activeGranCompare=isCatFiltered?ti.gran:"week";
      const granLabelCompare={day:"Diario",week:"Semanal",month:"Mensual",quarter:"Trimestral",year:"Anual"}[activeGranCompare]||"Semanal";
      useEffect(()=>{setArZoom(null);setArBrush(null);},[activeGranCompare]);
      const tabs=[{id:"compare",label:"Comparativa"},{id:"historic",label:"Histórico"},{id:"bars",label:"Barras"}];
      const hdr=<div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
        <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Comparativo Anual</div><div style={{fontSize:11,color:t.t2}}>{metricLabel} {granLabelCompare.toLowerCase()}</div></div>
        <div style={{display:"flex",gap:6,alignItems:"center"}}>
          <div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>
            {tabs.map(tb=><button key={tb.id} onClick={()=>svw(tb.id)} style={{padding:"6px 14px",fontSize:11,fontWeight:vw===tb.id?700:500,background:vw===tb.id?t.ac:"transparent",color:vw===tb.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{tb.label}</button>)}
          </div>
          <DlBtn getData={()=>cd.map(r=>({Anio:r.Ano,Mes:r.Mes,Semana:r.Sem,FP:r.FP,Pedidos:r.pedidos||0}))} name="comparativo-anual" t={t}/>
        </div>
      </div>;

      /* ====== VIEW 1: COMPARE (granularidad dinámica según filtro categórico) ====== */
      if(vw==="compare"){
        if(!cd.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;

        const years=[...new Set(cd.map(r=>r.Ano))].sort((a,b)=>a-b);
        const lastY=(ti.gran==="year"&&ti.curKey!==null)?ti.curKey:(f.Ano||years[years.length-1]);
        const prevY=(ti.gran==="year")?(tiPrevKey!==null?tiPrevKey:null):(
          f.Ano?(years.includes(f.Ano-1)?f.Ano-1:years.filter(y=>y<f.Ano).slice(-1)[0]||f.Ano-1):years[years.length-2]
        );
        if(!lastY)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;

        /* Construye períodos por granularidad */
        const buildPeriods=(gran,year)=>{
          const map={};
          cd.filter(r=>r.Ano===year).forEach(r=>{
            let k;
            if(gran==="day")k=r.Mes*100+(r.Dia||1);
            else if(gran==="week")k=r.Sem;
            else if(gran==="month")k=r.Mes;
            else if(gran==="quarter")k=Math.ceil(r.Mes/3);
            else k=r.Ano;
            if(!map[k])map[k]={k,fp:0,ped:0};
            map[k].fp+=r.FP;
            map[k].ped+=(r.pedidos||0);
          });
          return Object.values(map).sort((a,b)=>a.k-b.k);
        };

        const dataLast=buildPeriods(activeGranCompare,lastY);
        const dataPrev=prevY?buildPeriods(activeGranCompare,prevY):[];
        const allKeys=[...new Set([...dataLast.map(d=>d.k),...dataPrev.map(d=>d.k)])].sort((a,b)=>a-b);
        const getSeries=data=>{const m={};data.forEach(d=>m[d.k]=d.fp);return allKeys.map(k=>m[k]||0);};
        const sLast=getSeries(dataLast);
        const sPrev=getSeries(dataPrev);
        const _n=allKeys.length;
        const _i0=arZoom?Math.max(0,arZoom.i0):0;
        const _i1=arZoom?Math.min(_n-1,arZoom.i1):_n-1;
        const vKeys=allKeys.slice(_i0,_i1+1);
        const vLast=sLast.slice(_i0,_i1+1);
        const vPrev=sPrev.slice(_i0,_i1+1);

        const getXLabel=k=>{
          if(activeGranCompare==="day"){const mo=Math.floor(k/100),dy=k%100;return`${dy}/${mo}`;}
          if(activeGranCompare==="week")return`S${k}`;
          if(activeGranCompare==="month")return MO[k-1]||`M${k}`;
          if(activeGranCompare==="quarter")return`Q${k}`;
          return`${k}`;
        };

        const handlePeriodClick=k=>{
          if(activeGranCompare==="week"){setTi({gran:"week",curKey:lastY*100+k,prevKey:k>1?lastY*100+(k-1):(lastY-1)*100+52});}
          else if(activeGranCompare==="month"){setTi({gran:"month",curKey:lastY*100+k,prevKey:lastY*100+(k>1?k-1:12)});}
          else if(activeGranCompare==="quarter"){setTi({gran:"quarter",curKey:lastY*10+k,prevKey:k>1?lastY*10+(k-1):(lastY-1)*10+4});}
          else if(activeGranCompare==="day"){setTi({gran:"day",curKey:lastY*10000+k});}
          else handleYearClick(lastY);
        };

        /* Caso granularidad anual: mostrar barras de comparación */
        if(activeGranCompare==="year"){
          const barData=[{year:lastY,fp:dataLast[0]?.fp||0},...(prevY!=null?[{year:prevY,fp:dataPrev[0]?.fp||0}]:[])];
          const mx2=Math.max(...barData.map(b=>b.fp),1);
          const yS2=v=>P.t+iH-((v/mx2)*iH)*0.9;
          const bw=iW/Math.max(barData.length*2,2);
          const hotYr=selY||(hovYr!=null?hovYr:barData.reduce((mx,b)=>b.fp>mx.fp?b:mx,barData[0]).year);
          return(
            <div style={{position:"relative"}}>{hdr}
              <svg width="100%"viewBox={`0 0 ${W} ${H}`}style={{overflow:"visible"}}>
                <BarDefs/>
                {Array.from({length:4},(_,i)=>{const v=mx2/3*i;return<g key={i}><line x1={P.l}x2={W-P.r}y1={yS2(v)}y2={yS2(v)}stroke={t.bd}strokeWidth={0.5}strokeDasharray="3,3"opacity={0.6}/><text x={P.l-8}y={yS2(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmt(v)}</text></g>;})}
                {barData.map((b,i)=>{const x=P.l+iW/barData.length*i+(iW/barData.length-bw)/2;const by=yS2(b.fp);const bh=P.t+iH-by;const isHot=b.year===hotYr;const rxv=Math.min(4,bw/2,bh/2);return<g key={b.year}><rect x={x}y={by}width={bw}height={bh}rx={rxv}ry={rxv}fill={isHot?`url(#${gArH})`:`url(#${gArD})`}opacity={isHot?1:0.95}style={{cursor:"pointer"}}onClick={()=>handleYearClick(b.year)}onMouseEnter={e=>{sHovYr(b.year);stp({x:e.clientX,y:e.clientY,k:b.year,last:b.fp});}}onMouseLeave={()=>{sHovYr(null);stp(null);}}/>{isHot&&bh>14&&<text x={x+bw/2}y={by-6}textAnchor="middle"fontSize={12}fontWeight={700}fill={t.tx}>{fmt(b.fp)}</text>}<text x={x+bw/2}y={P.t+iH+14}textAnchor="middle"fontSize={11}fill={t.t3}>{b.year}</text></g>;})}
              </svg>
              {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.k}</b><br/>{fmt(tp.last)}</>}/>}
              <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
                {barData.map(b=><div key={b.year}style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",color:t.t2,opacity:selY?(selY===b.year?1:0.4):1,fontWeight:selY===b.year?700:400,transition:"all 0.2s"}}onClick={()=>handleYearClick(b.year)}><div style={{width:18,height:8,borderRadius:2,background:b.year===hotYr?"#E94A0E":"#3d3d3d"}}/>{b.year}</div>)}
              </div>
            </div>
          );
        }

        /* Vista líneas: day / week / month / quarter */
        const max=Math.max(...vLast,...vPrev,1);
        const yS=v=>P.t+iH-((v/max)*iH);
        const xS=i=>P.l+(i/(vKeys.length-1||1))*iW;

        const smoothLine=arr=>{let path="",started=false;for(let i=0;i<arr.length;i++){const v=arr[i];if(!v||v===0){started=false;continue;}const x=xS(i),y=yS(v);if(!started){path+=`M${x},${y}`;started=true;}else{const cx=(xS(i-1)+x)/2;path+=` Q${cx},${yS(arr[i-1]||v)} ${x},${y}`;}}return path;};
        const areaPath=arr=>{let fi=-1,li=-1;for(let i=0;i<arr.length;i++){if(arr[i]){if(fi===-1)fi=i;li=i;}}if(fi===-1)return"";const b=P.t+iH;let p=`M${xS(fi)},${b} L${xS(fi)},${yS(arr[fi])}`;for(let i=fi+1;i<=li;i++){if(!arr[i])continue;const cx=(xS(i-1)+xS(i))/2;p+=` Q${cx},${yS(arr[i-1]||arr[i])} ${xS(i)},${yS(arr[i])}`;}p+=` L${xS(li)},${b} Z`;return p;};
        /* Etiquetas eje X: siempre abreviatura de mes, solo cuando cambia el mes */
        const xAxisLabels=(()=>{
          if(activeGranCompare==="week"){
            let prevMo=-1;
            return vKeys.map((k,i)=>{const mo=new Date(lastY,0,1+(k-1)*7).getMonth();if(mo!==prevMo){prevMo=mo;return{i,label:MO[mo]};}return null;}).filter(Boolean);
          }
          if(activeGranCompare==="day"){
            let prevMo=-1;
            return vKeys.map((k,i)=>{const mo=Math.floor(k/100)-1;if(mo!==prevMo){prevMo=mo;return{i,label:MO[mo]};}return null;}).filter(Boolean);
          }
          return vKeys.map((k,i)=>({i,label:getXLabel(k)}));
        })();

        const getSvgPtAr=e=>{const el=arSvgRef.current;if(!el)return{sx:0,sy:0};const rc=el.getBoundingClientRect();return{sx:(e.clientX-rc.left)/rc.width*W,sy:(e.clientY-rc.top)/rc.height*H};};
        const onArMD=e=>{arDrag.current=0;const{sx,sy}=getSvgPtAr(e);setArBrush({sx,sy,cx:sx,cy:sy});};
        const onArMM=e=>{if(!arBrush)return;arDrag.current++;const{sx,sy}=getSvgPtAr(e);setArBrush(b=>b?{...b,cx:sx,cy:sy}:null);};
        const onArMU=e=>{if(!arBrush)return;const{sx,sy}=getSvgPtAr(e);const x1=Math.min(arBrush.sx,sx),x2=Math.max(arBrush.sx,sx);if(arDrag.current<4||x2-x1<10){setArBrush(null);return;}const nv=vKeys.length;const vi0=Math.max(0,Math.round((x1-P.l)/iW*(nv-1)));const vi1=Math.min(nv-1,Math.round((x2-P.l)/iW*(nv-1)));if(vi1<=vi0){setArBrush(null);return;}setArZoom({i0:_i0+vi0,i1:_i0+vi1});setArBrush(null);};
        const onArML=()=>{if(arDrag.current<4)setArBrush(null);};
        const arBrushRect=arBrush?{x:Math.min(arBrush.sx,arBrush.cx),y:P.t,w:Math.abs(arBrush.cx-arBrush.sx),h:iH}:null;
        const arAreaUid=arUid;
        return(
          <div style={{position:"relative"}}>{hdr}
            {arZoom&&<button onClick={()=>setArZoom(null)} style={{position:"absolute",top:36,right:4,zIndex:10,background:t.ac,color:"#FFF",border:"none",borderRadius:6,padding:"3px 10px",fontSize:10,fontWeight:700,cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>Reset zoom</button>}
            <svg ref={arSvgRef} width="100%"viewBox={`0 0 ${W} ${H}`}style={{cursor:arBrush?"crosshair":"default",userSelect:"none"}}onMouseDown={onArMD}onMouseMove={onArMM}onMouseUp={onArMU}onMouseLeave={onArML}>
              <defs>
                <linearGradient id={`arAreaHot-${arAreaUid}`} x1="0" x2="0" y1="0" y2="1">
                  <stop offset="0%" stopColor="#FF8A1F" stopOpacity="0.55"/>
                  <stop offset="55%" stopColor="#E94A0E" stopOpacity="0.22"/>
                  <stop offset="100%" stopColor="#5C1A00" stopOpacity="0"/>
                </linearGradient>
                <linearGradient id={`arAreaMut-${arAreaUid}`} x1="0" x2="0" y1="0" y2="1">
                  <stop offset="0%" stopColor="#4a4a4e" stopOpacity="0.35"/>
                  <stop offset="60%" stopColor="#2a2a2e" stopOpacity="0.12"/>
                  <stop offset="100%" stopColor="#2a2a2e" stopOpacity="0"/>
                </linearGradient>
              </defs>
              {Array.from({length:4},(_,i)=>{const v=max/3*i;return<g key={i}><line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={0.5}strokeDasharray="3,3"opacity={0.4}/><text x={P.l-8}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmt(v)}</text></g>;})}
              <path d={areaPath(vPrev)} fill={`url(#arAreaMut-${arAreaUid})`}/>
              <path d={smoothLine(vPrev)} fill="none" stroke="#4a4a4e" strokeWidth={1.6} opacity={0.85} strokeLinecap="round" strokeLinejoin="round"/>
              <path d={areaPath(vLast)} fill={`url(#arAreaHot-${arAreaUid})`}/>
              <path d={smoothLine(vLast)} fill="none" stroke="#FF8A1F" strokeWidth={2} strokeLinecap="round" strokeLinejoin="round"/>
              {vKeys.map((k,i)=><rect key={i}x={xS(i)-6}y={P.t}width={12}height={iH}fill="transparent"style={{cursor:arBrush?"crosshair":"pointer"}}onMouseEnter={e=>{if(arBrush)return;stp({x:e.clientX,y:e.clientY,k,last:vLast[i],prev:vPrev[i]});}}onMouseLeave={()=>stp(null)}onClick={()=>{if(arDrag.current>=4)return;handlePeriodClick(k);}}/>)}
              {xAxisLabels.map(({i,label})=><text key={i}x={xS(i)}y={H-6}fontSize={9}textAnchor="middle"fill={t.t3}>{label}</text>)}
              {arBrushRect&&<rect x={arBrushRect.x}y={arBrushRect.y}width={arBrushRect.w}height={arBrushRect.h}fill="rgba(59,130,246,0.08)"stroke="#3B82F6"strokeWidth={1.5}strokeDasharray="4,3"style={{pointerEvents:"none"}}/>}
            </svg>
            {tp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{getXLabel(tp.k)}</b><br/>{lastY}: {fmt(tp.last)}{prevY!=null&&<><br/>{prevY}: {fmt(tp.prev)}</>}</>}/>}
            <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
              <div style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",opacity:selY?(selY===lastY?1:0.4):1,color:t.t2,fontWeight:selY===lastY?700:400,transition:"all 0.2s"}}onClick={()=>handleYearClick(lastY)}><div style={{width:18,height:8,background:"#FF8A1F",borderRadius:2}}/>{lastY}</div>
              {prevY!=null&&<div style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",opacity:selY?(selY===prevY?1:0.4):1,color:t.t2,fontWeight:selY===prevY?700:400,transition:"all 0.2s"}}onClick={()=>handleYearClick(prevY)}><div style={{width:18,height:8,background:"#4a4a4e",borderRadius:2}}/>{prevY}</div>}
            </div>
          </div>
        );
      }

      /* ====== VIEW 2: HISTORIC (area chart semana a semana, todos los años como layers) ====== */
      if(vw==="historic"){
        if(!hist.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;
        const mx=Math.max(...hist.map(h=>h.fp),1);const yN=0,yX=mx*1.1;
        const xS=i=>P.l+(i/(hist.length-1||1))*iW;
        const yS=v=>P.t+iH-((v-yN)/(yX-yN))*iH;
        const yT=Array.from({length:5},(_,i)=>yN+(yX-yN)/4*i);
        /* Build paths per year */
        const byY={};hist.forEach((h,i)=>{if(!byY[h.ano])byY[h.ano]=[];byY[h.ano].push({...h,idx:i});});
        const yrColors=t===TH.dark?yrCD:yrC;
        /* area + line per year */
        const paths=years.map(y=>{const pts=byY[y]||[];if(!pts.length)return null;const lp=pts.map((p,j)=>(j===0?"M":"L")+xS(p.idx)+","+yS(p.fp)).join(" ");const ap=lp+" L"+xS(pts[pts.length-1].idx)+","+(P.t+iH)+" L"+xS(pts[0].idx)+","+(P.t+iH)+" Z";const c=yrColors[y]||"#888";return{y,lp,ap,c,pts};}).filter(Boolean);
        /* Labels: show some week markers */
        const step=Math.max(1,Math.floor(hist.length/12));
        const lbls=hist.filter((_,i)=>i%step===0);
        const maxPedH=Math.max(...hist.map(h=>h.ped),1);
        const yO=v=>P.t+iH-(v/maxPedH)*iH;
        const hOrdLine=(pts,scaleY)=>{let pa="",st=false;pts.forEach(pt=>{if(!pt.ped){st=false;return;}const x=xS(pt.idx),y=scaleY(pt.ped);if(!st){pa+=`M${x},${y}`;st=true;}else pa+=` L${x},${y}`;});return pa;};
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={"0 0 "+W+" "+H}style={{overflow:"visible"}}>
            {yT.map((v,i)=><g key={i}><line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={0.5}/><text x={P.l-8}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{fmt(v)}</text></g>)}
            {paths.map(p=>{const byPts=byY[p.y]||[];return<g key={p.y}><path d={p.ap}fill={p.c}opacity={0.15}/><path d={p.lp}fill="none"stroke={p.c}strokeWidth={2}strokeLinejoin="round"opacity={0.85}/>{showOrders&&<path d={hOrdLine(byPts,yO)}fill="none"stroke={ordCol}strokeWidth={2}strokeDasharray="4,3"opacity={0.9}/>}</g>;})}
            {hist.map((h,i)=><rect key={i}x={xS(i)-6}y={P.t}width={12}height={iH}fill="transparent"style={{cursor:"pointer"}}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,h})}onMouseLeave={()=>stp(null)}onClick={()=>{const wk=h.ano*100+h.sem;const prevWk=h.sem>1?h.ano*100+(h.sem-1):(h.ano-1)*100+52;setTi({gran:"week",curKey:wk,prevKey:prevWk});}}/>)}
            {lbls.map((h,i)=><text key={i}x={xS(hist.indexOf(h))}y={H-6}textAnchor="middle"fontSize={9}fill={t.t3}>{MO[new Date(h.ano,0,1+(h.sem*7)).getMonth()]+" "+h.ano.toString().slice(2)}</text>)}
            {showOrders&&<>{Array.from({length:4},(_,i)=>{const v=Math.round(maxPedH/3*i);return<g key={i}><line x1={W-P.r+2}x2={W-P.r+5}y1={yO(v)}y2={yO(v)}stroke={ordCol}strokeWidth={0.8}opacity={0.7}/><text x={W-P.r+7}y={yO(v)+4}fontSize={8}fill={ordCol}>{v}</text></g>;})}<text x={W-P.r/2}y={P.t-4}textAnchor="middle"fontSize={8}fill={ordCol}fontWeight={700}>Ped.</text></>}
          </svg>
          <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>{years.map(y=><div key={y}style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",opacity:selY?(selY===y?1:0.4):1,color:t.t2,fontWeight:selY===y?700:400,transition:"all 0.2s"}}onClick={()=>handleYearClick(y)}><div style={{width:18,height:8,borderRadius:2,background:yrColors[y]||"#888"}}/>{y}</div>)}{showOrders&&<div style={{display:"flex",alignItems:"center",gap:5,fontSize:10,color:ordCol,opacity:0.9}}><svg width={18}height={8}><line x1={0}y1={4}x2={18}y2={4}stroke={ordCol}strokeWidth={2}strokeDasharray="3,3"/></svg>Pedidos</div>}</div>
          {tp&&tp.h&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>Sem {tp.h.sem} - {tp.h.ano}</b><br/>{metricLabel}: {fmt(tp.h.fp)}<br/>Ped: {tp.h.ped}</>}/>}
        </div>;
      }

      /* ====== VIEW 3: BARS (grouped bar chart by month, all years side by side) ====== */
      if (vw === "bars") {
        // total por año (todos los años disponibles)
        const yearTotals = years.map(y => ({
          year: y,
          value: cd.filter(r=>r.Ano===y).reduce((s,r)=>s+r.FP,0)
        }));

        const mx = yearTotals.reduce((a,y)=>y.value>a?y.value:a,1);
        const yN = 0, yX = mx * 1.1;

        const yS = v => P.t + iH - ((v - yN) / (yX - yN)) * iH;
        const yT = Array.from({ length: 5 }, (_, i) => yN + (yX - yN) / 4 * i);

        const barWidth = iW / yearTotals.length * 0.5;
        const yrColors = t === TH.dark ? yrCD : yrC;

        const ordTotals=years.map(y=>({year:y,ped:cd.filter(r=>r.Ano===y).reduce((s,r)=>s+(r.pedidos||0),0)}));
        const maxPedB=Math.max(...ordTotals.map(o=>o.ped),1);
        const yOB=v=>P.t+iH-(v/maxPedB)*iH;
        const lastYear=years[years.length-1];
        const hotYr=selY||(hovYr!=null?hovYr:yearTotals.reduce((mx,y)=>y.value>mx.value?y:mx,yearTotals[0]).year);
        return (
          <div style={{ position: "relative" }}>
            {hdr}
            <svg width="100%" viewBox={`0 0 ${W} ${H}`} style={{ overflow: "visible" }}>
              <BarDefs/>
              {yT.map((v, i) => (
                <g key={i}>
                  <line x1={P.l} x2={W - P.r} y1={yS(v)} y2={yS(v)} stroke={t.bd} strokeWidth={0.5} strokeDasharray="3,3" opacity={0.6}/>
                  <text x={P.l - 8} y={yS(v) + 4} textAnchor="end" fontSize={9} fill={t.t3}>{fmt(v)}</text>
                </g>
              ))}
              {yearTotals.map((y, i) => {
                const x = P.l + (i / yearTotals.length) * iW + (iW / yearTotals.length - barWidth) / 2;
                const by = yS(y.value);
                const bh = P.t + iH - by;
                const isHot=y.year===hotYr;
                const rxv=Math.min(4,barWidth/2,bh/2);
                const ot=ordTotals.find(o=>o.year===y.year);
                return (
                  <g key={y.year}>
                    <rect x={x} y={by} width={barWidth} height={bh} rx={rxv} ry={rxv}
                      fill={isHot?`url(#${gArH})`:`url(#${gArD})`}
                      opacity={isHot?1:0.95}
                      style={{cursor:"pointer",transition:"opacity 0.2s"}}
                      onClick={()=>handleYearClick(y.year)}
                      onMouseEnter={e=>{sHovYr(y.year);const prev=yearTotals.find(yt=>yt.year===y.year-1);const pct=prev&&prev.value?((y.value-prev.value)/prev.value*100).toFixed(1):null;stp({x:e.clientX,y:e.clientY,yr:y.year,v:y.value,pct,ped:ot?.ped});}}
                      onMouseLeave={()=>{sHovYr(null);stp(null);}}/>
                    {isHot&&bh>14&&<text x={x+barWidth/2} y={by-6} textAnchor="middle" fontSize={12} fontWeight={700} fill={t.tx}>{fmt(y.value)}</text>}
                    <text x={x + barWidth / 2} y={H - 6} textAnchor="middle" fontSize={11} fill={t.t3}>{y.year}</text>
                  </g>
                );
              })}
              {showOrders&&<>
              <polyline points={ordTotals.map((o,i)=>{const x=P.l+(i/yearTotals.length)*iW+iW/yearTotals.length/2;return`${x},${yOB(o.ped)}`;}).join(" ")} fill="none" stroke={ordCol} strokeWidth={2} strokeDasharray="3,3" opacity={0.9}/>
              {ordTotals.map((o,i)=>{const x=P.l+(i/yearTotals.length)*iW+iW/yearTotals.length/2;return<circle key={i}cx={x}cy={yOB(o.ped)}r={4}fill={ordCol}opacity={0.95}/>;  })}
              {Array.from({length:4},(_,i)=>{const v=Math.round(maxPedB/3*i);return<g key={i}><line x1={W-P.r+2}x2={W-P.r+5}y1={yOB(v)}y2={yOB(v)}stroke={ordCol}strokeWidth={0.8}opacity={0.7}/><text x={W-P.r+7}y={yOB(v)+4}textAnchor="start"fontSize={8}fill={ordCol}>{v}</text></g>;})}
              <text x={W-P.r/2}y={P.t-4}textAnchor="middle"fontSize={8}fill={ordCol}fontWeight={700}>Ped.</text></>}
            </svg>
            <div style={{display:"flex",gap:14,justifyContent:"center",marginTop:6,flexWrap:"wrap",alignItems:"center"}}>
              {years.map(y=><div key={y}style={{display:"flex",alignItems:"center",gap:5,fontSize:11,cursor:"pointer",opacity:selY?(selY===y?1:0.3):0.85,color:t.t2,fontWeight:selY===y?700:400,transition:"all 0.2s"}}onClick={()=>handleYearClick(y)}><div style={{width:18,height:8,borderRadius:2,background:y===hotYr?"#E94A0E":"#3d3d3d"}}/>{y}</div>)}

              {showOrders&&<div style={{display:"flex",alignItems:"center",gap:5,fontSize:10,color:ordCol,opacity:0.9}}><svg width={18}height={8}><line x1={0}y1={4}x2={18}y2={4}stroke={ordCol}strokeWidth={2}strokeDasharray="3,3"/></svg>Pedidos</div>}
            </div>
            {tp&&tp.v!==undefined&&<Tp x={tp.x} y={tp.y} t={t} c={<><b>{tp.yr}</b><br/>{metricLabel}: {fmt(tp.v)}{showOrders&&tp.ped!==undefined&&<><br/>Ped: {tp.ped}</>}{tp.pct!==null&&tp.pct!==undefined&&<><br/><span style={{color:+tp.pct>=0?t.po:t.ne,fontWeight:700}}>{+tp.pct>=0?"▲":"▼"} {Math.abs(tp.pct)}% vs {tp.yr-1}</span></>}</>}/>}
          </div>
        );
      }
    }

        function Sc({tiCur,tiPrev,tiCurKey,tiPrevKey,gran,f,sf,t,dAll,setTi,noOl,isCurrency=true,metricLabel="FULLPRICE"}){const fmt=isCurrency===false?FN:F$;
      const[tp,stp]=useState(null);
      const[vw,setVw]=useState("chart");
      const[srt,setSrt]=useState({k:"fp",d:-1});
      const[scZoom,setScZoom]=useState(null);
      const[scBrush,setScBrush]=useState(null);
      const baseRef=useRef(null);
      const scSvgRef=useRef(null);
      const scDrag=useRef(0);
      const filterActive=Object.values(f||{}).some(v=>v!==null&&v!==undefined&&v!=="");
      if(!filterActive)baseRef.current={tiCur:[...(tiCur||[])],tiPrev:[...(tiPrev||[])],dAll:[...(dAll||[])]};
      useEffect(()=>{
        if(!filterActive)baseRef.current={tiCur:[...(tiCur||[])],tiPrev:[...(tiPrev||[])],dAll:[...(dAll||[])]};
      },[filterActive,tiCur,tiPrev,dAll]);
      const baseSnapshot=filterActive&&baseRef.current?baseRef.current:null;
      const viewTiCur=baseSnapshot?baseSnapshot.tiCur:tiCur;
      const viewTiPrev=baseSnapshot?baseSnapshot.tiPrev:tiPrev;
      const viewDAll=baseSnapshot?baseSnapshot.dAll:dAll;
      const liveCardIds=filterActive?new Set((tiCur||[]).map(r=>r.Card)):null;
      /* historial previo a tiCurKey para detectar clientes nuevos (primera compra ever) */
      const hasHistory=useMemo(()=>{if(!viewDAll||tiCurKey===null)return{};const h={};viewDAll.forEach(r=>{if(getPK(r,gran)<tiCurKey)h[r.Card]=true;});return h;},[viewDAll,tiCurKey,gran]);
      /* lastOrder desde TODOS los datos históricos (dAll) para inactive correcto */
      const lastOrderAll=useMemo(()=>{const lo={};(viewDAll||[]).forEach(r=>{const dt=new Date(r.Ano,r.Mes-1,r.Dia||1);if(!lo[r.Card]||dt>lo[r.Card])lo[r.Card]=dt;});return lo;},[viewDAll]);
      const cl=useMemo(()=>{
        const oneYearAgo=new Date();oneYearAgo.setFullYear(oneYearAgo.getFullYear()-1);
        const m={};
        viewTiPrev.forEach(r=>{if(!m[r.Card])m[r.Card]={fa:0,fb:0,n:r.CardFName||r.Card,cc:r.CardCode||"",id:r.Card};m[r.Card].fa+=r.FP;});
        viewTiCur.forEach(r=>{if(!m[r.Card])m[r.Card]={fa:0,fb:0,n:r.CardFName||r.Card,cc:r.CardCode||"",id:r.Card};m[r.Card].fb+=r.FP;});
        /* isNew    = aparece en período actual SIN historial previo (primera compra ever)
           inactive = no ha comprado en el último año (usando historial completo), excluyendo nuevos */
        let arr=Object.values(m).filter(c=>c.fa>0||(c.fb>0&&!hasHistory[c.id])).map(c=>{
          const isNew=c.fa===0&&c.fb>0;
          const inactive=!isNew&&(!lastOrderAll[c.id]||lastOrderAll[c.id]<oneYearAgo);
          const gr=c.fa>0?((c.fb-c.fa)/c.fa)*100:null;
          return{...c,fp:c.fa+c.fb,gr,inactive,isNew,lastPurchase:lastOrderAll[c.id]||null};
        });
        if(noOl){const fps=arr.filter(c=>c.gr!==null).map(x=>x.fp).sort((a,b)=>a-b);const q1=fps[Math.floor(fps.length*0.25)]||0;const q3=fps[Math.floor(fps.length*0.75)]||0;arr=arr.filter(x=>x.isNew||x.gr===null||x.fp<=q3+1.5*(q3-q1));}
        return arr;
      },[viewTiCur,viewTiPrev,hasHistory,lastOrderAll,noOl]);
      const W=540,H=147,P={t:16,r:22,b:30,l:43},iW=W-P.l-P.r,iH=H-P.t-P.b;
      if(!cl.length)return<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div>;
      const allXN=cl.reduce((a,c)=>c.fp<a?c.fp:a,Infinity)*0.85;
      const allXX=cl.reduce((a,c)=>c.fp>a?c.fp:a,0)*1.1||1;
      const allYL=cl.filter(c=>c.gr!==null).reduce((a,c)=>c.gr<a?c.gr:a,-5)-3;
      const allYH=cl.filter(c=>c.gr!==null).reduce((a,c)=>c.gr>a?c.gr:a,5)+3;
      const xRng=scZoom?{min:scZoom.xMin,max:scZoom.xMax}:{min:allXN,max:allXX};
      const yRng=scZoom?{min:scZoom.yMin,max:scZoom.yMax}:{min:allYL,max:allYH};
      const xSpanSc=xRng.max-xRng.min||1,ySpanSc=yRng.max-yRng.min||1;
      const xS=v=>P.l+((v-xRng.min)/xSpanSc)*iW;
      const yS=v=>P.t+iH-((v-yRng.min)/ySpanSc)*iH;
      const getSvgPtSc=e=>{const el=scSvgRef.current;if(!el)return{sx:0,sy:0};const rc=el.getBoundingClientRect();return{sx:(e.clientX-rc.left)/rc.width*W,sy:(e.clientY-rc.top)/rc.height*H};};
      const svgToDataSc=(sx,sy)=>({fx:(sx-P.l)/iW*xSpanSc+xRng.min,gy:yRng.min+(P.t+iH-sy)/iH*ySpanSc});
      const onScMD=e=>{scDrag.current=0;const{sx,sy}=getSvgPtSc(e);setScBrush({sx,sy,cx:sx,cy:sy});};
      const onScMM=e=>{if(!scBrush)return;scDrag.current++;const{sx,sy}=getSvgPtSc(e);setScBrush(b=>b?{...b,cx:sx,cy:sy}:null);};
      const onScMU=e=>{if(!scBrush)return;if(scDrag.current<4){setScBrush(null);return;}const{sx,sy}=getSvgPtSc(e);const x1=Math.min(scBrush.sx,sx),x2=Math.max(scBrush.sx,sx),y1=Math.min(scBrush.sy,sy),y2=Math.max(scBrush.sy,sy);if(x2-x1<10&&y2-y1<10){setScBrush(null);return;}const d1=svgToDataSc(x1,y2),d2=svgToDataSc(x2,y1);setScZoom({xMin:d1.fx,xMax:d2.fx,yMin:d1.gy,yMax:d2.gy});setScBrush(null);};
      const onScML=()=>{if(scDrag.current<4)setScBrush(null);};
      const bRectSc=scBrush?{x:Math.min(scBrush.sx,scBrush.cx),y:Math.min(scBrush.sy,scBrush.cy),w:Math.abs(scBrush.cx-scBrush.sx),h:Math.abs(scBrush.cy-scBrush.sy)}:null;
      const visCl=scZoom?cl.filter(c=>{const inX=c.fp>=scZoom.xMin&&c.fp<=scZoom.xMax;const inY=c.isNew||c.inactive||(c.gr!==null&&c.gr>=scZoom.yMin&&c.gr<=scZoom.yMax);return inX&&inY;}):cl;
      const sfp=[...cl.map(c=>c.fp)].sort((a,b)=>a-b);
      const medFP=sfp[Math.floor(sfp.length/2)]||0;
      const sgr=[...cl.filter(c=>c.gr!==null).map(c=>c.gr)].sort((a,b)=>a-b);
      const medGr=sgr[Math.floor(sgr.length/2)]||0;
      const doSort=k=>setSrt(p=>({k,d:p.k===k?-p.d:-1}));
      const arrow=k=>srt.k===k?(srt.d>0?" ▲":" ▼"):"";
      const thS={fontSize:10,fontWeight:700,color:t.t2,textTransform:"uppercase",letterSpacing:0.5,padding:"8px 10px",cursor:"pointer",userSelect:"none",borderBottom:"2px solid "+t.bd,textAlign:"left",whiteSpace:"nowrap"};
      const tdS={fontSize:11,padding:"7px 10px",borderBottom:"1px solid "+t.bd+"88",color:t.tx};
      const sortedCl=[...cl].sort((a,b)=>{if(srt.k==="lastPurchase"){const va=a.lastPurchase?a.lastPurchase.getTime():0;const vb=b.lastPurchase?b.lastPurchase.getTime():0;return srt.d*(va-vb);}if(srt.k==="n"||srt.k==="cc"){const va=(a[srt.k]||"").toLowerCase();const vb=(b[srt.k]||"").toLowerCase();return srt.d*(va<vb?-1:va>vb?1:0);}if(srt.k==="inactive")return srt.d*((a.inactive?2:a.isNew?1:0)-(b.inactive?2:b.isNew?1:0));return srt.d*((a[srt.k]||0)-(b[srt.k]||0));});
      return<div style={{position:"relative"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
          <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Dispersión Clientes</div><div style={{fontSize:11,color:t.t2}}>{tiPrevKey&&tiCurKey?fmtPK(tiPrevKey,gran)+" vs "+fmtPK(tiCurKey,gran):"% Crecimiento vs "+metricLabel}</div></div>
          <div style={{display:"flex",gap:6,alignItems:"center"}}><div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}><button onClick={()=>setVw("chart")} style={{padding:"5px 12px",fontSize:11,fontWeight:vw==="chart"?700:500,background:vw==="chart"?t.ac:"transparent",color:vw==="chart"?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>Dispersión</button><button onClick={()=>setVw("list")} style={{padding:"5px 12px",fontSize:11,fontWeight:vw==="list"?700:500,background:vw==="list"?t.ac:"transparent",color:vw==="list"?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>Lista</button></div><DlBtn getData={()=>cl.map(c=>({Cliente:c.n,CardCode:c.cc,FP_Prev:c.fa,FP_Act:c.fb,"Crec_%":c.gr!==null?+c.gr.toFixed(2):null,Estado:c.isNew?"Nuevo":c.inactive?"Inactivo":"Activo"}))} name="dispersion-clientes" t={t}/></div>
        </div>
        {vw==="chart"
          ?<div style={{position:"relative"}}>
            {scZoom&&<button onClick={()=>setScZoom(null)} style={{position:"absolute",top:4,right:4,zIndex:10,background:t.ac,color:"#FFF",border:"none",borderRadius:6,padding:"3px 10px",fontSize:10,fontWeight:700,cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>Reset zoom</button>}
            <svg ref={scSvgRef} width="100%"viewBox={"0 0 "+W+" "+H}style={{cursor:scBrush?"crosshair":"default",userSelect:"none"}}
              onMouseDown={onScMD}onMouseMove={onScMM}onMouseUp={onScMU}onMouseLeave={onScML}>
            <line x1={P.l}x2={W-P.r}y1={yS(0)}y2={yS(0)}stroke={t.ne}strokeWidth={0.7}strokeDasharray="4,3"opacity={0.4}/>
            <line x1={xS(medFP)}x2={xS(medFP)}y1={P.t}y2={P.t+iH}stroke={t.t2}strokeWidth={1.2}strokeDasharray="5,3"opacity={0.6}/>
            <text x={xS(medFP)+4}y={P.t+10}fontSize={9}fill={t.t2}opacity={0.8}>{metricLabel} med.</text>
            <line x1={P.l}x2={W-P.r}y1={yS(medGr)}y2={yS(medGr)}stroke={t.t2}strokeWidth={1.2}strokeDasharray="5,3"opacity={0.6}/>
            <text x={P.l+4}y={yS(medGr)-4}fontSize={9}fill={t.t2}opacity={0.8}>Crec {medGr.toFixed(1)}%</text>
            {visCl.map((c,i)=>{
              const isSel=f.Card===c.id;
              const normFp=Math.min(1,Math.max(0,c.fp/(allXX||1)));
              const normGr=c.gr!==null?Math.min(1,Math.max(0,(c.gr-allYL)/((allYH-allYL)||1))):0.5;
              const norm=c.gr!==null?normFp*0.35+normGr*0.65:normFp;
              const _lo=[40,40,42],_hi=[233,74,14];
              const baseCol="rgb("+Math.round(_lo[0]+(_hi[0]-_lo[0])*norm)+","+Math.round(_lo[1]+(_hi[1]-_lo[1])*norm)+","+Math.round(_lo[2]+(_hi[2]-_lo[2])*norm)+")";
              const col=isSel?"#E94A0E":(c.inactive?"#9CA3AF":(c.isNew?"#3B82F6":baseCol));
              const cy=c.isNew?P.t+6:(c.inactive?P.t+iH-6:yS(c.gr));
              const isGlowing=filterActive&&liveCardIds&&liveCardIds.has(c.id);
              const r=f.Card===c.id?10:(isGlowing?Math.max(8,(c.fp/allXX)*12):Math.max(6,(c.fp/allXX)*12));
              const op=f.Card?(f.Card===c.id?0.9:0.15):filterActive?(isGlowing?0.92:0.1):(c.inactive?0.35:(c.isNew?0.8:0.65));
              return<circle key={i}cx={xS(c.fp)}cy={cy}r={r}fill={col}opacity={op}stroke={isSel?"#FF8A1F":(isGlowing?t.fa:col)}strokeWidth={f.Card===c.id?2.5:(isGlowing?2.5:(c.isNew?2:1.5))}strokeDasharray={c.isNew?"4,2":"none"}style={{cursor:"pointer",transition:"all 0.25s"}}onClick={()=>{if(scDrag.current>=4)return;sf(p=>({...p,Card:p.Card===c.id?null:c.id}));}}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,c})}onMouseLeave={()=>stp(null)}/>;
            })}
            {bRectSc&&<rect x={bRectSc.x}y={bRectSc.y}width={bRectSc.w}height={bRectSc.h}fill="rgba(59,130,246,0.08)"stroke="#3B82F6"strokeWidth={1.5}strokeDasharray="4,3"/>}
            </svg>
          </div>
          :<div style={{maxHeight:340,overflowY:"auto",borderRadius:8,border:"1px solid "+t.bd}}><table style={{width:"100%",borderCollapse:"collapse",fontFamily:"'Montserrat',sans-serif"}}><thead><tr style={{position:"sticky",top:0,background:t.cd,zIndex:2}}><th style={{...thS,width:"26%"}} onClick={()=>doSort("n")}>Cliente{arrow("n")}</th><th style={{...thS,width:"13%"}} onClick={()=>doSort("cc")}>CardCode{arrow("cc")}</th><th style={{...thS,width:"18%"}} onClick={()=>doSort("lastPurchase")}>Última Compra{arrow("lastPurchase")}</th><th style={{...thS,width:"16%",textAlign:"right"}} onClick={()=>doSort("fp")}>{metricLabel}{arrow("fp")}</th><th style={{...thS,width:"13%",textAlign:"center"}} onClick={()=>doSort("inactive")}>Estatus{arrow("inactive")}</th><th style={{...thS,width:"14%",textAlign:"right"}} onClick={()=>doSort("gr")}>Crecimiento{arrow("gr")}</th></tr></thead><tbody>{sortedCl.map((c,i)=>{const lpStr=c.lastPurchase?c.lastPurchase.toLocaleDateString("es-MX",{year:"numeric",month:"short",day:"numeric"}):"—";const isGrow=c.gr!==null&&c.gr>=0;return<tr key={i} style={{cursor:"default",background:i%2?t.nb:"transparent"}} onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,c})} onMouseLeave={()=>stp(null)}><td style={{...tdS,fontWeight:500,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",maxWidth:0}}>{c.n||"—"}</td><td style={{...tdS,color:t.t2,fontFamily:"monospace",fontSize:10}}>{c.cc||"—"}</td><td style={{...tdS,color:t.t2,whiteSpace:"nowrap"}}>{lpStr}</td><td style={{...tdS,textAlign:"right",fontWeight:700,color:t.ac}}>{fmt(c.fp)}</td><td style={{...tdS,textAlign:"center"}}><span style={{padding:"2px 8px",borderRadius:20,fontSize:10,fontWeight:700,background:c.isNew?"#3B82F618":c.inactive?"#6B728018":"#10B98118",color:c.isNew?"#3B82F6":c.inactive?"#9CA3AF":"#10B981"}}>{c.isNew?"Nuevo":c.inactive?"Inactivo":"Activo"}</span></td><td style={{...tdS,textAlign:"right",fontWeight:700,color:c.isNew?"#3B82F6":(isGrow?t.po:t.ne),whiteSpace:"nowrap"}}>{c.isNew?"Primera compra":(isGrow?"▲":"▼")+" "+Math.abs(c.gr||0).toFixed(1)+"%"}</td></tr>;})}</tbody></table></div>
        }
        {tp&&tp.c&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.c.n}</b>{tp.c.isNew&&<span style={{color:"#3B82F6",fontSize:10}}> · Nuevo</span>}{tp.c.inactive&&<span style={{color:"#9CA3AF",fontSize:10}}> · Inactivo</span>}<br/>{metricLabel}:{fmt(tp.c.fp)}<br/>{tp.c.gr!==null?"Crec:"+tp.c.gr.toFixed(1)+"%":"Primera compra"}</>}/>}
      </div>;
    }

    function ScSO({tiCurCust,tiCurProds,gran,t,f,sf,metricLabel="Ventas Und.",noOl=false,invCoverage={},prodMetrics={}}){
      const[entity,setEntity]=useState("clientes");
      const[listView,setListView]=useState(false);
      const[listSrt,setListSrt]=useState({k:"units",d:-1});
      const[tp,stp]=useState(null);
      const[zoom,setZoom]=useState(null);   // {xMin,xMax,yMin,yMax} en coordenadas de dato
      const[brush,setBrush]=useState(null); // {sx,sy,cx,cy} en coordenadas SVG
      const svgRef=useRef(null);
      const dragCount=useRef(0);            // cuántos onMouseMove ocurrieron — distingue click vs drag
      const baseRef=useRef(null);
      const filterActive=Object.values(f||{}).some(v=>v!==null&&v!==undefined&&v!=="");
      const selId=entity==="clientes"?f.Card:f.Item;
      if(!filterActive)baseRef.current={tiCurCust:[...(tiCurCust||[])],tiCurProds:[...(tiCurProds||[])]};
      useEffect(()=>{
        if(!filterActive)baseRef.current={tiCurCust:[...(tiCurCust||[])],tiCurProds:[...(tiCurProds||[])]};
      },[filterActive,tiCurCust,tiCurProds]);
      const baseSnapshot=filterActive&&baseRef.current?baseRef.current:null;
      const viewTiCurCust=baseSnapshot?baseSnapshot.tiCurCust:tiCurCust;
      const viewTiCurProds=baseSnapshot?baseSnapshot.tiCurProds:tiCurProds;
      const liveIds=filterActive?(entity==="clientes"?new Set((tiCurCust||[]).map(r=>r.Card)):new Set((tiCurProds||[]).map(r=>r.ItemName))):null;

      const dots=useMemo(()=>{
        if(entity==="clientes"){
          const m={};
          viewTiCurCust.forEach(r=>{
            if(!r.Card)return;
            if(!m[r.Card])m[r.Card]={id:r.Card,n:r.CardFName||r.Card,cardCode:r.CardCode||r.Card,units:0,soStores:0};
            m[r.Card].units+=r.FP||0;
            m[r.Card].soStores+=(r.pedidos||0);
          });
          return Object.values(m).filter(d=>d.units>0||d.soStores>0).map(d=>{
            const inv_t=(invCoverage.clients||{})[d.cardCode]||0;
            const tiendas=inv_t||d.soStores;
            return{...d,tiendas,vpt:tiendas>0?d.units/tiendas:null};
          });
        }else{
          const m={};
          viewTiCurProds.forEach(r=>{
            if(!r.ItemName||r.ItemName==="Sin informacion")return;
            if(!m[r.ItemName])m[r.ItemName]={id:r.ItemName,n:r.ItemName,itemCode:r.ItemCode||"",units:0,soStores:0};
            m[r.ItemName].units+=r.FP||0;
            m[r.ItemName].soStores+=(r.pedidos||0);
          });
          return Object.values(m).filter(d=>d.units>0||d.soStores>0).map(d=>{
            const inv_t=(invCoverage.products||{})[d.itemCode]||0;
            const tiendas=inv_t||d.soStores;
            const cr=(prodMetrics||{})[d.itemCode]?.conv_ratio??null;
            return{...d,tiendas,vpt:tiendas>0?d.units/tiendas:null,conv_ratio:cr};
          });
        }
      },[entity,viewTiCurCust,viewTiCurProds,invCoverage,prodMetrics]);

      const visibleDots=useMemo(()=>{
        if(!noOl||dots.length<4)return dots;
        const vals=[...dots.map(d=>d.units)].sort((a,b)=>a-b);
        const q1=vals[Math.floor(vals.length*0.25)]||0;
        const q3=vals[Math.floor(vals.length*0.75)]||0;
        const fence=q3+1.5*(q3-q1);
        return dots.filter(d=>d.units<=fence);
      },[dots,noOl]);

      const W=540,H=154,P={t:19,r:22,b:42,l:51},iW=W-P.l-P.r,iH=H-P.t-P.b;
      if(!visibleDots.length)return<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div>;

      const allMaxT=Math.max(...visibleDots.map(d=>d.tiendas),1);
      const allMaxU=Math.max(...visibleDots.map(d=>d.units),1);
      const sortedT=[...visibleDots.map(d=>d.tiendas)].sort((a,b)=>a-b);
      const medT=sortedT[Math.floor(sortedT.length/2)]||0;
      const sortedU=[...visibleDots.map(d=>d.units)].sort((a,b)=>a-b);
      const medU=sortedU[Math.floor(sortedU.length/2)]||0;
      const p95T=sortedT.length>=8?sortedT[Math.floor(sortedT.length*0.95)]:allMaxT;
      const p95U=sortedU.length>=8?sortedU[Math.floor(sortedU.length*0.95)]:allMaxU;

      const xR=zoom?{min:zoom.xMin,max:zoom.xMax}:{min:0,max:p95T*1.12};
      const yR=zoom?{min:zoom.yMin,max:zoom.yMax}:{min:0,max:p95U*1.12};
      const xSpan=xR.max-xR.min||1, ySpan=yR.max-yR.min||1;
      const xS=v=>Math.max(P.l,Math.min(W-P.r,P.l+((v-xR.min)/xSpan)*iW));
      const yS=v=>Math.max(P.t,Math.min(P.t+iH,P.t+iH-((v-yR.min)/ySpan)*iH));

      const getSvgPt=e=>{
        const el=svgRef.current; if(!el)return{x:P.l,y:P.t};
        const r=el.getBoundingClientRect();
        return{
          x:Math.max(P.l,Math.min(W-P.r,(e.clientX-r.left)*W/r.width)),
          y:Math.max(P.t,Math.min(P.t+iH,(e.clientY-r.top)*H/r.height))
        };
      };
      const svgToData=(sx,sy)=>({
        tx:(sx-P.l)/iW*xSpan+xR.min,
        uy:(P.t+iH-sy)/iH*ySpan+yR.min
      });

      const onMD=e=>{
        if(e.button!==0)return;
        stp(null); dragCount.current=0;
        const pt=getSvgPt(e);
        setBrush({sx:pt.x,sy:pt.y,cx:pt.x,cy:pt.y});
      };
      const onMM=e=>{
        if(!brush)return;
        dragCount.current++;
        const pt=getSvgPt(e);
        setBrush(b=>b?{...b,cx:pt.x,cy:pt.y}:null);
      };
      const onMU=e=>{
        if(!brush)return;
        const{sx,sy,cx,cy}=brush; setBrush(null);
        if(dragCount.current<4||Math.abs(cx-sx)<8||Math.abs(cy-sy)<8)return;
        const x1=Math.min(sx,cx),x2=Math.max(sx,cx);
        const y1=Math.min(sy,cy),y2=Math.max(sy,cy);
        const d1=svgToData(x1,y2), d2=svgToData(x2,y1);
        setZoom({xMin:Math.max(0,d1.tx),xMax:d2.tx,yMin:Math.max(0,d1.uy),yMax:d2.uy});
      };
      const onML=()=>{setBrush(null);};

      const isDragging=brush&&dragCount.current>=4;
      const visDots=zoom?visibleDots.filter(d=>d.tiendas>=zoom.xMin&&d.tiendas<=zoom.xMax&&d.units>=zoom.yMin&&d.units<=zoom.yMax):visibleDots;
      const yTicks=Array.from({length:5},(_,i)=>yR.min+ySpan/4*i);
      const xTicks=Array.from({length:5},(_,i)=>Math.round(xR.min+xSpan/4*i));
      const getCol=d=>{const n=Math.min(1,Math.max(0,d.units/(allMaxU||1)));const lo=[40,40,42],hi=[233,74,14];return"rgb("+Math.round(lo[0]+(hi[0]-lo[0])*n)+","+Math.round(lo[1]+(hi[1]-lo[1])*n)+","+Math.round(lo[2]+(hi[2]-lo[2])*n)+")";}
      const bRect=isDragging?{x:Math.min(brush.sx,brush.cx),y:Math.min(brush.sy,brush.cy),w:Math.abs(brush.cx-brush.sx),h:Math.abs(brush.cy-brush.sy)}:null;

      return<div style={{position:"relative"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
          <div>
            <div style={{fontSize:16,fontWeight:700,color:t.tx}}>Viabilidad</div>
            <div style={{fontSize:11,color:t.t2}}>Distribución real × {metricLabel}</div>
          </div>
          <div style={{display:"flex",gap:6,alignItems:"center",flexWrap:"wrap"}}>
            {!listView&&zoom&&<button onClick={()=>setZoom(null)}style={{padding:"4px 10px",fontSize:10,fontWeight:700,borderRadius:7,background:t.ac+"18",color:t.ac,border:"1px solid "+t.ac+"40",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",gap:4,transition:"all 0.2s"}}><svg width="10"height="10"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2.5"><path d="M3 12a9 9 0 1018 0 9 9 0 00-18 0"/><path d="M3 12h4m10 0h4M12 3v4m0 10v4"/></svg>Reset zoom</button>}
            <select value={entity} onChange={e=>{setEntity(e.target.value);setZoom(null);}}style={{padding:"5px 12px",fontSize:11,fontWeight:600,borderRadius:8,border:"1px solid "+t.bd,background:t.cd,color:t.tx,fontFamily:"'Montserrat',sans-serif",outline:"none",cursor:"pointer"}}>
              <option value="clientes">Clientes</option>
              <option value="productos">Productos</option>
            </select>
            <div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>
              <button onClick={()=>setListView(false)}style={{padding:"5px 10px",fontSize:10,fontWeight:!listView?700:500,background:!listView?t.ac:"transparent",color:!listView?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",gap:4,transition:"all 0.2s"}}><svg width="10"height="10"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2"><circle cx="12"cy="12"r="2"/><circle cx="19"cy="12"r="2"/><circle cx="5"cy="12"r="2"/></svg>Gráfico</button>
              <button onClick={()=>setListView(true)}style={{padding:"5px 10px",fontSize:10,fontWeight:listView?700:500,background:listView?t.ac:"transparent",color:listView?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",gap:4,transition:"all 0.2s"}}><svg width="10"height="10"viewBox="0 0 24 24"fill="none"stroke="currentColor"strokeWidth="2"><line x1="8"y1="6"x2="21"y2="6"/><line x1="8"y1="12"x2="21"y2="12"/><line x1="8"y1="18"x2="21"y2="18"/><line x1="3"y1="6"x2="3.01"y2="6"/><line x1="3"y1="12"x2="3.01"y2="12"/><line x1="3"y1="18"x2="3.01"y2="18"/></svg>Lista</button>
            </div>
            <DlBtn getData={()=>dots.map(dot=>({Nombre:dot.n,"Tiendas c/Inventario":dot.tiendas,[metricLabel]:dot.units,"VPT (und/tienda)":dot.vpt!=null?Math.round(dot.vpt):"","PC (%)":dot.conv_ratio!=null?Math.round(dot.conv_ratio*100):""}))} name="viabilidad" t={t}/>
          </div>
        </div>
        {listView&&(()=>{
          const doLs=k=>setListSrt(p=>({k,d:p.k===k?-p.d:-1}));
          const arrow=k=>listSrt.k===k?(listSrt.d>0?" ▲":" ▼"):"";
          const showPc=entity==="productos";
          const getQuad=d=>{const hiT=d.tiendas>=medT,hiU=d.units>=medU;if(hiT&&hiU)return{l:"⭐ Éxito",c:t.po};if(!hiT&&hiU)return{l:"⚡ Alta vel.",c:"#3B82F6"};if(hiT&&!hiU)return{l:"📦 Sin rot.",c:"#F59E0B"};return{l:"💤 Sin tracc.",c:t.t3};};
          const qOrd={"⭐ Éxito":0,"⚡ Alta vel.":1,"📦 Sin rot.":2,"💤 Sin tracc.":3};
          const sorted=[...visibleDots].sort((a,b)=>{
            if(listSrt.k==="n")return listSrt.d*(String(a.n)<String(b.n)?-1:1);
            if(listSrt.k==="quad"){const qa=getQuad(a).l,qb=getQuad(b).l;return listSrt.d*((qOrd[qa]??9)-(qOrd[qb]??9));}
            return listSrt.d*((a[listSrt.k]||0)-(b[listSrt.k]||0));
          });
          const thS={fontSize:10,fontWeight:700,color:t.t2,textTransform:"uppercase",letterSpacing:0.5,padding:"7px 6px",cursor:"pointer",userSelect:"none",borderBottom:"2px solid "+t.bd,textAlign:"left",whiteSpace:"nowrap",background:t.cd};
          const tdS={fontSize:11,padding:"6px 6px",borderBottom:"1px solid "+t.bd+"66",color:t.tx};
          return<div style={{maxHeight:280,overflowY:"auto",borderRadius:8,border:"1px solid "+t.bd}}>
            <table style={{width:"100%",borderCollapse:"collapse",fontFamily:"'Montserrat',sans-serif"}}>
              <thead><tr style={{position:"sticky",top:0,zIndex:2}}>
                <th style={{...thS,width:"35%"}} onClick={()=>doLs("n")}>Nombre{arrow("n")}</th>
                <th style={{...thS,width:"12%",textAlign:"right"}} onClick={()=>doLs("tiendas")}>Tiendas{arrow("tiendas")}</th>
                <th style={{...thS,width:"15%",textAlign:"right"}} onClick={()=>doLs("units")}>{metricLabel}{arrow("units")}</th>
                <th style={{...thS,width:"12%",textAlign:"right"}} onClick={()=>doLs("vpt")}>VPT{arrow("vpt")}</th>
                {showPc&&<th style={{...thS,width:"10%",textAlign:"right"}} onClick={()=>doLs("conv_ratio")}>PC%{arrow("conv_ratio")}</th>}
                <th style={{...thS,width:"16%",cursor:"pointer"}} onClick={()=>doLs("quad")}>Cuadrante{arrow("quad")}</th>
              </tr></thead>
              <tbody>{sorted.map((d,i)=>{
                const isSel=selId===d.id;
                const q=getQuad(d);
                return<tr key={i}style={{background:isSel?t.fa+"10":"transparent",cursor:"pointer"}}
                  onClick={()=>{if(entity==="clientes")sf(p=>({...p,Card:p.Card===d.id?null:d.id}));else sf(p=>({...p,Item:p.Item===d.id?null:d.id}));}}
                  onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,d})} onMouseLeave={()=>stp(null)}>
                  <td style={{...tdS,fontWeight:isSel?700:400,color:isSel?t.ac:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap",maxWidth:0}}>{d.n}</td>
                  <td style={{...tdS,textAlign:"right",fontWeight:600}}>{FN(d.tiendas)}</td>
                  <td style={{...tdS,textAlign:"right",fontWeight:700}}>{FN(Math.round(d.units))}</td>
                  <td style={{...tdS,textAlign:"right",color:"#3B82F6",fontWeight:600}}>{d.vpt!=null?FN(Math.round(d.vpt)):"—"}</td>
                  {showPc&&<td style={{...tdS,textAlign:"right",color:"#F59E0B",fontWeight:600}}>{d.conv_ratio!=null?Math.round(d.conv_ratio*100)+"%":"—"}</td>}
                  <td style={{...tdS}}><span style={{fontSize:9,fontWeight:700,color:q.c,background:q.c+"15",borderRadius:4,padding:"2px 5px",whiteSpace:"nowrap"}}>{q.l}</span></td>
                </tr>;
              })}</tbody>
            </table>
          </div>;
        })()}
        {!listView&&<svg ref={svgRef}width="100%"viewBox={"0 0 "+W+" "+H}style={{overflow:"visible",cursor:isDragging?"crosshair":"default",userSelect:"none"}}
          onMouseDown={onMD}onMouseMove={onMM}onMouseUp={onMU}onMouseLeave={onML}>
          {/* Grid y ticks */}
          {yTicks.map((v,i)=><g key={i}>
            <line x1={P.l}x2={W-P.r}y1={yS(v)}y2={yS(v)}stroke={t.bd}strokeWidth={i===0?1.2:0.5}/>
            <text x={P.l-6}y={yS(v)+4}textAnchor="end"fontSize={9}fill={t.t3}>{FN(Math.round(v))}</text>
          </g>)}
          {xTicks.map((v,i)=><text key={i}x={xS(v)}y={H-P.b+14}textAnchor="middle"fontSize={9}fill={t.t3}>{FN(v)}</text>)}
          {/* Líneas de mediana (solo si están en rango) */}
          {medT>0&&medT>=xR.min&&medT<=xR.max&&<line x1={xS(medT)}x2={xS(medT)}y1={P.t}y2={P.t+iH}stroke={t.t2}strokeWidth={1}strokeDasharray="4,3"opacity={0.4}/>}
          {medU>0&&medU>=yR.min&&medU<=yR.max&&<line x1={P.l}x2={W-P.r}y1={yS(medU)}y2={yS(medU)}stroke={t.t2}strokeWidth={1}strokeDasharray="4,3"opacity={0.4}/>}
          {medT>0&&medU>0&&medT>=xR.min&&medT<=xR.max&&medU>=yR.min&&medU<=yR.max&&<>
            <rect x={xS(medT)} y={P.t} width={W-P.r-xS(medT)} height={yS(medU)-P.t} fill="#22C55E" opacity={0.05}/>
            <rect x={P.l} y={P.t} width={xS(medT)-P.l} height={yS(medU)-P.t} fill="#3B82F6" opacity={0.05}/>
            <rect x={xS(medT)} y={yS(medU)} width={W-P.r-xS(medT)} height={P.t+iH-yS(medU)} fill="#F59E0B" opacity={0.04}/>
            <rect x={P.l} y={yS(medU)} width={xS(medT)-P.l} height={P.t+iH-yS(medU)} fill="#6B7280" opacity={0.03}/>
            <text x={(xS(medT)+W-P.r)/2}y={(P.t+yS(medU))/2}textAnchor="middle"fontSize={8}fill={t.po}opacity={0.85}>⭐ Éxito</text>
            <text x={(P.l+xS(medT))/2}y={(P.t+yS(medU))/2}textAnchor="middle"fontSize={8}fill="#3B82F6"opacity={0.85}>⚡ Alta vel.</text>
            <text x={(xS(medT)+W-P.r)/2}y={(yS(medU)+P.t+iH)/2}textAnchor="middle"fontSize={8}fill="#F59E0B"opacity={0.65}>📦 Sin rot.</text>
            <text x={(P.l+xS(medT))/2}y={(yS(medU)+P.t+iH)/2}textAnchor="middle"fontSize={8}fill={t.t3}opacity={0.65}>💤 Sin tracc.</text>
          </>}
          <text x={P.l+iW/2}y={H-P.b+30}textAnchor="middle"fontSize={10}fill={t.t2}fontWeight={600}>Tiendas con Inventario</text>
          <text x={14}y={P.t+iH/2}textAnchor="middle"fontSize={10}fill={t.t2}fontWeight={600}transform={"rotate(-90 14 "+(P.t+iH/2)+")"}>{metricLabel}</text>
          {/* Overlay transparente — fuerza cursor crosshair en zona del plot */}
          <rect x={P.l}y={P.t}width={iW}height={iH}fill="transparent"style={{cursor:"crosshair"}}/>
          {/* Puntos */}
          {visDots.map((d,i)=>{
            const col=getCol(d);
            const isSel=selId===d.id;
            const isGlowing=filterActive&&liveIds&&liveIds.has(d.id);
            const r=isSel?9:(isGlowing?Math.max(6,Math.min(10,(d.units/allMaxU)*8+4)):Math.max(4,Math.min(8,(d.units/allMaxU)*8+3)));
            const op=selId?(isSel?0.95:0.15):filterActive?(isGlowing?0.95:0.1):0.72;
            return<circle key={i}cx={xS(d.tiendas)}cy={yS(d.units)}r={r}fill={isSel?"#E94A0E":col}opacity={op}stroke={isSel?"#FF8A1F":(isGlowing?t.fa:col)}strokeWidth={isSel?2.5:(isGlowing?2.5:1)}style={{cursor:isDragging?"crosshair":"pointer",transition:"all 0.2s"}}
              onClick={()=>{if(dragCount.current>=4)return;if(entity==="clientes")sf(p=>({...p,Card:p.Card===d.id?null:d.id}));else sf(p=>({...p,Item:p.Item===d.id?null:d.id}));}}
              onMouseEnter={e=>{if(brush)return;stp({x:e.clientX,y:e.clientY,d});}}
              onMouseLeave={()=>stp(null)}/>;
          })}
          {/* Rectángulo de selección (brush) */}
          {bRect&&<rect x={bRect.x}y={bRect.y}width={bRect.w}height={bRect.h}fill="rgba(59,130,246,0.07)"stroke="#3B82F6"strokeWidth={1.5}strokeDasharray="5,3"rx={2}style={{pointerEvents:"none"}}/>}
          {/* Indicador de zoom activo */}
          {zoom&&<text x={W-P.r}y={P.t-6}textAnchor="end"fontSize={8}fill={t.ac}fontWeight={600}>zoom activo</text>}
        </svg>}
        {!listView&&<div style={{display:"flex",gap:8,justifyContent:"center",marginTop:4,flexWrap:"wrap",fontSize:10,color:t.t2,alignItems:"center"}}>
          <span style={{display:"flex",alignItems:"center",gap:5}}><span style={{width:8,height:8,borderRadius:"50%",background:"rgb(40,40,42)",display:"inline-block",border:"1px solid #555"}}/>{metricLabel} bajo</span>
          <span style={{width:48,height:7,borderRadius:4,background:"linear-gradient(to right,rgb(40,40,42),#E94A0E)",display:"inline-block",flexShrink:0}}/>
          <span style={{display:"flex",alignItems:"center",gap:5}}><span style={{width:8,height:8,borderRadius:"50%",background:"#E94A0E",display:"inline-block"}}/>{metricLabel} alto</span>
          {!zoom&&<span style={{fontSize:9,color:t.t3,marginLeft:6,fontStyle:"italic"}}>arrastrá para hacer zoom</span>}
        </div>}
        {tp&&tp.d&&!brush&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.d.n}</b><br/>Tiendas c/inventario: {FN(tp.d.tiendas)}<br/>{metricLabel}: {FN(Math.round(tp.d.units))}{tp.d.vpt!=null&&<><br/>VPT: {FN(Math.round(tp.d.vpt))} und/tienda</>}{tp.d.conv_ratio!=null&&<><br/>PC: {Math.round(tp.d.conv_ratio*100)}% conversión SO/SI</>}</>}/>}
      </div>;
    }

    function De({d,dProds,f,sf,t,setTi,ti,tiPeriods,gran,tiCurKey,metricLabel,isCurrency}){
      const fmt=isCurrency===false?FN:F$;
      const preDensRef=useRef(null);
      const densityActiveRef=useRef(false);
      const densityActive=f.Dia!==null||f.Dow!==null||f.Wom!==null||f.Mes!==null||f.Sem!==null||(gran==="day"&&tiCurKey!==null);
      densityActiveRef.current=densityActive;
      if(!densityActive&&d.length)preDensRef.current={d:[...d],dProds:[...(dProds||[])]};
      useEffect(()=>{if(!densityActiveRef.current&&d.length)preDensRef.current={d:[...d],dProds:[...(dProds||[])]};},[d,dProds]);
      const srcD=densityActive&&preDensRef.current?preDensRef.current.d:d;
      const srcP=densityActive&&preDensRef.current?preDensRef.current.dProds:dProds;
      /* Derivar el año a mostrar del período seleccionado */
      const viewY=useMemo(()=>{
        if(tiCurKey!==null){
          if(gran==="year")return tiCurKey;
          if(gran==="month")return Math.floor(tiCurKey/100);
          if(gran==="quarter")return Math.floor(tiCurKey/10);
          if(gran==="week")return Math.floor(tiCurKey/100);
          if(gran==="day")return Math.floor(tiCurKey/10000);
        }
        return srcD.length?srcD.reduce((a,r)=>r.Ano>a?r.Ano:a,0):new Date().getFullYear();
      },[srcD,gran,tiCurKey]);
      const yd=useMemo(()=>srcD.filter(r=>r.Ano===viewY),[srcD,viewY]);
      const availMos = useMemo(()=>{
        const ms = new Set(yd.map(r=>r.Mes));
        return [...ms].sort((a,b)=>a-b);
      },[yd]);
      // 🔥 TOP MES REAL (no el último)
      const topMo = useMemo(()=>{
        const m = {};
        yd.forEach(r=>{
          m[r.Mes] = (m[r.Mes] || 0) + r.FP;
        });

        let best = { m: null, fp: 0 };

        Object.entries(m).forEach(([k,v])=>{
          if(v > best.fp) best = { m: +k, fp: v };
        });

        return best.m;
      },[yd]);

      const currentMonth=useMemo(()=>{
        const now=new Date();
        return now.getMonth()+1;
      },[]);
      const currentDay=useMemo(()=>new Date().getDate(),[]);
      const currentYear=useMemo(()=>new Date().getFullYear(),[]);
      const isCurrentPeriod=sm===currentMonth&&viewY===currentYear;
      const defaultDayMonth=useMemo(()=>{
        if(gran==="year"||gran==="quarter")return topMo||availMos[availMos.length-1]||1;
        if(gran==="week")return availMos[availMos.length-1]||currentMonth||1;
        return availMos.includes(currentMonth)?currentMonth:topMo||availMos[availMos.length-1]||1;
      },[availMos,currentMonth,topMo,gran]);
      const[localMes,setLocalMes]=useState(null);
      // Mes seleccionado — navegación local del calendario (no toca el filtro global)
      const rangeTopMonth=useMemo(()=>{
        const m={};
        yd.forEach(r=>{m[r.Mes]=(m[r.Mes]||0)+r.FP;});
        let best=defaultDayMonth||1,fp=-1;
        Object.entries(m).forEach(([mo,v])=>{if(v>fp){best=+mo;fp=v;}});
        return best;
      },[yd,defaultDayMonth]);
      const sm=gran==="day"&&tiCurKey!==null?Math.floor(tiCurKey/100)%100:gran==="month"&&tiCurKey!==null?tiCurKey%100:(localMes||f.Mes||((ti&&ti.rangeMode)||gran==="quarter"||gran==="year"?rangeTopMonth:defaultDayMonth));
      const[tp,stp]=useState(null);
      const[op,sop]=useState(false);
      const[deView,setDeView]=useState("day");const[hovDe,sHovDe]=useState(null);const deUid=React.useId();const gDeD=`deD-${deUid}`,gDeH=`deH-${deUid}`;
      const advancedViewsEnabled=gran==="quarter"||gran==="year"||gran==="month";
      const deViews=advancedViewsEnabled
        ?[{id:"day",lb:"Diario"},{id:"dow",lb:"Días S."},{id:"wom",lb:"Semanas"},{id:"mon",lb:"Meses"}]
        :[{id:"day",lb:"Diario"}];
      useEffect(()=>{
        if(!advancedViewsEnabled&&deView!=="day")setDeView("day");
        if(deView!=="day")sop(false);
      },[advancedViewsEnabled,deView]);
      useEffect(()=>{setLocalMes(null);},[f.Mes,gran]);
      const densityScope=useMemo(()=>{
        if(gran==="quarter"&&tiCurKey!==null){
          const yr=Math.floor(tiCurKey/10);
          const q=tiCurKey%10;
          return yd.filter(r=>Math.ceil(r.Mes/3)===q&&r.Ano===yr);
        }
        if(gran==="year"&&tiCurKey!==null){
          return yd.filter(r=>r.Ano===tiCurKey);
        }
        if(gran==="month"&&tiCurKey!==null){
          return yd.filter(r=>r.Mes===tiCurKey%100);
        }
        return yd;
      },[yd,gran,tiCurKey]);
      const densityScopeLabel=useMemo(()=>{
        if(gran==="quarter"&&tiCurKey!==null){
          return "Q"+(tiCurKey%10)+" "+Math.floor(tiCurKey/10);
        }
        if(gran==="year"&&tiCurKey!==null){
          return String(tiCurKey);
        }
        if(gran==="month"&&tiCurKey!==null){
          return MOF[(tiCurKey%100)-1]+" "+Math.floor(tiCurKey/100);
        }
        return String(viewY);
      },[gran,tiCurKey,viewY]);
      /* Data para vistas de barra */
      const dowData=useMemo(()=>{const d=[{dow:0,label:"Lun",fp:0},{dow:1,label:"Mar",fp:0},{dow:2,label:"Mié",fp:0},{dow:3,label:"Jue",fp:0},{dow:4,label:"Vie",fp:0},{dow:5,label:"Sáb",fp:0},{dow:6,label:"Dom",fp:0}];densityScope.forEach(r=>{d[getDowIdx(r)].fp+=r.FP;});return d;},[densityScope]);
      const womData=useMemo(()=>Array.from({length:5},(_,i)=>({sem:i+1,label:"Sem "+(i+1),fp:0})).map(x=>{const fp=densityScope.filter(r=>getWomIdx(r)===x.sem).reduce((s,r)=>s+r.FP,0);return{...x,fp};}).filter(x=>x.fp>0),[densityScope]);
      const monData=useMemo(()=>{const m={};densityScope.forEach(r=>{if(!m[r.Mes])m[r.Mes]=0;m[r.Mes]+=r.FP;});return Array.from({length:12},(_,i)=>({mo:i+1,label:MO[i],fp:m[i+1]||0})).filter(x=>advancedViewsEnabled?x.fp>0:true);},[densityScope,advancedViewsEnabled]);
      const{days,top,nar}=useMemo(()=>{
        const md=yd.filter(r=>r.Mes===sm);
        const dm={};md.forEach(r=>{dm[r.Dia]=(dm[r.Dia]||0)+r.FP;});
        const dim=new Date(viewY,sm,0).getDate();
        const dA=[];for(let i=1;i<=dim;i++)dA.push({day:i,val:dm[i]||0});
        // Top producto: usar dProds (tiene ItemName) si está disponible
        const pm={};
        const pSrc=(srcP||[]).filter(r=>r.Ano===viewY&&r.Mes===sm);
        const pFallback=pSrc.length?pSrc:(srcP&&srcP.length?srcP:null);
        if(pFallback){pFallback.forEach(r=>{if(r.ItemName&&r.ItemName!=="Sin informacion")pm[r.ItemName]=(pm[r.ItemName]||0)+r.FP;});}
        else{(f.Dia?md.filter(r=>r.Dia===f.Dia):md).forEach(r=>{if(r.ItemName)pm[r.ItemName]=(pm[r.ItemName]||0)+r.FP;});}
        let tp={n:"—",fp:0};Object.entries(pm).forEach(([k,v])=>{if(k&&k!=="Sin informacion"&&v>tp.fp)tp={n:k,fp:v};});
        const tot=md.reduce((s,r)=>s+r.FP,0);
        const wm={};md.forEach(r=>{const s=r.Sem!=null?r.Sem:Math.ceil((r.Dia||1)/7);wm[s]=(wm[s]||0)+r.FP;});
        let bw={n:1,fp:0};Object.entries(wm).forEach(([w,v])=>{const n=+w;if(!isNaN(n)&&v>bw.fp)bw={n,fp:v};});
        return{days:dA,top:tp,nar:{tot,bw,avg:dim>0?tot/dim:0,mn:MOF[sm-1]}};
      },[yd,sm,viewY,f.Dia,srcP]);
      const mx=Math.max(...days.map(x=>x.val),1);
      const maxDayIdx=days.length?days.reduce((mi,d,i,arr)=>d.val>arr[mi].val?i:mi,0):-1;
      const cs=v=>{const tt=Math.min(v/(mx||1),1);const lo=t===TH.dark?[28,28,28]:[240,240,240];const hi=[233,74,14];return"rgb("+Math.round(lo[0]+(hi[0]-lo[0])*tt)+","+Math.round(lo[1]+(hi[1]-lo[1])*tt)+","+Math.round(lo[2]+(hi[2]-lo[2])*tt)+")";};
      const firstDow=new Date(viewY,sm-1,1).getDay();
      const offset=(firstDow+6)%7;
      const numWeeks=Math.ceil((offset+days.length)/7);
      const colTotals=Array(7).fill(0);
      days.forEach((x,i)=>{colTotals[(offset+i)%7]+=x.val;});
      const rowTotals=Array(numWeeks).fill(0);
      days.forEach((x,i)=>{rowTotals[Math.floor((offset+i)/7)]+=x.val;});
      const mxRow=Math.max(...rowTotals,1);
      const mxCol=Math.max(...colTotals,1);
      const csT=(v,mx2)=>{const tt=Math.min(v/(mx2||1),1);const lo=t===TH.dark?[28,28,28]:[240,240,240];const hi=[233,74,14];return"rgb("+Math.round(lo[0]+(hi[0]-lo[0])*tt)+","+Math.round(lo[1]+(hi[1]-lo[1])*tt)+","+Math.round(lo[2]+(hi[2]-lo[2])*tt)+")";};
      const isT = sm === topMo;
      /* helper: tooltip label para barras */
      const barTp=tp&&tp.bar;
      /* SVG helpers para gráficos de barra */
      const deHBar=(data,barColor,onBarClick,isActive)=>{
        const maxV=Math.max(...data.map(d=>d.fp),1);
        const rowH=34,pad={l:72,r:96,t:16,b:26},W=680;
        const H=data.length*rowH+pad.t+pad.b,iW=W-pad.l-pad.r;
        const hasActive=data.some(d=>isActive&&isActive(d));
        const maxIdx=data.reduce((mi,d,i,arr)=>d.fp>arr[mi].fp?i:mi,0);
        return<svg width="100%"viewBox={"0 0 "+W+" "+H}style={{display:"block",overflow:"visible"}}>
          <defs><linearGradient id={gDeD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gDeH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
          {[0.25,0.5,0.75,1].map((p,i)=>{const x=pad.l+p*iW;return<g key={i}><line x1={x}x2={x}y1={pad.t}y2={H-pad.b}stroke={t.bd}strokeWidth={0.8}strokeDasharray="4,3"/><text x={x}y={H-pad.b+18}textAnchor="middle"fontSize={11}fill={t.t3}fontWeight={500}>{fmt(maxV*p)}</text></g>;})}
          {data.map((d,i)=>{const cy=pad.t+rowH*i+rowH/2,bH=Math.round(rowH*0.58),y=cy-bH/2,bW=(d.fp/maxV)*iW,active=isActive?isActive(d):false,isHot=hasActive?active:(hovDe!==null?hovDe===i:i===maxIdx),rxv=Math.min(6,bH/2,Math.max(bW,5)/2);return<g key={i}onMouseEnter={e=>{sHovDe(i);stp({x:e.clientX,y:e.clientY,bar:d});}}onMouseLeave={()=>{sHovDe(null);stp(null);}}onClick={()=>onBarClick&&onBarClick(d)} style={{cursor:onBarClick?"pointer":"default"}}>
            <text x={pad.l-14}y={cy+5}textAnchor="end"fontSize={14}fill={isHot?t.ac:t.tx}fontWeight={isHot?700:600}>{d.label}</text>
            <rect x={pad.l}y={y}width={Math.max(bW,5)}height={bH}rx={rxv}fill={isHot?`url(#${gDeH})`:`url(#${gDeD})`}/>
            <text x={W-pad.r+12}y={cy+5}fontSize={13}fill={isHot?t.ac:t.tx}fontWeight={700}>{fmt(d.fp)}</text>
          </g>;})}
          <line x1={pad.l}x2={pad.l}y1={pad.t}y2={H-pad.b}stroke={t.bd}strokeWidth={1.2}/>
        </svg>;};
      const deVBar=(data,onBarClick,isActive)=>{
        const maxV=Math.max(...data.map(d=>d.fp),1),W=680,H=240,pad={l:61,r:13,t:16,b:40};
        const iW=W-pad.l-pad.r,iH=H-pad.t-pad.b,bW=Math.min(54,iW/Math.max(data.length,1)*0.65),gap=iW/Math.max(data.length,1);
        const hasActive=data.some(d=>isActive&&isActive(d));
        const maxIdx=data.reduce((mi,d,i,arr)=>d.fp>arr[mi].fp?i:mi,0);
        return<svg width="100%"viewBox={"0 0 "+W+" "+H}style={{display:"block",overflow:"visible"}}>
          <defs><linearGradient id={gDeD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gDeH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
          {[0,0.25,0.5,0.75,1].map((p,i)=>{const v=maxV*p,y=pad.t+iH-p*iH;return<g key={i}><line x1={pad.l}x2={W-pad.r}y1={y}y2={y}stroke={t.bd}strokeWidth={p===0?1.2:0.7}strokeDasharray={p>0?"3,3":null}opacity={p>0?0.4:1}/><text x={pad.l-10}y={y+5}textAnchor="end"fontSize={11}fill={t.t3}fontWeight={600}>{fmt(v)}</text></g>;})}
          {data.map((d,i)=>{const x=pad.l+gap*i+(gap-bW)/2,bH=(d.fp/maxV)*iH||0,by=pad.t+iH-bH,active=isActive?isActive(d):false,isHot=hasActive?active:(hovDe!==null?hovDe===i:i===maxIdx),rxv=Math.min(4,bW/2,Math.max(bH,0)/2);return<g key={i}onMouseEnter={e=>{sHovDe(i);stp({x:e.clientX,y:e.clientY,bar:d});}}onMouseLeave={()=>{sHovDe(null);stp(null);}}onClick={()=>onBarClick&&onBarClick(d)} style={{cursor:onBarClick?"pointer":"default"}}>
            <rect x={x}y={by}width={bW}height={Math.max(bH,0)}rx={rxv}ry={rxv}fill={d.fp>0?(isHot?`url(#${gDeH})`:`url(#${gDeD})`):"transparent"}/>
            {bH>14&&<text x={x+bW/2}y={by-6}textAnchor="middle"fontSize={11}fill={isHot?t.fa:t.ac}fontWeight={700}>{fmt(d.fp)}</text>}
            <text x={x+bW/2}y={H-16}textAnchor="middle"fontSize={13}fill={isHot?t.ac:t.t2}fontWeight={isHot?700:600}>{d.label}</text>
          </g>;})}
        </svg>;};
      const toggleDensityFilter=next=>{
        if(!densityActive)preDensRef.current={d:[...(d||[])],dProds:[...(dProds||[])]};
        sf(p=>({...p,Dia:null,Dow:null,Wom:null,Mes:null,Sem:null,...next}));
      };
      const densityChartWrap={width:"100%",paddingTop:8};
      return<div style={{position:"relative"}}>
        {/* HEADER */}
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:10,flexWrap:"wrap",gap:8}}>
          <div><div style={{fontSize:16,fontWeight:700,color:t.tx}}>Densidad Diaria</div><div style={{fontSize:11,color:t.t2}}>{metricLabel||"FULLPRICE"} - {advancedViewsEnabled&&deView!=="day"?densityScopeLabel:viewY}</div></div>
          <div style={{display:"flex",alignItems:"center",gap:6,flexWrap:"wrap"}}>
            {/* View mode buttons */}
            <div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>
              {deViews.map(v=><button key={v.id}type="button"onClick={()=>setDeView(v.id)}style={{padding:"5px 9px",fontSize:10,fontWeight:deView===v.id?700:500,background:deView===v.id?t.ac:"transparent",color:deView===v.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{v.lb}</button>)}
            </div>
            <DlBtn getData={()=>yd.map(r=>({Anio:r.Ano,Mes:r.Mes,Dia:r.Dia,Semana:r.Sem,[metricLabel]:r.FP}))} name="densidad-diaria" t={t}/>
            {deView==="day"&&isCurrentPeriod&&<button type="button" onClick={()=>toggleDensityFilter({Dia:f.Dia===currentDay?null:currentDay})} style={{padding:"5px 10px",fontSize:10,fontWeight:700,background:f.Dia===currentDay?t.ac+"20":"transparent",color:f.Dia===currentDay?t.ac:t.t2,border:"1px solid "+(f.Dia===currentDay?t.ac+"50":t.bd),borderRadius:8,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",letterSpacing:"0.04em"}}>HOY</button>}
            {/* Month dropdown solo para la vista diaria */}
            {deView==="day"&&<div style={{position:"relative"}}><button type="button"onClick={()=>sop(!op)}style={{background:isT?t.ac+"12":t.db,border:"1px solid "+(isT?t.ac+"40":t.dd),borderRadius:8,padding:"6px 12px",fontSize:12,fontWeight:600,color:t.tx,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",gap:6}}>{isT&&<span style={{fontSize:9,background:t.ac,color:"#FFF",borderRadius:4,padding:"1px 5px",fontWeight:700}}>TOP</span>}{MOF[sm-1]}<span style={{fontSize:8}}>▼</span></button>{op&&<div style={{position:"absolute",top:"100%",right:0,marginTop:4,background:t.db,border:"1px solid "+t.dd,borderRadius:10,boxShadow:t.sh,zIndex:100,maxHeight:220,overflowY:"auto",minWidth:150}}>{topMo&&<div onClick={()=>{setLocalMes(topMo);sop(false);}}style={{padding:"8px 14px",fontSize:12,color:t.ac,cursor:"pointer",fontWeight:isT?700:600,borderBottom:"1px solid "+t.bd,display:"flex",alignItems:"center",gap:6}}><span style={{fontSize:9,background:t.ac,color:"#FFF",borderRadius:4,padding:"1px 5px"}}>TOP</span>{MOF[(topMo||1)-1]}</div>}{availMos.map(mo=><div key={mo}onClick={()=>{setLocalMes(mo);sop(false);}}style={{padding:"7px 14px",fontSize:12,color:t.tx,cursor:"pointer",fontWeight:sm===mo?700:400}}>{MOF[mo-1]}</div>)}</div>}</div>}
          </div>
        </div>
        {/* === VISTA: DIAS DE LA SEMANA (barras horizontales) === */}
        {deView==="dow"&&<div style={densityChartWrap}>{deHBar(dowData,t===TH.dark?"#E5E7EB":"#374151",d=>toggleDensityFilter({Dow:f.Dow===d.dow?null:d.dow}),d=>f.Dow===d.dow)}{barTp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{barTp.label}</b><br/>{metricLabel||"FP"}: {fmt(barTp.fp)}</>}/>}</div>}
        {/* === VISTA: SEMANAS DEL MES (barras horizontales) === */}
        {deView==="wom"&&<div style={densityChartWrap}>{womData.length?deHBar(womData,"#10B981",d=>toggleDensityFilter({Wom:f.Wom===d.sem?null:d.sem}),d=>f.Wom===d.sem):<div style={{color:t.t3,padding:30,textAlign:"center",width:"100%"}}>Sin datos</div>}{barTp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{barTp.label}</b><br/>{metricLabel||"FP"}: {fmt(barTp.fp)}</>}/>}</div>}
        {/* === VISTA: MESES (columnas verticales) === */}
        {deView==="mon"&&<div style={densityChartWrap}>{deVBar(monData,d=>toggleDensityFilter({Mes:f.Mes===d.mo?null:d.mo}),d=>f.Mes===d.mo)}{barTp&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{barTp.label}</b><br/>{metricLabel||"FP"}: {fmt(barTp.fp)}</>}/>}</div>}
        {/* === VISTA: DIARIO (heatmap original) === */}
        {deView==="day"&&<><div style={{display:"flex",gap:16,alignItems:"flex-start",flexWrap:"wrap"}}><div><div style={{display:"flex",gap:3,marginBottom:4,alignItems:"center"}}>{["L","M","X","J","V","S","D"].map(x=><div key={x}style={{width:24,fontSize:9,fontWeight:600,color:t.t3,textAlign:"center"}}>{x}</div>)}<div style={{width:20}}/><div style={{width:24,fontSize:9,fontWeight:600,color:t.t3,textAlign:"center"}}>Σ</div></div>{Array.from({length:numWeeks},(_,row)=><div key={row}style={{display:"flex",gap:3,marginBottom:3,alignItems:"center"}}>{Array.from({length:7},(_,col)=>{const idx=row*7+col-offset;const day=idx>=0&&idx<days.length?days[idx]:null;return day?<div key={col}style={{width:24,height:24,borderRadius:4,background:idx===maxDayIdx&&day.val>0?"linear-gradient(to bottom,#FF8A1F,#E94A0E 55%,#5C1A00)":cs(day.val),cursor:"pointer",outline:(gran==="day"&&!f.Dia?tiCurKey%100===day.day:f.Dia===day.day)?"2.5px solid "+t.fa:"none",outlineOffset:2,display:"flex",alignItems:"center",justifyContent:"center",fontSize:9,fontWeight:700,color:day.val>(mx*0.1)?"#FFF":t.t3,boxShadow:(gran==="day"&&!f.Dia?tiCurKey%100===day.day:f.Dia===day.day)?"0 0 10px 3px "+t.fa+"70, inset 0 0 0 1px "+t.bd+"44":"inset 0 0 0 1px "+t.bd+"44",transition:"box-shadow 0.2s, outline 0.2s"}}onClick={()=>toggleDensityFilter({Dia:f.Dia===day.day?null:day.day})}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,d:day})}onMouseLeave={()=>stp(null)}>{day.day}</div>:<div key={col}style={{width:24,height:24}}/>;})}<div style={{width:20}}/><div style={{width:24,height:24,borderRadius:4,background:csT(rowTotals[row],mxRow),cursor:"pointer",outline:f.Wom===row+1?"2px solid "+t.fa:"none",outlineOffset:1}}onClick={()=>toggleDensityFilter({Wom:f.Wom===row+1?null:row+1})}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,d:{label:"Σ Sem. "+(row+1),val:rowTotals[row]}})}onMouseLeave={()=>stp(null)}/></div>)}<div style={{height:12}}/><div style={{display:"flex",gap:3,alignItems:"center"}}>{colTotals.map((v,i)=><div key={i}style={{width:24,height:24,borderRadius:4,background:csT(v,mxCol),cursor:"pointer",outline:f.Dow===i?"2px solid "+t.fa:"none",outlineOffset:1}}onClick={()=>toggleDensityFilter({Dow:f.Dow===i?null:i})}onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,d:{label:"Σ "+["Lunes","Martes","Miérc.","Jueves","Viernes","Sábado","Domingo"][i],val:v}})}onMouseLeave={()=>stp(null)}/>)}<div style={{width:20}}/></div><div style={{display:"flex",alignItems:"center",gap:5,marginTop:8}}><span style={{fontSize:9,color:t.t3}}>-</span>{[.1,.3,.5,.7,.9].map(v=><div key={v}style={{width:11,height:11,borderRadius:3,background:cs(v*mx)}}/>)}<span style={{fontSize:9,color:t.t3}}>+</span></div></div><div style={{flex:1,display:"flex",flexDirection:"column",alignItems:"center",justifyContent:"center"}}><div style={{fontSize:9,color:t.t3,fontWeight:600,textTransform:"uppercase",letterSpacing:0.8,marginBottom:6}}>Producto estrella del mes</div><div style={{width:72,height:72,borderRadius:12,overflow:"hidden",background:t.bd,marginBottom:6,border:"2px solid "+t.ac+"30"}}><div style={{width:"100%",height:"100%",display:"flex",alignItems:"center",justifyContent:"center",fontSize:24}}>📦</div></div><div style={{fontSize:11,fontWeight:700,color:t.tx,textAlign:"center",maxWidth:140,whiteSpace:"normal",wordBreak:"break-word",lineHeight:1.2}}>{top.n}</div><div style={{fontSize:16,fontWeight:800,color:t.ac,marginTop:2}}>{fmt(top.fp)}</div></div></div><div style={{marginTop:12,padding:"10px 12px",borderRadius:10,background:t.nb,border:"1px solid "+t.bd,fontSize:11,color:t.t2,lineHeight:1.7}}>Durante el mes de <b style={{color:t.tx}}>{nar.mn}</b> se generó <b style={{color:t.ac}}>{fmt(nar.tot)}</b>, la semana número <b style={{color:t.tx}}>{nar.bw.n}</b> fue la mejor obteniendo <b style={{color:t.ac}}>{fmt(nar.bw.fp)}</b> con un promedio diario de <b style={{color:t.tx}}>{fmt(nar.avg)}</b></div>{tp&&tp.d&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.d.label||("Día "+tp.d.day)}</b><br/>{metricLabel||"FP"}:{fmt(tp.d.val)}</>}/>}</>}</div>;}

    const CH_COLORS=["#6C2BD9","#F59E0B","#10B981","#EF4444","#3B82F6","#EC4899","#14B8A6","#F97316"];
    function DonutMini({data,sz,t,lb,fk,f,sf,beforeSelect,isCurrency=true,metricLabel="FULLPRICE"}){const fmt=isCurrency===false?FN:F$;
      const[tp,stp]=useState(null);const[h,sh]=useState(null);const tot=data.reduce((s,x)=>s+x.v,0);if(!tot)return<div style={{textAlign:"center",color:t.t3,padding:20}}>Sin datos</div>;const r=sz/2,ir=r*0.55,cx=r,cy=r;let cm=-PI/2;const sl=data.map((x,i)=>{const a=(x.v/tot)*PI*2;const s=cm;cm+=a;const e=cm;const la=a>PI?1:0;const oR=h===i?r+4:r;const iA=fk&&f[fk]===x.n;return{...x,i,iA,p:"M"+(cx+oR*Math.cos(s))+","+(cy+oR*Math.sin(s))+" A"+oR+","+oR+" 0 "+la+" 1 "+(cx+oR*Math.cos(e))+","+(cy+oR*Math.sin(e))+" L"+(cx+ir*Math.cos(e))+","+(cy+ir*Math.sin(e))+" A"+ir+","+ir+" 0 "+la+" 0 "+(cx+ir*Math.cos(s))+","+(cy+ir*Math.sin(s))+" Z"};});
      return<div style={{display:"flex",flexDirection:"column",alignItems:"center",position:"relative"}}>
        <svg width={sz+10} height={sz+10} viewBox={"-5 -5 "+(sz+10)+" "+(sz+10)}>{sl.map(s=><path key={s.i} d={s.p} fill={s.c} opacity={fk&&f[fk]?(s.iA?1:0.2):1} stroke={s.iA?t.tx:"none"} strokeWidth={s.iA?2:0} style={{cursor:"pointer"}} onClick={()=>{if(beforeSelect)beforeSelect();fk&&sf(p=>({...p,[fk]:p[fk]===s.n?null:s.n}));}} onMouseEnter={e=>{sh(s.i);stp({x:e.clientX,y:e.clientY,s});}} onMouseMove={e=>stp(p=>p?{...p,x:e.clientX,y:e.clientY}:null)} onMouseLeave={()=>{sh(null);stp(null);}}/>)}<text x={cx} y={cy-3} textAnchor="middle" fontSize={13} fontWeight={800} fill={t.tx}>{fmt(tot)}</text><text x={cx} y={cy+11} textAnchor="middle" fontSize={8} fill={t.t3}>{metricLabel}</text></svg>
        <div style={{display:"flex",flexWrap:"wrap",gap:5,justifyContent:"center",marginTop:4,maxWidth:sz+40}}>{data.map((x,i)=><div key={i} style={{display:"flex",alignItems:"center",gap:3,fontSize:10,color:t.t2,cursor:fk?"pointer":"default",opacity:fk&&f[fk]?(f[fk]===x.n?1:0.35):1}} onClick={()=>{if(beforeSelect)beforeSelect();fk&&sf(p=>({...p,[fk]:p[fk]===x.n?null:x.n}));}}><div style={{width:7,height:7,borderRadius:2,background:x.c}}/>{x.n}</div>)}</div>
        {tp&&<Tp x={tp.x} y={tp.y} t={t} c={<><b>{tp.s.n}</b><br/>{metricLabel}:{fmt(tp.s.v)}<br/>{((tp.s.v/tot)*100).toFixed(1)}%</>}/>}
      </div>;
    }

    function Km({d,dDim,dAll,dCust,dGeo=[],dStatus=[],f,sf,t,isCurrency=true,metricLabel="FULLPRICE",kamMode=false,showGeo=false,noOl=false}){const fmt=isCurrency===false?FN:F$;const[tp,stp]=useState(null);const[vw,svw]=useState(kamMode?"kam":"client");const[showAll,setShowAll]=useState(false);const[hovKm,sHovKm]=useState(null);const[compact,setCompact]=useState(false);const kmUid=React.useId();const gKmD=`kmD-${kmUid}`,gKmH=`kmH-${kmUid}`;const frozenRef=useRef(null);
      const freezeSelf=()=>{frozenRef.current={d:[...(d||[])],dDim:[...(dDim||[])],dAll:[...(dAll||[])],dCust:[...(dCust||[])],dGeo:[...(dGeo||[])],dStatus:[...(dStatus||[])]};};
      const kmActive=f.Card!==null||f.KAM!==null||f.Canal!==null||f.ProdStatus!==null||f.Ciudad!==null;
      const viewD=frozenRef.current?frozenRef.current.d:d;
      const viewDDim=frozenRef.current?frozenRef.current.dDim:dDim;
      const viewDAll=frozenRef.current?frozenRef.current.dAll:dAll;
      const viewDCust=frozenRef.current?frozenRef.current.dCust:dCust;
      const viewDGeo=frozenRef.current?frozenRef.current.dGeo:dGeo;
      const viewDStatus=frozenRef.current?frozenRef.current.dStatus:dStatus;
      const CHAN_PAL=["#FF8A1F","#E94A0E","#FBBF24","#F97316","#D97706","#FB923C","#C05621","#FCD34D"];
      const STAT_PAL=["#FF8A1F","#FBBF24","#E94A0E","#F97316","#D97706","#FB923C","#C05621","#FCD34D"];
      /* allKC: soporte dual — Set (datos crudos) o número (datos agregados) */
      useEffect(()=>{if(!kmActive&&frozenRef.current)frozenRef.current=null;},[d,dCust,dDim,dAll,dGeo,dStatus]);
      const allKC=useMemo(()=>{const m={};(viewDAll||viewD).forEach(r=>{const id=r.CardCode||r.Card;if(id){if(!(m[r.KAM] instanceof Set))m[r.KAM]=new Set();m[r.KAM].add(id);}else if(typeof r.clientes==="number"&&r.clientes>0){const cur=m[r.KAM];m[r.KAM]=Math.max(cur instanceof Set?cur.size:(typeof cur==="number"?cur:0),r.clientes);}});return m;},[viewDAll,viewD]);
      /* ks: soporte dual - Set (datos crudos, usa Doc/CardCode) o acumulado (datos agregados, usa pedidos/clientes) */
      const ks=useMemo(()=>{const m={};viewD.forEach(r=>{if(!m[r.KAM])m[r.KAM]={n:r.KAM,fp:0,pd:0,cSold:0,ds:null,cs:null,dc:{}};m[r.KAM].fp+=r.FP;if(r.Doc!==undefined&&r.Doc!==null){if(!m[r.KAM].ds)m[r.KAM].ds=new Set();m[r.KAM].ds.add(r.Doc);if(!m[r.KAM].cs)m[r.KAM].cs=new Set();m[r.KAM].cs.add(r.CardCode||r.Card);const dk=r.Ano+"-"+r.Mes+"-"+(r.Dia||1);if(!m[r.KAM].dc[dk])m[r.KAM].dc[dk]=new Set();m[r.KAM].dc[dk].add(r.CardCode||r.Card);}else{m[r.KAM].pd+=(r.pedidos||0);if(r.Card||r.CardCode){if(!m[r.KAM].cs)m[r.KAM].cs=new Set();m[r.KAM].cs.add(r.CardCode||r.Card);}else{m[r.KAM].cSold+=(r.clientes||0);}}});const sorted=Object.values(m).map(k=>{const pd=k.ds?k.ds.size:k.pd;const cSold=k.cs?k.cs.size:k.cSold;const aKC=allKC[k.n];const cTot=aKC instanceof Set?aKC.size:(typeof aKC==="number"?aKC:cSold);const dayArr=Object.values(k.dc);const avgDayC=dayArr.length?+(dayArr.reduce((s,s2)=>s+s2.size,0)/dayArr.length).toFixed(1):0;return{...k,pd,cSold,cTotal:cTot||cSold,cov:cTot?cSold/cTot:1,avgDayC,activeDays:dayArr.length};});const ksAll=sorted.sort((a,b)=>b.fp-a.fp);if(noOl&&ksAll.length>=4){const fps=ksAll.map(k=>k.fp).sort((a,b)=>a-b);const q1=fps[Math.floor(fps.length*0.25)]||0;const q3=fps[Math.floor(fps.length*0.75)]||0;const fence=q3+1.5*(q3-q1);return ksAll.filter(k=>k.fp<=fence).slice(0,3);}return ksAll.slice(0,3);},[viewD,allKC,noOl]);
      const ch=useMemo(()=>{const src=viewDDim||viewD;const m={};src.forEach(r=>{const cn=r.Canal||"(En blanco)";if(!m[cn])m[cn]={n:cn,v:0};m[cn].v+=r.FP;});return Object.values(m).sort((a,b)=>b.v-a.v).map((c,i)=>({...c,c:CHAN_PAL[i%CHAN_PAL.length]}));},[viewDDim,viewD]);
      const st=useMemo(()=>{const src=viewDStatus&&viewDStatus.length?viewDStatus:(viewDDim||viewD);const m={};src.forEach(r=>{const ps=r.ProdStatus||"(En blanco)";if(!m[ps])m[ps]={n:ps,v:0};m[ps].v+=r.FP;});return Object.values(m).sort((a,b)=>b.v-a.v).map((c,i)=>({...c,c:STAT_PAL[i%STAT_PAL.length]}));},[viewDStatus,viewDDim,viewD]);
      const clients=useMemo(()=>{if(!viewDCust||!viewDCust.length)return[];const m={};viewDCust.forEach(r=>{const k=r.CardCode||r.Card;if(!k)return;if(!m[k])m[k]={k,n:r.CardFName||r.Card||"—",card:r.Card,fp:0,pd:0};m[k].fp+=r.FP;m[k].pd+=(r.pedidos||0);});return Object.values(m).sort((a,b)=>b.fp-a.fp);},[viewDCust]);
      const allKs=useMemo(()=>{const fp={};viewD.forEach(r=>{if(!fp[r.KAM])fp[r.KAM]=0;fp[r.KAM]+=r.FP;});let arr=Object.entries(fp).map(([n,v])=>({n,fp:v,cli:allKC[n] instanceof Set?allKC[n].size:(typeof allKC[n]==="number"?allKC[n]:0)})).sort((a,b)=>b.fp-a.fp);if(noOl&&arr.length>=4){const fps=arr.map(k=>k.fp).sort((a,b)=>a-b);const q1=fps[Math.floor(fps.length*0.25)]||0;const q3=fps[Math.floor(fps.length*0.75)]||0;arr=arr.filter(k=>k.fp<=q3+1.5*(q3-q1));}return arr;},[viewD,allKC,noOl]);
      const tabs=kamMode?[{id:"kam",label:"KAM"},{id:showGeo?"geo":"chan",label:showGeo?"Geografía":"Canales"},{id:"status",label:"Estatus Producto"}]:[{id:"client",label:"Clientes"},{id:showGeo?"geo":"chan",label:showGeo?"Geografía":"Canales"},{id:"status",label:"Estatus Producto"}];
      const hdr=<div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12,flexWrap:"nowrap",gap:8}}><div style={{fontSize:16,fontWeight:700,color:t.tx,minWidth:0,flex:1}}>Unidades de Venta</div><div style={{display:"flex",gap:6,alignItems:"center",flexShrink:0}}><div style={{display:"flex",gap:0,borderRadius:8,overflow:"hidden",border:"1px solid "+t.bd}}>{tabs.map(tb=><button type="button" key={tb.id} onClick={()=>svw(tb.id)} style={{padding:"5px 10px",fontSize:10,fontWeight:vw===tb.id?700:500,background:vw===tb.id?t.ac:"transparent",color:vw===tb.id?"#FFF":t.t2,border:"none",cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.2s"}}>{tb.label}</button>)}</div><DlBtn getData={()=>{if(vw==="client")return clients.map(c=>({Cliente:c.n,Card:c.card,FP:c.fp,Pedidos:c.pd}));if(vw==="kam")return allKs.map(k=>({KAM:k.n,FP:k.fp,Clientes:k.cli}));if(vw==="chan")return ch.map(c=>({Canal:c.n,[metricLabel]:c.v}));if(vw==="geo"){const norm=s=>(s||"").toLowerCase().trim().normalize("NFD").replace(/[̀-ͯ]/g,"");const gm={};(viewDGeo||[]).forEach(r=>{const ck=norm(r.Ciudad);if(!ck||!GEO_CITIES_LL[ck])return;if(!gm[ck])gm[ck]={Ciudad:r.Ciudad,[metricLabel]:0,_s:new Set()};gm[ck][metricLabel]+=r.FP||0;if(r.Card)gm[ck]._s.add(r.Card);});return Object.values(gm).sort((a,b)=>b[metricLabel]-a[metricLabel]).map(c=>({Ciudad:c.Ciudad,[metricLabel]:c[metricLabel],Clientes:c._s.size}));}return st.map(s=>({Status:s.n,FP:s.v}));}} name="unidades-venta" t={t}/></div></div>;

      if(vw==="client"){
        if(!clients.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;
        const visClients=clients.slice(0,compact?clients.length:3);
        const maxFP=clients[0]?.fp||1;
        const tot=clients.reduce((s,c)=>s+c.fp,0)||1;
        const tn=n=>n&&n.length>21?n.slice(0,20)+"…":n;
        const rowH=compact?24:42,padL=150,padR=70,padT=6,W=540;
        const H=visClients.length*rowH+padT*2;
        const iW=W-padL-padR;
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={`0 0 ${W} ${H}`}>
            <defs><linearGradient id={gKmD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gKmH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
            {visClients.map((c,i)=>{
              const isSel=f.Card===c.card;
              const hasSel=f.Card!==null;
              const isHot=hasSel?isSel:(hovKm!==null?hovKm===i:i===0);
              const op=hasSel&&!isSel?0.3:1;
              const bW=Math.max((c.fp/maxFP)*iW,2);
              const y=padT+i*rowH;
              const cy=y+rowH/2+1;
              const rxv=Math.min(4,(rowH*0.6)/2,bW/2);
              return<g key={i}opacity={op}style={{cursor:"pointer"}}onClick={()=>{if(f.Card!==c.card)freezeSelf();sf(p=>({...p,Card:p.Card===c.card?null:c.card}));}}onMouseEnter={e=>{sHovKm(i);stp({x:e.clientX,y:e.clientY,c});}}onMouseLeave={()=>{sHovKm(null);stp(null);}}>
                <text x={padL-8}y={cy}textAnchor="end"fontSize={11}fontWeight={isSel?700:400}fill={isSel?t.ac:t.t2}>{tn(c.n)}</text>
                <rect x={padL}y={y+rowH*0.2}width={bW}height={rowH*0.6}rx={rxv}fill={isHot?`url(#${gKmH})`:`url(#${gKmD})`}/>
                <text x={W-6}y={cy-1}textAnchor="end"fontSize={10}fontWeight={isSel?700:400}fill={isSel?t.ac:t.t3}>{fmt(c.fp)}</text>
                <text x={W-6}y={cy+10}textAnchor="end"fontSize={8}fill={t.t3}>{((c.fp/tot)*100).toFixed(1)}%</text>
              </g>;
            })}
          </svg>
          <div style={{marginTop:6,fontSize:10,color:t.t3,textAlign:"right"}}>{clients.length} clientes · Total: {fmt(tot)}</div>
          {clients.length>3&&<div style={{textAlign:"center",marginTop:6}}><button onClick={()=>setCompact(p=>!p)} style={{background:"transparent",border:"1px solid "+t.bd,color:t.t2,borderRadius:6,padding:"4px 14px",fontSize:10,cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>{compact?"▲ Mostrar menos":"▼ Mostrar más"}</button></div>}
          {tp&&tp.c&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.c.n}</b><br/>{metricLabel}: {fmt(tp.c.fp)}<br/>Ped: {tp.c.pd}</>}/>}
        </div>;
      }

      if(vw==="kam"){
        if(!allKs.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center"}}>Sin datos</div></div>;
        const visKs=allKs.slice(0,compact?allKs.length:3);
        const maxFP=allKs[0]?.fp||1;
        const tot=allKs.reduce((s,k)=>s+k.fp,0)||1;
        const tn=n=>n&&n.length>21?n.slice(0,20)+"…":n;
        const rowH=compact?24:42,padL=150,padR=70,padT=6,W=540;
        const H=visKs.length*rowH+padT*2;
        const iW=W-padL-padR;
        const totalUniqCli=(()=>{const s=new Set();Object.values(allKC).forEach(v=>{if(v instanceof Set)v.forEach(c=>s.add(c));});return s.size||allKs.reduce((a,k)=>a+k.cli,0);})();
        return<div style={{position:"relative"}}>{hdr}
          <svg width="100%"viewBox={`0 0 ${W} ${H}`}>
            <defs><linearGradient id={gKmD} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#3d3d3d"/><stop offset="100%" stopColor="#1c1c1c"/></linearGradient><linearGradient id={gKmH} x1="0" x2="0" y1="0" y2="1"><stop offset="0%" stopColor="#FF8A1F"/><stop offset="55%" stopColor="#E94A0E"/><stop offset="100%" stopColor="#5C1A00"/></linearGradient></defs>
            {visKs.map((k,i)=>{
              const isSel=f.KAM===k.n;
              const hasSel=f.KAM!==null;
              const isHot=hasSel?isSel:(hovKm!==null?hovKm===i:i===0);
              const op=hasSel&&!isSel?0.3:1;
              const bW=Math.max((k.fp/maxFP)*iW,2);
              const y=padT+i*rowH;
              const cy=y+rowH/2+1;
              const rxv=Math.min(4,(rowH*0.6)/2,bW/2);
              return<g key={i}opacity={op}style={{cursor:"pointer"}}onClick={()=>{if(f.KAM!==k.n)freezeSelf();sf(p=>({...p,KAM:p.KAM===k.n?null:k.n}));}}onMouseEnter={e=>{sHovKm(i);stp({x:e.clientX,y:e.clientY,k});}}onMouseLeave={()=>{sHovKm(null);stp(null);}}>
                <text x={padL-8}y={cy}textAnchor="end"fontSize={11}fontWeight={isSel?700:400}fill={isSel?t.ac:t.t2}>{tn(k.n||"Sin KAM")}</text>
                <rect x={padL}y={y+rowH*0.2}width={bW}height={rowH*0.6}rx={rxv}fill={isHot?`url(#${gKmH})`:`url(#${gKmD})`}/>
                <text x={W-6}y={cy-1}textAnchor="end"fontSize={10}fontWeight={isSel?700:400}fill={isSel?t.ac:t.t3}>{fmt(k.fp)}</text>
                <text x={W-6}y={cy+10}textAnchor="end"fontSize={8}fill={t.t3}>{FN(k.cli)} cli</text>
              </g>;
            })}
          </svg>
          <div style={{marginTop:6,fontSize:10,color:t.t3,textAlign:"right"}}>{FN(totalUniqCli)} clientes · Total: {fmt(tot)}</div>
          {allKs.length>3&&<div style={{textAlign:"center",marginTop:6}}><button onClick={()=>setCompact(p=>!p)} style={{background:"transparent",border:"1px solid "+t.bd,color:t.t2,borderRadius:6,padding:"4px 14px",fontSize:10,cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>{compact?"▲ Mostrar menos":"▼ Mostrar más"}</button></div>}
          {tp&&tp.k&&<Tp x={tp.x}y={tp.y}t={t}c={<><b>{tp.k.n||"Sin KAM"}</b><br/>{metricLabel}: {fmt(tp.k.fp)}<br/>Clientes: {FN(tp.k.cli)}<br/>{(tp.k.fp/tot*100).toFixed(1)}% del total</>}/>}
        </div>;
      }

      if(vw==="chan"){
        return<div>{hdr}<div style={{display:"flex",justifyContent:"center",paddingTop:10}}><DonutMini data={ch} sz={190} t={t} lb="Canal" fk="Canal" f={f} sf={sf} beforeSelect={freezeSelf} isCurrency={isCurrency} metricLabel={metricLabel}/></div></div>;
      }

      if(vw==="geo"){
        const norm=s=>(s||"").toLowerCase().trim().normalize("NFD").replace(/[\u0300-\u036f]/g,"");
        const cityMap={};
        viewDGeo.forEach(r=>{const ck=norm(r.Ciudad);if(!ck||!GEO_CITIES_LL[ck])return;if(!cityMap[ck])cityMap[ck]={n:r.Ciudad,fp:0,clients:[],ll:GEO_CITIES_LL[ck]};cityMap[ck].fp+=r.FP||0;if(r.Card&&!cityMap[ck].clients.includes(r.Card))cityMap[ck].clients.push(r.Card);});
        const cities=Object.values(cityMap).sort((a,b)=>b.fp-a.fp);
        const maxFP=cities[0]?.fp||1;
        if(!cities.length)return<div>{hdr}<div style={{color:t.t3,padding:40,textAlign:"center",fontSize:12}}>Sin datos geográficos</div></div>;
        return<div style={{position:"relative"}}>{hdr}
          <svg viewBox="0 0 540 270" style={{width:"100%",height:"auto",borderRadius:8,background:t.nb}}>
            <path d={GEO_MEX_PATH} fill={t.bd} stroke={t.t3} strokeWidth="0.8"/>
            <path d={GEO_BAJA_PATH} fill={t.bd} stroke={t.t3} strokeWidth="0.8"/>
            {cities.map((c,i)=>{const cx=15+(c.ll[0]+118.5)/32*510;const cy=15+(32.8-c.ll[1])/18.3*240;const baseR=4+Math.sqrt(c.fp/maxFP)*16;const isSel=f.Ciudad===c.n;const hasSel=f.Ciudad!==null;const r=isSel?baseR+3:baseR;const op=hasSel?(isSel?1:0.22):0.8;return<circle key={i} cx={cx} cy={cy} r={r} fill={isSel?t.fa:t.ac+"CC"} stroke={isSel?t.fa:t.ac} strokeWidth={isSel?2.5:0.8} opacity={op} style={{cursor:"pointer",transition:"all 0.2s",filter:isSel?"drop-shadow(0 0 7px "+t.fa+")":"none"}} onClick={()=>{if(f.Ciudad!==c.n)freezeSelf();sf(p=>({...p,Ciudad:p.Ciudad===c.n?null:c.n}));}} onMouseEnter={e=>stp({x:e.clientX,y:e.clientY,city:c})} onMouseLeave={()=>stp(null)}/>;})}</svg>
          <div style={{marginTop:8,display:"flex",flexWrap:"wrap",gap:6}}>
            {cities.slice(0,8).map((c,i)=>{const isSel=f.Ciudad===c.n;const hasSel=f.Ciudad!==null;return<div key={i} style={{display:"flex",alignItems:"center",gap:4,fontSize:10,color:t.t2,minWidth:160,overflow:"hidden",cursor:"pointer",opacity:hasSel&&!isSel?0.3:1,transition:"opacity 0.2s"}} onClick={()=>{if(f.Ciudad!==c.n)freezeSelf();sf(p=>({...p,Ciudad:p.Ciudad===c.n?null:c.n}));}}>
              <div style={{width:7,height:7,borderRadius:"50%",background:isSel?t.fa:t.ac,flexShrink:0,opacity:isSel?1:cities.length>1?(0.35+0.65*(cities.length-1-i)/(cities.length-1)):1}}/>
              <span style={{fontWeight:600,color:isSel?t.fa:t.tx,overflow:"hidden",textOverflow:"ellipsis",whiteSpace:"nowrap"}}>{c.n}</span>
              <span style={{color:t.t3,flexShrink:0}}> · {c.clients.length} cl · {fmt(c.fp)}</span>
            </div>;})}
          </div>
          {tp&&tp.city&&<Tp x={tp.x} y={tp.y} t={t} c={<><b>{tp.city.n}</b><br/>{metricLabel}: {fmt(tp.city.fp)}<br/>Clientes: {tp.city.clients.length}{tp.city.clients.slice(0,4).map((cl,j)=><span key={j}><br/>· {cl}</span>)}{tp.city.clients.length>4&&<span><br/>+{tp.city.clients.length-4} más</span>}</>}/>}
        </div>;
      }

      if(vw==="status"){
        return<div>{hdr}<div style={{display:"flex",justifyContent:"center",paddingTop:10}}><DonutMini data={st} sz={190} t={t} lb="Estatus" fk="ProdStatus" f={f} sf={sf} beforeSelect={freezeSelf} isCurrency={isCurrency} metricLabel={metricLabel}/></div></div>;
      }
      return null;
    }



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



    /* ================================================================
     * MÓDULO: chat
     * Asistente de BI embebido (Ollama phi3:mini).
     * Modificar aquí: prompt, UI del chat, temas de conversación.
     * Componentes: ChatWidget
     * ================================================================ */
    const _CHAT_API_BASE = window.location.port === "5500" ? "http://127.0.0.1:8000" : "";
    const _chatFetch = (url, opts={}) => fetch(url, {credentials:"include", ...opts});
    function ChatWidget({f,t}){
      const[open,setOpen]=useState(false);
      const[msgs,setMsgs]=useState([{role:"bot",text:"Hola, soy Aldito. Puedes preguntarme sobre ventas, productos, clientes, tendencias o KPIs del dashboard.",ts:0}]);
      const[input,setInput]=useState("");
      const[loading,setLoading]=useState(false);
      const endRef=useRef(null);

      useEffect(()=>{if(open&&endRef.current)endRef.current.scrollIntoView({behavior:"smooth"});},[msgs,open,loading]);

      const send=async()=>{
        const q=input.trim();
        if(!q||loading)return;
        setInput("");
        setMsgs(p=>[...p,{role:"user",text:q,ts:Date.now()}]);
        setLoading(true);
        try{
          const res=await _chatFetch(_CHAT_API_BASE+"/api/chat",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({question:q,filters:f})
          });
          const data=await res.json();
          setMsgs(p=>[...p,{role:"bot",text:data.response||"Sin respuesta.",ts:Date.now()}]);
        }catch(e){
          setMsgs(p=>[...p,{role:"bot",text:"Error al conectar con el servidor. Verifica que el backend esté corriendo.",ts:Date.now()}]);
        }finally{
          setLoading(false);
        }
      };

      const onKey=e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();send();}};
      const nFiltros=Object.values(f).filter(Boolean).length;
      const isDark=t===TH.dark;

      return(
        <div style={{position:"fixed",bottom:24,right:24,zIndex:1500,fontFamily:"'Montserrat',sans-serif"}}>
          {/* Botón toggle */}
          <div style={{display:"flex",justifyContent:"flex-end"}}>
            <button type="button" onClick={()=>setOpen(o=>!o)} style={{width:56,height:56,borderRadius:"50%",background:"linear-gradient(135deg,#6C2BD9,#8B5CF6)",border:"none",cursor:"pointer",boxShadow:"0 4px 24px rgba(108,43,217,0.55)",display:"flex",alignItems:"center",justifyContent:"center",transition:"transform 0.2s",position:"relative"}}
              onMouseEnter={e=>e.currentTarget.style.transform="scale(1.08)"}
              onMouseLeave={e=>e.currentTarget.style.transform="scale(1)"}>
              {open
                ?<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FFF" strokeWidth="2.5" strokeLinecap="round"><path d="M18 6L6 18M6 6l12 12"/></svg>
                :<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#FFF" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M21 15a2 2 0 01-2 2H7l-4 4V5a2 2 0 012-2h14a2 2 0 012 2z"/></svg>
              }
              {!open&&nFiltros>0&&<div style={{position:"absolute",top:2,right:2,width:16,height:16,borderRadius:"50%",background:"#EF4444",border:"2px solid #FFF",fontSize:8,fontWeight:800,color:"#FFF",display:"flex",alignItems:"center",justifyContent:"center"}}>{nFiltros}</div>}
            </button>
          </div>

          {/* Panel */}
          {open&&(
            <div style={{position:"absolute",bottom:68,right:0,width:370,maxWidth:"calc(100vw - 48px)",background:t.cd,borderRadius:18,boxShadow:"0 12px 48px rgba(0,0,0,0.28)",border:"1px solid "+t.bd,display:"flex",flexDirection:"column",overflow:"hidden"}}>

              {/* Header */}
              <div style={{background:"linear-gradient(135deg,#4C1D95,#6C2BD9,#8B5CF6)",padding:"14px 18px",display:"flex",alignItems:"center",gap:10}}>
                <div style={{width:36,height:36,borderRadius:"50%",background:"rgba(255,255,255,0.18)",display:"flex",alignItems:"center",justifyContent:"center",flexShrink:0}}>
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#FFF" strokeWidth="1.8" strokeLinecap="round"><circle cx="12" cy="8" r="4"/><path d="M4 20c0-3.3 3.6-6 8-6s8 2.7 8 6"/></svg>
                </div>
                <div style={{flex:1}}>
                  <div style={{fontSize:13,fontWeight:700,color:"#FFF",letterSpacing:0.2}}>Aldito Analyst</div>
                  <div style={{fontSize:9,color:"rgba(255,255,255,0.65)",marginTop:1}}>phi3:mini · datos en tiempo real</div>
                </div>
                {nFiltros>0&&<div style={{background:"rgba(255,255,255,0.2)",borderRadius:8,padding:"3px 10px",fontSize:10,fontWeight:700,color:"#FFF",letterSpacing:0.3}}>{nFiltros} filtro{nFiltros>1?"s":""}</div>}
              </div>

              {/* Mensajes */}
              <div style={{flex:1,overflowY:"auto",padding:"14px 14px 6px",display:"flex",flexDirection:"column",gap:10,maxHeight:380,minHeight:120,scrollbarWidth:"thin"}}>
                {msgs.map((m,i)=>(
                  <div key={i} style={{display:"flex",flexDirection:"column",alignItems:m.role==="user"?"flex-end":"flex-start"}}>
                    {m.role==="bot"&&<div style={{fontSize:9,color:t.t3,marginBottom:3,paddingLeft:4}}>Aldito</div>}
                    <div style={{maxWidth:"88%",padding:"9px 13px",
                      borderRadius:m.role==="user"?"14px 14px 4px 14px":"14px 14px 14px 4px",
                      background:m.role==="user"?"linear-gradient(135deg,#6C2BD9,#8B5CF6)":isDark?"#252840":"#F3F4F8",
                      color:m.role==="user"?"#FFF":t.tx,
                      fontSize:12,lineHeight:1.65,
                      border:m.role==="bot"?"1px solid "+t.bd:"none",
                      boxShadow:"0 1px 6px rgba(0,0,0,0.07)",
                      whiteSpace:"pre-wrap",wordBreak:"break-word"
                    }}>{m.text}</div>
                  </div>
                ))}
                {loading&&(
                  <div style={{display:"flex",alignItems:"flex-start"}}>
                    <div style={{padding:"10px 14px",borderRadius:"14px 14px 14px 4px",background:isDark?"#252840":"#F3F4F8",border:"1px solid "+t.bd,display:"flex",gap:5,alignItems:"center"}}>
                      {[0,1,2].map(i=><div key={i} style={{width:7,height:7,borderRadius:"50%",background:"#8B5CF6",animationName:"chatBounce",animationDuration:"1.2s",animationTimingFunction:"ease",animationIterationCount:"infinite",animationDelay:i*0.18+"s"}}/>)}
                    </div>
                  </div>
                )}
                <div ref={endRef}/>
              </div>

              {/* Sugerencias rápidas */}
              {msgs.length===1&&!loading&&(
                <div style={{padding:"0 14px 10px",display:"flex",flexWrap:"wrap",gap:6}}>
                  {["¿Cuál es el top producto?","Ventas por canal","¿Quién es el mejor KAM?","Tendencia mensual"].map(s=>(
                    <button key={s} type="button" onClick={()=>{setInput(s);}}
                      style={{padding:"4px 10px",borderRadius:20,border:"1px solid "+t.bd,background:"transparent",color:t.t2,fontSize:10,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",transition:"all 0.15s"}}
                      onMouseEnter={e=>{e.currentTarget.style.background=t.ac;e.currentTarget.style.color="#FFF";e.currentTarget.style.borderColor=t.ac;}}
                      onMouseLeave={e=>{e.currentTarget.style.background="transparent";e.currentTarget.style.color=t.t2;e.currentTarget.style.borderColor=t.bd;}}>
                      {s}
                    </button>
                  ))}
                </div>
              )}

              {/* Input */}
              <div style={{padding:"10px 12px 12px",borderTop:"1px solid "+t.bd,display:"flex",gap:8,alignItems:"flex-end"}}>
                <textarea
                  value={input}
                  onChange={e=>setInput(e.target.value)}
                  onKeyDown={onKey}
                  placeholder="Pregunta sobre el dashboard..."
                  rows={1}
                  disabled={loading}
                  style={{flex:1,padding:"9px 12px",borderRadius:10,border:"1px solid "+(input?t.ac:t.bd),background:t.bg,color:t.tx,fontSize:12,fontFamily:"'Montserrat',sans-serif",outline:"none",resize:"none",lineHeight:1.5,transition:"border-color 0.2s",maxHeight:80,overflowY:"auto"}}
                />
                <button type="button" onClick={send} disabled={loading||!input.trim()}
                  style={{width:38,height:38,borderRadius:10,background:input.trim()&&!loading?"linear-gradient(135deg,#6C2BD9,#8B5CF6)":isDark?"#2D3348":"#E5E7EB",border:"none",cursor:input.trim()&&!loading?"pointer":"default",display:"flex",alignItems:"center",justifyContent:"center",flexShrink:0,transition:"all 0.2s"}}>
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke={input.trim()&&!loading?"#FFF":t.t3} strokeWidth="2.5" strokeLinecap="round" strokeLinejoin="round"><line x1="22" y1="2" x2="11" y2="13"/><polygon points="22 2 15 22 11 13 2 9 22 2"/></svg>
                </button>
              </div>

            </div>
          )}
          <style>{`@keyframes chatBounce{0%,80%,100%{transform:translateY(0)}40%{transform:translateY(-5px)}}`}</style>
        </div>
      );
    }



    /* ================================================================
     * MÓDULO: sell-out
     * Sección completa de Sell OUT + NotificationSidebar.
     * Modificar aquí: layout SO, filtros SO, correcciones, KPIs SO.
     * Componentes: SellOutSection · NotificationSidebar
     * ================================================================ */
    function SellOutSection({apiAgg,t,cdStyle,f,sf,filterOpen,setFilterOpen,ti,setTi,tiPeriods,tiCurKey,tiPrevKey,noOl=false,invCoverage={products:{},clients:{}},prodMetrics={}}){
      const fdBase=useMemo(()=>ti.gran==="day"?apiAgg?.heatmap||[]:apiAgg?.timeseries||[],[apiAgg,ti.gran]);
      const tiCur=useMemo(()=>filterTiCur(fdBase,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[fdBase,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiPrev=useMemo(()=>filterTiPrev(fdBase,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[fdBase,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const customers=useMemo(()=>apiAgg?.customers||[],[apiAgg]);
      const tiCurCust=useMemo(()=>filterTiCur(customers,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,customers),[customers,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiPrevCust=useMemo(()=>filterTiPrev(customers,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode),[customers,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurKam=useMemo(()=>filterTiCur(apiAgg?.kam||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.kam||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurCanal=useMemo(()=>filterTiCur(apiAgg?.canal||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.canal||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurStatus=useMemo(()=>filterTiCur(apiAgg?.status||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.status||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurProds=useMemo(()=>filterTiCur(apiAgg?.products||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.products||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurGeo=useMemo(()=>filterTiCur(apiAgg?.geography||[],ti.gran,tiCurKey,tiPrevKey,ti.rangeMode,apiAgg?.geography||[]),[apiAgg,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode]);
      const tiCurProdsFiltered=useMemo(()=>f.Item?tiCurProds.filter(r=>r.ItemName===f.Item):tiCurProds,[tiCurProds,f.Item]);
      const tiCurCustFiltered=useMemo(()=>f.Card?tiCurCust.filter(r=>(r.CardCode||r.Card)===f.Card):tiCurCust,[tiCurCust,f.Card]);
      const fdFiltered=useMemo(()=>{if(f.Item)return(apiAgg?.products||[]).filter(r=>r.ItemName===f.Item);return fdBase;},[fdBase,f.Item,apiAgg]);
      const tiCurFd=useMemo(()=>(f.Item||f.Card)?filterTiCur(fdFiltered,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode):tiCur,[fdFiltered,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode,f.Item,f.Card,tiCur]);
      const tiPrevFd=useMemo(()=>(f.Item||f.Card)?filterTiPrev(fdFiltered,ti.gran,tiCurKey,tiPrevKey,ti.rangeMode):tiPrev,[fdFiltered,tiCurKey,tiPrevKey,ti.gran,ti.rangeMode,f.Item,f.Card,tiPrev]);
      return<>
        {tiCurKey!==null&&tiCur.length===0&&<div style={{padding:"14px 20px",borderRadius:12,border:"1px solid rgba(255,255,255,0.08)",background:"rgba(255,255,255,0.03)",marginBottom:16,display:"flex",alignItems:"center",gap:10}}><span style={{fontSize:18,opacity:0.5}}>📭</span><span style={{fontSize:12,color:"rgba(255,255,255,0.4)"}}>Sin datos registrados {{"day":"el día","week":"la semana","month":"el mes","quarter":"el trimestre","year":"el año"}[ti.gran]||"en el período"} seleccionado.</span></div>}
        <KR tiCur={tiCurFd} tiPrev={tiPrevFd} tiAll={fdFiltered} gran={ti.gran} tiPrevKey={tiPrevKey} rangeMode={ti.rangeMode} t={t} metricLabel="Ventas Und." isCurrency={false} soMode={true} cliPeriod={apiAgg?.cli_period||{}}/>
        <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18,marginBottom:18}}>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><Ar f={f} sf={sf} t={t} d={fdFiltered} ti={ti} setTi={setTi} tiPrevKey={tiPrevKey} isCurrency={false} metricLabel="Ventas Und." showOrders={false}/></FullscreenWrapper>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><ScSO tiCurCust={tiCurCust} tiCurProds={tiCurProds} gran={ti.gran} f={f} sf={sf} t={t} metricLabel="Ventas Und." noOl={noOl} invCoverage={invCoverage} prodMetrics={prodMetrics}/></FullscreenWrapper>
        </div>
        <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18,marginBottom:18}}>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><De d={apiAgg?.heatmap||[]} dProds={tiCurProds} f={f} sf={sf} t={t} setTi={setTi} ti={ti} tiPeriods={tiPeriods} gran={ti.gran} tiCurKey={tiCurKey} isCurrency={false} metricLabel="Ventas Und."/></FullscreenWrapper>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><Km d={tiCurKam} dDim={tiCurCanal} dAll={apiAgg?.kam||[]} dCust={tiCurCustFiltered} dGeo={tiCurGeo} dStatus={tiCurStatus} f={f} sf={sf} t={t} isCurrency={false} metricLabel="Ventas Und." showGeo={tiCurGeo.length>0}/></FullscreenWrapper>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><Pa d={tiCurProds} dCust={tiCurCust} f={f} sf={sf} t={t} isCurrency={false} metricLabel="Ventas Und."/></FullscreenWrapper>
        </div>
        <div style={{display:"grid",gridTemplateColumns:"repeat(auto-fit,minmax(min(420px,100%),1fr))",gap:18}}>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><CP d={tiCurProdsFiltered} gran={ti.gran} tiCurKey={tiCurKey} f={f} sf={sf} t={t} isCurrency={false} metricLabel="Ventas Und."/></FullscreenWrapper>
          <FullscreenWrapper t={t} cdStyle={cdStyle}><Pr d={tiCurProdsFiltered} f={f} sf={sf} t={t} isCurrency={false} metricLabel="Ventas Und." soMode={true} prodMetrics={prodMetrics}/></FullscreenWrapper>
        </div>
        <FilterSidebar open={filterOpen} onClose={()=>setFilterOpen(false)} f={f} sf={sf} d={[]} filters={apiAgg?.filters||{}} ti={ti} setTi={setTi} tiPeriods={tiPeriods}/>
      </>;
    }

    /* ============ NOTIFICATION SIDEBAR ============ */
    const NOTIF_LS_KEY="dashboard_growth_history_si";
    const NOTIF_LS_KEY_SO="dashboard_growth_history_so";
    const NOTIF_LS_KEY_INV="dashboard_growth_history_inv";
    const fmtTs=ts=>{const d=new Date(ts);return d.toLocaleDateString("es-MX",{day:"2-digit",month:"short",year:"numeric"})+" "+d.toLocaleTimeString("es-MX",{hour:"2-digit",minute:"2-digit"});};
    const fmtTsShort=ts=>{const d=new Date(ts);const now=new Date();const diff=now-d;if(diff<86400000)return d.toLocaleTimeString("es-MX",{hour:"2-digit",minute:"2-digit"});if(diff<604800000)return d.toLocaleDateString("es-MX",{weekday:"short",day:"2-digit",month:"short"});return d.toLocaleDateString("es-MX",{day:"2-digit",month:"short",year:"numeric"});};

    function NotificationSidebar({open,onClose,notifs,notifHistory,onClearHistory,t,tiCurKey,tiPrevKey,gran,sectionMode="si",sectionLabel,corrections=[],retroactiveAdds=[],soSeenSet}){
      const ref=useRef(null);
      const closeCb=useCallback(()=>onClose(),[onClose]);
      const[tab,setTab]=useState("current");

      useEffect(()=>{
        if(!open)return;
        const h=e=>{if(ref.current&&!ref.current.contains(e.target))closeCb();};
        const tm=setTimeout(()=>document.addEventListener("mousedown",h),80);
        return()=>{clearTimeout(tm);document.removeEventListener("mousedown",h);};
      },[open,closeCb]);
      useEffect(()=>{
        if(open)document.body.style.overflow="hidden";
        else document.body.style.overflow="";
        return()=>{document.body.style.overflow="";};
      },[open]);

      const isInv=sectionMode==="inv";
      const hasData=!isInv&&tiCurKey!==null&&tiPrevKey!==null;
      const submarcaNotifs=isInv?[]:notifs.filter(n=>n.type==="submarca");
      const subcatNotifs=isInv?[]:notifs.filter(n=>n.type==="subcategoria");
      const sortedHistory=[...notifHistory].sort((a,b)=>b.lastSeen-a.lastSeen);
      const histSubM=sortedHistory.filter(h=>h.type==="submarca");
      const histSubC=sortedHistory.filter(h=>h.type==="subcategoria");
      const TAG_COLORS={"STOCK MUERTO":{c:"#6B7280",bg:"rgba(107,114,128,0.12)"},"VENTA DETENIDA":{c:"#EF4444",bg:"rgba(239,68,68,0.12)"},"CAÍDA DE DEMANDA":{c:"#8B5CF6",bg:"rgba(139,92,246,0.12)"}};

      const cardStyle={background:"rgba(255,255,255,0.04)",border:"1px solid rgba(255,255,255,0.08)",borderRadius:12,padding:"12px 14px",marginBottom:10,fontFamily:"'Montserrat',sans-serif"};
      const badge=(v,pos)=><span style={{fontSize:11,fontWeight:700,color:pos?"#34D399":"#F87171",background:pos?"rgba(52,211,153,0.12)":"rgba(248,113,113,0.12)",borderRadius:6,padding:"2px 7px"}}>{pos?"+":""}{(v*100).toFixed(1)}%</span>;

      const NotifCard=({n,isHistory})=><div style={{...cardStyle,borderColor:isHistory?"rgba(255,255,255,0.05)":"rgba(255,255,255,0.08)"}}>
        <div style={{display:"flex",justifyContent:"space-between",alignItems:"flex-start",marginBottom:8}}>
          <div style={{flex:1,minWidth:0}}>
            <div style={{fontSize:13,fontWeight:400,color:"#F1F5F9",marginBottom:2,fontFamily:"'Montserrat',sans-serif"}}>{n.name}</div>
            <div style={{fontSize:10,color:"rgba(255,255,255,0.4)",fontFamily:"'Montserrat',sans-serif"}}>dentro de <span style={{color:n.type==="submarca"?"#A78BFA":"#FBBF24",fontWeight:400}}>{n.parent}</span></div>
          </div>
          <div style={{textAlign:"right",flexShrink:0,marginLeft:10}}>
            {isHistory
              ?<><div style={{fontSize:9,color:"rgba(255,255,255,0.3)",marginBottom:2}}>Última vez</div><div style={{fontSize:10,fontWeight:600,color:"rgba(255,255,255,0.5)"}}>{fmtTsShort(n.lastSeen)}</div></>
              :<><div style={{fontSize:10,color:"rgba(255,255,255,0.4)",marginBottom:3}}>Ventaja</div><span style={{fontSize:12,fontWeight:800,color:"#34D399"}}>+{((n.diff||0)*100).toFixed(1)}pp</span></>
            }
          </div>
        </div>
        {isHistory&&<>
          <div style={{display:"flex",gap:6,marginBottom:8,flexWrap:"wrap"}}>
            <span style={{fontSize:9,color:"rgba(255,255,255,0.35)",background:"rgba(255,255,255,0.05)",borderRadius:5,padding:"2px 8px"}}>Primera alerta: {fmtTs(n.firstSeen)}</span>
            <span style={{fontSize:9,color:"rgba(255,255,255,0.35)",background:"rgba(255,255,255,0.05)",borderRadius:5,padding:"2px 8px"}}>{n.occurrences.length} {n.occurrences.length===1?"vez":"veces"} detectada{n.occurrences.length>1?"s":""}</span>
          </div>
          <div style={{maxHeight:110,overflowY:"auto",marginBottom:4}}>
            {[...n.occurrences].reverse().map((o,i)=><div key={i} style={{display:"flex",justifyContent:"space-between",alignItems:"center",padding:"5px 8px",borderRadius:6,background:"rgba(255,255,255,0.02)",marginBottom:4,border:"1px solid rgba(255,255,255,0.04)"}}>
              <div style={{fontSize:9,color:"rgba(255,255,255,0.4)"}}>{fmtTs(o.ts)}</div>
              <div style={{display:"flex",gap:6}}>
                <span style={{fontSize:9,color:"rgba(255,255,255,0.4)"}}>hijo {badge(o.growth,o.growth>0)}</span>
                <span style={{fontSize:9,color:"rgba(255,255,255,0.4)"}}>padre {badge(o.parentGrowth,o.parentGrowth>0)}</span>
              </div>
            </div>)}
          </div>
        </>}
        {!isHistory&&<div style={{display:"flex",gap:8}}>
          <div style={{flex:1,background:"rgba(255,255,255,0.04)",borderRadius:8,padding:"8px 10px",textAlign:"center"}}>
            <div style={{fontSize:9,color:"rgba(255,255,255,0.35)",marginBottom:4,textTransform:"uppercase",letterSpacing:0.5}}>{n.type==="submarca"?"Submarca":"Subcateg."}</div>
            {badge(n.growth,n.growth>0)}
          </div>
          <div style={{flex:1,background:"rgba(255,255,255,0.04)",borderRadius:8,padding:"8px 10px",textAlign:"center"}}>
            <div style={{fontSize:9,color:"rgba(255,255,255,0.35)",marginBottom:4,textTransform:"uppercase",letterSpacing:0.5}}>{n.type==="submarca"?"Marca padre":"Categ. padre"}</div>
            {badge(n.parentGrowth,n.parentGrowth>0)}
          </div>
          <div style={{flex:1,background:"rgba(255,255,255,0.04)",borderRadius:8,padding:"8px 10px",textAlign:"center"}}>
            <div style={{fontSize:9,color:"rgba(255,255,255,0.35)",marginBottom:4,textTransform:"uppercase",letterSpacing:0.5}}>Participación</div>
            <span style={{fontSize:11,fontWeight:700,color:"#FBBF24"}}>{(n.pct*100).toFixed(1)}%</span>
          </div>
        </div>}
        {!isHistory&&<div style={{marginTop:8,fontSize:10,color:"rgba(255,255,255,0.5)"}}>{F$(n.fp)} en el período actual</div>}
      </div>;

      const SectionHeader=({label,count,color,border})=><div style={{display:"flex",alignItems:"center",gap:8,marginBottom:12}}>
        <div style={{background:color,borderRadius:6,padding:"4px 10px",fontSize:11,fontWeight:400,color:border,border:"1px solid "+border+"44",fontFamily:"'Montserrat',sans-serif"}}>{label}</div>
        <div style={{flex:1,height:1,background:"rgba(255,255,255,0.06)"}}/>
        <span style={{fontSize:10,color:"rgba(255,255,255,0.3)",fontWeight:400,fontFamily:"'Montserrat',sans-serif"}}>{count}</span>
      </div>;

      return <>
        <div style={{position:"fixed",inset:0,background:"rgba(0,0,0,0.45)",zIndex:290,opacity:open?1:0,pointerEvents:open?"auto":"none",transition:"opacity 0.3s cubic-bezier(0.4,0,0.2,1)"}} onClick={closeCb}/>
        <div ref={ref} style={{position:"fixed",top:0,right:0,bottom:0,width:window.innerWidth<=768?"100vw":400,background:"#0a0a0c",borderLeft:"1px solid rgba(255,255,255,0.06)",zIndex:300,transform:open?"translateX(0)":"translateX(calc(100% + 2px))",transition:"transform 0.3s cubic-bezier(0.4,0,0.2,1)",display:"flex",flexDirection:"column",boxShadow:open?"-2px 0 40px rgba(0,0,0,0.7)":"none"}}>

          {/* Header */}
          <div style={{padding:"20px 22px 0",borderBottom:"1px solid rgba(255,255,255,0.06)",flexShrink:0}}>
            <div style={{display:"flex",justifyContent:"space-between",alignItems:"center",marginBottom:12}}>
              <div style={{display:"flex",alignItems:"center",gap:10}}>
                <div>
                  <div style={{fontSize:14,fontWeight:300,letterSpacing:"0.06em",color:"#ffffff"}}>Notificaciones</div>
                  <div style={{fontSize:10,fontWeight:300,color:"rgba(255,255,255,0.35)",letterSpacing:"0.06em"}}>{sectionLabel||({si:"Crecimiento · Sell IN · Full Price",so:"Crecimiento · Sell OUT · Unidades",inv:"Diagnóstico · Inventarios"}[sectionMode]||"")}</div>
                </div>
                {(notifs.length+corrections.length+retroactiveAdds.length)>0&&<span style={{background:"rgba(200,169,110,0.15)",color:"#c8a96e",borderRadius:10,padding:"2px 8px",fontSize:10,fontWeight:400,border:"1px solid rgba(200,169,110,0.25)",letterSpacing:"0.08em"}}>{notifs.length+corrections.length+retroactiveAdds.length}</span>}
              </div>
              <button onClick={closeCb} style={{background:"rgba(255,255,255,0.05)",border:"1px solid rgba(255,255,255,0.08)",borderRadius:8,width:32,height:32,display:"flex",alignItems:"center",justifyContent:"center",cursor:"pointer",color:"rgba(255,255,255,0.45)",fontSize:18,fontFamily:"sans-serif"}}>&times;</button>
            </div>
            {/* Tabs */}
            <div style={{display:"flex",gap:0,marginBottom:0}}>
              {(isInv?[["current","Diagnóstico",notifs.length]]:[ ["current","Actuales",notifs.length],["history","Historial",notifHistory.length]]).map(([id,label,cnt])=><button key={id} onClick={()=>setTab(id)} style={{flex:1,padding:"10px 0",background:"transparent",border:"none",borderBottom:tab===id?"2px solid #c8a96e":"2px solid transparent",color:tab===id?"#c8a96e":"rgba(255,255,255,0.35)",fontSize:12,fontWeight:tab===id?400:300,cursor:"pointer",fontFamily:"'Montserrat',sans-serif",display:"flex",alignItems:"center",justifyContent:"center",gap:6,letterSpacing:"0.06em",transition:"all 0.2s"}}>
                {label}
                {cnt>0&&<span style={{background:tab===id?"rgba(200,169,110,0.15)":"rgba(255,255,255,0.06)",color:tab===id?"#c8a96e":"rgba(255,255,255,0.35)",borderRadius:8,padding:"1px 6px",fontSize:10,fontWeight:400,border:tab===id?"1px solid rgba(200,169,110,0.25)":"1px solid transparent"}}>{cnt}</span>}
              </button>)}
            </div>
          </div>

          {/* Body */}
          <div className="sidebar-scroll" style={{flex:1,overflowY:"auto",padding:"18px 22px"}}>

            {/* ── TAB: ACTUALES / DIAGNÓSTICO ── */}
            {tab==="current"&&<>
              {isInv&&notifs.length===0&&<div style={{textAlign:"center",padding:"40px 20px"}}>
                <div style={{color:"rgba(255,255,255,0.5)",fontSize:12,fontWeight:400,lineHeight:1.6,fontFamily:"'Montserrat',sans-serif"}}>Sin artículos críticos detectados en el inventario actual.</div>
              </div>}
              {isInv&&notifs.length>0&&(()=>{
                const byTag={};
                notifs.forEach(n=>{if(!byTag[n.tag])byTag[n.tag]=[];byTag[n.tag].push(n);});
                return Object.entries(byTag).map(([tag,items],ti)=>{
                  const tc=TAG_COLORS[tag]||{c:"#9CA3AF",bg:"rgba(156,163,175,0.12)"};
                  return<div key={tag} style={{marginTop:ti>0?20:0}}>
                    <SectionHeader label={tag} count={items.length} color={tc.bg} border={tc.c}/>
                    {items.slice(0,30).map((n,i)=><div key={i} style={{background:"rgba(255,255,255,0.04)",border:"1px solid rgba(255,255,255,0.08)",borderLeft:"3px solid "+tc.c,borderRadius:8,padding:"10px 12px",marginBottom:8}}>
                      <div style={{fontSize:12,fontWeight:700,color:"#F1F5F9",marginBottom:3}}>{n.name}</div>
                      <div style={{fontSize:10,color:"rgba(255,255,255,0.4)",marginBottom:4}}>Rango: {n.range} · {n.dias!==undefined?Math.round(n.dias)+" días":"—"}</div>
                      {n.tactic&&<div style={{fontSize:10,color:"rgba(255,255,255,0.55)",lineHeight:1.4}}>{n.tactic}</div>}
                    </div>)}
                    {items.length>30&&<div style={{fontSize:10,color:"rgba(255,255,255,0.3)",textAlign:"center",padding:"6px 0"}}>+{items.length-30} artículos más</div>}
                  </div>;
                });
              })()}
              {!isInv&&retroactiveAdds.length>0&&(()=>{
                // Agrupar por codigoSap+cliente para mostrar todas las fechas juntas
                const groups={};
                retroactiveAdds.forEach(a=>{
                  const key=a.codigoSap+"|"+a.cliente;
                  if(!groups[key])groups[key]={codigoSap:a.codigoSap,cliente:a.cliente,nombreCliente:a.nombreCliente,fechaArchivo:a.fechaArchivo,diasRetraso:a.diasRetraso,detectedAt:a.detectedAt,fechas:[]};
                  groups[key].fechas.push({fecha:a.fechaVenta,nombreArchivo:a.nombreArchivo,unidades:a.unidades});
                });
                const groupList=Object.values(groups);
                return<>
                  <SectionHeader label="Artículos Añadidos Retroactivamente" count={retroactiveAdds.length} color="rgba(251,191,36,0.1)" border="#FBBF24"/>
                  <div style={{fontSize:10,color:"rgba(255,255,255,0.3)",marginBottom:10,lineHeight:1.5}}>Artículos que no estaban en la carga anterior y fueron añadidos para fechas históricas ya registradas.</div>
                  {groupList.slice(0,50).map((g,i)=>{
                    const isSeen=soSeenSet&&g.fechas.every(f=>soSeenSet.has("add|"+g.cliente+"|"+g.codigoSap+"|"+f.fecha));
                    const MOS=["","ene","feb","mar","abr","may","jun","jul","ago","sep","oct","nov","dic"];
                    const fmtFV=f=>{const p=f.split("-");return p[2]+" "+MOS[parseInt(p[1])||0];};
                    return<div key={i} style={{background:"rgba(251,191,36,0.05)",border:"1px solid rgba(251,191,36,"+(isSeen?"0.12":"0.3")+")",borderLeft:"3px solid "+(isSeen?"rgba(251,191,36,0.2)":"#FBBF24"),borderRadius:8,padding:"10px 12px",marginBottom:8,opacity:isSeen?0.6:1}}>
                      <div style={{display:"flex",justifyContent:"space-between",alignItems:"flex-start",marginBottom:6}}>
                        <div style={{flex:1,minWidth:0}}>
                          <div style={{fontSize:11,fontWeight:700,color:"#F1F5F9",marginBottom:1}}>{g.codigoSap}</div>
                          <div style={{fontSize:10,color:"rgba(255,255,255,0.5)"}}>{g.nombreCliente||g.cliente}</div>
                        </div>
                        <div style={{flexShrink:0,marginLeft:10,textAlign:"right"}}>
                          <div style={{fontSize:9,color:"rgba(255,255,255,0.3)"}}>Cargado</div>
                          <div style={{fontSize:10,fontWeight:600,color:"#FBBF24"}}>{g.fechaArchivo}</div>
                          {g.diasRetraso!=null&&<div style={{fontSize:9,color:"rgba(255,255,255,0.3)"}}>+{g.diasRetraso}d de retraso</div>}
                        </div>
                      </div>
                      <div style={{display:"flex",gap:4,flexWrap:"wrap",marginBottom:4}}>
                        {g.fechas.map((f,j)=><span key={j} style={{fontSize:9,background:"rgba(251,191,36,0.12)",color:"#FBBF24",borderRadius:5,padding:"2px 8px",border:"1px solid rgba(251,191,36,0.25)"}} title={"Archivo: "+f.nombreArchivo+" · "+f.unidades+" uds"}>{fmtFV(f.fecha)}</span>)}
                      </div>
                      {g.fechas[0]?.nombreArchivo&&<div style={{fontSize:9,color:"rgba(255,255,255,0.2)"}}>Archivo: {g.fechas[0].nombreArchivo}{g.fechas.length>1?"  y otros":""}</div>}
                    </div>;
                  })}
                  {groupList.length>50&&<div style={{fontSize:9,color:"rgba(255,255,255,0.25)",textAlign:"center",padding:"6px 0"}}>+{groupList.length-50} artículos más</div>}
                  <div style={{height:16}}/>
                </>;
              })()}
              {!isInv&&corrections.length>0&&<>
                <SectionHeader label="Correcciones Retroactivas" count={corrections.length} color="rgba(239,68,68,0.12)" border="#F87171"/>
                <div style={{fontSize:10,color:"rgba(255,255,255,0.3)",marginBottom:10,lineHeight:1.5}}>El proveedor modificó cantidades ya reportadas en cargas anteriores.</div>
                {corrections.map((c,i)=>{
                  const isSeen=soSeenSet&&soSeenSet.has("corr|"+c.cliente+"|"+c.codigoSap+"|"+c.fecha);
                  const isPos=c.delta>0;
                  return<div key={i} style={{background:"rgba(239,68,68,0.07)",border:"1px solid rgba(239,68,68,"+(isSeen?"0.15":"0.35")+")",borderLeft:"3px solid "+(isSeen?"rgba(239,68,68,0.3)":"#F87171"),borderRadius:8,padding:"10px 12px",marginBottom:8,opacity:isSeen?0.65:1}}>
                    <div style={{display:"flex",justifyContent:"space-between",alignItems:"flex-start",marginBottom:6}}>
                      <div style={{flex:1,minWidth:0}}>
                        <div style={{fontSize:11,fontWeight:700,color:"#F1F5F9",marginBottom:1}}>{c.codigoSap}</div>
                        <div style={{fontSize:10,color:"rgba(255,255,255,0.4)"}}>{c.cliente}</div>
                      </div>
                      <div style={{flexShrink:0,marginLeft:10,textAlign:"right"}}>
                        <span style={{fontSize:11,fontWeight:800,color:isPos?"#34D399":"#F87171"}}>{isPos?"+":""}{c.delta} uds</span>
                      </div>
                    </div>
                    <div style={{display:"flex",gap:6,alignItems:"center",flexWrap:"wrap"}}>
                      <span style={{fontSize:9,color:"rgba(255,255,255,0.35)",background:"rgba(255,255,255,0.05)",borderRadius:5,padding:"2px 7px"}}>{c.fecha}</span>
                      <span style={{fontSize:9,color:"rgba(255,255,255,0.35)"}}>{c.old} → {c.new}</span>
                      <span style={{fontSize:9,color:"rgba(255,255,255,0.25)",marginLeft:"auto"}}>{c.detectedAt}</span>
                    </div>
                  </div>;
                })}
                <div style={{height:16}}/>
              </>}
              {!isInv&&!hasData&&corrections.length===0&&<div style={{textAlign:"center",padding:"40px 20px"}}>
                <div style={{color:"rgba(255,255,255,0.5)",fontSize:12,fontWeight:400,lineHeight:1.6,fontFamily:"'Montserrat',sans-serif"}}>Selecciona un período con período anterior para ver notificaciones de crecimiento.</div>
              </div>}
              {!isInv&&hasData&&notifs.length===0&&corrections.length===0&&<div style={{textAlign:"center",padding:"40px 20px"}}>
                <div style={{color:"rgba(255,255,255,0.5)",fontSize:12,fontWeight:400,lineHeight:1.6,fontFamily:"'Montserrat',sans-serif"}}>No hay submarcas ni subcategorías que superen el crecimiento de su padre en este período.</div>
              </div>}
              {!isInv&&hasData&&submarcaNotifs.length>0&&<>
                <SectionHeader label="Submarcas → Marcas" count={submarcaNotifs.length} color="rgba(139,92,246,0.15)" border="#A78BFA"/>
                <div style={{fontSize:10,color:"rgba(255,255,255,0.3)",marginBottom:10,lineHeight:1.5}}>Submarcas cuyo crecimiento supera al de su marca padre.</div>
                {submarcaNotifs.map((n,i)=><NotifCard key={i} n={n} isHistory={false}/>)}
              </>}
              {!isInv&&hasData&&subcatNotifs.length>0&&<>
                <div style={{marginTop:submarcaNotifs.length>0?20:0}}/>
                <SectionHeader label="Subcategorías → Categorías" count={subcatNotifs.length} color="rgba(245,158,11,0.15)" border="#FBBF24"/>
                <div style={{fontSize:10,color:"rgba(255,255,255,0.3)",marginBottom:10,lineHeight:1.5}}>Subcategorías cuyo crecimiento supera al de su categoría padre.</div>
                {subcatNotifs.map((n,i)=><NotifCard key={i} n={n} isHistory={false}/>)}
              </>}
            </>}

            {/* ── TAB: HISTORIAL ── */}
            {tab==="history"&&<>
              {notifHistory.length===0&&<div style={{textAlign:"center",padding:"40px 20px"}}>
                <div style={{color:"rgba(255,255,255,0.5)",fontSize:12,fontWeight:400,lineHeight:1.6,fontFamily:"'Montserrat',sans-serif"}}>El historial se llena automáticamente cada vez que se detectan alertas al cargar la página.</div>
              </div>}
              {histSubM.length>0&&<>
                <SectionHeader label="Submarcas" count={histSubM.length} color="rgba(139,92,246,0.15)" border="#A78BFA"/>
                {histSubM.map((n,i)=><NotifCard key={i} n={n} isHistory={true}/>)}
              </>}
              {histSubC.length>0&&<>
                <div style={{marginTop:histSubM.length>0?20:0}}/>
                <SectionHeader label="Subcategorías" count={histSubC.length} color="rgba(245,158,11,0.15)" border="#FBBF24"/>
                {histSubC.map((n,i)=><NotifCard key={i} n={n} isHistory={true}/>)}
              </>}
            </>}
          </div>

          {/* Footer */}
          <div style={{padding:"12px 22px",borderTop:"1px solid rgba(255,255,255,0.06)",flexShrink:0,display:"flex",justifyContent:"space-between",alignItems:"center"}}>
            <div style={{fontSize:10,color:"rgba(255,255,255,0.25)",lineHeight:1.5}}>{isInv?"Inventarios · Foto actual":"Período actual vs anterior"}<br/>{isInv?"Artículos críticos por diagnóstico":sectionMode==="so"?"Ventas Unidades · Sell OUT":"Full Price · Sell IN"}</div>
            {!isInv&&tab==="history"&&notifHistory.length>0&&<button onClick={onClearHistory} style={{background:"rgba(239,68,68,0.08)",border:"1px solid rgba(239,68,68,0.25)",borderRadius:8,padding:"6px 12px",fontSize:11,fontWeight:700,color:"#F87171",cursor:"pointer",fontFamily:"'Montserrat',sans-serif"}}>Limpiar historial</button>}
          </div>
        </div>
      </>;
    }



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


(function () {
  if (!document.getElementById("form")) return;

  /* ═══════════════════════════════════════════════════════════════
     CONFIGURACIÓN — completar con los datos de Azure AD
     ───────────────────────────────────────────────────────────────
     1. Portal Azure → Azure Active Directory → Registros de aplicaciones
     2. Crear nuevo registro (o usar existente)
     3. Copiar "Id. de aplicación (cliente)" → CLIENT_ID
     4. Copiar "Id. de directorio (inquilino)" → TENANT_ID
     5. En "URI de redirección" agregar: el origen de esta página
        Ejemplo: https://dashboard.norjal.com/login.html
     ═══════════════════════════════════════════════════════════════ */
  const CLIENT_ID  = "00000000-0000-0000-0000-000000000000"; // ← reemplazar
  const TENANT_ID  = "00000000-0000-0000-0000-000000000000"; // ← reemplazar
  const DASHBOARD  = "index.html";   // ruta al dashboard después del login
  const DOMAIN     = "@norjal.com";  // único dominio permitido
  const API_BASE   = window.location.port === "5500" ? "http://127.0.0.1:8000" : "";
  /* ═══════════════════════════════════════════════════════════════ */

  /* ── DOM ── */
  const errEl    = document.getElementById("err");
  const emailEl  = document.getElementById("email");
  const passEl   = document.getElementById("password");
  const form     = document.getElementById("form");
  const btnMs    = document.getElementById("btn-ms");
  const msIcon   = document.getElementById("ms-icon");
  const msLabel  = document.getElementById("ms-label");
  const btnLogin = document.getElementById("btn-login");

  /* ── Helpers ── */
  function showError(msg) {
    errEl.textContent = msg;
    errEl.classList.add("visible");
  }
  function clearError() {
    errEl.classList.remove("visible");
    emailEl.classList.remove("invalid");
  }
  function validateDomain(email) {
    return email.toLowerCase().endsWith(DOMAIN);
  }
  function isValidEmail(email) {
    return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email);
  }

  /* ── Input listeners ── */
  [emailEl, passEl].forEach(el =>
    el.addEventListener("input", () => { clearError(); el.classList.remove("invalid"); })
  );

  /* ── Form submit ── */
  form.addEventListener("submit", async e => {
    e.preventDefault();
    clearError();
    const email = emailEl.value.trim().toLowerCase();
    const pass  = passEl.value;

    if (!email) {
      showError("Ingresá tu correo electrónico.");
      emailEl.focus();
      return;
    }
    if (!isValidEmail(email)) {
      emailEl.classList.add("invalid");
      showError("El formato del correo no es válido.");
      emailEl.focus();
      return;
    }
    if (!validateDomain(email)) {
      emailEl.classList.add("invalid");
      showError(`Solo se permiten cuentas del dominio ${DOMAIN}.`);
      emailEl.focus();
      return;
    }
    if (!pass) {
      showError("Ingresá tu contraseña.");
      passEl.focus();
      return;
    }

    btnLogin.disabled = true;
    try {
      const fd = new FormData();
      fd.append("email", email);
      fd.append("password", pass);
      const res  = await fetch(API_BASE + "/auth/login", { method: "POST", body: fd, credentials: "include" });
      const data = await res.json();
      if (data.ok) {
        sessionStorage.setItem("auth_account", JSON.stringify({
          name:   data.user.Nombre,
          email:  data.user.Correo,
          puesto: data.user.Puesto,
          area:   data.user.Area,
          ts:     Date.now(),
        }));
        window.location.href = DASHBOARD;
      } else {
        showError(data.error || "Credenciales incorrectas.");
        btnLogin.disabled = false;
      }
    } catch {
      showError("Error de conexión. Intentá de nuevo.");
      btnLogin.disabled = false;
    }
  });

  /* ── Microsoft MSAL ── */
  let pca = null;

  const msalConfig = {
    auth: {
      clientId:   CLIENT_ID,
      authority:  `https://login.microsoftonline.com/${TENANT_ID}`,
      redirectUri: window.location.origin + window.location.pathname,
      navigateToLoginRequestUrl: false,
    },
    cache: {
      cacheLocation: "sessionStorage",
      storeAuthStateInCookie: false,
    },
  };

  const loginRequest = {
    scopes: ["openid", "profile", "email", "User.Read"],
    prompt: "select_account",
  };

  async function initMSAL() {
    if (typeof msal === "undefined") {
      console.warn("[Auth] MSAL no disponible — verificar conexión a internet.");
      return;
    }
    const unconfigured =
      CLIENT_ID === "00000000-0000-0000-0000-000000000000" ||
      TENANT_ID === "00000000-0000-0000-0000-000000000000";

    if (unconfigured) {
      if (btnMs) btnMs.title = "Configurar CLIENT_ID y TENANT_ID en login.js";
      console.warn("[Auth] Azure AD no configurado. Actualizá CLIENT_ID y TENANT_ID.");
      return;
    }

    try {
      pca = new msal.PublicClientApplication(msalConfig);
      if (typeof pca.initialize === "function") await pca.initialize();
      const result = await pca.handleRedirectPromise();
      if (result) handleAuthResult(result);
    } catch (err) {
      console.error("[MSAL init]", err);
    }
  }

  function setMsLoading(loading) {
    if (!btnMs || !msIcon || !msLabel) return;
    btnMs.disabled = loading;
    msIcon.style.display = loading ? "none" : "block";
    if (loading) {
      const s = document.createElement("div");
      s.className = "spinner"; s.id = "ms-spinner";
      btnMs.insertBefore(s, msLabel);
      msLabel.textContent = "Conectando…";
    } else {
      const s = document.getElementById("ms-spinner");
      if (s) s.remove();
      msLabel.textContent = "Microsoft";
    }
  }

  function handleAuthResult(result) {
    if (!result) return;
    const email = (result.account?.username || "").toLowerCase();

    if (!validateDomain(email)) {
      if (pca) {
        pca.logoutPopup({ account: result.account })
           .catch(() => pca.logoutRedirect({ account: result.account }).catch(() => {}));
      }
      setMsLoading(false);
      showError(`Solo cuentas ${DOMAIN} tienen acceso al sistema.\nSe detectó: ${email}`);
      return;
    }

    sessionStorage.setItem("auth_account", JSON.stringify({
      name:    result.account.name || email,
      email:   result.account.username,
      idToken: result.idToken,
      ts:      Date.now(),
    }));

    window.location.href = DASHBOARD;
  }

  if (btnMs) btnMs.addEventListener("click", async () => {
    clearError();

    if (!pca) {
      const unconfigured =
        CLIENT_ID === "00000000-0000-0000-0000-000000000000" ||
        TENANT_ID === "00000000-0000-0000-0000-000000000000";
      showError(
        unconfigured
          ? "Azure AD no está configurado. Editá CLIENT_ID y TENANT_ID en login.js."
          : "La autenticación de Microsoft no está disponible. Recargá la página."
      );
      return;
    }

    setMsLoading(true);
    try {
      const result = await pca.loginPopup(loginRequest);
      handleAuthResult(result);
    } catch (err) {
      setMsLoading(false);
      if (err.errorCode === "user_cancelled" || err.errorCode === "popup_window_error") return;
      if (err.errorCode === "popup_blocked") {
        showError("El popup fue bloqueado por el navegador. Permitilo para este sitio e intentá de nuevo.");
        return;
      }
      showError("No se pudo completar el inicio de sesión con Microsoft. Intentá de nuevo.");
      console.error("[MSAL loginPopup]", err);
    }
  });

  initMSAL();
})();
