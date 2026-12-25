/* Schnell-Check und Kontaktformular auf /kapitalanleger/. Der Schnell-Check sendet nichts. */
(function(){
  'use strict';
  var el=function(id){return document.getElementById(id);};
  var check=el('anlegerCheck');
  if(check){
    /* Deutsche Eingabe: Punkt trennt Tausender, Komma Dezimalstellen. "8.5" gilt als 8,5. */
    var zahl=function(id){
      var t=el(id).value.replace(/[^\d.,]/g,'');
      t=/,/.test(t)?t.replace(/\./g,'').replace(',','.'):(/^\d+\.\d{1,2}$/.test(t)?t:t.replace(/\./g,''));
      return parseFloat(t)||0;
    };
    var geld=function(n){return Math.round(n).toLocaleString('de-DE')+' €';};
    var eins=function(n){return n.toLocaleString('de-DE',{minimumFractionDigits:1,maximumFractionDigits:1});};
    var rechne=function(){
      var preis=zahl('aPreis'),jahr=zahl('aMiete')*12,neben=preis*zahl('aNeben')/100,ok=preis>0&&jahr>0;
      el('aFaktor').textContent=ok?eins(preis/jahr):'–';
      el('aRendite').textContent=ok?eins(jahr/preis*100)+' %':'–';
      el('aNk').textContent=preis>0?geld(neben):'–';
      el('aGesamt').textContent=preis>0?geld(preis+neben):'–';
    };
    var schoen=function(id){var n=zahl(id);if(n)el(id).value=Math.round(n).toLocaleString('de-DE');};
    check.addEventListener('input',rechne);
    check.addEventListener('submit',function(e){e.preventDefault();});
    ['aPreis','aMiete'].forEach(function(id){schoen(id);el(id).addEventListener('blur',function(){schoen(id);});});
    rechne();
  }

  var form=el('anlegerForm');if(!form)return;
  var fehler=el('nFehler'),knopf=el('nSenden'),w=function(id){return el(id).value.trim();};
  form.addEventListener('submit',function(e){
    e.preventDefault();fehler.textContent='';
    var d={quelle:'kontakt',vorname:w('nVorname'),nachname:w('nNachname'),email:w('nMail'),telefon:w('nTel'),nachricht:('Von der Seite für Kapitalanleger\n'+w('nText')).trim(),website:w('nWebsite'),einwilligung:el('nDsgvo').checked};
    var f=[];if(!d.vorname)f.push('Vorname');if(!d.nachname)f.push('Nachname');
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(d.email))f.push('eine gültige E-Mail-Adresse');
    if(!d.einwilligung)f.push('das Häkchen beim Datenschutz');
    if(f.length){fehler.textContent='Es fehlt noch: '+f.join(', ')+'.';return;}
    knopf.disabled=true;knopf.textContent='Wird gesendet …';
    fetch('/api/lead',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(d)})
    .then(function(a){return a.json().catch(function(){return{ok:a.ok};});})
    .then(function(r){
      if(!r||!r.ok)throw new Error((r&&r.fehler)||'');
      var ok=document.createElement('p');ok.className='an-danke';ok.setAttribute('role','status');ok.tabIndex=-1;
      ok.textContent='Danke, Ihre Nachricht ist da. Wir melden uns bei Ihnen.';
      form.replaceWith(ok);ok.focus();
    })
    .catch(function(x){
      knopf.disabled=false;knopf.textContent='Nachricht senden';
      fehler.textContent=x&&x.message&&x.name==='Error'&&x.message||'Das hat leider nicht geklappt. Rufen Sie uns gern an: +49 221 29294420.';
    });
  });
})();
