/* Bewegung und Kontaktformular der Startseite. */
(function(){
  'use strict';
  var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var $=function(s){return document.querySelector(s);};
  var clamp=function(v,a,b){return Math.max(a,Math.min(b,v));};

  /* Word split */
  var wp=$('#words'),gold={'48':1,'Stunden':1,'klare':1,'Antwort.':1};
  wp.innerHTML=wp.textContent.split(' ').map(function(w){return '<span class="w'+(gold[w]?' g':'')+'">'+w+'</span>';}).join(' ');
  var words=[].slice.call(wp.querySelectorAll('.w'));

  /* Video: only when present */
  var v=$('#heroVideo');
  v.addEventListener('loadeddata',function(){v.style.opacity=1;});
  v.style.opacity=0;v.style.transition='opacity 1.2s';
  if(!reduce){var vio=new IntersectionObserver(function(es){if(es[0].isIntersecting){var p=v.play();if(p&&p.catch)p.catch(function(){});vio.disconnect();}},{threshold:.45});vio.observe(document.getElementById('media'));}

  /* Reveal */
  var io=new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;e.target.classList.add('in');io.unobserve(e.target);
    e.target.querySelectorAll('[data-count]').forEach(count);
    if(e.target.querySelector('#bar'))setTimeout(function(){$('#bar').style.setProperty('--w','100%');$('#bar i').style.width='100%';},300);
  });},{threshold:.15,rootMargin:'0px 0px -60px 0px'});
  document.querySelectorAll('.rv').forEach(function(el){io.observe(el);});
  function count(el){var to=+el.dataset.count,t0=null,d=reduce?1:1400;
    function f(t){if(!t0)t0=t;var k=clamp((t-t0)/d,0,1);var n=Math.round(to*(1-Math.pow(1-k,3)));el.textContent=el.dataset.fmt?n.toLocaleString('de-DE'):n;if(k<1)requestAnimationFrame(f);}requestAnimationFrame(f);}

  var nav=$('#nav'),stage=$('#stage'),media=$('#media'),copy=$('#mediaCopy'),steps=$('#steps'),track=$('.track i'),stepEls=[].slice.call(document.querySelectorAll('.step')),portrait=$('#portrait'),statement=$('.statement');
  var ticking=false;
  function frame(){
    ticking=false;var vh=innerHeight;
    /* Hero card expands */
    var r=stage.getBoundingClientRect(),k=clamp(-r.top/(r.height-vh)*1.6,0,1);
    if(!reduce){media.style.setProperty('--s',(.72+.28*k).toFixed(4));media.style.setProperty('--r',(36*(1-k)).toFixed(1)+'px');}
    copy.style.setProperty('--o',clamp((k-.55)/.4,0,1).toFixed(3));
    /* Word reveal */
    var sr=wp.getBoundingClientRect(),prog=clamp((vh*.8-sr.top)/(sr.height+vh*.35),0,1),n=Math.round(prog*words.length);
    words.forEach(function(w,i){w.classList.toggle('on',i<n);});
    /* Nav theme */
    var dark=[].some.call(document.querySelectorAll('section'),function(s){var b=s.getBoundingClientRect();return b.top<=26&&b.bottom>26;});
    nav.classList.toggle('light',!dark);
    /* Steps */
    var st=steps.getBoundingClientRect(),sp=clamp((vh*.6-st.top)/st.height,0,1);
    track.style.setProperty('--p',(sp*100).toFixed(1)+'%');
    stepEls.forEach(function(s){s.classList.toggle('on',s.getBoundingClientRect().top<vh*.6);});
    /* Portrait parallax */
    var pr=portrait.getBoundingClientRect(),pp=(pr.top+pr.height/2-vh/2)/vh;
    if(!reduce){portrait.style.setProperty('--py',(pp*-40).toFixed(1)+'px');portrait.style.setProperty('--gs',(1.1-Math.abs(pp)*.3).toFixed(3));}
  }
  function onScroll(){if(!ticking){ticking=true;requestAnimationFrame(frame);}}
  addEventListener('scroll',onScroll,{passive:true});addEventListener('resize',onScroll);frame();

  /* Kontaktformular; das Fenster „Objekt anbieten“ steht in /start/anfrage.js */
  var form=$('#kontaktForm'),fehler=$('#formFehler'),knopf=$('#kSenden'),w=function(id){return document.getElementById(id).value.trim();};
  form.addEventListener('submit',function(e){
    e.preventDefault();fehler.textContent='';
    var rolle=(form.querySelector('input[name=rolle]:checked')||{}).value||'';
    var info=['Rolle: '+rolle,'Lage: '+w('kOrt'),'Einheiten: '+w('kWE'),'Preis: '+w('kPreis'),w('kText')].join('\n');
    var d={quelle:'ankauf',vorname:w('kVorname'),nachname:w('kNachname'),email:w('kMail'),telefon:w('kTel'),nachricht:info,website:w('kWebsite'),einwilligung:$('#kDsgvo').checked};
    var f=[];if(!d.vorname)f.push('Vorname');if(!d.nachname)f.push('Nachname');
    if(!d.email||d.email.indexOf('@')<1)f.push('eine gültige E-Mail-Adresse');
    if(!d.einwilligung)f.push('das Häkchen beim Datenschutz');
    if(f.length){fehler.textContent='Es fehlt noch: '+f.join(', ')+'.';return;}
    knopf.disabled=true;knopf.textContent='Wird gesendet …';
    fetch('/api/lead',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)})
    .then(function(a){return a.json().catch(function(){return{ok:a.ok};});})
    .then(function(r){if(!r||!r.ok)throw new Error(r&&r.fehler);var ok=document.createElement('p');ok.className='danke';ok.textContent='Danke. Wir melden uns innerhalb von 48 Stunden.';ok.setAttribute('role','status');form.parentNode.replaceChild(ok,form);})
    .catch(function(x){knopf.disabled=false;knopf.textContent='Objekt anbieten';fehler.textContent=(x&&x.message)?x.message:'Das hat leider nicht geklappt. Rufen Sie uns gern an: +49 221 29294420.';});
  });
})();
