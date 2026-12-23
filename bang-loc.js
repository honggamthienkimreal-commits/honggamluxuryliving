/* Bộ lọc "Chọn đúng căn, hiểu rõ giá." trên trang Bảng hàng.
   Dữ liệu lấy thẳng từ giỏ hàng trong bang-hang.js; chỉ hiện những mức giá, khu vực, loại căn đang có căn.
   Khu vực ghi theo vị trí trên trang từng dự án. Thêm dự án mới có căn thì thêm vào KHU và ANH. */
(function(){
  const D=window.BANG_HANG, box=document.getElementById('loc'); if(!D||!box) return;
  const KHU=[ // [mã, tên VI, tên EN, các dự án]
    ['nhs','Ngũ Hành Sơn','Ngu Hanh Son',['fours-tower','newtown-diamond','sun-saphia']],
    ['song-han','Ven sông Hàn','Han Riverside',['capital-square','symphony-5']],
    ['an-hai','An Hải · gần biển Mỹ Khê','An Hai · near My Khe beach',['futa-kim-an']],
    ['hoa-xuan','Hòa Xuân','Hoa Xuan',['cora-tower']],
    ['hai-van','Hải Vân (Liên Chiểu cũ)','Hai Van (former Lien Chieu)',['hai-van-bay']],
    ['hoa-khanh','Hòa Khánh','Hoa Khanh',['futa-kim-phat']]];
  const ANH={'sun-saphia':'ss1','symphony-5':'sy1','fours-tower':'fo1','cora-tower':'co1','capital-square':'cs1',
             'newtown-diamond':'nt3','futa-kim-an':'ka3','futa-kim-phat':'kp4','hai-van-bay':'hv2'};
  const GIA=[['d3',0,3,'Dưới 3 tỷ','Under 3 bn'],['3-5',3,5,'3 – 5 tỷ','3 – 5 bn'],['5-8',5,8,'5 – 8 tỷ','5 – 8 bn'],
             ['8-12',8,12,'8 – 12 tỷ','8 – 12 bn'],['12-20',12,20,'12 – 20 tỷ','12 – 20 bn'],['t20',20,1e9,'Trên 20 tỷ','Over 20 bn']];
  const LOAI=['Studio','1PN','1PN+','1PN+1','2PN','2PN+','2PN+1','3PN','Liền kề','Song lập','Đơn lập'];
  const LOAI_EN={'1PN':'1BR','1PN+':'1BR+','1PN+1':'1BR+1','2PN':'2BR','2PN+':'2BR+','2PN+1':'2BR+1','3PN':'3BR','Liền kề':'Townhouse','Song lập':'Semi-detached villa','Đơn lập':'Detached villa'};
  const T={
    vi:{ns:'Ngân sách',kv:'Khu vực',lc:'Loại căn',chonNs:'Chọn ngân sách',chonKv:'Chọn khu vực',chonLc:'Chọn loại căn',
        moiNs:'Mọi mức giá',moiKv:'Mọi khu vực',moiLc:'Mọi loại căn',chon:'Chọn',thieu:'Anh chị chọn đủ ngân sách, khu vực và loại căn rồi bấm “Chọn”.',
        co:n=>`${n} căn phù hợp, xếp theo giá từ thấp đến cao.`,khong:'Chưa có căn khớp đủ ba tiêu chí trong giỏ hàng hiện tại. Anh chị thử nới ngân sách hoặc khu vực, hoặc nhắn Gấm để được báo khi có căn mới.',
        dt:'Diện tích',dat:'Đất',xd:'Xây dựng',gia:'Giá',ty:'tỷ',can:'Căn',ptg:'Nhận phiếu tính giá',them:n=>`Xem thêm ${n} căn`,
        msg:(m,p)=>`Gửi giúp tôi phiếu tính giá căn ${m} (${p}).`,anh:p=>`Phối cảnh dự án ${p}`,pc:'Phối cảnh'},
    en:{ns:'Budget',kv:'Area',lc:'Unit type',chonNs:'Choose a budget',chonKv:'Choose an area',chonLc:'Choose a unit type',
        moiNs:'Any budget',moiKv:'Any area',moiLc:'Any unit type',chon:'Choose',thieu:'Choose a budget, an area and a unit type, then press “Choose”.',
        co:n=>`${n} matching unit${n>1?'s':''}, sorted from lowest price.`,khong:'No unit in the current list matches all three. Try a wider budget or area, or message me to hear when new units open.',
        dt:'Area',dat:'Land',xd:'Floor area',gia:'Price',ty:'bn VND',can:'Unit',ptg:'Get price sheet',them:n=>`Show ${n} more units`,
        msg:(m,p)=>`Please send me the price sheet for unit ${m} (${p}).`,anh:p=>`Rendering of ${p}`,pc:'Rendering'}};
  const L=()=>window.HG_LANG==='en'?'en':'vi', t=k=>T[L()][k];
  const nf=(x,d)=>x.toLocaleString(L()==='en'?'en-US':'vi-VN',{minimumFractionDigits:0,maximumFractionDigits:d});
  const esc=s=>String(s).replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));

  // toàn bộ căn đang có trong giỏ hàng
  const khuCua=id=>(KHU.find(k=>k[3].includes(id))||[])[0];
  const CAN=[];D.duan.forEach(p=>p.can.forEach(u=>{if(u.gia>0)CAN.push({p,u,khu:khuCua(p.id)})}));
  const coGia=GIA.filter(g=>CAN.some(c=>c.u.gia>=g[1]&&c.u.gia<g[2]));
  const coKhu=KHU.filter(k=>CAN.some(c=>c.khu===k[0]));
  const coLoai=[...new Set(CAN.map(c=>c.u.loai))].sort((a,b)=>(LOAI.indexOf(a)+1||99)-(LOAI.indexOf(b)+1||99));
  const tenKhu=k=>L()==='en'?k[2]:k[1], tenLoai=x=>L()==='en'?(LOAI_EN[x]||x):x;
  const duAnKhu=k=>D.duan.filter(p=>k[3].includes(p.id)&&p.can.length).map(p=>p.ten).join(', ');

  let chon={ns:'',kv:'',lc:''}, kq=null, hien=12;
  function sel(id,nhan,ph,moi,opts){
    return `<label>${nhan}<select id="${id}" required><option value="" disabled${chon[id.slice(4)]?'':' selected'}>${ph}</option>`+
      `<option value="*">${moi}</option>`+opts.map(([v,txt,sub])=>`<option value="${esc(v)}"${sub?` title="${esc(sub)}"`:''}>${esc(txt)}</option>`).join('')+`</select></label>`}
  function form(){
    box.innerHTML=
      sel('loc-ns',t('ns'),t('chonNs'),t('moiNs'),coGia.map(g=>[g[0],L()==='en'?g[4]:g[3]]))+
      sel('loc-kv',t('kv'),t('chonKv'),t('moiKv'),coKhu.map(k=>[k[0],tenKhu(k),duAnKhu(k)]))+
      sel('loc-lc',t('lc'),t('chonLc'),t('moiLc'),coLoai.map(x=>[x,tenLoai(x)]))+
      `<button class="btn" type="submit" id="loc-chon">${t('chon')}</button>`;
    ['ns','kv','lc'].forEach(k=>{const s=document.getElementById('loc-'+k);if(chon[k])s.value=chon[k];s.onchange=()=>{chon[k]=s.value;s.setCustomValidity('')}});
  }
  function loc(){
    const g=GIA.find(x=>x[0]===chon.ns);
    return CAN.filter(c=>(chon.ns==='*'||(g&&c.u.gia>=g[1]&&c.u.gia<g[2]))&&(chon.kv==='*'||c.khu===chon.kv)&&(chon.lc==='*'||c.u.loai===chon.lc))
              .sort((a,b)=>a.u.gia-b.u.gia);
  }
  function the(c){
    const {p,u}=c, a=ANH[p.id];
    const dt=u.dt?`${nf(u.dt,2)} m²`:u.dtdat?`${t('dat')} ${nf(u.dtdat,1)} m²${u.dtxd?` · ${t('xd')} ${nf(u.dtxd,1)} m²`:''}`:'';
    const noi=[u.toa,u.khu].filter(Boolean).join(' · ');
    return `<article class="lc">
      <a class="lc-a" href="du-an-${p.id}.html">${a?`<img src="img/${a}.jpg" alt="${esc(t('anh')(p.ten))}" loading="lazy">`:''}<span class="pc">${t('pc')}</span></a>
      <div class="lc-b"><span class="eb">${esc(p.ten)}${noi?` · ${esc(noi)}`:''}</span>
        <h3>${esc(tenLoai(u.loai))}</h3>
        <dl><div><dt>${t('dt')}</dt><dd>${dt}</dd></div><div><dt>${t('gia')}</dt><dd class="lc-g">${nf(u.gia,3)} ${t('ty')}</dd></div><div><dt>${t('can')}</dt><dd>${esc(u.ma)}</dd></div></dl>
        <a class="btn ol lc-ptg" href="#lien-he" data-ma="${esc(u.ma)}" data-p="${esc(p.ten)}">${t('ptg')}</a></div></article>`;
  }
  function ve(){
    const tb=document.getElementById('loc-tb'), o=document.getElementById('loc-kq'), m=document.getElementById('loc-them');
    if(!kq){o.innerHTML='';m.hidden=true;return}
    tb.textContent=kq.length?t('co')(kq.length):t('khong');
    o.innerHTML=kq.slice(0,hien).map(the).join('');
    m.hidden=kq.length<=hien; if(!m.hidden)m.textContent=t('them')(Math.min(12,kq.length-hien));
    o.querySelectorAll('a[data-ma]').forEach(a=>a.onclick=()=>{const d=document.getElementById('d'),x=document.getElementById('t');
      if(d)d.value=a.dataset.p; if(x&&(!x.value.trim()||x.value===x.dataset.tu))x.value=x.dataset.tu=t('msg')(a.dataset.ma,a.dataset.p)});
  }
  box.onsubmit=e=>{
    e.preventDefault();
    const thieu=['ns','kv','lc'].find(k=>!chon[k]);
    if(thieu){const s=document.getElementById('loc-'+thieu);s.setCustomValidity(t('thieu'));s.reportValidity();
      document.getElementById('loc-tb').textContent=t('thieu');return}
    kq=loc();hien=12;ve();
    const o=document.getElementById('loc-tb');if(o.getBoundingClientRect().top>innerHeight*.7)o.scrollIntoView({behavior:'smooth',block:'center'});
  };
  document.getElementById('loc-them').onclick=()=>{hien+=12;ve()};
  ['loc','loc-tb','loc-kq','loc-them'].forEach(id=>document.getElementById(id).setAttribute('data-noi18n',''));
  document.addEventListener('langchange',()=>{form();if(kq)ve();else document.getElementById('loc-tb').textContent=''});
  form();
})();
