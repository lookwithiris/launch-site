logo = open('logo.svg').read().replace('<svg ', '<svg class="logo" ', 1)
FORM = "https://docs.google.com/forms/d/e/1FAIpQLSeACgSATHsnA8ZoNEELl4CePs1iUnZ9veS9UyoRTp67whT6MA"

def page(market):
    ca = market == "ca"
    title = "WithIris: opening early 2027"
    url = "https://lookwithiris.com/ca/" if ca else "https://lookwithiris.com/"
    foot = "A Canadian company. Your clinic's original files are stored in Canada." if ca else "&copy; 2027 WithIris"
    help_word = "Help centre" if ca else "Help center"
    country = "Canada" if ca else "United States"
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="WithIris reads what your clinic already produces, tells you what it's worth, and shows you what to do next. Opening early 2027.">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/img/touch.png">
<meta name="theme-color" content="#F9F6F5">
<meta property="og:type" content="website">
<meta property="og:site_name" content="WithIris">
<meta property="og:url" content="{url}">
<meta property="og:title" content="See how your clinic is really doing.">
<meta property="og:description" content="WithIris reads what your clinic already produces, tells you what it's worth, and shows you what to do next. Opening early 2027.">
<meta property="og:image" content="https://lookwithiris.com/img/share.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="WithIris: see how your clinic is really doing">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Lora:wght@500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>
:root{{--page:#F9F6F5;--ink:#231A29;--aub:#2A1A2E;--violet:#5B3FA6;--tint:#ECE7EF;--lilac:#C9B3DA;--muted:#6B5F73;--green:#1B5E41;--card:#FFFFFF}}
*{{box-sizing:border-box}}
body{{margin:0;background:var(--page);color:var(--ink);font-family:Poppins,system-ui,sans-serif;line-height:1.6;min-height:100vh;display:flex;flex-direction:column;overflow-x:hidden}}
a{{color:var(--violet)}}
.rise{{opacity:0;transform:translateY(14px);animation:rise .7s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:calc(var(--i,0)*110ms)}}
@keyframes rise{{to{{opacity:1;transform:none}}}}
:focus-visible{{outline:2px solid var(--violet);outline-offset:3px}}
@media (prefers-reduced-motion:reduce){{*,*::before,*::after{{animation:none!important;transition:none!important}}.rise{{opacity:1;transform:none}}}}
</style>
</head>
<body>
<style>
header{{padding:26px 6vw;display:flex;justify-content:space-between;align-items:center;gap:16px}}
.logo{{height:30px;width:auto;display:block}}
.signin{{font-size:14px;font-weight:500;text-decoration:none;color:var(--aub);border:1px solid var(--lilac);padding:8px 16px;border-radius:999px;white-space:nowrap;transition:background .2s}}
.signin:hover{{background:var(--tint)}}
</style>
<header>
{logo}
<a class="signin" href="https://app.lookwithiris.com">Client sign in</a>
</header>
<style>
main{{flex:1;display:grid;grid-template-columns:minmax(0,1.05fr) minmax(0,.95fr);gap:56px;align-items:center;padding:16px 6vw 56px;max-width:1320px;width:100%;margin:0 auto}}
.tag{{display:inline-flex;align-items:center;gap:8px;font-size:13px;font-weight:500;color:var(--violet);background:var(--tint);padding:5px 12px;border-radius:999px;margin-bottom:20px}}
.tag i{{width:7px;height:7px;border-radius:50%;background:var(--violet);animation:pulse 2.4s ease-out 3}}
@keyframes pulse{{0%{{box-shadow:0 0 0 0 rgba(91,63,166,.45)}}100%{{box-shadow:0 0 0 9px rgba(91,63,166,0)}}}}
h1{{font-family:Lora,Georgia,serif;font-weight:500;font-size:clamp(34px,5vw,56px);line-height:1.1;margin:0 0 18px;color:var(--aub);text-wrap:balance}}
h1 em{{font-style:normal;background:linear-gradient(transparent 62%,var(--lilac) 62%);background-size:0 100%;background-repeat:no-repeat;animation:mark .9s .9s ease-out forwards}}
@keyframes mark{{to{{background-size:100% 100%}}}}
.lead{{font-size:clamp(16px,1.5vw,18px);color:var(--muted);max-width:54ch;margin:0 0 24px}}
ul.pts{{list-style:none;padding:0;margin:0 0 28px;display:grid;gap:10px}}
ul.pts li{{padding-left:22px;position:relative;font-size:15px}}
ul.pts li::before{{content:"";position:absolute;left:0;top:.62em;width:8px;height:8px;border-radius:50%;background:var(--lilac)}}
</style>
<main>
<section>
<span class="tag rise" style="--i:0"><i></i>Opening early 2027</span>
<h1 class="rise" style="--i:1">See how your clinic is <em>really</em> doing.</h1>
<p class="lead rise" style="--i:2">WithIris reads what your clinic already produces, tells you what it's worth, and shows you what to do next. Sales, rebooking, team hours, equipment and profit, without building a spreadsheet.</p>
<ul class="pts">
<li class="rise" style="--i:3">Built by medical aesthetics industry veterans who have run clinics and the finance behind them.</li>
<li class="rise" style="--i:4">Brings your bookings and your books together, then everything else your business has: leases and contracts, marketing, and the other systems you rely on.</li>
<li class="rise" style="--i:5">Patient names and contact details never reach the dashboards.</li>
</ul>
<style>
form{{background:var(--card);border:1px solid var(--tint);border-radius:16px;padding:18px;max-width:520px}}
form h2{{font-size:16px;font-weight:600;margin:0 0 4px;color:var(--aub)}}
form p{{font-size:13px;color:var(--muted);margin:0 0 12px}}
.row{{display:grid;grid-template-columns:1fr 1fr;gap:10px}}
label{{font-size:12px;font-weight:500;color:var(--muted);display:block}}
input{{width:100%;margin-top:4px;font:inherit;font-size:15px;padding:10px 12px;border:1px solid var(--lilac);border-radius:10px;background:#fff;color:var(--ink)}}
button{{margin-top:12px;width:100%;font:inherit;font-weight:600;font-size:15px;color:#fff;background:var(--violet);border:0;border-radius:999px;padding:12px 18px;cursor:pointer;transition:transform .15s,background .2s}}
button:hover{{background:#4a3190;transform:translateY(-1px)}}
button:active{{transform:none}}
#msg{{font-size:14px;margin:10px 0 0;min-height:1.4em}}
#msg.ok{{color:var(--green);font-weight:500}}
#msg.bad{{color:#8A2B2B}}
@media (max-width:520px){{.row{{grid-template-columns:1fr}}}}
</style>
<form id="list" class="rise" style="--i:6" novalidate>
<h2>Be first to know when we open</h2>
<p>One email when we open. Nothing else, and we never share your details.</p>
<div class="row">
<label for="email">Email<input id="email" name="email" type="email" autocomplete="email" required placeholder="you@yourclinic.com"></label>
<label for="clinic">Clinic name<input id="clinic" name="clinic" type="text" autocomplete="organization" placeholder="Optional"></label>
</div>
<button type="submit">Add me to the list</button>
<p id="msg" role="status" aria-live="polite"></p>
</form>
</section>
<style>
.sheet{{background:var(--card);border:1px solid var(--tint);border-radius:20px;padding:26px 26px 20px;box-shadow:10px 10px 0 var(--tint),0 30px 60px -30px rgba(42,26,46,.35)}}
.sheet h2{{font-family:Lora,Georgia,serif;font-weight:500;font-size:22px;margin:0;color:var(--aub)}}
.sheet .sub{{font-size:13px;color:var(--muted);margin:2px 0 16px}}
.item{{border-top:1px solid var(--tint);padding:14px 0;opacity:0;transform:translateX(18px);transition:opacity .6s,transform .6s cubic-bezier(.2,.7,.2,1)}}
.item.in{{opacity:1;transform:none}}
.item .top{{display:flex;justify-content:space-between;align-items:baseline;gap:12px}}
.item .what{{font-weight:500;font-size:15px}}
.item .num{{font-weight:600;font-size:22px;color:var(--aub);font-variant-numeric:tabular-nums;white-space:nowrap}}
.item .why{{font-size:13px;color:var(--muted);margin:2px 0 0}}
.bar{{height:8px;border-radius:99px;background:var(--tint);margin-top:10px;overflow:hidden}}
.bar b{{display:block;height:100%;width:0;border-radius:99px;background:var(--violet);transition:width 1.6s cubic-bezier(.2,.7,.2,1)}}
.marks{{display:flex;flex-wrap:wrap;gap:3px 9px;margin-top:10px}}
.marks span{{display:flex;gap:3px}}
.marks u{{width:3px;height:14px;border-radius:2px;background:var(--lilac);opacity:0;transition:opacity .25s,background .25s}}
.marks u.on{{opacity:1;background:var(--violet)}}
.marks u.booked{{opacity:1;background:transparent;outline:1.5px solid var(--violet);outline-offset:-1.5px}}
.marks u.open{{opacity:1}}
.note{{font-size:12px;color:var(--muted);margin:12px 0 0;border-top:1px solid var(--tint);padding-top:12px}}
@media (max-width:900px){{main{{grid-template-columns:1fr;gap:36px}}.sheet{{box-shadow:6px 6px 0 var(--tint)}}}}
</style>
<aside class="sheet rise" style="--i:3" aria-label="Sample Monday list">
<h2>Monday with Iris</h2>
<p class="sub">Three things worth your attention this week</p>
<div class="item" id="i1">
<div class="top"><span class="what">Your laser is short of its lease</span><span class="num" id="n1">$3,000</span></div>
<p class="why" id="w1">24 of the 30 visits it needs this month. Four more are booked, so you need two.</p>
<div class="bar"><b id="b1"></b></div>
<div class="marks" id="m1" aria-hidden="true"></div>
</div>
<div class="item" id="i2">
<div class="top"><span class="what">Missed visits nobody rebooked</span><span class="num" id="n2">$0</span></div>
<p class="why">38 patients cancelled or didn't show last month and have nothing booked.</p>
</div>
<div class="item" id="i3">
<div class="top"><span class="what">Cash on hand covers</span><span class="num" id="n3">0 weeks</span></div>
<p class="why">$84,000 in the bank against about $12,000 going out each week.</p>
</div>
<p class="note">Sample clinic with made-up numbers. Yours come from your own systems.</p>
</aside>
</main>
<style>
footer{{padding:20px 6vw;border-top:1px solid var(--tint);font-size:13px;color:var(--muted);display:flex;flex-wrap:wrap;gap:8px 22px;justify-content:space-between}}
footer a{{color:var(--muted)}}
</style>
<footer>
<span>{foot}</span>
<span><a href="https://withiris.helpscoutdocs.com">{help_word}</a> · <a href="mailto:support@lookwithiris.com">support@lookwithiris.com</a></span>
</footer>
<script>
(function(){{
var still = matchMedia('(prefers-reduced-motion: reduce)').matches;
var $ = function(i){{return document.getElementById(i)}};
function money(v){{return '$' + Math.round(v).toLocaleString('en-US')}}
function count(el, from, to, ms, fmt){{
  if(still){{el.textContent = fmt(to);return}}
  var t0 = null;
  function step(t){{if(t0===null)t0=t;var p=Math.min((t-t0)/ms,1);var e=1-Math.pow(1-p,3);el.textContent=fmt(from+(to-from)*e);if(p<1)requestAnimationFrame(step)}}
  requestAnimationFrame(step);
}}
var m = $('m1');
for(var g=0;g<6;g++){{var s=document.createElement('span');for(var k=0;k<5;k++){{s.appendChild(document.createElement('u'))}}m.appendChild(s)}}
var marks = m.querySelectorAll('u');
function lightMarks(){{
  marks.forEach(function(u,i){{
    var cls = i<24 ? 'on' : (i<28 ? 'booked' : 'open');
    if(still){{u.className=cls;return}}
    setTimeout(function(){{u.className=cls}}, 40*i);
  }});
}}
function show(){{
  var d = still ? 0 : 1;
  setTimeout(function(){{ $('i1').classList.add('in'); $('b1').style.width='80%'; count($('n1'),3000,600,1600,function(v){{return money(v)+' short'}}); lightMarks(); }}, 500*d);
  setTimeout(function(){{ $('i2').classList.add('in'); count($('n2'),0,19000,1300,money); }}, 1700*d);
  setTimeout(function(){{ $('i3').classList.add('in'); count($('n3'),0,7,900,function(v){{return Math.round(v)+' weeks'}}); }}, 2700*d);
}}
if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',show);else show();

var FORM = '{FORM}';
var f = $('list'), msg = $('msg');
f.addEventListener('submit', function(e){{
  e.preventDefault();
  var email = $('email').value.trim(), clinic = $('clinic').value.trim();
  if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(email)){{msg.className='bad';msg.textContent='Please enter a valid email address.';$('email').focus();return}}
  var body = new URLSearchParams();
  body.append('entry.1882679052', email);
  body.append('entry.64721861', clinic);
  body.append('entry.1743636006', '{country}');
  msg.className='';msg.textContent='Adding you...';
  fetch(FORM + '/formResponse', {{method:'POST', mode:'no-cors', body:body}}).then(function(){{
    f.reset();msg.className='ok';msg.textContent="You're on the list. We'll email you when we open.";
  }}).catch(function(){{
    msg.className='bad';
    msg.innerHTML = 'That did not go through from this page. <a href="' + FORM + '/viewform" target="_blank" rel="noopener">Open the sign-up form</a> instead.';
  }});
}});
}})();
</script>
</body>
</html>
'''
import os
os.makedirs('public/ca',exist_ok=True); open('public/ca/index.html','w').write(page('ca'))
open('public/index.html','w').write(page('us'))
us = open('public/index.html').read(); assert 'Canad' not in us and 'Toronto' not in us and 'centre' not in us
print('ok', len(us))
