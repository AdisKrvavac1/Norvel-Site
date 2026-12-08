"""Apple Platform Apps: CSS device mockups (Mac, iPad, iPhone, Watch) with a Norvel-styled
sample app, plus the dedicated service page. Everything is sized in em, so one markup scales
from the home bento card to the full-width hero by changing the container's font-size."""
from html import escape as e

MARK = ('<svg class="amark" viewBox="0 0 463.94 500.74" aria-hidden="true"><polygon points="0 162.26 195.42 500.74 0 500.74 0 162.26"/>'
        '<polygon points="463.94 341.1 267.01 0 463.94 0 463.94 341.1"/><polygon points="463.94 500.74 288.95 500.74 0 .26 174.99 .26 463.94 500.74"/></svg>')


def _ring(cls="ar"):
    return (f'<svg class="{cls}" viewBox="0 0 40 40" aria-hidden="true"><circle cx="20" cy="20" r="16"/>'
            '<circle class="arv" cx="20" cy="20" r="16" pathLength="100"/></svg>')


def _phone_ui():
    return f'''<div class="aui">
  <div class="asb"><b>9:41</b><i></i></div>
  <div class="ahd"><small>Today</small><b>Good morning</b></div>
  <div class="aring">{_ring()}<span><b class="acount" data-to="86">86</b><small>% of goal</small></span></div>
  <div class="ali"><span class="aico">{MARK}</span><div><b>Weekly review</b><small>Ready on all devices</small></div></div>
  <div class="ali"><span class="aico alt"></span><div><b>Synced via iCloud</b><small>iPhone · iPad · Mac</small></div></div>
  <div class="anote"><span class="aico">{MARK}</span><div><b>Your app</b><small>Build 1.0 (42) is live</small></div></div>
</div>'''


def _pad_ui():
    bars = "".join(f'<i style="--h:{h}%"></i>' for h in (38, 62, 48, 80, 56, 92, 70))
    return f'''<div class="aui aui-pad">
  <div class="asb"><b>9:41</b><i></i></div>
  <div class="ahd"><small>Overview</small><b>This week</b></div>
  <div class="abars">{bars}</div>
  <div class="agrid"><div><small>Sessions</small><b>1,284</b></div><div><small>Streak</small><b>12 days</b></div></div>
  <div class="ali"><span class="aico">{MARK}</span><div><b>Insights</b><small>On-device, private</small></div></div>
</div>'''


def _mac_ui():
    return f'''<div class="aui aui-mac">
  <div class="amenu"><span>●</span><b>Your app</b><em>File</em><em>Edit</em><em>View</em><em>Window</em></div>
  <div class="awin">
    <div class="aside"><i class="atl"></i><i class="atl"></i><i class="atl"></i>
      <span class="on">{MARK}Home</span><span>Library</span><span>Insights</span><span>Settings</span></div>
    <div class="amain">
      <div class="ahd"><small>Dashboard</small><b>Everything in one place</b></div>
      <div class="acards"><div class="acard g"><small>Progress</small><b>86%</b></div><div class="acard"><small>Devices</small><b>4</b></div><div class="acard"><small>Sync</small><b>Live</b></div></div>
      <div class="aline"><svg viewBox="0 0 300 70" preserveAspectRatio="none"><path d="M0 58 C40 50 60 30 100 36 S160 60 200 30 S260 8 300 14"/></svg></div>
    </div>
  </div>
</div>'''


def _watch_ui():
    return f'''<div class="aui aui-watch"><small class="atime">9:41</small>{_ring("ar arw")}<b class="acount" data-to="86">86</b><small>% goal</small></div>'''


