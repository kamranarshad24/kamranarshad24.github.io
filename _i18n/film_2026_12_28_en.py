"""28 Dec 2026, English side: the 3:28 film on the home page (replaces the 1:09 intro), watched-share tracking,
Facebook/Instagram/YouTube links next to every LinkedIn link, privacy text. Run once, then film_2026_12_28_tr.py."""
import os, re, urllib.parse
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rd(f): return open(os.path.join(ROOT, f), encoding="utf-8", newline="").read()
def wr(f, s): open(os.path.join(ROOT, f), "w", encoding="utf-8", newline="").write(s)
def rep(s, a, b, n=1):
    assert s.count(a) == n, (s.count(a), a[:90]); return s.replace(a, b)

SOC = [("fb", "Facebook", "https://www.facebook.com/marketingkamranofficial", "facebook.com/marketingkamranofficial"),
       ("ig", "Instagram", "https://www.instagram.com/marketingkamranofficial/", "instagram.com/marketingkamranofficial"),
       ("yt", "YouTube", "https://www.youtube.com/@MarketingKamran", "youtube.com/@MarketingKamran")]
LI = "https://linkedin.com/in/kamran-arshad24"
V = "<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24'>%s</svg>"
ICON = {
 "li": "<path d='M20.45 20.45h-3.55v-5.57c0-1.33-.03-3.04-1.85-3.04-1.86 0-2.14 1.45-2.14 2.94v5.67H9.35V9h3.41v1.56h.05c.48-.9 1.64-1.85 3.37-1.85 3.6 0 4.27 2.37 4.27 5.46v6.28zM5.34 7.43a2.06 2.06 0 1 1 0-4.13 2.06 2.06 0 0 1 0 4.13zm1.78 13.02H3.55V9h3.57v11.45zM22.22 0H1.77C.79 0 0 .77 0 1.73v20.54C0 23.23.79 24 1.77 24h20.45c.98 0 1.78-.77 1.78-1.73V1.73C24 .77 23.2 0 22.22 0z'/>",
 "fb": "<path d='M24 12.07C24 5.45 18.63.07 12 .07S0 5.45 0 12.07c0 5.99 4.39 10.96 10.13 11.86v-8.39H7.08v-3.47h3.05V9.43c0-3.01 1.79-4.67 4.53-4.67 1.31 0 2.69.24 2.69.24v2.95h-1.52c-1.49 0-1.96.93-1.96 1.87v2.25h3.33l-.53 3.47h-2.8v8.39C19.61 23.03 24 18.06 24 12.07z'/>",
 "ig": "<path fill-rule='evenodd' d='M7 0h10a7 7 0 0 1 7 7v10a7 7 0 0 1-7 7H7a7 7 0 0 1-7-7V7a7 7 0 0 1 7-7zm0 2.4A4.6 4.6 0 0 0 2.4 7v10A4.6 4.6 0 0 0 7 21.6h10a4.6 4.6 0 0 0 4.6-4.6V7A4.6 4.6 0 0 0 17 2.4H7zm5 3.5a6.1 6.1 0 1 1 0 12.2 6.1 6.1 0 0 1 0-12.2zm0 2.4a3.7 3.7 0 1 0 0 7.4 3.7 3.7 0 0 0 0-7.4zm6.4-4.1a1.45 1.45 0 1 1 0 2.9 1.45 1.45 0 0 1 0-2.9z'/>",
 "yt": "<path d='M23.5 6.19a3.02 3.02 0 0 0-2.12-2.14C19.5 3.55 12 3.55 12 3.55s-7.5 0-9.38.5A3.02 3.02 0 0 0 .5 6.19C0 8.07 0 12 0 12s0 3.93.5 5.81a3.02 3.02 0 0 0 2.12 2.14c1.87.5 9.38.5 9.38.5s7.5 0 9.38-.5a3.02 3.02 0 0 0 2.12-2.14C24 15.93 24 12 24 12s0-3.93-.5-5.81zM9.55 15.57V8.43L15.82 12l-6.27 3.57z'/>"}
def uri(k): return 'url("data:image/svg+xml,%s")' % urllib.parse.quote(V % ICON[k], safe=" ='/:;,.()-")
CSS = ('<style id="soc-css">.soc::before{content:"";flex:0 0 auto;width:16px;height:16px;background:currentColor;-webkit-mask:var(--i) center/contain no-repeat;mask:var(--i) center/contain no-repeat}'
       + "".join(".soc-%s{--i:%s}" % (k, uri(k)) for k in ("li", "fb", "ig", "yt"))
       + '.hero-contactline .soc{display:inline-flex;align-items:center;justify-content:center;width:36px;height:36px;margin:0 -9px}.hero-contactline .soc::before{width:18px;height:18px}</style>\n')
