/* Rechner auf /mehrfamilienhaus-wert-berechnen/. Rechnet nur im Browser, sendet nichts. */
(function(){
  'use strict';
  var f=document.getElementById('wertRechner');if(!f)return;
  var el=function(id){return document.getElementById(id);};
  /* Deutsche Eingabe: Punkt trennt Tausender, Komma Dezimalstellen. "22.5" gilt als 22,5. */
  function zahl(id){
    var t=el(id).value.replace(/[^\d.,]/g,'');
    t=/,/.test(t)?t.replace(/\./g,'').replace(',','.'):(/^\d+\.\d{1,2}$/.test(t)?t:t.replace(/\./g,''));
    return parseFloat(t)||0;
  }
  var geld=function(n){return Math.round(n).toLocaleString('de-DE')+' €';};
  var prozent=function(n){return isFinite(n)?(n*100).toLocaleString('de-DE',{minimumFractionDigits:1,maximumFractionDigits:1})+' %':'–';};
  function rechne(){
    var miete=zahl('wMiete')+zahl('wLeer'),einsatz=miete*zahl('wFaktor'),wert=einsatz-zahl('wSan'),flaeche=zahl('wFlaeche');
    el('wWert').textContent=wert>0?geld(Math.round(wert/1000)*1000):'unter 0 €';
    el('wQm').textContent=wert>0&&flaeche>0?geld(wert/flaeche):'–';
    el('wBrutto').textContent=einsatz>0?prozent(miete/einsatz):'–';
    el('wNetto').textContent=einsatz>0?prozent((miete-zahl('wKosten'))/einsatz):'–';
  }
  f.addEventListener('input',rechne);
  f.addEventListener('submit',function(e){e.preventDefault();});
  f.addEventListener('focusout',function(e){
    if(e.target.id&&e.target.id!=='wFaktor')e.target.value=Math.round(zahl(e.target.id)).toLocaleString('de-DE');
  });
  ['wMiete','wLeer','wSan','wKosten','wFlaeche'].forEach(function(id){el(id).value=zahl(id).toLocaleString('de-DE');});
  rechne();
})();