def devices(cls=""):
    return f'''<div class="adev {cls}" aria-hidden="true">
  <div class="amac"><div class="amac-lid"><div class="ascr">{_mac_ui()}</div></div><div class="amac-base"></div></div>
  <div class="apad"><div class="ascr">{_pad_ui()}</div></div>
  <div class="aphone"><div class="ascr">{_phone_ui()}</div><i class="aisl"></i></div>
  <div class="awatch"><i class="aband abt"></i><i class="aband abb"></i><div class="awc"><div class="ascr">{_watch_ui()}</div></div></div>
  <div class="atoast"><span class="aok">✓</span><div><b>TestFlight</b><small>Build 1.0 (42) ready to test</small></div></div>
</div>'''


PLATFORMS = [
    ("iPhone", "iOS", '<rect x="7" y="2" width="10" height="20" rx="2.4"/><path d="M10.5 4.5h3"/>'),
    ("iPad", "iPadOS", '<rect x="3.5" y="2.5" width="17" height="19" rx="2"/><circle cx="12" cy="19" r=".4"/>'),
    ("Mac", "macOS", '<rect x="3" y="4" width="18" height="12" rx="1.4"/><path d="M1.5 19.5h21"/>'),
    ("Apple Watch", "watchOS", '<rect x="6" y="6" width="12" height="12" rx="3.4"/><path d="M8.5 6V2.5h7V6M8.5 18v3.5h7V18"/>'),
    ("Vision Pro", "visionOS", '<path d="M3 9.5C3 7.5 5 6 7 6h10c2 0 4 1.5 4 3.5v2c0 2.6-2 4.5-4.4 4.5-1.6 0-2.6-1-3.3-2.2-.6-1-1.9-1-2.6 0C10 15 9 16 7.4 16 5 16 3 14.1 3 11.5z"/>'),
    ("Apple TV", "tvOS", '<rect x="2.5" y="4" width="19" height="12" rx="1.4"/><path d="M8 20h8M12 16v4"/>'),
]

FEATURES = [
    ("lg", "SwiftUI, in your brand", "A native component system built on Apple’s Human Interface Guidelines — with your type, colour and motion on top.", "type"),
    ("", "Widgets & Live Activities", "Home Screen, Lock Screen and StandBy widgets that keep your app one glance away.", "widget"),
    ("", "Sync everywhere", "SwiftData and CloudKit keep every device up to date, without your users noticing.", "sync"),
    ("", "Private by design", "On-device intelligence with Core ML and Apple’s privacy frameworks — data stays with the user.", "lock"),
    ("", "Payments that convert", "StoreKit subscriptions, Apple Pay and Sign in with Apple — set up properly from day one.", "pay"),
    ("", "Launch-ready", "TestFlight betas, App Store screenshots, privacy labels and review — handled for you.", "store"),
    ("lg", "Accessible to everyone", "VoiceOver, Dynamic Type, Reduce Motion and full keyboard support, tested on real devices before launch.", "a11y"),
]

SPECS = [
    ("Languages", "Swift 6 · Swift Concurrency"),
    ("Interface", "SwiftUI · UIKit · AppKit · RealityKit"),
    ("Data & sync", "SwiftData · Core Data · CloudKit"),
    ("System features", "WidgetKit · ActivityKit · App Intents · Push notifications"),
    ("Payments & accounts", "StoreKit 2 · Apple Pay · Sign in with Apple"),
    ("Intelligence", "Core ML · Vision · on-device processing"),
    ("Quality", "Swift Testing · XCTest · Xcode Cloud · TestFlight"),
    ("Distribution", "App Store · Mac App Store · notarized direct download"),
]


