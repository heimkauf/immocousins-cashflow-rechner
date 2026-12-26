/* Startseite: spielt das Köln-Video einmal ab, sobald es zu sehen ist. */
(function(){
  'use strict';
  var v=document.getElementById('heroVideo');
  if(!v||window.matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  v.addEventListener('playing',function(){v.classList.add('da');});
  var io=new IntersectionObserver(function(es){
    if(!es[0].isIntersecting)return;
    io.disconnect();
    var p=v.play();if(p&&p.catch)p.catch(function(){});
  },{threshold:.35});
  io.observe(document.getElementById('media'));
})();
