# 아티팩트 '로또 추천 노트'의 index.html로 이 웹사이트를 다시 만든다
# 사용: python3 tools/build_site.py 아티팩트_index.html (저장소 맨 위 폴더에서)
import json,sys
t=open(sys.argv[1]).read()
def r(a,b):
  global t
  assert t.count(a)==1,(t.count(a),a[:60]);t=t.replace(a,b)
U='https://uooyopor-art.github.io/lotto/'
r('<style>\n@font-face',f'''<meta name="description" content="로또 통계로 성향별 번호를 추천하고, 추첨 통에서 직접 뽑아 보는 페이지"><meta name="robots" content="noindex"><meta name="theme-color" content="#ffd447">
<link rel="manifest" href="manifest.webmanifest"><link rel="icon" href="icon3-192.png"><link rel="apple-touch-icon" href="apple3-180.png"><meta name="apple-mobile-web-app-capable" content="yes"><meta name="mobile-web-app-capable" content="yes"><meta name="apple-mobile-web-app-title" content="로또 노트">
<meta property="og:title" content="로또 추천 노트"><meta property="og:description" content="공을 뽑아 이번 주 번호를 골라 보세요"><meta property="og:type" content="website"><meta property="og:url" content="{U}"><meta property="og:image" content="{U}og2.png">
<style>
@font-face''')
r('<h1 id="ttl">다음 회차 추천 번호</h1>','<div class="top"><h1 id="ttl">다음 회차 추천 번호</h1><button id="inst" aria-label="웹 앱 설치" hidden><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11m0 0 4-4m-4 4-4-4M5 20h14"/></svg>웹 앱 설치</button></div>')
# 도움말에 사이트에서만 필요한 안내 추가 (hpB)
r('<dt>토요일 밤에 뽑으면요?</dt>','<dt>뽑은 번호는 어디에 저장되나요?</dt><dd>지금 쓰는 기기에만 남아요. 다른 사람은 볼 수 없고, 인터넷 사용 기록을 지우면 함께 사라질 수 있어요.</dd><dt>웹 앱이 뭔가요?</dt><dd>이 사이트를 홈 화면에 아이콘으로 두고 바로 여는 거예요. 앱 스토어에서 받는 앱은 아니에요.</dd><dt>토요일 밤에 뽑으면요?</dt>')
r('<footer class="band">','''<style>.top h1{font-size:clamp(24px,8vw,32px)}.slots{gap:clamp(2px,1.6vw,8px)}.top{display:flex;justify-content:space-between;align-items:center;gap:10px}#inst{position:relative;flex:none;display:flex;align-items:center;gap:4px;min-height:30px;border:1px solid #241c0080;border-radius:15px;background:none;color:#241c00;padding:0 10px 0 7px;font-size:12px;white-space:nowrap}#inst[hidden]{display:none}#inst::after{content:"";position:absolute;inset:-8px}#inst svg{width:15px;height:15px;fill:none;stroke:currentColor;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
#how{border:0;border-radius:20px;padding:24px;width:min(400px,calc(100vw - 32px));background:var(--bg);color:var(--ink)}#how::backdrop{background:#000a}#how ol{list-style:none;padding:0;margin:16px 0 0}#how li{display:grid;grid-template-columns:44px minmax(0,1fr);gap:12px;align-items:center;padding:10px 0;border-top:1px solid var(--line)}#how svg{width:44px;height:44px;border-radius:12px;background:var(--soft);padding:9px;fill:none;stroke:currentColor;stroke-width:2;stroke-linecap:round;stroke-linejoin:round}#how .x{width:100%;margin-top:18px;border:0;border-radius:24px;background:#ffd447;color:#241c00;font-weight:600;min-height:48px}</style>
<dialog id="how"><h3 id="howT"></h3><ol id="howL"></ol><button class="x" id="howX">확인</button></dialog>
<footer class="band">''')
# 공개 사이트에는 시트 주소를 넣지 않고, 저작권 표시를 넣는다
import re
t,n=re.subn(r'<p id="sheet" hidden>.*?</p>','<p>© 2027 uooyopor. 허락 없이 복제하거나 다시 배포할 수 없어요.</p>',t);assert n==1
r("document.getElementById('sheet').hidden=false;","")
r('*{box-sizing:border-box;min-width:0;letter-spacing:-.011em}','*{box-sizing:border-box;min-width:0;letter-spacing:-.011em}body{-webkit-user-select:none;user-select:none;-webkit-touch-callout:none}')
r('</body></html>','''<script>
// 홈 화면에 앱으로 설치
{
const $=i=>document.getElementById(i),ua=navigator.userAgent,ios=/iPhone|iPad|iPod/.test(ua)||(/Macintosh/.test(ua)&&navigator.maxTouchPoints>1),kakao=/KAKAOTALK/i.test(ua),inapp=kakao||/Instagram|FBAN|FBAV|NAVER\\(|Line\\/|DaumApps/i.test(ua),phone=ios||/Android/.test(ua);
const P={share:'<path d="M12 15V3m0 0L8 7m4-4 4 4M6 11H5v10h14V11h-1"/>',add:'<rect x="4" y="4" width="16" height="16" rx="4"/><path d="M12 8v8m-4-4h8"/>',ok:'<path d="m5 13 5 5L20 7"/>',menu:'<path d="M12 5h.01M12 12h.01M12 19h.01" stroke-width="3.5"/>',open:'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>'};
const guide=(t,l)=>{$('howT').textContent=t;$('howL').innerHTML=l.map(([i,x])=>`<li><svg viewBox="0 0 24 24" aria-hidden="true">${P[i]}</svg><span>${x}</span></li>`).join('');$('how').showModal()};
const app=()=>matchMedia('(display-mode:standalone)').matches||navigator.standalone===true;
let ask=null;if(!app()&&phone)$('inst').hidden=false;
addEventListener('beforeinstallprompt',e=>{e.preventDefault();ask=e;if(!app())$('inst').hidden=false});
addEventListener('appinstalled',()=>{ask=null;$('inst').hidden=true});
$('howX').addEventListener('click',()=>$('how').close());
$('inst').addEventListener('click',async()=>{
  if(ask){const a=ask;ask=null;a.prompt();const c=await a.userChoice;if(c.outcome==='accepted')$('inst').hidden=true;return}
  if(kakao){location.href='kakaotalk://web/openExternal?url='+encodeURIComponent(location.href);guide('브라우저에서 열어 주세요',[['open',(ios?'사파리가':'크롬이')+' 열리면 거기서 웹 앱 설치 버튼을 다시 눌러 주세요.'],['menu','안 열리면 카카오톡 화면의 메뉴에서 다른 브라우저로 열기를 눌러 주세요.']]);return}
  if(inapp){guide('브라우저에서 열어 주세요',[['menu','이 화면의 메뉴를 눌러 주세요.'],['open',(ios?'사파리로':'크롬으로')+' 열기를 고른 뒤 웹 앱 설치 버튼을 다시 눌러 주세요.']]);return}
  if(ios){guide('웹 앱 설치하기',[['share','공유 버튼을 눌러 주세요. 안 보이면 점 세 개 메뉴 안에 있어요.'],['add','홈 화면에 추가를 눌러 주세요.'],['ok','오른쪽 위 추가를 누르면 끝나요.']]);return}
  guide('웹 앱 설치하기',[['menu','브라우저의 점 세 개 메뉴를 눌러 주세요.'],['add','홈 화면에 추가 또는 앱 설치를 눌러 주세요.'],['ok','설치를 누르면 끝나요. 이미 설치했다면 홈 화면에서 열어 주세요.']])});
// 글자 선택, 오른쪽 클릭, 끌어서 저장 막기 (복사 버튼은 그대로 쓸 수 있음)
for(const x of['contextmenu','dragstart','selectstart'])document.addEventListener(x,e=>{if(e.target.id!=='shI')e.preventDefault()});
if('serviceWorker'in navigator)navigator.serviceWorker.register('sw.js').catch(()=>{});
}
</script></body></html>''')
open('index.html','w').write(t)
json.dump({"name":"로또 추천 노트","short_name":"로또 노트","lang":"ko","id":"./","start_url":"./","scope":"./","display":"standalone","background_color":"#2f2f33","theme_color":"#ffd447","icons":[{"src":"icon3-192.png","sizes":"192x192","type":"image/png"},{"src":"icon3-512.png","sizes":"512x512","type":"image/png"},{"src":"mask3-512.png","sizes":"512x512","type":"image/png","purpose":"maskable"}]},open('manifest.webmanifest','w'),ensure_ascii=False,indent=1)
open('sw.js','w').write('''// 인터넷이 되면 항상 새 내용을, 안 되면 마지막으로 본 내용을 보여 준다
const C='lotto-1';
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil(caches.open(C).then(c=>c.addAll(['./','f/4Regular.woff2','f/6SemiBold.woff2','f/7Bold.woff2','f/Jua-num.woff2'])))});
self.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x.startsWith('lotto-')&&x!==C).map(x=>caches.delete(x)))).then(()=>self.clients.claim())));
self.addEventListener('fetch',e=>{const r=e.request;if(r.method!=='GET'||!r.url.startsWith(self.registration.scope))return;
e.respondWith(fetch(r,r.mode==='navigate'?{cache:'no-cache'}:{}).then(x=>{if(x.ok){const y=x.clone();e.waitUntil(caches.open(C).then(c=>c.put(r.mode==='navigate'?'./':r,y)))}return x}).catch(()=>caches.match(r.mode==='navigate'?'./':r)))});
''')
