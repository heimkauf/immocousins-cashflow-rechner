/* Fünf Fragen „Objekt anbieten“: als Fenster auf allen Seiten, auf der Startseite zusätzlich unten in #anfrageHier. Sendet an /api/lead (Pages-Projekt immocousins-rechner). */
(function(){
  'use strict';
  /* Funnel-Fenster öffnen/schließen */
  (function(){
    var m=document.getElementById('fModal');if(!m)return;var vorher=null;
    function auf(e){if(e)e.preventDefault();vorher=document.activeElement;m.hidden=false;document.body.classList.add('f-offen');var c=m.querySelector('.fchip');if(c)c.focus({preventScroll:true});}
    function zu(){m.hidden=true;document.body.classList.remove('f-offen');if(vorher)vorher.focus({preventScroll:true});}
    document.querySelectorAll('[data-open-funnel]').forEach(function(b){b.addEventListener('click',auf);});
    m.querySelectorAll('[data-close-funnel]').forEach(function(b){b.addEventListener('click',zu);});
    document.addEventListener('keydown',function(e){if(e.key==='Escape'&&!m.hidden)zu();});
  })();
  /* Fragen und Versand; p steht vor allen ids dieses Formulars */
  function starte(f,p){
    var el=function(id){return document.getElementById(p+id);};
    var steps=[].slice.call(f.querySelectorAll('.f-step')),cur=1,daten={},back=el('fBack'),prog=el('fProg'),zahl=el('fZahl'),fe=el('fFehler'),knopf=el('fSenden');
    function zeige(n){cur=n;steps.forEach(function(s){s.classList.toggle('on',+s.dataset.step===n);});
      prog.style.width=Math.min(n,5)*20+'%';zahl.textContent=n>5?'Fertig':n+' / 5';back.hidden=(n===1||n>5);fe.textContent='';
      /* Tastatur und Vorleser landen auf der neuen Frage */
      var ziel=n===5&&window.innerWidth>640?el('fVorname'):steps[n-1].querySelector('.f-frage');
      if(ziel.className==='f-frage')ziel.tabIndex=-1;
      ziel.focus({preventScroll:true});}
    f.querySelectorAll('.fchip').forEach(function(b){b.addEventListener('click',function(){
      daten[b.dataset.k]=b.dataset.v;b.parentNode.querySelectorAll('.fchip').forEach(function(x){x.classList.toggle('sel',x===b);});
      setTimeout(function(){zeige(cur+1);},180);});});
    back.addEventListener('click',function(){if(cur>1)zeige(cur-1);});
    var v=function(id){return el(id).value.trim();};
    f.addEventListener('submit',function(e){e.preventDefault();if(cur!==5)return;
      if(!v('fVorname')||!v('fNachname')){fe.textContent='Bitte Vor- und Nachnamen angeben.';return;}
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v('fMail'))){fe.textContent='Bitte eine gültige E-Mail angeben.';return;}
      if(!el('fDsgvo').checked){fe.textContent='Bitte das Häkchen beim Datenschutz setzen.';return;}
      var info='Formular auf '+location.pathname+' | Objekt: '+(daten.art||'-')+' | Lage: '+(daten.lage||'-')+' | Einheiten: '+(daten.we||'-')+' | Rolle: '+(daten.rolle||'-');
      var d={quelle:'ankauf',vorname:v('fVorname'),nachname:v('fNachname'),email:v('fMail'),telefon:v('fTel'),nachricht:info,website:v('fWebsite'),einwilligung:true};
      knopf.disabled=true;knopf.textContent='Wird gesendet …';fe.textContent='';
      fetch('/api/lead',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)})
        .then(function(r){if(!r.ok)throw new Error(r.status);zeige(6);})
        .catch(function(){fe.textContent='Das hat nicht geklappt. Bitte rufen Sie uns an: +49 221 29294420';knopf.disabled=false;knopf.textContent='Anfrage senden';});
    });
  }
  var fenster=document.getElementById('funnel'),platz=document.getElementById('anfrageHier');
  if(!fenster)return;
  if(platz){
    var kopie=fenster.cloneNode(true),zu=kopie.querySelector('.f-close');
    zu.parentNode.removeChild(zu);
    kopie.id='hier-funnel';
    kopie.querySelectorAll('[id]').forEach(function(x){x.id='hier-'+x.id;});
    kopie.querySelectorAll('label[for]').forEach(function(x){x.htmlFor='hier-'+x.htmlFor;});
    platz.textContent='';platz.appendChild(kopie);
    starte(kopie,'hier-');
  }
  starte(fenster,'');
})();