def row(k, href, text): return '<a class="soc soc-%s" href="%s" target="_blank" rel="noopener">%s</a>' % (k, href, text)
def icon(k, name, href): return '<a class="soc soc-%s" href="%s" target="_blank" rel="noopener" aria-label="%s"></a>' % (k, href, name)

# ---- 1. social links wherever LinkedIn is linked
OLD_ROW = '<a href="%s" target="_blank" rel="noopener">in&nbsp;&nbsp;linkedin.com/in/kamran-arshad24</a>' % LI
for f in ("index.html", "privacy-policy.html", "website-design-for-small-businesses.html"):
    s = rd(f); assert OLD_ROW in s, f
    s = re.sub(r"\n([ \t]*)" + re.escape(OLD_ROW), lambda m: "\n" + ("\n" + m.group(1)).join(
        [m.group(1) + row("li", LI, "linkedin.com/in/kamran-arshad24")] + [row(k, h, t) for k, _, h, t in SOC]), s)
    assert OLD_ROW not in s, f
    s = rep(s, "</head>", CSS + "</head>"); wr(f, s)
n = 0
for f in sorted(os.listdir(ROOT)):
    if f.endswith(".html") and f != "index.html":
        s = rd(f); a = '<a href="%s" target="_blank">LinkedIn ↗</a>' % LI
        if a in s:
            s = rep(s, a, a + "".join('\n      <a href="%s" target="_blank" rel="noopener">%s ↗</a>' % (h, name) for _, name, h, _ in SOC)); wr(f, s); n += 1
print("case study footers:", n)

s = rd("index.html")
s = rep(s, '<a href="%s" target="_blank" rel="noopener">LinkedIn ↗</a>' % LI,
        "\n          ".join([icon("li", "LinkedIn", LI)] + [icon(k, name, h) for k, name, h, _ in SOC]))
s = rep(s, '    "https://www.linkedin.com/in/kamran-arshad24",\n', '    "https://www.linkedin.com/in/kamran-arshad24",\n' + "".join('    "%s",\n' % h for _, _, h, _ in SOC), 2)

# ---- 2. the film: hero link, section under the stats band, end card
s = rep(s, 'class="btn btn-primary btn-lg">Get Your Free Audit →</a>\n        </div>\n        <p class="hero-alt">',
        'class="btn btn-primary btn-lg">Get Your Free Audit →</a>\n          <a href="#intro-video" class="hero-film" id="hero-film">Watch the 3½-minute film</a>\n        </div>\n        <p class="hero-alt">')
a, b = s.index("<!-- INTRO VIDEO -->"), s.index("<!-- SITE SCANNER -->"); s = s[:a] + s[b:]
FILM = '''<!-- FILM (3:28). Tracking: script "Film" near the end of the page -->
<section class="intro-video" id="intro-video" aria-labelledby="intro-video-title">
  <div class="container">
    <div class="section-head fade-up">
      <span class="kicker">The 3½-minute film</span>
      <h2 id="intro-video-title">Facebook said about 100 orders. The shop had 70 at most.</h2>
      <p>How I find out which ad results are real, shown on my own shop and on real client accounts.</p>
    </div>
    <div class="video-card fade-up" id="intro-video-card">
      <video id="intro-video-player"
             preload="none"
             playsinline
             poster="media/kamran-film-poster.jpg"
             data-film="Marketing Kamran film (3:28)"
             aria-label="Film: how Kamran Arshad checks which ad results are real">
        <source src="media/kamran-film-720.mp4" type="video/mp4" media="(max-width: 820px)">
        <source src="media/kamran-film-1080.mp4" type="video/mp4">
        Your browser does not support HTML5 video.
      </video>
      <button type="button" class="video-play" id="intro-video-play" aria-label="Play the film (3 minutes 28 seconds, with sound)">
        <span class="pill"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 4l15 8-15 8z"/></svg><span class="lbl">Play · 3:28 · sound on</span></span>
      </button>
      <div class="film-end" id="film-end" hidden>
        <p class="fe-t">How many of your results are real?</p>
        <a href="#contact" class="btn btn-primary" id="film-book">Book your free 15-minute audit →</a>
        <button type="button" class="fe-again" id="film-again">Watch again</button>
      </div>
    </div>
    <p class="video-caption">Want the same check on your ads? <a href="#contact" id="film-caption-book">Book your free 15-minute audit</a></p>
  </div>
</section>

'''
s = rep(s, "\n\n\n\n<!-- CASE STUDIES -->", "\n\n" + FILM + "<!-- CASE STUDIES -->")

