import streamlit as st
import configparser
import io
import pandas as pd

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="REALISTA 2.0 – INI Converter",
    page_icon="🎾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─────────────────────────────────────────────
#  STYLES
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;600;700;900&display=swap');

*, html, body, [class*="css"] { font-family: 'Outfit', sans-serif; }

/* ── Background ── */
.stApp {
    background: radial-gradient(ellipse at 10% 0%, #1a0533 0%, #0d101f 45%, #060b18 100%);
    min-height: 100vh;
}

/* ── Hide streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }

/* ── Hero ── */
.hero-wrap {
    text-align: center;
    padding: 2.5rem 1rem 1.5rem;
}
.hero-eyebrow {
    font-size: .75rem;
    font-weight: 600;
    letter-spacing: 4px;
    text-transform: uppercase;
    color: #a78bfa;
    margin-bottom: .6rem;
}
.hero-title {
    font-size: clamp(2.8rem, 6vw, 5rem);
    font-weight: 900;
    line-height: 1;
    background: linear-gradient(135deg, #c4b5fd 0%, #818cf8 40%, #38bdf8 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: -2px;
    margin: 0;
}
.hero-sub {
    margin-top: .7rem;
    color: rgba(255,255,255,.35);
    font-size: 1rem;
    letter-spacing: .3px;
}

/* ── Glass card ── */
.glass {
    background: rgba(255,255,255,.04);
    border: 1px solid rgba(255,255,255,.09);
    border-radius: 20px;
    padding: 1.6rem 1.8rem;
    backdrop-filter: blur(14px);
    box-shadow: 0 8px 40px rgba(0,0,0,.45);
    margin-bottom: 1.2rem;
}

/* ── Step badge ── */
.step-badge {
    display: inline-flex;
    align-items: center;
    gap: .5rem;
    padding: .35rem 1rem;
    border-radius: 999px;
    font-size: .72rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    margin-bottom: .8rem;
}
.step-1 { background: rgba(167,139,250,.12); color: #c4b5fd; border: 1px solid rgba(167,139,250,.3); }
.step-2 { background: rgba(56,189,248,.12);  color: #7dd3fc; border: 1px solid rgba(56,189,248,.3);  }
.step-3 { background: rgba(52,211,153,.12);  color: #6ee7b7; border: 1px solid rgba(52,211,153,.3);  }
.step-4 { background: rgba(251,146,60,.14);  color: #fdba74; border: 1px solid rgba(251,146,60,.3);  }

/* ── Formula pill ── */
.formula-box {
    background: linear-gradient(135deg, rgba(124,58,237,.18), rgba(56,189,248,.12));
    border: 1px solid rgba(167,139,250,.25);
    border-radius: 14px;
    padding: 1.1rem 1.4rem;
    font-family: 'Courier New', monospace;
    font-size: 1.05rem;
    font-weight: 600;
    color: #e0d7ff;
    letter-spacing: .5px;
    text-align: center;
    margin: .6rem 0 1rem;
}

/* ── Metric grid ── */
.metric-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(120px, 1fr));
    gap: .9rem;
    margin: 1rem 0;
}
.metric-card {
    background: rgba(255,255,255,.045);
    border: 1px solid rgba(255,255,255,.08);
    border-radius: 16px;
    padding: 1.1rem .8rem;
    text-align: center;
    transition: transform .2s, box-shadow .2s;
}
.metric-card:hover { transform: translateY(-3px); box-shadow: 0 10px 28px rgba(0,0,0,.35); }
.metric-val { font-size: 2rem; font-weight: 800; }
.metric-lbl { font-size: .7rem; color: rgba(255,255,255,.38); text-transform: uppercase; letter-spacing: 1.5px; margin-top: .3rem; }
.col-purple { color: #a78bfa; }
.col-blue   { color: #60a5fa; }
.col-green  { color: #34d399; }
.col-orange { color: #fb923c; }
.col-red    { color: #f87171; }

/* ── Convert button ── */
.stButton > button {
    width: 100%;
    padding: .85rem 2rem;
    background: linear-gradient(90deg, #7c3aed 0%, #2563eb 100%);
    color: #fff;
    border: none;
    border-radius: 14px;
    font-size: 1.05rem;
    font-weight: 700;
    letter-spacing: .4px;
    cursor: pointer;
    transition: all .25s;
    box-shadow: 0 4px 24px rgba(124,58,237,.4);
}
.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 32px rgba(124,58,237,.55);
}

/* ── Download button ── */
[data-testid="stDownloadButton"] > button {
    width: 100%;
    padding: 1rem 2rem;
    background: linear-gradient(90deg, #059669 0%, #0891b2 100%);
    color: #fff;
    border: none;
    border-radius: 14px;
    font-size: 1.1rem;
    font-weight: 800;
    letter-spacing: .5px;
    cursor: pointer;
    transition: all .25s;
    box-shadow: 0 4px 28px rgba(5,150,105,.45);
}
[data-testid="stDownloadButton"] > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 36px rgba(5,150,105,.6);
}

/* ── File uploader ── */
[data-testid="stFileUploader"] section {
    border: 2px dashed rgba(167,139,250,.35) !important;
    border-radius: 16px !important;
    background: rgba(167,139,250,.04) !important;
    padding: 1.4rem !important;
    transition: border-color .2s;
}
[data-testid="stFileUploader"] section:hover {
    border-color: rgba(167,139,250,.6) !important;
}

/* ── Divider ── */
hr { border-color: rgba(255,255,255,.06) !important; margin: 1.5rem 0 !important; }

/* ── Info boxes ── */
.stAlert { border-radius: 14px !important; }

/* ── Dataframe container ── */
[data-testid="stDataFrame"] { border-radius: 16px; overflow: hidden; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: transparent; }
::-webkit-scrollbar-thumb { background: rgba(167,139,250,.3); border-radius: 99px; }

/* ── Glow accent line under hero ── */
.glow-line {
    height: 2px;
    width: 120px;
    margin: .8rem auto 0;
    background: linear-gradient(90deg, transparent, #7c3aed, #38bdf8, transparent);
    border-radius: 99px;
}

/* ── Download CTA banner ── */
.dl-banner {
    background: linear-gradient(135deg, rgba(5,150,105,.18), rgba(8,145,178,.14));
    border: 1px solid rgba(52,211,153,.3);
    border-radius: 20px;
    padding: 1.8rem;
    text-align: center;
    margin-top: .5rem;
}
.dl-banner h3 { margin: 0 0 .4rem; font-size: 1.3rem; color: #6ee7b7; }
.dl-banner p  { margin: 0 0 1.2rem; color: rgba(255,255,255,.5); font-size: .9rem; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────
#  SKILL WHITELIST
# ─────────────────────────────────────────────
SKILL_WHITELIST = {
    # ── Rally ────────────────────────────────
    "backhand_consistency", "backhand_power", "backhand_precision",
    "forehand_consistency", "forehand_power", "forehand_precision",
    # ── Volley ───────────────────────────────
    "backhandvolley", "forehandvolley", "smash", "netpresence",
    # ── Service ──────────────────────────────
    "service_consistency", "service_power", "service_precision",
    # ── Special ──────────────────────────────
    "focus", "counter", "lob", "dropshot",
    # ── Physique ─────────────────────────────
    "speed", "stamina", "tonicity",
    "energymax",
    # ── Excluded by user request (preserved as-is in output) ──
    # BallFeeling, ColdBlood, Concentration, Constancy, DoubleSpirit,
    # Experience, InjuryResistance, LongTermForm, Motivation, Passing,
    # Positioning, Reflexes, Return, SelfEsteem, Service_Kick,
    # Service_Slice, Slider, Strength, Surface_*, Tactic
}

EXCLUDED_PREFIXES = ("anim", "st_", "force", "headscale")

TOTAL_POINTS_BUDGET = 2345   # Fixed career budget: TotalPoints = budget − Σ whitelist skills


# ─────────────────────────────────────────────
#  HELPERS
# ─────────────────────────────────────────────

def is_skill_key(key: str, value: str) -> bool:
    k = key.lower()
    for p in EXCLUDED_PREFIXES:
        if k.startswith(p):
            return False
    if k not in SKILL_WHITELIST:
        return False
    try:
        v = int(value.strip())
        return 0 <= v <= 100
    except ValueError:
        return False


def realista_formula(x: int) -> int:
    """Ingame Realistic mode: 30 + 60 * x / 100  →  100→90, 0→30"""
    return 30 + (60 * x) // 100


def read_ini(text: str) -> configparser.RawConfigParser:
    text = text.lstrip("\ufeff")
    p = configparser.RawConfigParser()
    p.optionxform = str
    p.read_string(text)
    return p


def compute_total_points(parser: configparser.RawConfigParser) -> int | None:
    """TotalPoints = TOTAL_POINTS_BUDGET − Σ(whitelist skills)."""
    if "Section" not in parser:
        return None
    total = sum(
        int(val.strip())
        for key, val in parser["Section"].items()
        if is_skill_key(key, val)
    )
    return TOTAL_POINTS_BUDGET - total


def apply_realista(parser: configparser.RawConfigParser):
    changes = {}
    if "Section" not in parser:
        return changes
    for key, val in parser["Section"].items():
        if is_skill_key(key, val):
            orig = int(val.strip())
            new  = realista_formula(orig)
            parser["Section"][key] = str(new)
            changes[key] = (orig, new)
    # Recalculate TotalPoints after skill conversion
    new_tp = compute_total_points(parser)
    if new_tp is not None:
        for key in parser["Section"]:
            if key.lower() == "totalpoints":
                changes["__totalpoints__"] = (int(parser["Section"][key]), new_tp)
                parser["Section"][key] = str(new_tp)
                break
    return changes


def ini_to_bytes(parser: configparser.RawConfigParser) -> bytes:
    buf = io.StringIO()
    parser.write(buf)
    return buf.getvalue().encode("utf-8")


# ─────────────────────────────────────────────
#  SESSION STATE
# ─────────────────────────────────────────────
for k in ("raw_text", "converted_bytes", "changes", "filename"):
    if k not in st.session_state:
        st.session_state[k] = None


# ═══════════════════════════════════════════════════════════
#  HERO
# ═══════════════════════════════════════════════════════════
st.markdown("""
<div class="hero-wrap">
    <p class="hero-eyebrow">🎾 &nbsp; Game Build Editor</p>
    <h1 class="hero-title">REALISTA 2.0</h1>
    <p class="hero-sub">Upload · Convert · Download &nbsp;—&nbsp; INI skill converter using the in-game Realistic mode formula</p>
    <div class="glow-line"></div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")

# ═══════════════════════════════════════════════════════════
#  ROW 1  –  Upload  |  Formula card
# ═══════════════════════════════════════════════════════════
col_up, col_formula = st.columns([3, 2], gap="large")

with col_up:
    st.markdown('<span class="step-badge step-1">① Upload</span>', unsafe_allow_html=True)
    st.markdown("#### 📂 Drop your `.ini` file here")
    uploaded = st.file_uploader(
        label="ini upload",
        type=["ini"],
        label_visibility="collapsed",
        help="Select the player build .ini file",
    )

with col_formula:
    st.markdown('<span class="step-badge step-2">Formula</span>', unsafe_allow_html=True)
    st.markdown("#### 📐 REALISTA 2.0")
    st.markdown("""
    <div class="formula-box">
        Ingame Skill = 30 + 60 &times; Skill / 100
    </div>
    """, unsafe_allow_html=True)
    st.caption(
        "Applied **only** to whitelisted skill stats (integer 0–100) in `[Section]`. "
        "Flags, physical attributes, match stats and cosmetic sections are preserved exactly."
    )

st.markdown("---")

# ═══════════════════════════════════════════════════════════
#  PROCESS UPLOAD
# ═══════════════════════════════════════════════════════════
if uploaded is not None:
    raw_bytes = uploaded.read()
    try:
        raw_text = raw_bytes.decode("utf-8-sig")
    except UnicodeDecodeError:
        raw_text = raw_bytes.decode("latin-1")

    if st.session_state.raw_text != raw_text:
        st.session_state.raw_text       = raw_text
        st.session_state.converted_bytes = None
        st.session_state.changes        = None
        st.session_state.filename       = uploaded.name

    parser_orig = read_ini(raw_text)
    orig_dict   = dict(parser_orig["Section"]) if "Section" in parser_orig else {}
    skill_count = sum(1 for k, v in orig_dict.items() if is_skill_key(k, v))
    sect_count  = len(parser_orig.sections())

    # ── File info ──────────────────────────────
    st.markdown(f"""
    <div class="glass" style="display:flex; align-items:center; gap:1.2rem; flex-wrap:wrap;">
        <div style="font-size:2.2rem">✅</div>
        <div>
            <div style="font-weight:700; font-size:1.1rem; color:#e8e2ff">{uploaded.name}</div>
            <div style="color:rgba(255,255,255,.4); font-size:.85rem; margin-top:.2rem">
                {sect_count} sections detected &nbsp;·&nbsp; {len(orig_dict)} keys in [Section] &nbsp;·&nbsp;
                <span style="color:#a78bfa; font-weight:600">{skill_count} skill stats ready to convert</span>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    # ── Metric row ─────────────────────────────
    st.markdown(f"""
    <div class="metric-grid">
        <div class="metric-card">
            <div class="metric-val col-purple">{sect_count}</div>
            <div class="metric-lbl">Sections</div>
        </div>
        <div class="metric-card">
            <div class="metric-val col-blue">{len(orig_dict)}</div>
            <div class="metric-lbl">Total keys</div>
        </div>
        <div class="metric-card">
            <div class="metric-val col-green">{skill_count}</div>
            <div class="metric-lbl">Skills found</div>
        </div>
        <div class="metric-card">
            <div class="metric-val col-orange">{len(orig_dict) - skill_count}</div>
            <div class="metric-lbl">Preserved as-is</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ═══════════════════════════════════════════
    #  STEP 2  –  CONVERT
    # ═══════════════════════════════════════════
    st.markdown('<span class="step-badge step-2">② Convert</span>', unsafe_allow_html=True)

    col_btn, col_note = st.columns([1, 2], gap="medium")
    with col_btn:
        convert_clicked = st.button("⚗️  Convert to REALISTA 2.0", use_container_width=True)
    with col_note:
        st.markdown(
            "<p style='color:rgba(255,255,255,.35); font-size:.88rem; margin-top:.7rem'>"
            "Applies the Realistic mode formula to all whitelisted skills. "
            "Everything else (flags, cosmetics, match stats) stays untouched."
            "</p>",
            unsafe_allow_html=True,
        )

    if convert_clicked:
        with st.spinner("Applying REALISTA 2.0 formula…"):
            p2      = read_ini(raw_text)
            changes = apply_realista(p2)
            st.session_state.changes        = changes
            st.session_state.converted_bytes = ini_to_bytes(p2)
        st.success(f"✅ Done! **{len(changes)}** skill stats converted.")

    # ═══════════════════════════════════════════
    #  STEP 3  –  TABLE  +  STEP 4  –  DOWNLOAD
    # ═══════════════════════════════════════════
    if st.session_state.changes is not None:
        changes = st.session_state.changes

        st.markdown("---")

        # ── Comparison table ───────────────────
        st.markdown('<span class="step-badge step-3">③ Comparison</span>', unsafe_allow_html=True)
        st.markdown("#### 📊 Stats before → after REALISTA 2.0")

        # Separate TotalPoints entry from skill rows
        tp_change = changes.pop("__totalpoints__", None)

        rows = []
        for key, (orig, new) in sorted(changes.items(), key=lambda x: x[0].lower()):
            delta = new - orig
            rows.append({
                "Attribute":    key,
                "Original":     orig,
                "REALISTA 2.0": new,
                "Δ Delta":      f"{delta:+d}",
            })

        df = pd.DataFrame(rows)

        def colour_delta(val):
            try:
                n = int(val.replace("+", ""))
                if n > 0:  return "color: #34d399; font-weight:700"
                if n < 0:  return "color: #f87171; font-weight:700"
                return "color: rgba(255,255,255,.25)"
            except Exception:
                return ""

        styled = df.style.map(colour_delta, subset=["Δ Delta"])
        st.dataframe(styled, use_container_width=True, hide_index=True, height=480)

        # ── TotalPoints banner ─────────────────
        if tp_change:
            tp_orig, tp_new = tp_change
            tp_delta = tp_new - tp_orig
            tp_color = "#34d399" if tp_delta > 0 else "#f87171" if tp_delta < 0 else "rgba(255,255,255,.4)"
            st.markdown(f"""
            <div class="glass" style="display:flex; align-items:center; gap:1.4rem; flex-wrap:wrap; margin-top:.8rem;">
                <div style="font-size:1.8rem">🎯</div>
                <div>
                    <div style="font-weight:700; font-size:1rem; color:#e8e2ff">TotalPoints (puntos restantes)</div>
                    <div style="margin-top:.3rem; font-size:1.1rem;">
                        <span style="color:rgba(255,255,255,.45)">{tp_orig}</span>
                        <span style="color:rgba(255,255,255,.3)"> → </span>
                        <span style="font-weight:800; color:#a78bfa">{tp_new}</span>
                        <span style="margin-left:.6rem; font-weight:700; color:{tp_color}">({tp_delta:+d})</span>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        deltas    = [v[1] - v[0] for v in changes.values()]
        avg_d     = sum(deltas) / len(deltas) if deltas else 0
        max_delta = max(deltas)
        min_delta = min(deltas)
        pos_count = sum(1 for d in deltas if d > 0)
        neg_count = sum(1 for d in deltas if d < 0)

        st.markdown(f"""
        <div class="metric-grid" style="margin-top:1rem;">
            <div class="metric-card">
                <div class="metric-val col-blue">{len(changes)}</div>
                <div class="metric-lbl">Converted</div>
            </div>
            <div class="metric-card">
                <div class="metric-val col-green">+{max_delta}</div>
                <div class="metric-lbl">Max gain</div>
            </div>
            <div class="metric-card">
                <div class="metric-val col-red">{min_delta:+d}</div>
                <div class="metric-lbl">Max loss</div>
            </div>
            <div class="metric-card">
                <div class="metric-val col-purple">{avg_d:+.1f}</div>
                <div class="metric-lbl">Avg delta</div>
            </div>
            <div class="metric-card">
                <div class="metric-val col-green">{pos_count}</div>
                <div class="metric-lbl">Buffed ↑</div>
            </div>
            <div class="metric-card">
                <div class="metric-val col-red">{neg_count}</div>
                <div class="metric-lbl">Nerfed ↓</div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # ── DOWNLOAD ───────────────────────────
        st.markdown("---")
        st.markdown('<span class="step-badge step-4">④ Download</span>', unsafe_allow_html=True)

        out_name = (st.session_state.filename or "build").replace(".ini", "_REALISTA20.ini")

        st.markdown(f"""
        <div class="dl-banner">
            <h3>🎮 &nbsp; Your converted build is ready!</h3>
            <p>All {len(changes)} skill stats updated · All other keys preserved intact · Processed fully in-memory</p>
        </div>
        """, unsafe_allow_html=True)

        col_dl, col_sp = st.columns([1, 1])
        with col_dl:
            st.download_button(
                label=f"⬇️  Download  {out_name}",
                data=st.session_state.converted_bytes,
                file_name=out_name,
                mime="text/plain",
                use_container_width=True,
            )
        with col_sp:
            st.markdown(
                "<p style='color:rgba(255,255,255,.3); font-size:.82rem; margin-top:1rem; padding-left:.5rem'>"
                "🔒 No data is written to disk. The file is generated in-memory and sent directly to your browser."
                "</p>",
                unsafe_allow_html=True,
            )

else:
    # ── Empty state ────────────────────────────
    st.markdown("""
    <div style="text-align:center; padding: 5rem 2rem;">
        <div style="font-size:5rem; margin-bottom:1rem;">🎾</div>
        <p style="font-size:1.4rem; font-weight:700; color:rgba(255,255,255,.55);">
            Drop your player <code>.ini</code> file above to get started
        </p>
        <p style="font-size:.9rem; color:rgba(255,255,255,.25); margin-top:.5rem;">
            All cosmetic sections (<code>[Section_OutFit_*]</code>, <code>[Section_Face]</code>, etc.) are fully preserved.
        </p>
    </div>
    """, unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────
st.markdown("---")
st.markdown("""
<p style="text-align:center; color:rgba(255,255,255,.15); font-size:.78rem; letter-spacing:.8px;">
    REALISTA 2.0 &nbsp;·&nbsp; INI Converter &nbsp;·&nbsp; Streamlit + configparser &nbsp;·&nbsp; In-memory processing
</p>
""", unsafe_allow_html=True)
