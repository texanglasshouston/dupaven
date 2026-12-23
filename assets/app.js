/* DUPAVEN shade matcher MVP
   STARTER DATA ONLY — sample entries to prove structure/UI.
   DO NOT publish as factual matches. Verify every shade code, descriptor,
   finish and price from primary brand shade lists / authorised retailers,
   record source + date, then replace this dataset before launch. */
const SHADE_DATA = [
  {id:"sample-nars-1",brand:"NARS (sample)",product:"Natural Radiant Longwear (sample)",shade:"SAMPLE — verify shade code",depth:3,undertone:"warm",finish:"radiant",coverage:"medium-full",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false},
  {id:"sample-mac-1",brand:"MAC (sample)",product:"Studio Fix Fluid (sample)",shade:"SAMPLE — verify shade code",depth:3,undertone:"warm",finish:"matte",coverage:"medium-full",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false},
  {id:"sample-drugstore-1",brand:"Drugstore brand (sample)",product:"Foundation (sample)",shade:"SAMPLE — verify shade code",depth:3,undertone:"warm",finish:"radiant",coverage:"medium",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false},
  {id:"sample-armani-1",brand:"Armani (sample)",product:"Luminous Silk (sample)",shade:"SAMPLE — verify shade code",depth:4,undertone:"neutral",finish:"radiant",coverage:"medium",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false},
  {id:"sample-dior-1",brand:"Dior (sample)",product:"Forever Matte (sample)",shade:"SAMPLE — verify shade code",depth:4,undertone:"neutral",finish:"matte",coverage:"full",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false},
  {id:"sample-el-1",brand:"Estée Lauder (sample)",product:"Double Wear (sample)",shade:"SAMPLE — verify shade code",depth:5,undertone:"cool",finish:"matte",coverage:"full",price:null,priceDate:null,source:"TODO primary brand shade list",verified:false}
];
function scoreMatch(a,b){
  let s=100;
  s-=Math.abs(a.depth-b.depth)*18;
  if(a.undertone!==b.undertone)s-=a.undertone==="neutral"||b.undertone==="neutral"?10:28;
  if(a.finish!==b.finish)s-=14;
  if(a.coverage!==b.coverage)s-=6;
  return Math.max(0,Math.round(s));
}
function initShadeMatcher(){
  const brand=document.querySelector("#shade-brand"),product=document.querySelector("#shade-product"),shade=document.querySelector("#shade-name"),out=document.querySelector("#shade-results"),form=document.querySelector("#shade-form");
  if(!brand||!out)return;
  const brands=[...new Set(SHADE_DATA.map(x=>x.brand))];
  brand.innerHTML=brands.map(b=>`<option>${b}</option>`).join("");
  function fillProducts(){
    const items=SHADE_DATA.filter(x=>x.brand===brand.value);
    product.innerHTML=[...new Set(items.map(x=>x.product))].map(p=>`<option>${p}</option>`).join("");
    fillShades();
  }
  function fillShades(){
    const items=SHADE_DATA.filter(x=>x.brand===brand.value&&x.product===product.value);
    shade.innerHTML=items.map(x=>`<option value="${x.id}">${x.shade} — depth ${x.depth}, ${x.undertone}, ${x.finish}</option>`).join("");
  }
  brand.addEventListener("change",fillProducts);product.addEventListener("change",fillShades);fillProducts();
  form.addEventListener("submit",e=>{
    e.preventDefault();
    const target=SHADE_DATA.find(x=>x.id===shade.value);
    const matches=SHADE_DATA.filter(x=>x.id!==target.id).map(x=>({...x,score:scoreMatch(target,x)})).sort((a,b)=>b.score-a.score).slice(0,3);
    out.innerHTML=`<div class="notice"><strong>Starter-data demo:</strong> matches below use clearly labelled sample entries and descriptor scoring only. They are not verified shade equivalents and must not be used to buy foundation until primary-source data replaces the samples.</div>`+
      matches.map(m=>`<article class="card result"><p class="pill">Descriptor score ${m.score}/100</p><h3>${m.brand} — ${m.product}</h3><p><strong>Shade:</strong> ${m.shade}<br><strong>Descriptors:</strong> depth ${m.depth}, ${m.undertone} undertone, ${m.finish} finish, ${m.coverage} coverage<br><strong>Price:</strong> ${m.price?`$${m.price} checked ${m.priceDate}`:"Not yet verified — dated price to be added from primary retailer"}<br><strong>Source:</strong> ${m.source}</p><p class="small">Descriptor-matched, not swatch-tested. Undertone and finish can look different on skin; check the brand shade list and, where possible, sample before buying.</p></article>`).join("");
    out.focus();
  });
}
document.addEventListener("DOMContentLoaded",initShadeMatcher);
