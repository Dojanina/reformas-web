/* HandyMatt London: shared behaviour for every page */
(function(){
  var d=document, head=d.querySelector('.site-head');

  /* Header turns solid after scrolling past the hero/banner */
  if(head && !d.body.classList.contains('no-hero')){
    var onScroll=function(){head.classList.toggle('solid',window.scrollY>60)};
    onScroll(); window.addEventListener('scroll',onScroll,{passive:true});
  }

  /* Dropdowns: click/keyboard support (hover handled in CSS) */
  [].forEach.call(d.querySelectorAll('.menu>li>button'),function(b){
    b.addEventListener('click',function(e){
      var li=b.parentNode, open=!li.classList.contains('open');
      [].forEach.call(d.querySelectorAll('.menu>li.open'),function(x){x.classList.remove('open');x.firstElementChild.setAttribute('aria-expanded','false')});
      li.classList.toggle('open',open); b.setAttribute('aria-expanded',open?'true':'false'); e.stopPropagation();
    });
  });
  d.addEventListener('click',function(){[].forEach.call(d.querySelectorAll('.menu>li.open'),function(x){x.classList.remove('open')})});
  d.addEventListener('keydown',function(e){if(e.key==='Escape'){[].forEach.call(d.querySelectorAll('.menu>li.open'),function(x){x.classList.remove('open')});closePanel()}});

  /* Mobile menu */
  var panel=d.getElementById('panel'), burger=d.querySelector('.burger');
  function closePanel(){if(!panel)return;panel.classList.remove('open');d.body.classList.remove('locked');if(burger)burger.setAttribute('aria-expanded','false')}
  if(panel&&burger){
    burger.addEventListener('click',function(){panel.classList.add('open');d.body.classList.add('locked');burger.setAttribute('aria-expanded','true');var x=panel.querySelector('.x');if(x)x.focus()});
    panel.querySelector('.x').addEventListener('click',closePanel);
    [].forEach.call(panel.querySelectorAll('a'),function(a){a.addEventListener('click',closePanel)});
  }

  /* Home hero slideshow */
  var slides=d.querySelectorAll('.hero .slides img');
  if(slides.length){
    var i=0; slides[0].classList.add('on');
    if(slides.length>1) setInterval(function(){slides[i].classList.remove('on');i=(i+1)%slides.length;slides[i].classList.add('on')},6500);
  }

  /* Reveal on scroll */
  var rv=d.querySelectorAll('.rv');
  if('IntersectionObserver' in window && rv.length){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    [].forEach.call(rv,function(el){io.observe(el)});
  } else [].forEach.call(rv,function(el){el.classList.add('in')});

  /* Muted videos play only while on screen */
  var vids=d.querySelectorAll('video[data-auto]');
  var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(vids.length && 'IntersectionObserver' in window && !reduce){
    var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){v.preload='auto';var p=v.play();if(p&&p.catch)p.catch(function(){})}else v.pause()})},{threshold:.4});
    [].forEach.call(vids,function(v){vo.observe(v)});
  }

  /* Project filters */
  var fl=d.querySelector('.filters');
  if(fl){
    fl.addEventListener('click',function(e){
      var b=e.target.closest('button'); if(!b)return;
      [].forEach.call(fl.querySelectorAll('button'),function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});
      var f=b.getAttribute('data-f');
      [].forEach.call(d.querySelectorAll('.pgrid .pitem'),function(it){it.classList.toggle('hide',f!=='all'&&(' '+it.getAttribute('data-cat')+' ').indexOf(' '+f+' ')<0)});
    });
  }

  /* Lightbox for project photos */
  var items=d.querySelectorAll('.pitem[data-full]');
  if(items.length){
    var lb=d.createElement('div'); lb.className='lb'; lb.setAttribute('role','dialog'); lb.setAttribute('aria-modal','true'); lb.setAttribute('aria-label','Project photo');
    lb.innerHTML='<figure style="margin:0;max-width:100%;max-height:100%;display:flex"></figure><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button>';
    d.body.appendChild(lb);
    var fig=lb.querySelector('figure'), cur=0, list=[];
    function show(k){
      cur=(k+list.length)%list.length; var it=list[cur], src=it.getAttribute('data-full'), cap=it.getAttribute('data-cap')||'';
      fig.innerHTML=(/\.mp4$/.test(src)?'<video src="'+src+'" controls autoplay playsinline></video>':'<img src="'+src+'" alt="'+cap.replace(/"/g,'&quot;')+'">')+'<figcaption>'+cap+'</figcaption>';
    }
    function close(){lb.classList.remove('open');fig.innerHTML='';d.body.classList.remove('locked')}
    [].forEach.call(items,function(it){it.addEventListener('click',function(){
      list=[].filter.call(items,function(x){return !x.classList.contains('hide')}); show(list.indexOf(it)); lb.classList.add('open'); d.body.classList.add('locked'); lb.querySelector('.x').focus();
    })});
    lb.querySelector('.x').onclick=close; lb.querySelector('.p').onclick=function(){show(cur-1)}; lb.querySelector('.n').onclick=function(){show(cur+1)};
    lb.addEventListener('click',function(e){if(e.target===lb)close()});
    d.addEventListener('keydown',function(e){if(!lb.classList.contains('open'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(cur-1);if(e.key==='ArrowRight')show(cur+1)});
  }

  /* Quote form: sends in the background (FormSubmit can be slow), with a WhatsApp fallback */
  [].forEach.call(d.querySelectorAll('form.quote-form'),function(f){
    if(!window.fetch)return;
    var st=f.querySelector('.form-status'), btn=f.querySelector('button[type=submit]');
    var WA='https://wa.me/447346818846?text=';
    function waLink(v){
      var t="Hi HandyMatt, I'd like a quote.\nName: "+(v.name||'')+"\nPhone: "+(v.phone||'')+"\nPostcode: "+(v.postcode||'')+"\nProject: "+(v.type||'')+(v.job?"\nDetails: "+v.job:'');
      return WA+encodeURIComponent(t);
    }
    function show(html,err){st.innerHTML=html;st.className='form-status show'+(err?' err':'')}
    f.addEventListener('submit',function(e){
      if(f._honey&&f._honey.value)return;
      e.preventDefault();
      var v={}; new FormData(f).forEach(function(val,k){v[k]=val});
      btn.disabled=true; btn.textContent='Sending…'; show('Sending your request…');
      var slow=setTimeout(function(){show('Still sending: this can take up to a minute. Please keep this page open.<br>In a hurry? <a class="btn btn-gold" target="_blank" rel="noopener" href="'+waLink(v)+'">Send it on WhatsApp instead</a>')},6000);
      var ctl=window.AbortController?new AbortController():null, hard=setTimeout(function(){if(ctl)ctl.abort()},120000);
      fetch(f.action.replace('formsubmit.co/','formsubmit.co/ajax/'),{method:'POST',signal:ctl?ctl.signal:undefined,headers:{'Content-Type':'application/json','Accept':'application/json'},body:JSON.stringify(v)})
      .then(function(r){return r.json().catch(function(){return {}}).then(function(j){return {ok:r.ok,j:j}})})
      .then(function(x){clearTimeout(slow);clearTimeout(hard);
        if(x.ok&&String(x.j.success)==='true'){window.location.href=(f._next&&f._next.value)||'/thanks.html'} else throw new Error('failed')})
      .catch(function(){clearTimeout(slow);clearTimeout(hard);btn.disabled=false;btn.textContent='Send request';
        show("Sorry, your request didn't go through. Please send it on WhatsApp, your details are already filled in:<br><a class=\"btn btn-gold\" target=\"_blank\" rel=\"noopener\" href=\""+waLink(v)+"\">Send on WhatsApp</a><br><small>Or email <a href=\"mailto:info@handymattlondon.com\">info@handymattlondon.com</a></small>",true)});
    });
  });

  var y=d.getElementById('y'); if(y) y.textContent=new Date().getFullYear();

  /* Cookie notice: the site uses no cookies; the 'seen' flag is kept in this browser only */
  var seen=false; try{seen=localStorage.getItem('hm-cookie-notice')==='1'}catch(e){}
  if(!seen){
    var c=d.createElement('div'); c.className='cookie'; c.setAttribute('role','dialog'); c.setAttribute('aria-label','Cookies');
    c.innerHTML='<b>Cookies</b>This website does not use cookies, analytics or tracking. Read more in our <a href="/privacy.html#cookies">Privacy & Cookies Policy</a>.<br><button type="button" class="btn btn-gold">OK</button>';
    d.body.appendChild(c); setTimeout(function(){c.classList.add('show')},600);
    c.querySelector('button').addEventListener('click',function(){try{localStorage.setItem('hm-cookie-notice','1')}catch(e){} c.classList.remove('show'); setTimeout(function(){c.remove()},400)});
  }
})();
