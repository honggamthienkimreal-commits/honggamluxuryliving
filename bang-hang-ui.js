/* Hiển thị bảng hàng (dữ liệu trong bang-hang.js, do tools/cap_nhat_bang_hang.py sinh ra).
   Tóm tắt chính sách bên dưới lấy từ tab CSBH trong bảng hàng từng dự án; khi CĐT ra chính sách mới thì sửa ở đây. */
(function(){
  const CSBH={
    'fours-tower':[ // han: hạn chiết khấu thanh toán sớm, quá ngày thì web tự báo hết hạn
      {han:'2026-12-25',vi:'Tòa F1 & F5 · áp dụng từ 26/11/2026',en:'Towers F1 & F5 · from 26/11/2026',
       li:[['Chiết khấu Early Bird 5% và chiết khấu không vay 5%','5% Early Bird discount plus 5% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 12%, 70% chiết khấu 5%, 50% chiết khấu 1,5% (hạn 25/12/2026)','Early payment: 95% → 12% off, 70% → 5% off, 50% → 1.5% off (by 25/12/2026)'],
           ['Vay tới 70%, hỗ trợ lãi suất tới 30 tháng (không muộn hơn 30/04/2029)','Loans up to 70% with interest support up to 30 months (until 30/04/2029)'],
           ['Sun Early Key: thanh toán 70% là nhận nhà sử dụng, dự kiến 31/03/2028','Sun Early Key: move in after paying 70%, expected 31/03/2028'],
           ['Miễn phí phí quản lý 1 năm','1 year free management fee']]},
      {han:'2026-12-25',vi:'Tòa F2 · áp dụng từ 26/11/2026',en:'Tower F2 · from 26/11/2026',
       li:[['Chiết khấu Early Bird 3% và chiết khấu không vay 3%','3% Early Bird discount plus 3% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 10,5%, 70% chiết khấu 4%, 50% chiết khấu 1,5% (hạn 25/12/2026)','Early payment: 95% → 10.5% off, 70% → 4% off, 50% → 1.5% off (by 25/12/2026)'],
           ['Vay tới 70%, hỗ trợ lãi suất tới 24 tháng (không muộn hơn 31/01/2029)','Loans up to 70% with interest support up to 24 months (until 31/01/2029)'],
           ['Sun Early Key: nhận nhà dự kiến 31/05/2028','Sun Early Key: expected move-in 31/05/2028'],
           ['Miễn phí phí quản lý 2 năm','2 years free management fee']]}],
    'newtown-diamond':[
      {han:'2026-12-31',het:'cs',vi:'Căn của chủ đầu tư · áp dụng 28/10/2026 đến 31/12/2026',en:'Developer units · 28/10/2026 to 31/12/2026',
       li:[['Quà tặng 380 triệu đồng, trừ vào giá bán (số lượng có hạn)','380 million VND gift deducted from the price (limited quantity)'],
           ['Thanh toán theo tiến độ thường: chiết khấu 5% trên giá chưa VAT và phí bảo trì','Standard schedule: 5% off the price before VAT and maintenance fee'],
           ['Thanh toán sớm 95%: chiết khấu 9% trên giá chưa VAT và phí bảo trì','95% paid early: 9% off the price before VAT and maintenance fee'],
           ['Vay tới 70% giá bán gồm VAT, lãi suất 0% trong 24 tháng kể từ ngày giải ngân','Loans up to 70% of the price including VAT, 0% interest for 24 months from disbursement'],
           ['Miễn phí quản lý 12 tháng; căn giá niêm yết từ 8 tỷ có quà tặng chỗ đỗ ô tô 5 năm (số lượng có hạn)','12 months free management fee; units listed from 8 billion VND include 5 years of car parking (limited quantity)']]}],
    'symphony-5':[
      {han:'2026-12-25',vi:'Áp dụng từ 26/11/2026',en:'From 26/11/2026',
       li:[['Chiết khấu Early Bird 5%, chiết khấu không vay 5%','5% Early Bird discount, 5% no-loan discount'],
           ['Thanh toán sớm 95% chiết khấu 9,5%, 70% chiết khấu 2,5% (hạn 25/12/2026)','Early payment: 95% → 9.5% off, 70% → 2.5% off (by 25/12/2026)'],
           ['Tiến độ thanh toán tới 50 tháng; hỗ trợ lãi suất tới 30 tháng (không muộn hơn 31/03/2029)','Payment schedule up to 50 months; interest support up to 30 months (until 31/03/2029)'],
           ['Gói hoàn thiện nội thất chiết khấu 2%; khách hàng thân thiết thêm 1%','2% off with the interior package; extra 1% for loyal customers'],
           ['Sun Early Key: nhận nhà dự kiến 30/06/2028; miễn phí phí quản lý 1 năm','Sun Early Key: expected move-in 30/06/2028; 1 year free management fee']]}]
  };
  const KHAC={vi:'Chính sách tính riêng theo phiếu tính giá từng căn. Anh chị nhắn Gấm để nhận bản mới nhất.',
              en:'Sales policy is calculated per unit on its price sheet. Message me for the latest version.'};
  const T={
    vi:{dem:n=>`${n} căn đang mở bán`,tat:'Tất cả',ma:'Mã căn',loai:'Loại căn',dt:'Diện tích (m²)',huong:'Hướng',gia:'Giá bán (tỷ)',tts:'Thanh toán sớm 95% (tỷ)',vay:'Dùng gói vay (tỷ)',
        khu:'Phân khu',dat:'Đất / xây dựng (m²)',toa:'Tòa',nhan:'Nhận phiếu tính giá',cs:'Chính sách bán hàng',
        gGia:'Giá gồm VAT và phí bảo trì, trước khi chọn phương án thanh toán.',gGia2:'Giá theo bảng hàng từng tầng. Việc đã gồm VAT và phí bảo trì hay chưa sẽ ghi rõ trên phiếu tính giá.',
        gTts:'Giá khi khách trả sớm 95% giá trị căn để nhận chiết khấu.',gVay:'Giá khi dùng gói vay ngân hàng có hỗ trợ lãi suất. Có thể cao hoặc thấp hơn giá bán tùy chính sách dự án.',
        chuaTab:'chưa có',chuaH:'Bảng hàng chưa có trên web',chuaP:'Danh sách căn và giá của dự án này chưa đăng trên web. Để lại thông tin, Gấm gửi bản mới nhất ngay khi có.',
        loiH:'Bảng hàng đang được cập nhật',loiP:'Danh sách căn của dự án này tạm thời chưa hiển thị được. Nhắn Gấm để nhận bản mới nhất.',
        bao:'Nhận bảng hàng khi có',xem:'Xem trang dự án',them:n=>`Xem thêm ${n} căn`,het:'Hạn chiết khấu thanh toán sớm 25/12/2026 đã qua. Nhắn Gấm để nhận chính sách mới.',hetCS:'Chính sách này đã hết thời gian áp dụng. Nhắn Gấm để nhận chính sách mới.',ghi:n=>`Chính sách ghi nhận theo bảng hàng ngày ${n}.`,
        msg:m=>`Gửi giúp tôi phiếu tính giá căn ${m}.`,tom:(n,g)=>`${n} căn đang mở bán · từ ${g} tỷ`},
    en:{dem:n=>`${n} units on sale`,tat:'All',ma:'Unit',loai:'Type',dt:'Area (m²)',huong:'Facing',gia:'Price (bn VND)',tts:'95% paid early (bn VND)',vay:'With bank loan (bn VND)',
        khu:'Zone',dat:'Land / floor area (m²)',toa:'Tower',nhan:'Get price sheet',cs:'Sales policy',
        gGia:'Price including VAT and maintenance fee, before choosing a payment plan.',gGia2:'Price from the floor-by-floor list. The price sheet states whether VAT and the maintenance fee are included.',
        gTts:'Price when 95% of the unit value is paid early for a discount.',gVay:'Price with an interest-supported bank loan. It can be above or below the sale price depending on project policy.',
        chuaTab:'none yet',chuaH:'Price list not on the website yet',chuaP:'The unit list and prices for this project are not posted here yet. Leave your details and I will send the latest version as soon as it is available.',
        loiH:'Price list being updated',loiP:'The unit list for this project cannot be shown right now. Message me for the latest version.',
        bao:'Send me the list when ready',xem:'View project page',them:n=>`Show ${n} more units`,het:'The early-payment discount deadline of 25/12/2026 has passed. Message me for the new policy.',hetCS:'This policy period has ended. Message me for the new policy.',ghi:n=>`Policy as recorded in the price list of ${n}.`,
        msg:m=>`Please send me the price sheet for unit ${m}.`,tom:(n,g)=>`${n} units on sale · from ${g} bn VND`}
  };
  const HUONG_EN={'Đông':'E','Tây':'W','Nam':'S','Bắc':'N','ĐN':'SE','ĐB':'NE','TN':'SW','TB':'NW','Đông Nam':'SE','Đông Bắc':'NE','Tây Nam':'SW','Tây Bắc':'NW'};
  const LOAI_EN={'Liền kề':'Townhouse','Song lập':'Semi-detached villa','Đơn lập':'Detached villa','1PN':'1BR','1PN+':'1BR+','2PN':'2BR','2PN+1':'2BR+1','1PN+1':'1BR+1','3PN':'3BR'};
  const D=window.BANG_HANG; if(!D) return;
  let cur=(D.duan.find(x=>x.can.length)||D.duan[0]).id, lf='', het=false;
  const hep=matchMedia('(max-width:900px)'), GON=12; // màn hình nhỏ: hiện trước 12 căn
  try{const q=new URLSearchParams(location.search).get('duan');if(q&&D.duan.some(x=>x.id===q))cur=q}catch(_){}
  const L=()=>window.HG_LANG==='en'?'en':'vi', t=k=>T[L()][k];
  const f=(x,d=3)=>x==null?'':x.toLocaleString(L()==='en'?'en-US':'vi-VN',{minimumFractionDigits:Math.min(2,d),maximumFractionDigits:d});
  const lo=x=>L()==='en'?(LOAI_EN[x]||x):x, hu=x=>L()==='en'?(HUONG_EN[x]||x):x;
  const $=id=>document.getElementById(id);
  const minG=p=>Math.min(...p.can.map(u=>u.gia).filter(Boolean));
  function tabs(){
    $('bh-ngay').textContent=D.capnhat;
    $('bh-tabs').innerHTML=D.duan.map(p=>`<button type="button" data-id="${p.id}" aria-pressed="${p.id===cur}">${p.ten}<small>${p.can.length||t('chuaTab')}</small></button>`).join('');
    $('bh-tabs').querySelectorAll('button').forEach(b=>b.onclick=()=>{cur=b.dataset.id;lf='';het=false;try{history.replaceState(null,'','?duan='+cur)}catch(_){}render();chon()});
  }
  // báo cho form biết dự án khách đang xem
  const chon=()=>document.dispatchEvent(new CustomEvent('duanchon',{detail:D.duan.find(x=>x.id===cur).ten}));
  const ganTab=()=>{const h=$('bh-tabs'),b=h&&h.querySelector('[aria-pressed=true]');if(b)h.scrollLeft=b.offsetLeft-h.offsetLeft-16}; // đưa dự án đang chọn vào tầm nhìn trên điện thoại
  function tom(){
    if(!$('qc-tom'))return;
    $('qc-tom').innerHTML=D.duan.filter(x=>x.can.length).map(x=>`<a href="bang-hang.html?duan=${x.id}"><b>${x.ten}</b><span>${t('tom')(x.can.length,f(minG(x),2))}</span></a>`).join('');
    if($('qc-ngay'))$('qc-ngay').textContent=(L()==='en'?'Updated ':'Cập nhật ')+D.capnhat;
  }
  function render(){
    tom();
    if(!$('bh-b'))return;
    tabs();
    ganTab();
    const p=D.duan.find(x=>x.id===cur), hv=p.can.some(u=>u.dtdat), cs=p.can.some(u=>u.toa), rong=!!p.loi||!p.can.length;
    $('bh-co').hidden=rong;$('bh-trong').hidden=!rong;
    if(rong){
      $('bh-trong').innerHTML=`<h2>${t(p.loi?'loiH':'chuaH')}</h2><p>${t(p.loi?'loiP':'chuaP')}</p><div class="acts"><a class="btn" href="#lien-he" data-ma="" data-p="${p.ten}">${t('bao')}</a><a class="btn ol" href="du-an-${p.id}.html">${t('xem')}</a></div>`;
    }else{
      const loais=[...new Set(p.can.map(u=>u.loai))];
      $('bh-loai').innerHTML=loais.length>1?[['',t('tat')],...loais.map(x=>[x,lo(x)])].map(([v,n])=>`<button type="button" data-v="${v}" aria-pressed="${v===lf}">${n}</button>`).join(''):'';
      $('bh-loai').querySelectorAll('button').forEach(b=>b.onclick=()=>{lf=b.dataset.v;het=false;render()});
      const loc=p.can.filter(u=>!lf||u.loai===lf), rows=hep.matches&&!het?loc.slice(0,GON):loc;
      $('bh-dem').textContent=t('dem')(loc.length);
      const cols=hv?['ma','khu','loai','dat','huong','gia','tts','vay','']:cs?['ma','toa','loai','dt','huong','gia','']:['ma','loai','dt','huong','gia','tts','vay',''];
      const num=['dt','dat','gia','tts','vay'];
      $('bh-ngay').textContent=p.capnhat?p.capnhat+(L()==='en'?' (date retrieved)':' (ngày lấy bảng)'):D.capnhat;
      $('bh-gt').innerHTML=[['gia',cs&&!p.gomvat?'gGia2':'gGia'],...(cs?[]:[['tts','gTts'],['vay','gVay']])].map(([k,g])=>`<div><dt>${t(k)}</dt><dd>${t(g)}</dd></div>`).join('');
      $('bh-h').innerHTML='<tr>'+cols.map(c=>`<th scope="col" class="${num.includes(c)?'n':''}">${c?t(c):''}</th>`).join('')+'</tr>';
      const cell=(u,c)=>({khu:u.khu,toa:L()==='en'&&u.toa?u.toa.replace('chủ đầu tư','developer').replace('chuyển nhượng','resale'):u.toa,ma:`<b>${u.ma}</b>`,loai:lo(u.loai),dt:f(u.dt,2),dat:`${f(u.dtdat,1)} / ${f(u.dtxd,1)}`,huong:hu(u.huong||'')+(u.view?` · ${u.view}`:''),
        gia:f(u.gia),tts:f(u.tts),vay:f(u.vay),'':`<a href="#lien-he" data-ma="${u.ma}" data-p="${p.ten}">${t('nhan')}</a>`}[c]??'');
      $('bh-b').innerHTML=rows.map(u=>'<tr>'+cols.map(c=>{const h=cell(u,c);return `<td data-l="${c?t(c):''}" class="${num.includes(c)?'n':''}${c==='gia'?' g':''}${c==='ma'?' k':''}${c?'':' x'}${h===''?' tr':''}">${h}</td>`}).join('')+'</tr>').join('');
      const con=loc.length-rows.length;$('bh-them').hidden=!con;$('bh-them').textContent=t('them')(con);$('bh-them').onclick=()=>{het=true;render()};
    }
    document.querySelectorAll('#bang-hang a[data-ma]').forEach(a=>a.onclick=()=>{const d=$('d'),m=$('t');if(d)d.value=a.dataset.p;if(m&&a.dataset.ma&&(!m.value.trim()||m.value===m.dataset.tu)){m.value=m.dataset.tu=t('msg')(a.dataset.ma)}});
    const c=CSBH[p.id], qua=x=>x.han&&new Date()>new Date(x.han+'T23:59:59+07:00');
    $('bh-cs').innerHTML=(c?c.map(x=>`<div><h3>${x[L()]}</h3>${qua(x)?`<p class="het">${t(x.het==='cs'?'hetCS':'het')}</p>`:''}<ul>${x.li.map(l=>`<li>${l[L()==='en'?1:0]}</li>`).join('')}</ul><small>${t('ghi')(p.capnhat||D.capnhat)}</small></div>`).join(''):rong?'':`<div><h3>${t('cs')}</h3><p style="margin:0">${KHAC[L()]}</p></div>`);
  }
  ['bh-tabs','bh-loai','bh-dem','bh-gt','bh-h','bh-b','bh-them','bh-trong','bh-cs','qc-tom','qc-ngay'].forEach(id=>{const e=document.getElementById(id);e&&e.setAttribute('data-noi18n','')});
  render();
  document.addEventListener('langchange',render);
  if(hep.addEventListener)hep.addEventListener('change',render);
  if($('bh-b'))addEventListener('DOMContentLoaded',chon); // sau khi site.js đã sẵn sàng
})();
