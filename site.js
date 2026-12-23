/* Hồng Gấm Luxury Living · script chung cho mọi trang */
{
  const rvs=document.querySelectorAll('.rv');
  if('IntersectionObserver' in window){const io=new IntersectionObserver(es=>es.forEach(x=>{if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}}),{threshold:.12});rvs.forEach(r=>io.observe(r))}else rvs.forEach(r=>r.classList.add('in'));

  document.querySelectorAll('.gal').forEach(g=>{const st=g.querySelector('.strip');const step=d=>st.scrollBy({left:d*(st.firstElementChild.offsetWidth+16),behavior:'smooth'});g.querySelector('.pv').addEventListener('click',()=>step(-1));g.querySelector('.nx').addEventListener('click',()=>step(1));st.tabIndex=0;st.addEventListener('keydown',e=>{if(e.key==='ArrowRight')step(1);if(e.key==='ArrowLeft')step(-1)})});
  const CHUA='Chưa chọn dự án',f=document.getElementById('f'),ok=document.getElementById('ok'),msg=document.getElementById('msg'),d=document.getElementById('d');
  document.querySelectorAll('[data-proj]').forEach(a=>a.addEventListener('click',e=>{if(d){d.value=a.dataset.proj}else{e.preventDefault();location.href='lien-he.html?duan='+encodeURIComponent(a.dataset.proj)}}));
  /* Nút tư vấn theo từng mục dịch vụ: điền sẵn Mục đích và Lời nhắn, không đè lời khách đã tự viết */
  document.querySelectorAll('[data-muc]').forEach(a=>a.addEventListener('click',()=>{const m=document.getElementById('m'),t=document.getElementById('t');if(!m||!t)return;m.value=a.dataset.muc;
    if(!t.value.trim()||t.value===t.dataset.tu){t.value=(window.HG_LANG==='en'?a.dataset.nhanEn:a.dataset.nhan)||'';t.dataset.tu=t.value}}));
  /* Tin tức: lọc bài theo nhóm; link tin-tuc.html?nhom=... mở sẵn đúng nhóm */
  {const nb=[...document.querySelectorAll('.nhom button')],loc=n=>{if(!nb.some(b=>b.dataset.n===n))n='';nb.forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.n===n)));document.querySelectorAll('#ds-bai [data-nhom]').forEach(a=>{a.hidden=!!n&&a.dataset.nhom!==n})};
   if(nb.length){nb.forEach(b=>b.addEventListener('click',()=>loc(b.dataset.n)));loc(new URLSearchParams(location.search).get('nhom')||'')}}
  /* ===== CSKH: báo khách về Telegram qua cầu nối Google Apps Script =====
   Trên claude.ai trình duyệt chặn gửi ra ngoài: khách được chuyển sang WhatsApp/Zalo.
   Khi website đặt trên Netlify/tên miền riêng: mỗi khách để lại số sẽ báo thẳng về Telegram. */
  const HOOK='https://script.google.com/macros/s/AKfycbyxM0rYO-lVfEcVMt-9TVTxaJgpUBrF04Qa_NrdvdXZFgt2STspByfYh34L6azlgjSjnA/exec';
  const onClaude=/claude\.ai|claudeusercontent|anthropic/.test(location.hostname);
  const send=x=>onClaude?Promise.resolve(false):fetch(HOOK,{method:'POST',mode:'no-cors',headers:{'Content-Type':'text/plain'},body:JSON.stringify(x)}).then(()=>true,()=>false);
  const VNH=+new Date().toLocaleString('en-US',{timeZone:'Asia/Ho_Chi_Minh',hour:'numeric',hour12:false})%24;
  const OPEN=VNH>=8&&VNH<21;
  const SRC={'tu-tiktok':'TikTok','tu-facebook':'Facebook'};
  const src=()=>{const h=location.hash.slice(1);if(SRC[h]){try{sessionStorage.setItem('nguon',SRC[h])}catch(_){}}};
  addEventListener('hashchange',src);src();
  const nguon=()=>{let n='';try{n=sessionStorage.getItem('nguon')||''}catch(_){}return 'Website'+(n?' (từ '+n+')':'')};
  const MUC={nong:'KHÁCH NÓNG',am:'KHÁCH ẤM'};
  const txt=x=>['Yêu cầu tư vấn · '+x.nguon+(MUC[x.muc]?' · '+MUC[x.muc]:''),'Khách: '+x.ten,'SĐT: '+x.sdt,x.duan&&'Dự án: '+x.duan,'Nhu cầu: '+x.nhucau,x.loinhan&&'Lời nhắn: '+x.loinhan].filter(Boolean).join('\n');
  const copy=t=>{try{navigator.clipboard.writeText(t).catch(()=>{})}catch(_){}};
  /* Link vào bot Telegram, mang sẵn thông tin khách (bot nhận khi khách bấm Bắt đầu) */
  const b64=s=>btoa(unescape(encodeURIComponent(s))).replace(/\+/g,'-').replace(/\//g,'_').replace(/=+$/,'');
  const DA={'Sun Saphia Residence':'s','Vinhomes Hải Vân Bay':'h','FourS Tower':'f','Sun Symphony 5':'y','Cora Tower':'r','Nhiều dự án':'c'};
  const NC={'Để ở':'o','Nghỉ dưỡng':'n','Đầu tư cho thuê':'d','Nhận bảng giá':'g','Chính sách vay':'v','Giữ căn':'u','Đặt lịch xem nhà':'x','Hỏi khác':'k'};
  const tgLink=x=>{const s=/TikTok/.test(x.nguon)?'t':/Facebook/.test(x.nguon)?'f':'w';let p='w'+s+(DA[x.duan]||'x')+(NC[x.nhucau]||'k')+(x.muc==='nong'?'n':'a')+String(x.sdt||'').replace(/\D/g,'').slice(0,12);const n=b64(x.ten||''),room=Math.floor((64-p.length-1)/4)*4;if(n&&room>=4)p+='_'+n.slice(0,room);return 'https://t.me/honggam_cskh_bot?start='+p};
  if(f)f.addEventListener('submit',async e=>{
    e.preventDefault();
    const v=id=>document.getElementById(id).value.trim(),pe=document.getElementById('p');
    if(v('p').replace(/\D/g,'').length<9){pe.setCustomValidity(window.HG_LANG==='en'?'Phone number looks incorrect':'Số điện thoại chưa đúng');pe.reportValidity();return}
    const x={nguon:nguon(),muc:/giữ căn|đặt cọc|xem nhà|xem thực tế/i.test(v('t'))?'nong':'am',ten:v('n'),sdt:v('p').replace(/[^\d+]/g,''),duan:v('d'),nhucau:v('m'),loinhan:v('t')};
    msg.textContent=`Chào Hồng Gấm, tôi là ${v('n')} (${v('p')}).\nDự án quan tâm: ${v('d')}. Mục đích: ${v('m').toLowerCase()}.${v('t')?'\n'+v('t'):''}\nNhờ Gấm gửi bảng hàng và tư vấn giúp tôi.`;
    document.getElementById('wa').href='https://wa.me/84935082086?text='+encodeURIComponent(msg.textContent);
    const sent=x.sdt.length>=9&&await send(x);
    document.getElementById('okt').textContent=sent?'Đã gửi yêu cầu.':'Tin nhắn đã sẵn sàng.';
    document.getElementById('okd').textContent=sent?' Cảm ơn anh chị '+x.ten+', Hồng Gấm sẽ gọi số '+v('p')+(OPEN?' trong 15 phút.':' trước 9h sáng mai.')+' Cần gấp, anh chị gọi 0935 082 086.':' Bấm chép rồi dán vào Zalo, hoặc gửi thẳng qua WhatsApp cho Gấm.';
    msg.hidden=sent;document.getElementById('okb').style.display=sent?'none':'flex';
    ok.style.display='block';ok.scrollIntoView({block:'nearest'});
  });
  if(f)document.getElementById('p').addEventListener('input',e=>e.target.setCustomValidity(''));
  /* Trên claude.ai: 1 lần bấm mở thẳng WhatsApp với nội dung điền sẵn */
  if(f&&onClaude){
    const sb=document.getElementById('sb'),sbw=document.getElementById('sbw');
    sb.style.display='none';sbw.style.display='inline-flex';
    const val=id=>document.getElementById(id).value.trim();
    const mk=()=>`Chào Hồng Gấm, tôi là ${val('n')} (${val('p')}).\nDự án quan tâm: ${val('d')}. Mục đích: ${val('m').toLowerCase()}.${val('t')?'\n'+val('t'):''}\nNhờ Gấm gửi bảng hàng và tư vấn giúp tôi.`;
    const upd=()=>{sbw.href=tgLink({nguon:nguon(),muc:/giữ căn|đặt cọc|xem nhà|xem thực tế/i.test(val('t'))?'nong':'am',ten:val('n'),sdt:val('p'),duan:val('d'),nhucau:val('m')})};
    f.addEventListener('input',upd);f.addEventListener('change',upd);upd();
    sbw.addEventListener('click',e=>{
      if(!f.reportValidity()){e.preventDefault();return}
      upd();msg.textContent=mk();msg.hidden=true;
      document.getElementById('okt').textContent='Đã mở Telegram.';
      document.getElementById('okd').textContent=' Anh chị bấm Bắt đầu (Start) trong Telegram để gửi yêu cầu, Hồng Gấm sẽ phản hồi. Chưa có Telegram? Nhắn Zalo 0935 082 086.';
      document.getElementById('okb').style.display='none';
      ok.style.display='block';
    });
  }



  const sl=[...document.querySelectorAll('.hbg i')],hc=document.getElementById('hcap');let si=0;
  if(hc&&sl.length>1&&!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(()=>{sl[si].classList.remove('on');si=(si+1)%sl.length;sl[si].classList.add('on');hc.style.opacity=0;setTimeout(()=>{hc.textContent=sl[si].dataset.c;hc.style.opacity=1},500)},6500);
  /* Lightbox, parallax, hero chuyển động theo chuột */
  const lb=document.getElementById('lb'),li=lb.querySelector('img'),lc=lb.querySelector('p');let set=[],ix=0;
  const show=()=>{const im=set[ix];li.src=im.src;li.alt=im.alt;lc.textContent=im.alt};
  document.querySelectorAll('.strip, .tl, .mz').forEach(g=>g.querySelectorAll('img').forEach((im,k,all)=>im.addEventListener('click',()=>{set=[...all];ix=k;show();lb.classList.add('on')})));
  const mv=d=>{ix=(ix+d+set.length)%set.length;show()};
  document.getElementById('lbx').onclick=()=>lb.classList.remove('on');
  document.getElementById('lbp').onclick=()=>mv(-1);document.getElementById('lbn').onclick=()=>mv(1);
  lb.addEventListener('click',e=>{if(e.target===lb)lb.classList.remove('on')});
  addEventListener('keydown',e=>{if(!lb.classList.contains('on'))return;if(e.key==='Escape')lb.classList.remove('on');if(e.key==='ArrowRight')mv(1);if(e.key==='ArrowLeft')mv(-1)});
  const still=matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(!still){
    const arts=[...document.querySelectorAll('.art img')];let tick=false;
    const par=()=>{tick=false;const vh=innerHeight;for(const im of arts){const r=im.parentElement.getBoundingClientRect();if(r.bottom<0||r.top>vh)continue;const k=(r.top+r.height/2-vh/2)/vh;im.style.transform='translateY('+(k*-6).toFixed(2)+'%)'}};
    addEventListener('scroll',()=>{if(!tick){tick=true;requestAnimationFrame(par)}},{passive:true});par();
    const hero=document.querySelector('.hero'),pic=hero&&hero.querySelector('.hpic img'),hbg=hero&&hero.querySelector('.hbg');
    if(pic&&hbg&&matchMedia('(hover:hover)').matches)hero.addEventListener('mousemove',e=>{const x=e.clientX/innerWidth-.5,y=e.clientY/innerHeight-.5;pic.style.transform=`translate(${(x*-14).toFixed(1)}px,${(y*-8).toFixed(1)}px)`;hbg.style.translate=`${(x*12).toFixed(1)}px ${(y*8).toFixed(1)}px`});
  }


  /* Link cũ dạng #trang-... hoặc #muc trên trang chủ: chuyển sang trang riêng */
  {const OLD={'du-an':'bat-dong-san.html','loai-hinh':'bat-dong-san.html','quy-can':'bang-hang.html','bang-hang':'bang-hang.html','dich-vu':'tu-van-dau-tu.html','tin-tuc':'tin-tuc.html','hanh-trinh':'gioi-thieu.html','ve-toi':'gioi-thieu.html','lien-he':'lien-he.html'};
   if(/bat-dong-san/.test(location.pathname))OLD.vinhomes=OLD['hai-van-bay']='nha-pho-biet-thu.html#vinhomes';
   const go=()=>{const h=location.hash.slice(1),m=/^trang-(.+)$/.exec(h);
   if(m)location.replace('du-an-'+m[1]+'.html');else if(h&&!document.getElementById(h)&&OLD[h])location.replace(OLD[h])};
   go();addEventListener('hashchange',go);}
  /* Điền sẵn form từ đường link: lien-he.html?duan=...&muc=...&loinhan=... */
  {const q=new URLSearchParams(location.search),set=(id,v)=>{const e=document.getElementById(id);if(e&&v){if(e.tagName==='SELECT'&&![...e.options].some(o=>o.value===v))return;e.value=v}};
   /* Dự án trong form: theo đường link, rồi theo trang đang xem, rồi theo dự án vừa xem trước đó. Khách tự chọn thì giữ nguyên. */
   const TEN={'sun-saphia':'Sun Saphia Residence','hai-van-bay':'Vinhomes Hải Vân Bay','fours-tower':'FourS Tower','symphony-5':'Sun Symphony 5','cora-tower':'Cora Tower','sun-spana-tower':'Sun Spana Tower','sun-costa-residence':'Sun Costa Residence','capital-square':'Capital Square','newtown-diamond':'Newtown Diamond','futa-kim-an':'FUTA Kim An','masteri-rivera-danang':'Masteri Rivera Danang','sam-towers':'SAM Towers','futa-kim-phat':'FUTA Kim Phát'};
   const nho=v=>{try{if(v===undefined)return sessionStorage.getItem('duanxem')||'';sessionStorage.setItem('duanxem',v)}catch(_){return ''}};
   const id=q.get('duan');set('d',TEN[id]||id);set('m',q.get('muc'));set('t',q.get('loinhan'));
   if(d){d.addEventListener('change',()=>{d.dataset.tay='1'});
    if(d.value===CHUA){if(!/bds-cho-thue/.test(location.pathname))set('d',nho())}else if(d.value!=='Nhiều dự án')nho(d.value);
    document.addEventListener('duanchon',e=>{nho(e.detail);if(!d.dataset.tay)set('d',e.detail)})}}
  /* Menu điện thoại */
  {const bt=document.getElementById('mbtn'),nv=document.getElementById('menu');
   if(bt&&nv){const tg=o=>{document.body.classList.toggle('mopen',o);bt.setAttribute('aria-expanded',String(o))};
    bt.addEventListener('click',()=>tg(!document.body.classList.contains('mopen')));
    nv.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>tg(false)));
    addEventListener('keydown',e=>{if(e.key==='Escape')tg(false)})}}
  /* ===== Trợ lý chat theo kịch bản CSKH ===== */
  const KB={
   gia:{q:'Nhận bảng giá',muc:'am',next:1,a:'Dạ, bảng giá và chính sách mới nhất Gấm gửi anh chị qua Zalo nhé. Anh chị quan tâm dự án nào ạ?'},
   vay:{q:'Chính sách vay',muc:'am',a:'Dạ, Gấm tính giúp anh chị phương án vay và số tiền trả hằng tháng theo căn cụ thể. Anh chị cho Gấm xin tên và SĐT Zalo nhé.'},
   giu:{q:'Giữ căn',muc:'nong',a:'Dạ, anh chị cho Gấm xin tên, SĐT và căn quan tâm. Gấm kiểm tra tình trạng căn rồi liên hệ lại ạ.'},
   xem:{q:'Đặt lịch xem nhà',muc:'nong',a:'Dạ, Gấm đưa đón anh chị xem nhà mẫu và thực địa tại Đà Nẵng. Anh chị cho Gấm xin SĐT và ngày muốn xem để xác nhận lịch ạ.'},
   khac:{q:'Hỏi khác',muc:'am',a:'Dạ, anh chị cứ để lại câu hỏi, Gấm trả lời ngay. Để gửi thêm tài liệu, anh chị cho Gấm xin SĐT Zalo nhé.'}
  };
  const NOTE={gia:'Lời nhắn (không bắt buộc)',vay:'Ngân sách hoặc căn quan tâm',giu:'Căn hoặc loại căn quan tâm',xem:'Ngày giờ muốn xem nhà',khac:'Câu hỏi của anh chị'};
  const $=s=>document.querySelector(s),cb=$('#ch-b');let st={},started=false;
  const down=()=>{cb.scrollTop=cb.scrollHeight};
  const add=(c,t)=>{const m=document.createElement('div');m.className='m '+c;m.textContent=t;cb.append(m);down()};
  const bot=t=>add('bot',t),me=t=>add('me',t),later=fn=>setTimeout(fn,450);
  const qr=items=>{const w=document.createElement('div');w.className='qr';for(const[l,fn,href]of items){const b=document.createElement(href?'a':'button');b.textContent=l;if(href){b.href=href;b.target='_blank';b.rel='noopener'}else b.type='button';b.onclick=()=>{if(!href)w.remove();fn&&fn()};w.append(b)}cb.append(w);down()};
  const menu=()=>qr(Object.entries(KB).map(([k,o])=>[o.q,()=>pick(k)]));
  const pick=k=>{const o=KB[k];st={k,muc:o.muc,chon:o.q,duan:d&&d.value!==CHUA?d.value:''};me(o.q);later(()=>{bot(o.a);o.next?qr([['Sun Saphia',()=>duan('Sun Saphia Residence')],['Hải Vân Bay',()=>duan('Vinhomes Hải Vân Bay')],['FourS Tower',()=>duan('FourS Tower')],['Symphony 5',()=>duan('Sun Symphony 5')],['Cora Tower',()=>duan('Cora Tower')],['Spana Tower',()=>duan('Sun Spana Tower')],['Sun Costa',()=>duan('Sun Costa Residence')],['Capital Square',()=>duan('Capital Square')],['Newtown Diamond',()=>duan('Newtown Diamond')],['FUTA Kim An',()=>duan('FUTA Kim An')],['Masteri Rivera Danang',()=>duan('Masteri Rivera Danang')],['SAM Towers',()=>duan('SAM Towers')],['FUTA Kim Phát',()=>duan('FUTA Kim Phát')],['Nhiều dự án',()=>duan('Nhiều dự án')]]):lead()})};
  const duan=p=>{st.duan=p;me(p);later(()=>{bot('Dạ, anh chị cho Gấm xin tên và SĐT Zalo để Gấm gửi bảng giá '+p+' nhé.');lead()})};
  const lead=()=>{const fm=document.createElement('form');fm.className='lf';fm.innerHTML='<input name="ten" required placeholder="Họ và tên" aria-label="Họ và tên" autocomplete="name"><input name="sdt" required type="tel" placeholder="Số điện thoại / Zalo" aria-label="Số điện thoại" autocomplete="tel"><input name="ghi" aria-label="Lời nhắn"><button class="btn" type="submit">Gửi cho Gấm</button><button type="button" class="skip">Chưa muốn để số</button>';
   const E=fm.elements;E.ghi.placeholder=NOTE[st.k]||'Lời nhắn';E.sdt.oninput=()=>E.sdt.setCustomValidity('');
   fm.querySelector('.skip').onclick=()=>{fm.remove();me('Chưa muốn để số');later(()=>{bot('Dạ không sao ạ. Anh chị cứ xem dự án trên website, hoặc nhắn Zalo 0935 082 086 bất cứ lúc nào, Gấm luôn sẵn sàng.');qr([['Xem dự án',()=>{close();location.href='bat-dong-san.html'}],['Hỏi tiếp',menu]])})};
   fm.onsubmit=async e=>{e.preventDefault();const sdt=E.sdt.value.replace(/[^\d+]/g,'');if(sdt.length<9){E.sdt.setCustomValidity('Số điện thoại chưa đúng');E.sdt.reportValidity();return}
    const x={nguon:nguon(),muc:st.muc,ten:E.ten.value.trim(),sdt,duan:st.duan||'',nhucau:st.chon,loinhan:E.ghi.value.trim()};
    fm.remove();me(x.ten+' · '+x.sdt+(x.loinhan?'\n'+x.loinhan:''));
    const sent=await send(x);
    bot('Dạ Gấm cảm ơn anh chị '+x.ten+'. Gấm đã nhận thông tin và sẽ gọi hoặc nhắn Zalo số '+x.sdt+(OPEN?' trong 15 phút.':' trước 9h sáng mai.')+' Cần gấp, anh chị gọi thẳng 0935 082 086 ạ.');
    if(!sent){const t=txt(x);bot('Để Gấm nhận ngay, anh chị bấm "Gửi qua Telegram" rồi bấm Bắt đầu (Start). Hoặc gửi qua WhatsApp, Zalo (nội dung đã được sao chép, chỉ cần dán).');qr([['Gửi qua Telegram',null,tgLink(x)],['WhatsApp',null,'https://wa.me/84935082086?text='+encodeURIComponent(t)],['Zalo',()=>copy(t),'https://zalo.me/0935082086']])}
    qr([['Hỏi thêm',menu]])};
   cb.append(fm);down();E.ten.focus()};
  const greet=()=>{bot(OPEN?'Dạ chào anh chị, Hồng Gấm đây ạ, chuyên viên tư vấn các dự án căn hộ, nhà phố, biệt thự tại Đà Nẵng. Anh chị đang quan tâm nội dung nào ạ?':'Dạ chào anh chị, Hồng Gấm đây ạ. Hiện ngoài giờ trực (8h–21h), anh chị cứ để lại thông tin, Gấm liên hệ lại trước 9h sáng mai. Anh chị quan tâm nội dung nào ạ?');menu()};
  $('#ch-st').textContent=OPEN?'Trong giờ trực · phản hồi trong 15 phút':'Ngoài giờ · phản hồi trước 9h sáng';
  const open=()=>{$('#chat').hidden=false;$('#teaser').hidden=true;$('#fab').textContent='Đóng';$('#fab').setAttribute('aria-expanded','true');if(!started){started=true;greet()}try{sessionStorage.setItem('chat','1')}catch(_){}};
  const close=()=>{$('#chat').hidden=true;$('#fab').textContent='Tư vấn ngay';$('#fab').setAttribute('aria-expanded','false')};
  $('#fab').onclick=()=>$('#chat').hidden?open():close();
  document.querySelectorAll('a[href="#chat-mo"]').forEach(a=>a.addEventListener('click',e=>{e.preventDefault();open()}));
  $('#ch-x').onclick=close;$('#teaser').onclick=open;
  addEventListener('keydown',e=>{if(e.key==='Escape'&&!$('#chat').hidden)close()});
  /* Lời mời chat: sau 15 giây và khi khách đã cuộn qua ảnh chân dung đầu trang chủ */
  setTimeout(()=>{const hero=document.querySelector('.hero');const moi=()=>{if(hero&&hero.getBoundingClientRect().bottom>0)return;removeEventListener('scroll',moi);let s='';try{s=sessionStorage.getItem('chat')||''}catch(_){}if(!s&&$('#chat').hidden)$('#teaser').hidden=false};addEventListener('scroll',moi,{passive:true});moi()},15000);
  const cpb=document.getElementById('cp');if(cpb)cpb.addEventListener('click',async e=>{
    try{await navigator.clipboard.writeText(msg.textContent);e.target.textContent='Đã chép ✓'}catch(_){e.target.textContent='Hãy bôi đen để chép'}
  });
}
