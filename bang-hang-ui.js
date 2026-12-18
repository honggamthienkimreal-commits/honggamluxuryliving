/* Hiển thị bảng hàng (dữ liệu trong bang-hang.js, do tools/cap_nhat_bang_hang.py sinh ra).
   Tóm tắt chính sách bên dưới lấy từ tab CSBH trong bảng hàng từng dự án; khi CĐT ra chính sách mới thì sửa ở đây. */
(function(){
  const CSBH={
    'fours-tower':[
      {vi:'Tòa F1 & F5 · áp dụng từ 26/11/2026',en:'Towers F1 & F5 · from 26/11/2026',
       li:[['Chiết khấu Early Bird 5% và chiết khấu không vay 5%','5% Early Bird discount plus 5% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 12%, 70% chiết khấu 5%, 50% chiết khấu 1,5% (hạn 25/12/2026)','Early payment: 95% → 12% off, 70% → 5% off, 50% → 1.5% off (by 25/12/2026)'],
           ['Vay tới 70%, hỗ trợ lãi suất tới 30 tháng (không muộn hơn 30/04/2029)','Loans up to 70% with interest support up to 30 months (until 30/04/2029)'],
           ['Sun Early Key: thanh toán 70% là nhận nhà sử dụng, dự kiến 31/03/2028','Sun Early Key: move in after paying 70%, expected 31/03/2028'],
           ['Miễn phí phí quản lý 1 năm','1 year free management fee']]},
      {vi:'Tòa F2 · áp dụng từ 26/11/2026',en:'Tower F2 · from 26/11/2026',
       li:[['Chiết khấu Early Bird 3% và chiết khấu không vay 3%','3% Early Bird discount plus 3% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 10,5%, 70% chiết khấu 4%, 50% chiết khấu 1,5% (hạn 25/12/2026)','Early payment: 95% → 10.5% off, 70% → 4% off, 50% → 1.5% off (by 25/12/2026)'],
           ['Vay tới 70%, hỗ trợ lãi suất tới 24 tháng (không muộn hơn 31/01/2029)','Loans up to 70% with interest support up to 24 months (until 31/01/2029)'],
           ['Sun Early Key: nhận nhà dự kiến 31/05/2028','Sun Early Key: expected move-in 31/05/2028'],
           ['Miễn phí phí quản lý 2 năm','2 years free management fee']]}],
    'symphony-5':[
      {vi:'Áp dụng từ 26/11/2026',en:'From 26/11/2026',
       li:[['Chiết khấu Early Bird 5%, chiết khấu không vay 5%','5% Early Bird discount, 5% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 9,5%, 70% chiết khấu 2,5% (hạn 25/12/2026)','Early payment: 95% → 9.5% off, 70% → 2.5% off (by 25/12/2026)'],
           ['Tiến độ thanh toán tới 50 tháng; hỗ trợ lãi suất tới 30 tháng (không muộn hơn 31/03/2029)','Payment schedule up to 50 months; interest support up to 30 months (until 31/03/2029)'],
           ['Gói hoàn thiện nội thất chiết khấu 2%; khách hàng thân thiết thêm 1%','2% off with the interior package; extra 1% for loyal customers'],
           ['Sun Early Key: nhận nhà dự kiến 30/06/2028; miễn phí phí quản lý 1 năm','Sun Early Key: expected move-in 30/06/2028; 1 year free management fee']]}]
  };
  const KHAC={vi:'Chính sách tính riêng theo phiếu tính giá từng căn. Anh chị nhắn chị để nhận bản mới nhất.',
              en:'Sales policy is calculated per unit on its price sheet. Message me for the latest version.'};
  const T={
    vi:{can:'căn',dem:n=>`${n} căn sẵn sàng bán`,tat:'Tất cả',ma:'Mã căn',loai:'Loại',dt:'DT (m²)',huong:'Hướng',gia:'Giá (tỷ)',tts:'TT sớm 95%',vay:'Vay',
        khu:'Phân khu',dat:'Đất / XD (m²)',toa:'Tòa',view:'View',nhan:'Nhận PTG',cs:'Chính sách bán hàng',tu:'từ',ty:'tỷ',
        loi:'Bảng hàng dự án này chưa mở quyền xem; chị đang cập nhật.',chua:'Dự án chưa ra hàng. Anh chị để lại thông tin để nhận bảng hàng ngay khi mở bán.',msg:m=>`Chị gửi em phiếu tính giá căn ${m} nhé.`,
        tom:(n,g)=>`${n} căn sẵn sàng bán · từ ${g} tỷ`},
    en:{can:'units',dem:n=>`${n} units available`,tat:'All',ma:'Unit',loai:'Type',dt:'Area (m²)',huong:'Facing',gia:'Price (bn VND)',tts:'95% early pay',vay:'With loan',
        khu:'Zone',dat:'Land / GFA (m²)',toa:'Tower',view:'View',nhan:'Get price sheet',cs:'Sales policy',tu:'from',ty:'bn',
        loi:'This price list is not shared yet; it is being updated.',chua:'Units are not released yet. Leave your details to get the price list as soon as sales open.',msg:m=>`Please send me the price sheet for unit ${m}.`,
        tom:(n,g)=>`${n} units available · from ${g} bn VND`}
  };
  const HUONG_EN={'Đông':'E','Tây':'W','Nam':'S','Bắc':'N','ĐN':'SE','ĐB':'NE','TN':'SW','TB':'NW','Đông Nam':'SE','Đông Bắc':'NE','Tây Nam':'SW','Tây Bắc':'NW'};
  const LOAI_EN={'Liền kề':'Townhouse','Song lập':'Semi-detached villa','Đơn lập':'Detached villa','1PN':'1BR','1PN+':'1BR+','2PN':'2BR','2PN+1':'2BR+1','3PN':'3BR'};
  const D=window.BANG_HANG; if(!D) return;
  let cur=(D.duan.find(x=>x.can.length)||D.duan[0]).id, lf='';
  try{const q=new URLSearchParams(location.search).get('duan');if(q&&D.duan.some(x=>x.id===q))cur=q}catch(_){}
  const L=()=>window.HG_LANG==='en'?'en':'vi', t=k=>T[L()][k];
  const f=(x,d=3)=>x==null?'':x.toLocaleString(L()==='en'?'en-US':'vi-VN',{minimumFractionDigits:Math.min(2,d),maximumFractionDigits:d});
  const lo=x=>L()==='en'?(LOAI_EN[x]||x):x, hu=x=>L()==='en'?(HUONG_EN[x]||x):x;
  const $=id=>document.getElementById(id);
  const minG=p=>Math.min(...p.can.map(u=>u.gia).filter(Boolean));
  function tabs(){
    $('bh-ngay').textContent=D.capnhat;
    $('bh-tabs').innerHTML=D.duan.map(p=>`<button role="tab" data-id="${p.id}" aria-selected="${p.id===cur}">${p.ten}<small>${p.can.length}</small></button>`).join('');
    $('bh-tabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{cur=b.dataset.id;lf='';try{history.replaceState(null,'','?duan='+cur)}catch(_){}render()});
  }
  function tom(){
    if(!$('qc-tom'))return;
    $('qc-tom').innerHTML=D.duan.filter(x=>x.can.length).map(x=>`<a href="bang-hang.html?duan=${x.id}"><b>${x.ten}</b><span>${t('tom')(x.can.length,f(minG(x),2))}</span></a>`).join('');
    if($('qc-ngay'))$('qc-ngay').textContent=(L()==='en'?'Updated ':'Cập nhật ')+D.capnhat;
  }
  function render(){
    tom();
    if(!$('bh-b'))return;
    tabs();
    const p=D.duan.find(x=>x.id===cur), hv=p.can.some(u=>u.dtdat), cs=p.can.some(u=>u.toa);
    const loais=[...new Set(p.can.map(u=>u.loai))];
    $('bh-loai').innerHTML=loais.length>1?[['',t('tat')],...loais.map(x=>[x,lo(x)])].map(([v,n])=>`<button data-v="${v}" aria-pressed="${v===lf}">${n}</button>`).join(''):'';
    $('bh-loai').querySelectorAll('button').forEach(b=>b.onclick=()=>{lf=b.dataset.v;render()});
    const rows=p.can.filter(u=>!lf||u.loai===lf);
    $('bh-dem').textContent=p.loi||!p.can.length?'':t('dem')(rows.length);
    const cols=hv?['khu','ma','loai','dat','huong','gia','tts','vay','']:cs?['toa','ma','loai','dt','huong','gia','']:['ma','loai','dt','huong','gia','tts','vay',''];
    const num=['dt','dat','gia','tts','vay'];
    $('bh-h').innerHTML='<tr>'+cols.map(c=>`<th class="${num.includes(c)?'n':''}">${c?t(c):''}</th>`).join('')+'</tr>';
    const cell=(u,c)=>({khu:u.khu,toa:u.toa,ma:`<b>${u.ma}</b>`,loai:lo(u.loai),dt:f(u.dt,2),dat:`${f(u.dtdat,1)} / ${f(u.dtxd,1)}`,huong:hu(u.huong||'')+(u.view?` · ${u.view}`:''),
      gia:f(u.gia),tts:f(u.tts),vay:f(u.vay),'':`<a href="#lien-he" data-ma="${u.ma}" data-p="${p.ten}">${t('nhan')}</a>`}[c]??'');
    $('bh-b').innerHTML=p.loi||!p.can.length?`<tr><td colspan="${cols.length}" style="white-space:normal">${t(p.loi?'loi':'chua')} <a href="#lien-he" data-ma="" data-p="${p.ten}">${t('nhan')}</a></td></tr>`:rows.map(u=>'<tr>'+cols.map(c=>`<td class="${num.includes(c)?'n':''}${c==='gia'?' g':''}">${cell(u,c)}</td>`).join('')+'</tr>').join('');
    $('bh-b').querySelectorAll('a[data-ma]').forEach(a=>a.onclick=()=>{const d=$('d'),m=$('t');if(d)d.value=a.dataset.p;if(m&&a.dataset.ma)m.value=t('msg')(a.dataset.ma)});
    const c=CSBH[p.id];
    $('bh-cs').innerHTML=c?c.map(x=>`<div><h3>${x[L()]}</h3><ul>${x.li.map(l=>`<li>${l[L()==='en'?1:0]}</li>`).join('')}</ul></div>`).join(''):`<div><h3>${t('cs')}</h3><p style="margin:0">${KHAC[L()]}</p></div>`;
    $('bh-cs').querySelectorAll('div').forEach(d=>d.setAttribute('data-noi18n',''));
  }
  ['bh-tabs','bh-loai','bh-dem','bh-h','bh-b','bh-cs','qc-tom','qc-ngay'].forEach(id=>{const e=document.getElementById(id);e&&e.setAttribute('data-noi18n','')});
  render();
  document.addEventListener('langchange',render);
})();
