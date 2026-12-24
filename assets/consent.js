(function(){try{if(localStorage.getItem('dupaven-consent'))return;}catch(e){return;}
var b=document.createElement('div');b.className='consent-banner';b.setAttribute('role','dialog');b.setAttribute('aria-label','Cookie choices');
b.innerHTML='<p><strong>Cookie choices.</strong> DUPAVEN uses Google Analytics only if you accept. No advertising cookies are set by DUPAVEN. See our <a href="/privacy">privacy policy</a>.</p><div class="consent-actions"><button type="button" id="consent-reject">Reject analytics</button><button type="button" id="consent-accept">Accept analytics</button></div>';
document.body.appendChild(b);
function choose(v){try{localStorage.setItem('dupaven-consent',v);}catch(e){}
if(window.gtag){gtag('consent','update',{'analytics_storage':v==='granted'?'granted':'denied','ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied'});}
b.remove();}
document.getElementById('consent-accept').addEventListener('click',function(){choose('granted');});
document.getElementById('consent-reject').addEventListener('click',function(){choose('denied');});
})();