def _feat_viz(kind):
    if kind == "type":
        return '<div class="fv fv-type"><span class="aa">Aa</span><div class="fsw"><i></i><i></i><i></i><i></i></div><div class="tog"><i></i></div></div>'
    if kind == "widget":
        return f'<div class="fv fv-widget"><div class="wg">{_ring()}<b>86%</b></div><div class="wg wg2"><small>Next</small><b>Weekly review</b></div></div>'
    if kind == "sync":
        return '<div class="fv fv-sync"><i class="d1"></i><i class="d2"></i><i class="d3"></i><span></span></div>'
    if kind == "lock":
        return '<div class="fv fv-lock"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="2.4"/><path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg></div>'
    if kind == "pay":
        return '<div class="fv fv-pay"><div class="sheet"><small>Subscribe</small><b>Pro · yearly</b><span>Confirm</span></div></div>'
    if kind == "store":
        return f'<div class="fv fv-store"><div class="st"><span class="aico">{MARK}</span><div><b>Your app</b><small>Built by Norvel</small></div><em>Get</em></div></div>'
    return '<div class="fv fv-a11y"><span style="--s:.8">Aa</span><span style="--s:1">Aa</span><span style="--s:1.3">Aa</span><span style="--s:1.7">Aa</span></div>'


def page(sp, steps, faq_section, glass_bg, ARROW, CHECK):
    plat = "".join(f'<div class="aplat" data-rv><svg viewBox="0 0 24 24" aria-hidden="true">{ico}</svg><b>{e(n)}</b><small>{e(o)}</small></div>'
                   for n, o, ico in PLATFORMS)
    feats = "".join(f'<div class="afeat {sz}" data-rv>{_feat_viz(k)}<h3>{e(t)}</h3><p>{e(d)}</p></div>' for sz, t, d, k in FEATURES)
    specs = "".join(f'<div class="aspec"><dt>{e(a)}</dt><dd>{e(b)}</dd></div>' for a, b in SPECS)
    dl = "".join(f'<li>{CHECK}<span><b>{e(a)}</b> {e(b)}</span></li>' for a, b in sp["deliverables"])
    return f"""<div class="apl">
<section class="ahero">{glass_bg("apple-apps")}
  <div class="wrap ahero-in">
    <nav class="crumbs crumbs-l"><a href="/services/">Services</a><span>/</span><span>{e(sp['pillar'])}</span></nav>
    <div class="aey">{MARK}<span>{e(sp['pillar'])}</span></div>
    <h1 class="ah1">Native apps for<br><span class="agr">every Apple device.</span></h1>
    <p class="alead" data-rv>{e(sp['lead'])}</p>
    <div class="actas" data-rv><a class="btn" href="/contact/">Start an app project {ARROW}</a><a class="alink" href="#how">See how we build ›</a></div>
  </div>
  <div class="ahero-dev">{devices("adev-hero")}</div>
</section>

<section class="asec aplats"><div class="wrap">
  <p class="akick" data-rv>One team. One codebase. <span>Every screen your customers own.</span></p>
  <div class="aplatgrid">{plat}</div>
</div></section>

<section class="asec agray"><div class="wrap">
  <div class="ahead" data-rv><h2>Feels native.<br><span>Looks like you.</span></h2><p>{e(sp['intro'])}</p></div>
  <div class="afeats">{feats}</div>
</div></section>

<section class="asec adark"><div class="wrap asplit">
  <div class="asplit-copy" data-rv>
    <div class="eyebrow">What you get</div>
    <h2>From first sketch to the App Store.</h2>
    <ul class="checks achecks">{dl}</ul>
  </div>
  <div class="asplit-viz">{devices("adev-solo")}</div>
</div></section>

<section class="asec" id="how"><div class="wrap">
  <div class="ahead ahead-c" data-rv><h2>Tech specs.</h2><p>The stack we build with — chosen per project, always native.</p></div>
  <dl class="aspecs" data-rv>{specs}</dl>
</div></section>

{steps(sp['process'], 'How an app project runs')}
{faq_section(sp['faqs'], 'Apple app development FAQ')}
</div>"""


def bento_card(title, desc, ARROW):
    return f'''<div class="b c6 bapple" data-rv><div class="bapple-copy"><span class="bnew">New</span><h3>{e(title)}</h3><p>{e(desc)}</p>
    <a class="alink" href="/services/apple-apps/">Explore Apple apps ›</a></div>
    <div class="viz vapple">{devices("adev-bento")}</div></div>'''