# ---- 3. styles
a, b = s.index("/* ---------- INTRO VIDEO ---------- */"), s.index("/* ---------- SITE SCANNER ---------- */")
s = s[:a] + '''/* ---------- FILM ---------- */
.intro-video { padding: 72px 0 80px; }
.intro-video .section-head { margin: 0 auto 32px; text-align: center; }
.intro-video .kicker { justify-content: center; }
.video-card {
  position: relative;
  max-width: 960px;
  margin: 0 auto;
  border-radius: var(--r);
  overflow: hidden;
  background: var(--navy);
  border: 1px solid var(--line-strong);
  box-shadow: 0 30px 70px -30px rgba(8,26,54,.45);
  aspect-ratio: 16 / 9;
}
.video-card video { display: block; width: 100%; height: 100%; object-fit: cover; background: var(--navy); }
.video-play { position: absolute; inset: 0; border: 0; padding: 0; cursor: pointer; background: none; color: #fff; font-family: inherit; }
.video-play .pill {
  position: absolute; left: 5%; bottom: 6%;
  display: inline-flex; align-items: center; gap: 10px;
  padding: 15px 26px 15px 22px; border-radius: 999px;
  background: var(--blue); font-size: 17px; font-weight: 700; line-height: 1;
  box-shadow: 0 0 0 7px rgba(255,255,255,.16);
  transition: transform var(--t), box-shadow var(--t);
}
.video-play .pill svg { width: 20px; height: 20px; fill: #fff; flex: 0 0 auto; }
.video-play:hover .pill, .video-play:focus-visible .pill { transform: scale(1.04); box-shadow: 0 0 0 11px rgba(255,255,255,.2); }
.video-play:focus-visible { outline: 3px solid #4D9BF5; outline-offset: -3px; }
.video-card.playing .video-play { display: none; }
.film-end {
  position: absolute; inset: 0; padding: 16px;
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 18px;
  background: rgba(8,26,54,.93); text-align: center;
}
.film-end[hidden] { display: none; }
.film-end .fe-t { margin: 0; color: #fff; font-family: var(--display); font-size: clamp(19px, 3.4vw, 34px); font-weight: 700; line-height: 1.15; }
.film-end .fe-again { border: 0; background: none; padding: 8px 12px; color: #BFD3EE; font: inherit; font-size: 15px; text-decoration: underline; text-underline-offset: 3px; cursor: pointer; }
.film-end .fe-again:hover { color: #fff; }
.video-caption { text-align: center; margin-top: 18px; color: var(--muted); }
.video-caption a { color: var(--ink); font-weight: 600; text-decoration: underline; text-underline-offset: 3px; }
.hero-film { display: inline-flex; align-items: center; gap: 9px; min-height: 44px; color: var(--ink); font-weight: 600; text-decoration: none; }
.hero-film::before { content: ""; border-left: 12px solid var(--blue); border-top: 7.5px solid transparent; border-bottom: 7.5px solid transparent; }
.hero-film:hover { color: var(--blue); }
@media (max-width: 640px) {
  .intro-video { padding: 52px 0 56px; }
  .video-play .pill { bottom: 4.5%; padding: 10px 16px 10px 13px; font-size: 13.5px; gap: 7px; box-shadow: 0 0 0 4px rgba(255,255,255,.16); }
  .video-play .pill svg { width: 15px; height: 15px; }
  .film-end { gap: 8px; }
  .film-end .btn { padding: 11px 16px; font-size: 14px; }
  .film-end .fe-again { padding: 4px 10px; font-size: 14px; }
}

''' + s[b:]

# ---- 4. structured data
a = s.index('{\n  "@context": "https://schema.org",\n  "@type": "VideoObject"'); b = s.index("</script>", a)
s = s[:a] + '''{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "How many of your ad results are real? Google and Facebook ads, checked",
  "description": "Kamran Arshad shows how he checks which ad results are real: his own shop, where the ads reported 1,092 orders and 523 were delivered and paid for, and a carpet cleaner in Slough with 59 completed and paid jobs.",
  "thumbnailUrl": "https://marketingkamran.com/media/kamran-film-poster.jpg",
  "contentUrl": "https://marketingkamran.com/media/kamran-film-1080.mp4",
  "uploadDate": "2026-12-28T20:00:00+05:00",
  "duration": "PT3M28S",
  "embedUrl": "https://www.youtube.com/embed/blq31cD5BdY",
  "sameAs": "https://www.youtube.com/watch?v=blq31cD5BdY"
}
''' + s[b:]

