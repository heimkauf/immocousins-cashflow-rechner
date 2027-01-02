/* Investor-Brief: eintragen, bestätigen, abmelden. Sendet an /api/brief (Pages-Projekt immocousins-rechner). */
(function(){
  'use strict';
  function senden(daten){
    return fetch('/api/brief',{method:'POST',headers:{'content-type':'application/json'},body:JSON.stringify(daten)})
      .then(function(r){return r.json().catch(function(){return{};}).then(function(d){if(!r.ok||!d.ok)throw new Error(d.fehler||'');return d;});});
  }
  var FEHLER='Das hat nicht geklappt. Bitte versuchen Sie es später noch einmal.';

  document.querySelectorAll('.brief-form').forEach(function(f){
    var antwort=f.querySelector('.brief-antwort'),knopf=f.querySelector('button'),text=knopf.textContent;
    function sage(t,schlecht){antwort.textContent=t;antwort.classList.toggle('schlecht',!!schlecht);}
    f.addEventListener('submit',function(e){
      e.preventDefault();
      var mail=f.elements.email.value.trim();
      if(!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(mail)){sage('Bitte geben Sie eine gültige E-Mail-Adresse ein.',true);f.elements.email.focus();return;}
      knopf.disabled=true;knopf.textContent='Wird gesendet …';sage('');
      senden({aktion:'eintragen',email:mail,seite:location.pathname,website:f.elements.website.value})
        .then(function(){f.querySelector('.brief-zeile').hidden=true;f.querySelector('label').hidden=true;f.querySelector('.brief-klein').hidden=true;
          sage('Fast geschafft: Bitte öffnen Sie die E-Mail, die wir Ihnen gerade geschickt haben, und bestätigen Sie den Link. Schauen Sie auch im Spam-Ordner nach.');})
        .catch(function(x){sage(x.message||FEHLER,true);knopf.disabled=false;knopf.textContent=text;});
    });
  });

  /* Zielseite der Links aus den E-Mails. Der Schlüssel steht hinter #, damit er in keinem Protokoll landet.
     Erst der Klick auf den Knopf zählt, denn manche Mailprogramme öffnen Links von selbst. */
  var knopf=document.getElementById('eKnopf');
  if(knopf){
    var m=/^#(ja|ab)=([0-9a-f]{64})$/.exec(location.hash),text=document.getElementById('eText');
    if(!m)return;
    var ab=m[1]==='ab';
    text.textContent=ab?'Möchten Sie den Investor-Brief nicht mehr bekommen? Ein Klick genügt.':'Ein Klick fehlt noch, dann bekommen Sie den Investor-Brief.';
    knopf.textContent=ab?'Jetzt abmelden':'Eintragung bestätigen';knopf.hidden=false;
    knopf.addEventListener('click',function(){
      knopf.disabled=true;
      senden({aktion:ab?'abmelden':'bestaetigen',schluessel:m[2]}).then(function(){
        knopf.hidden=true;history.replaceState(null,'',location.pathname);
        text.textContent=ab?'Sie sind abgemeldet. Es kommen keine weiteren Briefe.':'Willkommen! Sie sind eingetragen. Der nächste Investor-Brief kommt automatisch.';
      }).catch(function(x){knopf.disabled=false;text.textContent=x.message||FEHLER;});
    });
  }
})();
