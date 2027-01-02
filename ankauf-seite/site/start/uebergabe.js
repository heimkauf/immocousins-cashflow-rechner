/* Rechner auf /mehrfamilienhaus-verkaufen-kaution/. Rechnet nur im Browser, sendet nichts. */
(function(){
  'use strict';
  var f=document.getElementById('uebergabeRechner');if(!f)return;
  var el=function(id){return document.getElementById(id);};
  /* Beträge in Cent. Punkt trennt Tausender, Komma Dezimalstellen. "22.5" gilt als 22,5. */
  function cent(id){
    var t=el(id).value.replace(/[^\d.,]/g,'');
    t=/,/.test(t)?t.replace(/\./g,'').replace(',','.'):(/^\d+\.\d{1,2}$/.test(t)?t:t.replace(/\./g,''));
    return Math.round((parseFloat(t)||0)*100);
  }
  var geld=function(c){return (c/100).toLocaleString('de-DE',{minimumFractionDigits:2,maximumFractionDigits:2})+' €';};
  function rechne(){
    var d=/^(\d{4})-(\d{2})-(\d{2})$/.exec(el('uTag').value);
    if(!d){
      el('uWer').textContent='Bitte ein Datum wählen';
      ['uSumme','uTage','uEin','uAus'].forEach(function(id){el(id).textContent='–';});
      return;
    }
    var tage=new Date(Date.UTC(+d[1],+d[2],0)).getUTCDate(),kaeufer=tage-d[3]+1;
    var teil=function(c){return Math.round(c*kaeufer/tage);};
    var ein=teil(cent('uMiete'))+teil(cent('uVoraus')),aus=teil(cent('uKosten')),saldo=ein-aus;
    el('uWer').textContent=saldo>0?'Sie zahlen an den Käufer':saldo<0?'Der Käufer zahlt an Sie':'Niemand muss etwas ausgleichen';
    el('uSumme').textContent=geld(Math.abs(saldo));
    el('uTage').textContent=kaeufer+' von '+tage;
    el('uEin').textContent=geld(ein);
    el('uAus').textContent=geld(aus);
  }
  f.addEventListener('input',rechne);
  f.addEventListener('submit',function(e){e.preventDefault();});
  rechne();
})();
