/* humanity.careers page script: seat memory, copy buttons, dashboard boxes, country choice, account name in the header */
(function(){
  var d=document, body=d.body, ROOT=body.getAttribute('data-root')||'', SEAT=body.getAttribute('data-seat')||'';
  var NAMES={candidate:'candidate',recruiter:'recruiter',operations:'TA operations',manager:'hiring manager',owner:'business owner'};
  function get(k){try{return localStorage.getItem(k)||''}catch(e){return ''}}
  function set(k,v){try{v?localStorage.setItem(k,v):localStorage.removeItem(k)}catch(e){}}
  function copy(text,done){function ok(){done(true)} function no(){try{var t=d.createElement('textarea');t.value=text;t.style.position='fixed';t.style.opacity='0';d.body.appendChild(t);t.select();var r=d.execCommand('copy');t.remove();done(!!r)}catch(e){done(false)}}
    try{navigator.clipboard.writeText(text).then(ok,no)}catch(e){no()}}
  // seat memory: visiting a seat's page makes it yours; the landing page points back to it
  if(NAMES[SEAT]){set('hc-seat',SEAT)}
  var mine=get('hc-seat');
  if(!SEAT&&mine){var a=d.querySelector('[data-seat-link="'+mine+'"]'); if(a){a.classList.add('mine'); var h=d.getElementById('seat-hint'); if(h) h.textContent='Welcome back. Your seat, '+NAMES[mine]+', is marked. Every page is open to everyone.';}}
  // copy buttons
  [].forEach.call(d.querySelectorAll('[data-copy]'),function(b){var label=b.textContent; b.addEventListener('click',function(){copy(d.getElementById(b.getAttribute('data-copy')).textContent,function(ok){b.textContent=ok?'Copied':'Select the text and copy it'; setTimeout(function(){b.textContent=label},1800)})})});
  // dashboard boxes: read first, copy, download
  [].forEach.call(d.querySelectorAll('[data-dash]'),function(box){
    var file=box.getAttribute('data-dash'), url=ROOT+'dash/'+file, text=null, pre=box.querySelector('[data-dash-text]'), msg=box.querySelector('[data-dash-msg]'), rb=box.querySelector('[data-dash-read]'), cb=box.querySelector('[data-dash-copy]');
    function load(f){ if(text!==null) return f(text); msg.textContent='Loading...'; fetch(url).then(function(r){if(!r.ok) throw 0; return r.text()}).then(function(t){text=t; msg.textContent=''; f(t)},function(){msg.textContent='We could not load the file. Use Download the file instead.'}) }
    rb.addEventListener('click',function(){ if(!pre.hidden){pre.hidden=true; rb.textContent='Read it first'; rb.setAttribute('aria-expanded','false'); return;} load(function(t){pre.textContent=t; pre.hidden=false; rb.textContent='Hide the text'; rb.setAttribute('aria-expanded','true')}) });
    cb.addEventListener('click',function(){ load(function(t){ copy(t,function(ok){ msg.textContent=ok?'Copied. Now paste it into your AI assistant and say "Set up my dashboard."':'Copy did not work here. Tap Read it first, then select the text and copy it.' }) }) });
  });
  // country choice on the candidates page
  var sel=d.getElementById('country');
  if(sel){ var note=d.getElementById('country-note');
    function applyC(v){ [].forEach.call(d.querySelectorAll('[data-country]'),function(n){n.hidden=!!v&&n.getAttribute('data-country')!==v}); note.textContent=v==='other'?'We started with the United States. Tell us what is different where you are with the microphone at the bottom of the page, and we will add it.':''; }
    sel.value=get('hc-country'); applyC(sel.value); sel.addEventListener('change',function(){set('hc-country',sel.value); applyC(sel.value)}); }
  // account: the seat goes with the account; the header shows the person's name once logged in
  var acct=d.getElementById('acct'), out=acct?acct.innerHTML:'';
  function saveSeat(){try{var A=window.HMRAuth, s=get('hc-seat'); if(!A||!A.user||!A.client||!s) return; var m=A.user.user_metadata||{}; if(m.careers_seat===s) return; A.client.auth.updateUser({data:{careers_seat:s}})}catch(e){}}
  function head(){var A=window.HMRAuth; if(!acct) return;
    if(A&&A.user){var n=A.name(); acct.textContent=''; var b=d.createElement('button'); b.type='button'; b.className='btn me'; b.setAttribute('data-hmr-login',''); b.setAttribute('aria-label','Logged in as '+n+'. Open your account'); var i=d.createElement('i'); i.textContent=n.charAt(0).toUpperCase(); b.appendChild(i); b.appendChild(d.createTextNode(n)); acct.appendChild(b);
      var m=A.user.user_metadata||{}; if(!get('hc-seat')&&NAMES[m.careers_seat]) set('hc-seat',m.careers_seat); else saveSeat(); }
    else if(!acct.querySelector('[data-hmr-signup]')) acct.innerHTML=out; }
  // Dec 5 (Leo, 14:19 recording): walk-throughs of the engineered process. A pop-up player, one step at a time. The person presses Next; nothing plays by itself.
  d.documentElement.classList.add('js');
  [].forEach.call(d.querySelectorAll('[data-walk]'),function(b){
    b.addEventListener('click',function(){
      var ol=d.getElementById(b.getAttribute('data-walk')); if(!ol) return;
      var steps=[].map.call(ol.children,function(li){var t=li.querySelector('b'); return [t?t.textContent:'', (li.textContent||'').slice(t?t.textContent.length:0)];});
      var n=0, veil=d.createElement('div'); veil.className='wk-veil';
      veil.innerHTML='<div class="wk" role="dialog" aria-modal="true" aria-label="'+(ol.getAttribute('data-title')||'Walk-through')+'"><div class="wk-hd"><b></b><button type="button" class="wk-x" aria-label="Close">\u00d7</button></div><div class="wk-bar"><i></i></div><div class="wk-st" aria-live="polite"><span class="wk-n"></span><h4></h4><p></p></div><div class="wk-ft"><span></span><button type="button" class="btn wk-b">Back</button><button type="button" class="btn pri wk-f">Next</button></div></div>';
      var q=function(s){return veil.querySelector(s)};
      q('.wk-hd b').textContent=ol.getAttribute('data-title')||'';
      function draw(){q('.wk-n').textContent=(n+1); q('.wk-st h4').textContent=steps[n][0]; q('.wk-st p').textContent=steps[n][1]; q('.wk-ft span').textContent='Step '+(n+1)+' of '+steps.length; q('.wk-bar i').style.width=((n+1)/steps.length*100)+'%'; q('.wk-b').disabled=n===0; q('.wk-f').textContent=n===steps.length-1?'Done':'Next'; q('.wk-st').scrollTop=0;}
      function close(){d.removeEventListener('keydown',key,true); veil.remove(); try{b.focus()}catch(e){}}
      function key(e){if(e.key==='Escape'){e.stopPropagation(); close();} else if(e.key==='ArrowRight'&&n<steps.length-1){n++;draw();} else if(e.key==='ArrowLeft'&&n>0){n--;draw();}}
      q('.wk-x').addEventListener('click',close); q('.wk-b').addEventListener('click',function(){if(n>0){n--;draw();}});
      q('.wk-f').addEventListener('click',function(){if(n<steps.length-1){n++;draw();}else close();});
      d.addEventListener('keydown',key,true); d.body.appendChild(veil); draw(); try{q('.wk-f').focus()}catch(e){}
    });
  });
  window.addEventListener('hmr-auth',head);
  try{var tok=false; for(var k=0;k<localStorage.length;k++){if(/^sb-[a-z0-9]+-auth-token$/.test(localStorage.key(k)||'')) tok=true;} if(tok&&!window.HMRAuth&&!d.querySelector('script[data-hmr-auth]')){var sc=d.createElement('script'); sc.src=ROOT+'hmr-auth.js?v=2'; sc.async=true; sc.setAttribute('data-hmr-auth',''); d.head.appendChild(sc);}}catch(e){}
})();