# ---- 5. player and tracking
a = s.index("<!-- Intro video: click-to-play"); b = s.index("</script>", a) + len("</script>")
s = s[:a] + '''<!-- Film: click-to-play, end card, and tracking through dataLayer (GTM tag "GA4 - Video Engagement").
     The percentage is the share of the film really played: skipping ahead does not count, replays count once. -->
<script>
(function(){
  function id(x){ return document.getElementById(x); }
  var v = id('intro-video-player'), btn = id('intro-video-play'), card = id('intro-video-card'), end = id('film-end');
  if (!v || !btn) return;
  var STEPS = [10, 25, 50, 75, 90], sent = {}, started = false, completed = false, top = 0;
  window.dataLayer = window.dataLayer || [];

  function push(evt, pct){
    window.dataLayer.push({
      event: evt,
      video_provider: 'html5',
      video_title: v.getAttribute('data-film'),
      video_url: v.currentSrc,
      video_duration: isFinite(v.duration) ? Math.round(v.duration) : 0,
      video_current_time: Math.round(v.currentTime || 0),
      video_percent: pct
    });
  }
  function watched(){
    if (!v.duration || !isFinite(v.duration)) return 0;
    for (var i = 0, t = 0; i < v.played.length; i++) t += v.played.end(i) - v.played.start(i);
    return Math.min(100, t / v.duration * 100);
  }
  function measure(){
    var pct = watched();
    if (pct <= top) return;
    top = pct;
    window.kaFilm = Math.round(pct); // form-guard.js adds it to an enquiry sent from this page; not stored anywhere
    STEPS.forEach(function(m){ if (pct >= m && !sent[m]) { sent[m] = true; push('video_progress', m); } });
    if (pct >= 97 && !completed) { completed = true; push('video_complete', 100); }
  }
  function play(){
    end.hidden = true;
    v.controls = true;
    card.classList.add('playing');
    var p = v.play();
    if (p && p.catch) p.catch(function(){});
  }
  function book(e){ e.preventDefault(); v.pause(); openModal(); }

  btn.addEventListener('click', play);
  id('hero-film').addEventListener('click', function(e){
    e.preventDefault();
    var calm = window.matchMedia && matchMedia('(prefers-reduced-motion: reduce)').matches;
    card.scrollIntoView({ behavior: calm ? 'auto' : 'smooth', block: 'center' });
    play();
    v.focus({ preventScroll: true });
  });
  id('film-book').addEventListener('click', book);
  id('film-caption-book').addEventListener('click', book);
  id('film-again').addEventListener('click', function(){ v.currentTime = 0; play(); v.focus({ preventScroll: true }); });
  v.addEventListener('play', function(){ card.classList.add('playing'); v.controls = true; end.hidden = true; });
  v.addEventListener('playing', function(){ if (!started) { started = true; push('video_start', 0); } });
  v.addEventListener('timeupdate', measure);
  v.addEventListener('pause', measure);
  v.addEventListener('ended', function(){
    measure();
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen();
    else if (v.webkitDisplayingFullscreen && v.webkitExitFullscreen) v.webkitExitFullscreen();
    v.controls = false;
    end.hidden = false;
  });
})();
</script>''' + s[b:]
wr("index.html", s)

# ---- 6. watched share travels with the enquiry
s = rd("form-guard.js")
s = rep(s, "    h.value = (now - (f._kaT || loaded)) + ',' + (now - loaded);\n", """    h.value = (now - (f._kaT || loaded)) + ',' + (now - loaded);
    if (window.kaFilm) { // share of the home page film this visitor played before writing (see index.html)
      var w = f.querySelector('input[name="film"]');
      if (!w) { w = document.createElement('input'); w.type = 'hidden'; w.name = 'film'; f.appendChild(w); }
      w.value = window.kaFilm;
    }
"""); wr("form-guard.js", s)

# ---- 7. privacy
s = rd("privacy-policy.html")
s = rep(s, "Last updated: 15 June 2026", "Last updated: 28 December 2026")
a = "This is gathered through cookies and analytics tools (see sections below).</p>"
s = rep(s, a, a + "\n          <p>If you play the film on the home page, I also measure how much of it was played. If you then send the form from that page, that percentage is added to your enquiry, so I know what you have already seen.</p>")
s = rep(s, "which can load tools such as Google Analytics (GA4) and advertising pixels. These help me understand traffic and measure performance.",
        "which can load tools such as Google Analytics (GA4), Microsoft Clarity and advertising pixels. These help me understand traffic, measure performance and, if you allow advertising cookies, may be used to show you my ads later, for example because you watched the film. You can change your choice at any time through Cookie Settings at the bottom of the home page.")
a = """See <a href="https://policies.google.com/privacy" target="_blank" rel="noopener">Google's Privacy Policy</a>.</li>\n"""
i = s.index(a) + len(a)
s = s[:i] + """            <li><strong>Microsoft Clarity</strong>: shows how pages are used, through anonymised session replays and heatmaps. See <a href="https://privacy.microsoft.com/privacystatement" target="_blank" rel="noopener">Microsoft's Privacy Statement</a>.</li>\n""" + s[i:]
wr("privacy-policy.html", s)
