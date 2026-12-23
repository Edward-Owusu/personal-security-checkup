"""Personal Security Checkup.

A free, private self-assessment that helps anyone see how well they protect their
own accounts, devices and personal data, with a ranked action plan.
Author: Edward Owusu, CISA. License: MIT.
"""

from datetime import date

import streamlit as st

from checkup import AREAS, QUESTIONS, action_plan, area_score, overall_score, rating

VERSION = "0.1.0"
REPO = "https://github.com/Edward-Owusu/personal-security-checkup"

st.set_page_config(page_title="Personal Security Checkup", page_icon="🔐",
                   layout="centered", initial_sidebar_state="collapsed")

# ---------- look and feel (warm paper, ink and coral; a stepper, not a dashboard) ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,600;9..144,700&family=Nunito+Sans:wght@400;600;700&display=swap');
:root { --ink:#1F2A44; --coral:#E4572E; --paper:#FBF6EE; --card:#FFFFFF; --muted:#5E6678; --line:#E9E1D4; --ok:#2E7D5B; --warn:#C7811A; }
html, body { background: var(--paper); }
[data-testid="stAppViewContainer"] {
  background:
    radial-gradient(circle at 1px 1px, rgba(255,255,255,.35) 1px, transparent 0) 0 0 / 24px 24px,
    radial-gradient(48rem 34rem at 0% 0%, rgba(228,87,46,.85), transparent 62%),
    radial-gradient(46rem 34rem at 100% 10%, rgba(91,79,207,.75), transparent 62%),
    radial-gradient(52rem 36rem at 15% 100%, rgba(242,166,90,.70), transparent 62%),
    radial-gradient(50rem 36rem at 95% 100%, rgba(31,42,68,.70), transparent 62%),
    linear-gradient(135deg, #F7B08A 0%, #C9B6F0 55%, #8E9AD6 100%);
  background-attachment: fixed;
}
.block-container { background: rgba(251,246,238,.93); backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  border: 1px solid rgba(255,255,255,.85); border-radius: 28px; box-shadow: 0 30px 80px rgba(31,42,68,.28);
  margin-top: 2.2rem; margin-bottom: 2.5rem; padding: 2.4rem 2.6rem 2rem !important; }
@media (max-width: 640px) { .block-container { margin: .8rem .5rem 1.5rem; padding: 1.4rem 1.1rem 1.2rem !important; border-radius: 20px; } }
[data-testid="stSidebar"], [data-testid="collapsedControl"], #MainMenu, footer, header[data-testid="stHeader"] { display:none; }
.block-container { max-width: 800px; }
html, body, p, li, label, .stMarkdown, .stRadio, button { font-family: 'Nunito Sans', system-ui, sans-serif; color: var(--ink); }
h1, h2, h3, .psc-title { font-family: 'Fraunces', Georgia, serif !important; color: var(--ink); letter-spacing:-0.01em; }
.psc-kicker { color: var(--coral); font-weight:700; letter-spacing:.12em; text-transform:uppercase; font-size:.78rem; }
.psc-title { font-size: 2.3rem; font-weight:700; line-height:1.1; margin:.2rem 0 .6rem; }
.psc-lede { color: var(--muted); font-size:1.08rem; line-height:1.55; }
.psc-steps { display:flex; gap:6px; margin: 0 0 1.4rem; }
.psc-steps span { flex:1; height:6px; border-radius:6px; background: var(--line); }
.psc-steps span.done { background: var(--ink); }
.psc-steps span.now { background: var(--coral); }
.psc-steplabel { color: var(--muted); font-size:.85rem; margin-bottom:.3rem; }
.psc-card { background: var(--card); border:1px solid var(--line); border-radius:18px; padding: 1.3rem 1.4rem; margin-bottom: 1rem; box-shadow: 0 1px 0 rgba(31,42,68,.04); }
.psc-pill { display:inline-block; background:#FDE7DF; color:#A33A1B; border-radius:999px; padding:.15rem .7rem; font-size:.78rem; font-weight:700; }
.psc-ring { width:180px; height:180px; border-radius:50%; display:grid; place-items:center; margin: .4rem auto; }
.psc-ring > div { width:138px; height:138px; border-radius:50%; background: var(--card); display:grid; place-items:center; text-align:center; }
.psc-ring b { font-family:'Fraunces', Georgia, serif; font-size:2.7rem; line-height:1; }
.psc-bar { height:10px; border-radius:10px; background: var(--line); overflow:hidden; margin:.25rem 0 .8rem; }
.psc-bar > i { display:block; height:100%; border-radius:10px; }
.psc-act { display:flex; gap:.8rem; align-items:flex-start; padding:.7rem 0; border-top:1px solid var(--line); }
.psc-act:first-child { border-top:none; }
.psc-num { flex:none; width:28px; height:28px; border-radius:50%; background: var(--ink); color:#fff; display:grid; place-items:center; font-weight:700; font-size:.85rem; }
.psc-tag { font-size:.75rem; font-weight:700; color: var(--muted); text-transform:uppercase; letter-spacing:.06em; }
.psc-foot { color: var(--muted); font-size:.82rem; text-align:center; margin-top:2.2rem; line-height:1.6; }
.psc-foot a { color: var(--ink); }
[data-testid="stElementContainer"]:has([data-testid="stRadio"]), div[data-testid="stRadio"], [data-testid="stRadioGroup"], [data-testid="stRadioGroup"] > div { width:100%; }
div[data-testid="stRadio"] { background: var(--card); border:1px solid var(--line); border-radius:18px; padding: 1rem 1.1rem .7rem; margin-bottom:.4rem; }
div[data-testid="stRadio"] [data-testid="stWidgetLabel"] p { font-weight:700; font-size:1.04rem; }
[data-testid="stRadioOption"] { display:flex; box-sizing:border-box; background:#FFFDFA; border:1px solid var(--line); border-radius:12px; padding:.55rem .8rem; margin:.25rem 0; width:100%; }
[data-testid="stRadioOption"]:has(input:checked) { border-color: var(--coral); background:#FFF3EE; }
.stButton > button { border-radius:999px; font-weight:700; padding:.5rem 1.4rem; border:1.5px solid var(--ink); color: var(--ink); background: transparent; }
.stButton > button[kind="primary"] { background: var(--coral); border-color: var(--coral); color:#fff; }
.stButton > button:hover { border-color: var(--coral); color: var(--coral); }
.stButton > button[kind="primary"]:hover { background:#C94A24; color:#fff; }
.stDownloadButton > button { border-radius:999px; font-weight:700; }
</style>
""", unsafe_allow_html=True)

N_AREAS = len(AREAS)
EXPOSURE_STEP = N_AREAS + 1
RESULTS_STEP = N_AREAS + 2

ss = st.session_state
ss.setdefault("step", 0)
ss.setdefault("answers", {})


def go(step):
    ss.step = step
    st.rerun()


def colour(score):
    return "#2E7D5B" if score >= 70 else ("#C7811A" if score >= 50 else "#E4572E")


def stepper(current):
    total = RESULTS_STEP
    bars = "".join(
        f'<span class="{"done" if i < current else "now" if i == current else ""}"></span>'
        for i in range(1, total + 1))
    st.markdown(f'<div class="psc-steplabel">Step {current} of {total}</div><div class="psc-steps">{bars}</div>',
                unsafe_allow_html=True)


def footer():
    st.markdown(
        f'<div class="psc-foot">Personal Security Checkup v{VERSION} · Built by Edward Owusu, CISA · '
        f'<a href="{REPO}" target="_blank">Open source (MIT)</a><br>'
        'Your answers stay in this session and are never stored or sent anywhere. '
        'This checkup is educational and is not a professional security assessment.</div>',
        unsafe_allow_html=True)


# ---------- welcome ----------
def page_welcome():
    st.markdown('<div class="psc-kicker">Free · Private · 5 minutes</div>'
                '<div class="psc-title">How safe are you online?</div>'
                '<p class="psc-lede">Answer a few quick questions about your passwords, accounts, devices and habits. '
                'You will get a security score and a short action plan, ranked so you fix the most important things first.</p>',
                unsafe_allow_html=True)
    cols = st.columns(3)
    for c, (t, d) in zip(cols, [("22 questions", "Across 7 areas of everyday security"),
                                ("Your action plan", "Ranked by what protects you most"),
                                ("Breach check", "See if a password or email has leaked")]):
        c.markdown(f'<div class="psc-card"><b>{t}</b><br><span style="color:#5E6678">{d}</span></div>',
                   unsafe_allow_html=True)
    st.markdown('<div class="psc-card"><span class="psc-pill">Your privacy</span><p style="margin:.6rem 0 0">'
                'There are no sign-ups. Your answers are not saved or shared, and they disappear when you close this page. '
                'Never type a password anywhere you do not trust, including here: the optional password check runs inside your '
                'own browser and only sends a short, anonymous fragment of a scrambled version of it.</p></div>',
                unsafe_allow_html=True)
    if st.button("Start my checkup  →", type="primary"):
        go(1)
    footer()


# ---------- one page per area ----------
def page_area(i):
    area = AREAS[i - 1]
    stepper(i)
    st.markdown(f'<div class="psc-kicker">Area {i} of {N_AREAS}</div><h2 style="margin-top:.2rem">{area.title}</h2>'
                f'<p class="psc-lede">{area.blurb}</p>', unsafe_allow_html=True)
    for q in area.questions:
        prev = ss.answers.get(q.key)
        choice = st.radio(q.text, options=list(range(len(q.options))), index=prev,
                          format_func=lambda j, q=q: q.options[j].label, key=f"w_{q.key}",
                          help=q.help or None)
        if choice is not None:
            ss.answers[q.key] = choice
    missing = [q for q in area.questions if q.key not in ss.answers]
    st.write("")
    left, right = st.columns([1, 1])
    with left:
        if st.button("←  Back"):
            go(i - 1)
    with right:
        nxt = "See my results  →" if i == N_AREAS else "Next  →"
        if st.button(nxt, type="primary", disabled=bool(missing)):
            go(i + 1)
    if missing:
        st.caption(f"Answer {len(missing)} more question{'s' if len(missing) > 1 else ''} to continue.")
    footer()


# ---------- optional exposure checks ----------
PW_CHECK = """
<div style="font-family:'Nunito Sans',system-ui,sans-serif;color:#1F2A44">
  <div style="display:flex;gap:8px;flex-wrap:wrap">
    <input id="pw" type="password" autocomplete="off" placeholder="Type a password to check"
      style="flex:1;min-width:200px;padding:12px 14px;border:1px solid #E9E1D4;border-radius:12px;font-size:15px">
    <button id="go" style="padding:12px 18px;border:none;border-radius:999px;background:#1F2A44;color:#fff;font-weight:700;cursor:pointer">Check</button>
  </div>
  <div id="out" style="margin-top:12px;font-size:15px;line-height:1.5"></div>
</div>
<script>
const out = document.getElementById('out');
async function check() {
  const pw = document.getElementById('pw').value;
  if (!pw) { out.textContent = 'Type a password first.'; return; }
  if (!(window.crypto && crypto.subtle)) { out.textContent = 'Your browser cannot run this check securely here. Use haveibeenpwned.com/Passwords instead.'; return; }
  out.textContent = 'Checking...';
  try {
    const buf = await crypto.subtle.digest('SHA-1', new TextEncoder().encode(pw));
    const hex = Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2,'0')).join('').toUpperCase();
    const prefix = hex.slice(0,5), suffix = hex.slice(5);
    const res = await fetch('https://api.pwnedpasswords.com/range/' + prefix, { headers: { 'Add-Padding': 'true' } });
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const text = await res.text();
    let count = 0;
    for (const line of text.split('\\n')) { const [s, c] = line.trim().split(':'); if (s === suffix) { count = parseInt(c, 10); break; } }
    document.getElementById('pw').value = '';
    if (count > 0) {
      out.innerHTML = '<b style="color:#E4572E">This password has appeared in data breaches ' + count.toLocaleString() +
        ' times.</b><br>Stop using it everywhere and replace it with a long, unique password.';
    } else {
      out.innerHTML = '<b style="color:#2E7D5B">Not found in known breaches.</b><br>That does not make it strong: it should still be long and used for only one account.';
    }
  } catch (e) {
    out.textContent = 'The check could not reach the breach database right now. Try again later or use haveibeenpwned.com/Passwords.';
  }
}
document.getElementById('go').addEventListener('click', check);
document.getElementById('pw').addEventListener('keydown', e => { if (e.key === 'Enter') check(); });
</script>
"""


def page_exposure():
    stepper(EXPOSURE_STEP)
    st.markdown('<div class="psc-kicker">Optional</div><h2 style="margin-top:.2rem">Has your data leaked?</h2>'
                '<p class="psc-lede">Two quick checks against known data breaches. Both are optional.</p>',
                unsafe_allow_html=True)

    st.markdown('<div class="psc-card"><h3 style="margin:0">1. Check a password</h3>'
                '<p style="color:#5E6678;margin:.4rem 0 0">This check runs inside your browser. Your password is scrambled '
                '(SHA-1 hash) on your device, and only the first 5 characters of that hash are sent to the free '
                '<a href="https://haveibeenpwned.com/Passwords" target="_blank">Pwned Passwords</a> service. '
                'Your password never leaves your device and is not seen by this app.</p></div>',
                unsafe_allow_html=True)
    st.iframe(PW_CHECK, height=150)

    st.markdown('<div class="psc-card"><h3 style="margin:0">2. Check your email address</h3>'
                '<p style="color:#5E6678;margin:.4rem 0 .8rem">Email checks happen on trusted breach-monitoring services. '
                'This app does not ask for or see your email. Open one of these, enter your email there, and change the '
                'password on any account it lists.</p></div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)
    c1.link_button("Have I Been Pwned  ↗", "https://haveibeenpwned.com/", width="stretch")
    c2.link_button("Mozilla Monitor  ↗", "https://monitor.mozilla.org/", width="stretch")

    st.write("")
    left, right = st.columns(2)
    with left:
        if st.button("←  Back"):
            go(N_AREAS)
    with right:
        if st.button("See my results  →", type="primary"):
            go(RESULTS_STEP)
    footer()


# ---------- results ----------
def plan_text(score, label, plan, areas):
    lines = [f"Personal Security Checkup – my action plan ({date.today():%B %d, %Y})", "",
             f"Overall score: {score}/100 ({label})", ""]
    lines += ["Scores by area:"] + [f"  - {t}: {s}/100" for t, s in areas] + ["", "What to do, most important first:"]
    lines += [f"  {n}. [{p['area']}] {p['action']}" for n, p in enumerate(plan, 1)] or ["  Nothing to fix. Keep it up!"]
    lines += ["", "Trusted guidance:",
              "  - CISA Secure Our World (US): https://www.cisa.gov/secure-our-world",
              "  - NCSC Cyber Aware (UK): https://www.ncsc.gov.uk/cyberaware",
              "  - Get Cyber Safe (Canada): https://www.getcybersafe.gc.ca/",
              "  - Australian Cyber Security Centre: https://www.cyber.gov.au/",
              "", f"Created with Personal Security Checkup v{VERSION} – {REPO}"]
    return "\n".join(lines)


def page_results():
    stepper(RESULTS_STEP)
    a = ss.answers
    score = overall_score(a)
    label, message = rating(score)
    plan = action_plan(a)
    areas = [(ar.title, area_score(ar, a)) for ar in AREAS]
    c = colour(score)

    st.markdown(f'<div class="psc-kicker">Your results</div><h2 style="margin-top:.2rem">Your security score</h2>',
                unsafe_allow_html=True)
    left, right = st.columns([1, 1.25])
    with left:
        st.markdown(f'<div class="psc-ring" style="background:conic-gradient({c} {score * 3.6}deg, #E9E1D4 0)">'
                    f'<div><div><b style="color:{c}">{score}</b><br><span style="color:#5E6678">out of 100</span></div></div></div>'
                    f'<p style="text-align:center;font-weight:700;color:{c};font-size:1.15rem;margin:0">{label}</p>',
                    unsafe_allow_html=True)
    with right:
        bars = "".join(f'<div style="display:flex;justify-content:space-between;font-weight:600"><span>{t}</span>'
                       f'<span>{s}</span></div><div class="psc-bar"><i style="width:{s}%;background:{colour(s)}"></i></div>'
                       for t, s in areas)
        st.markdown(f'<div class="psc-card">{bars}</div>', unsafe_allow_html=True)
    st.markdown(f'<p class="psc-lede" style="text-align:center">{message}</p>', unsafe_allow_html=True)

    st.markdown('<h3>Your action plan</h3>', unsafe_allow_html=True)
    if not plan:
        st.markdown('<div class="psc-card">You are following best practice in every area we checked. '
                    'Re-take this checkup every few months.</div>', unsafe_allow_html=True)
    else:
        top, rest = plan[:5], plan[5:]
        rows = "".join(f'<div class="psc-act"><div class="psc-num">{n}</div><div><div class="psc-tag">{p["area"]}</div>'
                       f'{p["action"]}</div></div>' for n, p in enumerate(top, 1))
        st.markdown(f'<div class="psc-card"><span class="psc-pill">Do these first</span>{rows}</div>',
                    unsafe_allow_html=True)
        if rest:
            with st.expander(f"{len(rest)} more improvement{'s' if len(rest) > 1 else ''}"):
                for n, p in enumerate(rest, 6):
                    st.markdown(f"**{n}.** *{p['area']}*: {p['action']}")

    st.download_button("Download my action plan (.txt)", plan_text(score, label, plan, areas),
                       file_name="my-security-action-plan.txt", mime="text/plain", type="primary")

    st.markdown('<div class="psc-card" style="margin-top:1rem"><b>Trusted guidance near you</b><br>'
                '<a href="https://www.cisa.gov/secure-our-world" target="_blank">CISA Secure Our World</a> (United States) · '
                '<a href="https://www.ncsc.gov.uk/cyberaware" target="_blank">NCSC Cyber Aware</a> (United Kingdom) · '
                '<a href="https://www.getcybersafe.gc.ca/" target="_blank">Get Cyber Safe</a> (Canada) · '
                '<a href="https://www.cyber.gov.au/" target="_blank">Australian Cyber Security Centre</a><br>'
                '<span style="color:#5E6678">Elsewhere, look for your country\'s national cybersecurity agency.</span></div>',
                unsafe_allow_html=True)

    left, right = st.columns(2)
    with left:
        if st.button("←  Change my answers"):
            go(1)
    with right:
        if st.button("Start over"):
            ss.answers = {}
            for k in list(ss.keys()):
                if k.startswith("w_"):
                    del ss[k]
            go(0)
    footer()


step = ss.step
if step == 0:
    page_welcome()
elif 1 <= step <= N_AREAS:
    page_area(step)
elif step == EXPOSURE_STEP:
    page_exposure()
else:
    page_results()
