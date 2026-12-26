const $=i=>document.getElementById(i),pins={};let map,line;
const phone=()=>matchMedia('(max-width:820px)').matches;
if(window.L){
  map=L.map('map',{scrollWheelZoom:false});
  L.tileLayer('https://cyberjapandata.gsi.go.jp/xyz/pale/{z}/{x}/{y}.png',{maxZoom:18,attribution:'<a href="https://maps.gsi.go.jp/development/ichiran.html">地理院タイル</a> | © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(map);
  fit();
}else $('map').textContent='地図を読み込めませんでした。下の一覧から読めます。';
function fit(){map&&map.fitBounds(S.map(s=>s.p),{padding:[36,36]})}
S.forEach((s,i)=>{
  if(map){pins[s.id]=L.marker(s.p,{title:s.n,alt:s.n,icon:L.divIcon({className:'pin',html:i+1,iconSize:[30,30]})}).addTo(map).on('click',()=>location.hash=s.id)}
  const li=document.createElement('li');
  li.innerHTML=`<button><span class="n">${i+1}</span><span><b>${s.n}</b><small>${s.k}</small></span></button>`;
  li.firstChild.onclick=()=>location.hash=s.id;$('list').append(li);
});
document.querySelectorAll('[data-r]').forEach(b=>b.onclick=()=>{
  const on=b.getAttribute('aria-pressed')!=='true';
  document.querySelectorAll('[data-r]').forEach(x=>x.setAttribute('aria-pressed',x===b&&on));
  if(line){line.remove();line=null}
  $('rnote').textContent=on?R[b.dataset.r+'_note']:'コースを選ぶと、道順が地図に出ます。';
  if(!map)return;
  if(on){line=L.polyline(R[b.dataset.r].map(c=>[c[1],c[0]]),{color:'#a8452f',weight:5,opacity:.75}).addTo(map);map.fitBounds(line.getBounds(),{padding:[36,36]})}else fit();
});
function show(move){
  const i=S.findIndex(s=>'#'+s.id===location.hash),s=S[i];
  Object.values(pins).forEach(p=>p.getElement().classList.remove('on'));
  $('home').hidden=!!s;$('detail').hidden=!s;
  if(s){
    const nx=S[(i+1)%S.length];
    $('detail').innerHTML=`<button id="back">一覧に戻る</button><h1 tabindex="-1" style="margin-top:20px">${s.n}</h1><p class="lead">${s.k}</p>`
     +(s.photo?`<figure class="ph"><img src="photos/${s.photo}" alt="${s.alt}"><figcaption>${s.cap}</figcaption></figure>`:'')
     +s.t.map(t=>`<p>${t}</p>`).join('')
     +(s.d.length?`<dl>${s.d.map(d=>`<dt>${d[0]}</dt><dd>${d[1]}</dd>`).join('')}</dl>`:'')
     +`<p><a href="https://www.google.com/maps/dir/?api=1&destination=${s.p}&travelmode=walking">ここへの道順を開く</a></p><p class="note">出典 ${s.src.map(x=>`<a href="${x[2]}">${x[1]}</a>`).join('、')}</p><button id="next">次へ ${nx.n}</button>`;
    $('back').onclick=()=>location.hash='';$('next').onclick=()=>location.hash=nx.id;
    if(map){pins[s.id].getElement().classList.add('on');map.setView(s.p,16)}
  }else if(move)fit();
  if(move){$('side').scrollTop=0;$('app').scrollIntoView();const h=$('detail').querySelector('h1');if(s&&h)h.focus({preventScroll:true})}
}
addEventListener('hashchange',()=>show(true));show(false);if(S.some(s=>'#'+s.id===location.hash))$('app').scrollIntoView();
