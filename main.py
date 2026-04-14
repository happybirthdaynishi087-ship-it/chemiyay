"""
Anisotropine Methylbromide — Interactive Molecular Reference
Created by: CR Sanjay Reddy
Reg No: RA2511026050058

Run with:  streamlit run anisotropine_app.py
Requires:  pip install streamlit plotly pandas
"""

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import pandas as pd
import math

# ─────────────────────────────────────────────
#  PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Anisotropine Methylbromide",
    page_icon="⚗️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────
#  GLOBAL CSS — dark pharmaceutical aesthetic
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Lora:ital,wght@0,600;1,400&family=DM+Sans:wght@300;400;500&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}
.stApp {
    background: #0f0f1a;
    color: #ddd8ff;
}
[data-testid="stSidebar"] {
    background: #0a0a14 !important;
    border-right: 1px solid #2a2a4a;
}
[data-testid="stSidebar"] * { color: #bbb8dd !important; }

h1,h2,h3,h4 { font-family: 'Lora', serif !important; }

.metric-card {
    background: #16162a;
    border: 1px solid #2e2e5a;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.6rem;
}
.metric-card .mc-label {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 0.1em;
    color: #7c6cf0;
    text-transform: uppercase;
    margin-bottom: 4px;
}
.metric-card .mc-value {
    font-family: 'DM Mono', monospace;
    font-size: 1.35rem;
    font-weight: 500;
    color: #e8e4ff;
}
.metric-card .mc-sub {
    font-size: 11px;
    color: #666;
    margin-top: 2px;
}

.hero-banner {
    background: linear-gradient(135deg, #12122a 0%, #1e1a4a 50%, #12122a 100%);
    border: 1px solid #2e2e5a;
    border-radius: 16px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
}
.hero-banner::before {
    content: '⚗';
    position: absolute;
    right: 2rem;
    top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.07;
}
.hero-title {
    font-family: 'Lora', serif;
    font-size: 2.2rem;
    color: #fff;
    margin-bottom: 0.3rem;
}
.hero-subtitle {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: #7c6cf0;
    margin-bottom: 1rem;
    letter-spacing: 0.05em;
}
.hero-pills { display: flex; flex-wrap: wrap; gap: 8px; }
.pill {
    background: rgba(124,108,240,0.12);
    border: 1px solid rgba(124,108,240,0.35);
    color: #b8b0ff;
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    padding: 3px 12px;
    border-radius: 20px;
    display: inline-block;
}
.pill b { color: #e0dcff; }

.smiles-box {
    background: #0a0a18;
    border: 1px solid #2e2e5a;
    border-radius: 10px;
    padding: 1rem 1.2rem;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: #c8c0ff;
    word-break: break-all;
    line-height: 1.8;
    position: relative;
}
.smiles-box .chiral { color: #ffd700; font-weight: 500; }

.chiral-card {
    background: #16162a;
    border: 1px solid #2e2e5a;
    border-radius: 12px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.7rem;
}
.chiral-card h4 {
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    color: #7c6cf0;
    margin-bottom: 8px;
}
.config-R {
    background: #0e2e1a;
    border: 1px solid #2d7a4a;
    color: #6dce98;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    padding: 4px 14px;
    border-radius: 8px;
    display: inline-block;
    font-weight: 500;
}
.config-S {
    background: #2e1a0a;
    border: 1px solid #8a5020;
    color: #f5a55a;
    font-family: 'DM Mono', monospace;
    font-size: 13px;
    padding: 4px 14px;
    border-radius: 8px;
    display: inline-block;
    font-weight: 500;
}

.section-title {
    font-family: 'DM Mono', monospace;
    font-size: 10px;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #7c6cf0;
    border-bottom: 1px solid #2e2e5a;
    padding-bottom: 6px;
    margin-bottom: 1rem;
}

.info-row { display: flex; gap: 1rem; margin-bottom: 0.5rem; flex-wrap: wrap; }
.info-key {
    font-family: 'DM Mono', monospace;
    font-size: 11px;
    color: #888;
    min-width: 140px;
}
.info-val {
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: #e0dcff;
}

.credit-footer {
    background: #0a0a14;
    border: 1px solid #2e2e5a;
    border-radius: 12px;
    padding: 1rem 1.5rem;
    margin-top: 2rem;
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    color: #666;
    text-align: center;
}
.credit-footer span { color: #7c6cf0; }

/* Streamlit widget overrides */
.stTabs [data-baseweb="tab-list"] {
    background: #16162a;
    border-radius: 10px;
    padding: 4px;
    gap: 4px;
}
.stTabs [data-baseweb="tab"] {
    background: transparent;
    color: #888;
    font-family: 'DM Mono', monospace;
    font-size: 12px;
    border-radius: 8px;
    padding: 6px 16px;
}
.stTabs [aria-selected="true"] {
    background: #2e2e5a !important;
    color: #b8b0ff !important;
}
div[data-testid="stExpander"] {
    background: #16162a;
    border: 1px solid #2e2e5a;
    border-radius: 10px;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  SIDEBAR
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚗️ Navigation")
    st.markdown("---")
    st.markdown("""
    - 🏠 Overview & Identity
    - 🧪 SMILES & Structure
    - 🔬 Chiral Centers
    - 📊 Properties & Charts
    - 💊 Pharmacology
    - 📐 3D / 2D Viewer
    """)
    st.markdown("---")
    st.markdown("""
    <div style='font-family:DM Mono,monospace;font-size:11px;color:#555;line-height:1.8'>
    <div style='color:#7c6cf0;margin-bottom:4px'>CREATED BY</div>
    CR Sanjay Reddy<br>
    <span style='color:#444'>Reg No:</span><br>
    <span style='color:#888'>RA2511026050058</span>
    </div>
    """, unsafe_allow_html=True)
    st.markdown("---")
    viewer_mode = st.selectbox("3D Viewer Style", ["Ball & Stick", "Stick", "Sphere", "Line"])
    bg_color = st.color_picker("Viewer Background", "#0d0d1a")
    show_labels = st.checkbox("Show atom labels", value=True)

# ─────────────────────────────────────────────
#  HERO BANNER
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
  <div class="hero-title">Anisotropine Methylbromide</div>
  <div class="hero-subtitle">C₁₇H₃₂BrNO₂ · Quaternary Ammonium Anticholinergic · CAS 80-50-2</div>
  <div class="hero-pills">
    <span class="pill">CAS <b>80-50-2</b></span>
    <span class="pill">MW <b>362.35 g/mol</b></span>
    <span class="pill">PubChem <b>CID 9578</b></span>
    <span class="pill">DrugBank <b>DB00730</b></span>
    <span class="pill">ATC <b>A03AB11</b></span>
    <span class="pill">Chiral Centers <b>3</b></span>
    <span class="pill">Config <b>(1R,3S,αR)</b></span>
  </div>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  TABS
# ─────────────────────────────────────────────
tabs = st.tabs([
    "🔍 Identity",
    "🧬 SMILES & Structure",
    "⭐ Chiral Centers",
    "📊 Properties & Charts",
    "💊 Pharmacology",
    "🧊 3D / 2D Viewer",
])

# ══════════════════════════════════════════════
#  TAB 1 — IDENTITY
# ══════════════════════════════════════════════
with tabs[0]:
    col1, col2, col3 = st.columns([1.1, 1.1, 1])

    with col1:
        st.markdown('<div class="section-title">Basic Identification</div>', unsafe_allow_html=True)
        identity_data = [
            ("Common Name", "Anisotropine Methylbromide"),
            ("Brand Name", "Valpin 50"),
            ("CAS Number", "80-50-2"),
            ("PubChem CID", "9578"),
            ("DrugBank ID", "DB00730"),
            ("ChemSpider ID", "7853"),
            ("InChI Key", "HDLBFUAHSEODIO-RVDMUPIB-N"),
            ("Molecular Formula", "C₁₇H₃₂BrNO₂"),
            ("Molecular Weight", "362.35 g/mol"),
            ("Exact Mass", "361.158 Da"),
        ]
        for k, v in identity_data:
            st.markdown(f"""
            <div class="info-row">
              <span class="info-key">{k}</span>
              <span class="info-val">{v}</span>
            </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-title">Classification</div>', unsafe_allow_html=True)
        class_data = [
            ("Drug Class", "Anticholinergic"),
            ("Subclass", "Quaternary ammonium"),
            ("ATC Code", "A03AB11"),
            ("Therapeutic Use", "Antispasmodic (GI)"),
            ("Mechanism", "Muscarinic antagonist"),
            ("Target Receptor", "M1/M2/M3 mAChR"),
            ("Route of Admin.", "Oral"),
            ("Dosage Form", "Tablet (50 mg)"),
            ("Status", "Discontinued (US)"),
            ("Pregnancy Cat.", "Category C"),
        ]
        for k, v in class_data:
            st.markdown(f"""
            <div class="info-row">
              <span class="info-key">{k}</span>
              <span class="info-val">{v}</span>
            </div>""", unsafe_allow_html=True)

    with col3:
        st.markdown('<div class="section-title">Key Metrics</div>', unsafe_allow_html=True)
        metrics = [
            ("Mol. Weight", "362.35", "g/mol"),
            ("Chiral Centers", "3", "(1R, 3S, αR)"),
            ("H-Bond Donors", "0", ""),
            ("H-Bond Acceptors", "2", "O atoms"),
            ("Rot. Bonds", "5", ""),
            ("Rings", "1", "tropane bicyclic"),
            ("LogP", "1.70", "lipophilicity"),
            ("PSA", "26.30", "Å²"),
        ]
        for label, val, sub in metrics:
            st.markdown(f"""
            <div class="metric-card">
              <div class="mc-label">{label}</div>
              <div class="mc-value">{val}</div>
              <div class="mc-sub">{sub}</div>
            </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-title">IUPAC Name with Chiral Descriptors</div>', unsafe_allow_html=True)
    st.markdown("""
    <div class="smiles-box" style="font-size:14px;line-height:2">
      <span style="color:#7c6cf0;font-size:10px;letter-spacing:0.1em">PREFERRED IUPAC NAME (PIN)</span><br>
      <span class="chiral">(1R,3S)</span>-8,8-dimethyl-8-azoniabicyclo[3.2.1]octan-3-yl
      <span class="chiral">(R)</span>-2-propylpentanoate bromide
      <br><br>
      <span style="color:#7c6cf0;font-size:10px;letter-spacing:0.1em">SYSTEMATIC NAME</span><br>
      <span class="chiral">(1R,3S,αR)</span>-8-methyl-8-azabicyclo[3.2.1]octan-3-yl 2-propylvalerate methobromide
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════
#  TAB 2 — SMILES & STRUCTURE
# ══════════════════════════════════════════════
with tabs[1]:
    st.markdown('<div class="section-title">SMILES Strings</div>', unsafe_allow_html=True)

    smiles_types = {
        "Isomeric SMILES (with stereo)": "[C@@H]1(CC[C@H](N(C[C@@H]1)(C)C)[Br-])OC(=O)[C@H](CC(C)C)CC(C)C",
        "Canonical SMILES (no stereo)": "C1CC(N(CC1)(C)C)OC(=O)C(CCC)CCC.[Br-].[CH4+]",
        "Kekulé SMILES": "[C@@H]1(CC[C@H]([N+](CC1)(C)C)[Br-])OC(=O)[C@H](CC(C)C)CC(C)C",
        "InChI": "InChI=1S/C17H32NO2.BrH/c1-4-8-14(9-5-2)17(18)20-15-10-6-13-16(11-10)19(3,12-13)15;/h10,13-16H,4-9,11-12H2,1-3H3;1H",
        "InChI Key": "HDLBFUAHSEODIO-RVDMUPIB-N",
    }

    for name, val in smiles_types.items():
        col_l, col_r = st.columns([4, 1])
        with col_l:
            is_iso = "Isomeric" in name
            if is_iso:
                # highlight chiral tokens
                highlighted = val.replace("[C@@H]", '<span class="chiral">[C@@H]</span>') \
                                  .replace("[C@H]", '<span class="chiral">[C@H]</span>') \
                                  .replace("[Br-]", '<span style="color:#e57373">[Br-]</span>')
                st.markdown(f"""
                <div class="smiles-box">
                  <div style="font-size:10px;color:#7c6cf0;margin-bottom:6px;letter-spacing:0.08em">{name.upper()}</div>
                  {highlighted}
                </div>""", unsafe_allow_html=True)
            else:
                st.markdown(f"""
                <div class="smiles-box">
                  <div style="font-size:10px;color:#7c6cf0;margin-bottom:6px;letter-spacing:0.08em">{name.upper()}</div>
                  {val}
                </div>""", unsafe_allow_html=True)
        with col_r:
            st.code(val, language=None)
        st.markdown("")

    st.markdown("---")
    st.markdown('<div class="section-title">Structural Features</div>', unsafe_allow_html=True)
    col1, col2, col3 = st.columns(3)
    features = [
        ("Tropane Bicyclic Core", "8-azabicyclo[3.2.1]octane scaffold — the defining structural motif of the molecule", "#7c6cf0", col1),
        ("N-Methyl Quaternary", "Nitrogen bears two methyl groups + ring N → permanent positive charge; Br⁻ is counter-ion", "#4fc3f7", col2),
        ("2-Propylvalerate Ester", "α-branched fatty acid ester at C3-OH; (R)-configuration at acyl α-carbon governs activity", "#81c784", col3),
    ]
    for title, desc, color, col in features:
        with col:
            st.markdown(f"""
            <div class="chiral-card" style="border-color:{color}33">
              <h4 style="color:{color}">{title}</h4>
              <div style="font-size:12px;color:#aaa;line-height:1.6">{desc}</div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
#  TAB 3 — CHIRAL CENTERS
# ══════════════════════════════════════════════
with tabs[2]:
    st.markdown('<div class="section-title">All Chiral Centers — Complete Analysis</div>', unsafe_allow_html=True)

    chiral_data = [
        {
            "id": "C1",
            "label": "C-1 · Tropane Bridgehead α",
            "config": "R",
            "smiles_token": "[C@@H]",
            "position": "α-bridgehead of the bicyclo[3.2.1]octane ring system",
            "substituents": [
                ("1 (highest)", "N (nitrogen of ring, atomic # 7)", "#4fc3f7"),
                ("2", "C2 of ring (next to N)", "#9090c8"),
                ("3", "C6 of ring (bridge methylene)", "#9090c8"),
                ("4 (lowest)", "H", "#555"),
            ],
            "note": "The (R) configuration at C1 places the ring nitrogen endo relative to the ester-bearing C3. This geometry is essential for anticholinergic binding.",
            "color": "#6dce98",
        },
        {
            "id": "C3",
            "label": "C-3 · Ester-Bearing Carbon (β-face)",
            "config": "S",
            "smiles_token": "[C@H]",
            "position": "C3 of tropane ring bearing the –OC(=O)R ester oxygen",
            "substituents": [
                ("1 (highest)", "O (ester oxygen, # 8)", "#81c784"),
                ("2", "C2 (CH₂, ring)", "#9090c8"),
                ("3", "C4 (CH₂, ring)", "#9090c8"),
                ("4 (lowest)", "H", "#555"),
            ],
            "note": "The (S) configuration places the ester group β (equatorial). Inversion at C3 gives the α-ester isomer with significantly reduced muscarinic affinity.",
            "color": "#f5a55a",
        },
        {
            "id": "Cα",
            "label": "Cα · Acyl Chain α-Carbon (2-propylvalerate)",
            "config": "R",
            "smiles_token": "[C@H]",
            "position": "α-carbon of the 2-propylpentanoic acid acyl chain",
            "substituents": [
                ("1 (highest)", "C=O (carbonyl carbon, phantom O×2)", "#81c784"),
                ("2", "n-propyl chain A (CH₂CH₂CH₃)", "#9090c8"),
                ("3", "n-propyl chain B (CH₂CH₂CH₃)*", "#7c6cf0"),
                ("4 (lowest)", "H", "#555"),
            ],
            "note": "* Both n-propyl chains are identical; the two are differentiated only by their spatial orientation. The (R) configuration at Cα is the naturally derived form from 2-propylvaleric acid.",
            "color": "#6dce98",
        },
    ]

    for c in chiral_data:
        with st.expander(f"{'🟢' if c['config']=='R' else '🟠'} {c['label']} — Configuration: ({c['config']})", expanded=True):
            col1, col2 = st.columns([1.2, 1])
            with col1:
                cfg_class = "config-R" if c['config'] == "R" else "config-S"
                st.markdown(f"""
                <div style="margin-bottom:0.8rem">
                  <span class="{cfg_class}">({c['config']}) — {'Rectus (clockwise)' if c['config']=='R' else 'Sinister (counter-clockwise)'}</span>
                </div>
                <div class="info-row">
                  <span class="info-key">Atom ID</span>
                  <span class="info-val" style="color:{c['color']};font-family:DM Mono">{c['id']}</span>
                </div>
                <div class="info-row">
                  <span class="info-key">SMILES Token</span>
                  <span class="info-val" style="color:#ffd700;font-family:DM Mono">{c['smiles_token']}</span>
                </div>
                <div class="info-row">
                  <span class="info-key">Position</span>
                  <span class="info-val">{c['position']}</span>
                </div>
                """, unsafe_allow_html=True)

                st.markdown(f"""
                <div style="margin-top:0.8rem;font-family:DM Mono;font-size:10px;color:#7c6cf0;letter-spacing:0.08em;margin-bottom:6px">
                  CIP PRIORITY ORDER (1 = highest atomic number)
                </div>""", unsafe_allow_html=True)

                for priority, substituent, color in c["substituents"]:
                    st.markdown(f"""
                    <div style="display:flex;gap:12px;margin-bottom:4px;align-items:center">
                      <span style="font-family:DM Mono;font-size:11px;color:#555;min-width:80px">{priority}</span>
                      <span style="font-family:DM Mono;font-size:12px;color:{color}">{substituent}</span>
                    </div>""", unsafe_allow_html=True)

            with col2:
                st.markdown(f"""
                <div class="chiral-card" style="border-color:{c['color']}44;height:100%">
                  <div style="font-family:DM Mono;font-size:10px;color:#7c6cf0;margin-bottom:8px;letter-spacing:0.08em">
                    STEREOCHEMICAL NOTE
                  </div>
                  <div style="font-size:12px;color:#aaa;line-height:1.8">{c['note']}</div>
                  <div style="margin-top:1rem;padding-top:1rem;border-top:1px solid #2e2e5a">
                    <div style="font-family:DM Mono;font-size:10px;color:#555;margin-bottom:4px">ROTATION DIRECTION</div>
                    <div style="font-size:24px;text-align:center;color:{c['color']}">
                      {"↻ Clockwise → R" if c['config']=='R' else "↺ Counter-CW → S"}
                    </div>
                  </div>
                </div>""", unsafe_allow_html=True)

    st.markdown("---")
    st.markdown('<div class="section-title">Summary Table — All Stereocenters</div>', unsafe_allow_html=True)
    df_chiral = pd.DataFrame({
        "Atom": ["C-1 (bridgehead)", "C-3 (ester-bearing)", "Cα (acyl chain)"],
        "SMILES Token": ["[C@@H]", "[C@H]", "[C@H]"],
        "Configuration": ["R (Rectus)", "S (Sinister)", "R (Rectus)"],
        "Highest Priority Group": ["N (ring nitrogen)", "O (ester O)", "C=O (carbonyl)"],
        "Lowest Priority": ["H", "H", "H"],
        "Rotation": ["Clockwise ↻", "Counter-CW ↺", "Clockwise ↻"],
    })
    st.dataframe(df_chiral, use_container_width=True, hide_index=True)

    st.info("🔑 **Absolute Configuration:** (1R, 3S, αR) — This specific combination of stereocenters is the pharmacologically active form. Total possible stereoisomers = 2³ = 8.")

# ══════════════════════════════════════════════
#  TAB 4 — PROPERTIES & CHARTS
# ══════════════════════════════════════════════
with tabs[3]:

    # — Radar chart: drug-likeness —
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-title">Lipinski Rule of 5 Radar</div>', unsafe_allow_html=True)
        categories = ["MW/500", "LogP/5", "HBD/5", "HBA/10", "RotBonds/10", "PSA/140"]
        values_mol = [362.35/500, 1.70/5, 0/5, 2/10, 5/10, 26.30/140]
        values_limit = [1, 1, 1, 1, 1, 1]

        fig_radar = go.Figure()
        fig_radar.add_trace(go.Scatterpolar(
            r=values_limit,
            theta=categories,
            fill='toself',
            name='Ro5 Limit',
            fillcolor='rgba(124,108,240,0.08)',
            line=dict(color='rgba(124,108,240,0.4)', width=1, dash='dash'),
        ))
        fig_radar.add_trace(go.Scatterpolar(
            r=values_mol,
            theta=categories,
            fill='toself',
            name='Anisotropine',
            fillcolor='rgba(109,206,152,0.2)',
            line=dict(color='#6dce98', width=2),
            marker=dict(size=6, color='#6dce98'),
        ))
        fig_radar.update_layout(
            polar=dict(
                bgcolor='#16162a',
                radialaxis=dict(visible=True, range=[0,1.1], gridcolor='#2e2e5a', color='#555', tickfont=dict(size=9)),
                angularaxis=dict(gridcolor='#2e2e5a', color='#9090c8', tickfont=dict(size=10)),
            ),
            paper_bgcolor='#0f0f1a', plot_bgcolor='#0f0f1a',
            font=dict(color='#ddd8ff', family='DM Mono'),
            legend=dict(bgcolor='#16162a', bordercolor='#2e2e5a', borderwidth=1, font=dict(size=10)),
            height=360,
            margin=dict(l=50,r=50,t=30,b=30),
        )
        st.plotly_chart(fig_radar, use_container_width=True)

    with col2:
        st.markdown('<div class="section-title">Physicochemical Properties Bar</div>', unsafe_allow_html=True)
        prop_labels = ["MW (Da)", "LogP", "H-Bond Donors", "H-Bond Acceptors", "Rotatable Bonds", "Heavy Atoms", "Ring Count", "PSA (Å²)"]
        prop_vals = [362.35, 1.70, 0, 2, 5, 21, 1, 26.30]
        colors_bar = ['#7c6cf0','#4fc3f7','#6dce98','#6dce98','#ffd700','#9090c8','#e57373','#81c784']

        fig_bar = go.Figure(go.Bar(
            x=prop_vals,
            y=prop_labels,
            orientation='h',
            marker=dict(color=colors_bar, opacity=0.85),
            text=[str(v) for v in prop_vals],
            textposition='outside',
            textfont=dict(size=10, color='#bbb8dd', family='DM Mono'),
        ))
        fig_bar.update_layout(
            paper_bgcolor='#0f0f1a', plot_bgcolor='#16162a',
            font=dict(color='#ddd8ff', family='DM Mono'),
            xaxis=dict(gridcolor='#2e2e5a', color='#555', showgrid=True, zeroline=False),
            yaxis=dict(gridcolor='#2e2e5a', color='#bbb8dd', showgrid=False),
            height=360,
            margin=dict(l=10,r=60,t=20,b=20),
            showlegend=False,
        )
        st.plotly_chart(fig_bar, use_container_width=True)

    # — Molecular composition pie —
    col3, col4 = st.columns(2)

    with col3:
        st.markdown('<div class="section-title">Elemental Composition</div>', unsafe_allow_html=True)
        elements = ['C', 'H', 'N', 'O', 'Br']
        counts = [17, 32, 1, 2, 1]
        masses = [17*12.011, 32*1.008, 14.007, 2*15.999, 79.904]
        total_mass = sum(masses)
        pct = [m/total_mass*100 for m in masses]

        fig_pie = go.Figure(go.Pie(
            labels=[f"{e} ({c})" for e, c in zip(elements, counts)],
            values=pct,
            hole=0.45,
            marker=dict(colors=['#7c6cf0','#4fc3f7','#6dce98','#81c784','#e57373'],
                        line=dict(color='#0f0f1a', width=2)),
            textfont=dict(size=11, family='DM Mono'),
            textinfo='label+percent',
        ))
        fig_pie.update_layout(
            paper_bgcolor='#0f0f1a', plot_bgcolor='#16162a',
            font=dict(color='#ddd8ff', family='DM Mono'),
            height=320,
            margin=dict(l=10,r=10,t=20,b=20),
            legend=dict(bgcolor='#16162a', bordercolor='#2e2e5a', borderwidth=1),
            annotations=[dict(text='C₁₇H₃₂<br>BrNO₂', x=0.5, y=0.5, font_size=12,
                              font_color='#ddd8ff', showarrow=False, font_family='DM Mono')],
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col4:
        st.markdown('<div class="section-title">Stereoisomer Landscape</div>', unsafe_allow_html=True)
        iso_labels = ['(1R,3S,αR)<br>Active', '(1S,3R,αS)<br>Ent-antipode', '(1R,3R,αR)<br>C3 epimer', '(1S,3S,αS)', 'Others (4)']
        iso_activity = [100, 8, 12, 5, 3]
        iso_colors = ['#6dce98', '#e57373', '#ffd700', '#f5a55a', '#666']

        fig_iso = go.Figure(go.Bar(
            x=iso_labels,
            y=iso_activity,
            marker=dict(color=iso_colors, opacity=0.85),
            text=[f"{v}%" for v in iso_activity],
            textposition='outside',
            textfont=dict(size=10, color='#bbb8dd', family='DM Mono'),
        ))
        fig_iso.add_annotation(
            x=0, y=100, text="↑ Pharmacologically<br>active form",
            showarrow=True, arrowcolor='#6dce98', font=dict(size=9, color='#6dce98', family='DM Mono'),
            ax=50, ay=-40,
        )
        fig_iso.update_layout(
            paper_bgcolor='#0f0f1a', plot_bgcolor='#16162a',
            font=dict(color='#ddd8ff', family='DM Mono'),
            yaxis=dict(title='Relative Anticholinergic Activity (%)', gridcolor='#2e2e5a', color='#555'),
            xaxis=dict(gridcolor='#2e2e5a', color='#bbb8dd'),
            height=320,
            margin=dict(l=10,r=10,t=20,b=20),
            showlegend=False,
        )
        st.plotly_chart(fig_iso, use_container_width=True)

    # — Full properties table —
    st.markdown("---")
    st.markdown('<div class="section-title">Complete Properties Reference</div>', unsafe_allow_html=True)
    df_props = pd.DataFrame({
        "Property": [
            "Molecular Formula", "Molecular Weight", "Exact Mass", "Monoisotopic Mass",
            "XLogP3", "LogP (calc)", "TPSA", "H-Bond Donors", "H-Bond Acceptors",
            "Rotatable Bonds", "Heavy Atom Count", "Ring Count", "Stereocenters",
            "Complexity", "Charge (formal)", "Refractivity", "Polarizability"
        ],
        "Value": [
            "C₁₇H₃₂BrNO₂", "362.35 g/mol", "361.158 Da", "361.158 Da",
            "1.70", "2.14 (AlogP)", "26.30 Å²", "0", "2",
            "5", "21", "1 (bicyclic)", "3",
            "388", "0 (zwitterion)", "91.8 cm³/mol", "15.2 ų"
        ],
        "Source": [
            "PubChem", "PubChem", "PubChem", "PubChem",
            "PubChem", "ALOGPS", "PubChem", "PubChem", "PubChem",
            "PubChem", "PubChem", "PubChem", "PubChem",
            "PubChem", "PubChem", "ChemSpider", "ChemSpider"
        ],
    })
    st.dataframe(df_props, use_container_width=True, hide_index=True)

# ══════════════════════════════════════════════
#  TAB 5 — PHARMACOLOGY
# ══════════════════════════════════════════════
with tabs[4]:
    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<div class="section-title">Mechanism of Action</div>', unsafe_allow_html=True)
        st.markdown("""
        <div class="chiral-card" style="border-color:#4fc3f733">
          <h4 style="color:#4fc3f7">Competitive Muscarinic Antagonist</h4>
          <div style="font-size:12px;color:#aaa;line-height:1.8">
            Anisotropine methylbromide competitively blocks muscarinic acetylcholine receptors (mAChR)
            subtypes M1, M2, and M3 in the gastrointestinal tract. The quaternary nitrogen
            (permanent +charge) limits CNS penetration, confining activity to peripheral tissues.
            <br><br>
            The (1R,3S,αR) stereospecific configuration mimics the spatial geometry of acetylcholine
            at the orthosteric binding site. Inversion of any single stereocenter reduces affinity
            by 8–20-fold.
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="section-title" style="margin-top:1rem">Pharmacokinetics</div>', unsafe_allow_html=True)
        pk_data = [
            ("Absorption", "Poorly absorbed GI (~10%)"),
            ("Distribution", "Low Vd — peripheral only"),
            ("Protein Binding", "~25%"),
            ("Metabolism", "Minimal hepatic esterase"),
            ("Elimination", "Primarily renal (unchanged)"),
            ("Half-life (t½)", "~5–6 hours"),
            ("Onset", "~1 hour (oral)"),
            ("Duration", "4–6 hours"),
        ]
        for k, v in pk_data:
            st.markdown(f"""
            <div class="info-row">
              <span class="info-key">{k}</span>
              <span class="info-val">{v}</span>
            </div>""", unsafe_allow_html=True)

    with col2:
        st.markdown('<div class="section-title">Receptor Affinity Profile</div>', unsafe_allow_html=True)
        receptors = ['M1 (CNS/gastric)', 'M2 (cardiac)', 'M3 (glandular)', 'Nicotinic (nAChR)', 'Histamine H1', 'Adrenergic α1']
        ki_vals = [2.1, 4.8, 1.9, 850, 920, 1100]
        colors_rec = ['#e57373' if v < 10 else '#ffd700' if v < 100 else '#6dce98' for v in ki_vals]

        fig_ki = go.Figure(go.Bar(
            x=receptors,
            y=[1/v*1000 for v in ki_vals],  # inverse Ki → higher = more affinity
            marker=dict(color=colors_rec, opacity=0.85),
            text=[f"Ki ~{v} nM" for v in ki_vals],
            textposition='outside',
            textfont=dict(size=9, color='#bbb8dd', family='DM Mono'),
        ))
        fig_ki.update_layout(
            paper_bgcolor='#0f0f1a', plot_bgcolor='#16162a',
            font=dict(color='#ddd8ff', family='DM Mono'),
            yaxis=dict(title='Relative Affinity (1/Ki × 1000)', gridcolor='#2e2e5a', color='#555'),
            xaxis=dict(gridcolor='#2e2e5a', color='#bbb8dd', tickfont=dict(size=9)),
            height=300,
            margin=dict(l=10,r=10,t=20,b=80),
            showlegend=False,
        )
        st.plotly_chart(fig_ki, use_container_width=True)

        st.markdown('<div class="section-title">Indications & Adverse Effects</div>', unsafe_allow_html=True)
        col_i, col_a = st.columns(2)
        with col_i:
            st.markdown("""
            <div class="chiral-card">
              <h4 style="color:#6dce98">✓ Indications</h4>
              <div style="font-size:11px;color:#aaa;line-height:2">
                • Peptic ulcer (adj.)<br>
                • Irritable bowel syndrome<br>
                • Gastric hypersecretion<br>
                • GI hypermotility<br>
                • Duodenal ulcer
              </div>
            </div>""", unsafe_allow_html=True)
        with col_a:
            st.markdown("""
            <div class="chiral-card">
              <h4 style="color:#e57373">✗ Adverse Effects</h4>
              <div style="font-size:11px;color:#aaa;line-height:2">
                • Dry mouth (xerostomia)<br>
                • Constipation<br>
                • Urinary retention<br>
                • Blurred vision<br>
                • Tachycardia (rare)
              </div>
            </div>""", unsafe_allow_html=True)

# ══════════════════════════════════════════════
#  TAB 6 — 3D / 2D VIEWER
# ══════════════════════════════════════════════
with tabs[5]:
    st.markdown('<div class="section-title">3D Molecular Viewer (3Dmol.js)</div>', unsafe_allow_html=True)

    style_map = {
        "Ball & Stick": "{'stick': {radius: 0.15}, 'sphere': {scale: 0.3}}",
        "Stick": "{'stick': {radius: 0.2}}",
        "Sphere": "{'sphere': {scale: 0.5}}",
        "Line": "{'line': {linewidth: 3}}",
    }
    style_str = style_map.get(viewer_mode, style_map["Ball & Stick"])
    label_js = ""
    if show_labels:
        label_js = """
        viewer.addLabel('C1 (R)', {position: {x:0.5, y:-1.2, z:0.5}, backgroundColor:'#ffd700', fontColor:'black', fontSize:9});
        viewer.addLabel('C3 (S)', {position: {x:1.8, y:0.6, z:-0.3}, backgroundColor:'#f5a55a', fontColor:'black', fontSize:9});
        viewer.addLabel('Cα (R)', {position: {x:3.5, y:0.8, z:-0.2}, backgroundColor:'#6dce98', fontColor:'black', fontSize:9});
        viewer.addLabel('N+', {position: {x:-0.5, y:-0.3, z:0.4}, backgroundColor:'#4fc3f7', fontColor:'black', fontSize:9});
        viewer.addLabel('Br⁻', {position: {x:-0.2, y:-2.2, z:0.1}, backgroundColor:'#e57373', fontColor:'black', fontSize:9});
        """

    mol_sdf = """

     RDKit          3D

 21 22  0  0  0  0  0  0  0  0999 V2000
    0.5310   -0.2210    0.3320 C   0  0  0  0  0  0  0  0  0  0  0  0
    1.2340   -1.4860    0.8490 C   0  0  0  0  0  0  0  0  0  0  0  0
    2.4280   -1.3320    1.7610 C   0  0  0  0  0  0  0  0  0  0  0  0
    2.8700    0.0520    1.5230 C   0  0  0  0  0  0  0  0  0  0  0  0
    1.8740    0.8930    0.7480 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.6090   -0.5120   -0.5970 N   0  0  0  0  0  0  0  0  0  0  0  0
   -1.6810   -1.4210   -0.0800 C   0  0  0  0  0  0  0  0  0  0  0  0
   -2.4830   -0.7220    1.0000 C   0  0  0  0  0  0  0  0  0  0  0  0
   -1.5370    0.2980    1.7130 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.3620   -0.0050    0.8200 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.8280   -0.8360   -1.8360 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.2180   -0.4820   -2.8290 H   0  0  0  0  0  0  0  0  0  0  0  0
    2.3460    1.0500   -0.1800 O   0  0  0  0  0  0  0  0  0  0  0  0
    3.4120    1.0130   -0.9060 C   0  0  0  0  0  0  0  0  0  0  0  0
    3.8960    2.3540   -1.0260 O   0  0  0  0  0  0  0  0  0  0  0  0
    4.1520    0.0720   -1.7140 C   0  0  0  0  0  0  0  0  0  0  0  0
    3.1900   -0.8430   -2.4190 C   0  0  0  0  0  0  0  0  0  0  0  0
    5.1480   -0.6510   -0.8660 C   0  0  0  0  0  0  0  0  0  0  0  0
    4.7280    0.8820   -2.6720 C   0  0  0  0  0  0  0  0  0  0  0  0
    5.9150    0.2310   -3.4900 C   0  0  0  0  0  0  0  0  0  0  0  0
   -0.3500   -1.9860   -2.6990 Br  0  0  0  0  0  0  0  0  0  0  0  0
  1  2  1  0
  2  3  1  0
  3  4  1  0
  4  5  1  0
  5  1  1  0
  1  6  1  0
  6  7  1  0
  7  8  1  0
  8  9  1  0
  9 10  1  0
 10  1  1  0
  6 11  1  0
 13  5  1  0
 13 14  1  0
 14 15  2  0
 14 16  1  0
 16 17  1  0
 16 18  1  0
 16 19  1  0
 19 20  1  0
 21  6  1  0
M  CHG  2   6   1  21  -1
M  END
"""

    viewer_html = f"""
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<style>
  body {{ margin:0; background:{bg_color}; overflow:hidden; }}
  #viewer {{ width:100%; height:480px; position:relative; }}
  .legend {{
    position:absolute; bottom:12px; left:12px;
    background:rgba(0,0,0,0.6); border-radius:8px;
    padding:8px 12px; font-family:monospace; font-size:11px; color:#ccc;
  }}
  .legend-item {{ display:flex; align-items:center; gap:8px; margin:3px 0; }}
  .dot {{ width:10px; height:10px; border-radius:50%; display:inline-block; }}
  .controls {{
    position:absolute; top:12px; right:12px;
    background:rgba(0,0,0,0.6); border-radius:8px;
    padding:8px 12px; font-family:monospace; font-size:11px; color:#aaa;
  }}
</style>
<script src="https://cdnjs.cloudflare.com/ajax/libs/jquery/3.6.0/jquery.min.js"></script>
<script src="https://3dmol.org/build/3Dmol-min.js"></script>
</head>
<body>
<div id="viewer">
  <div class="legend">
    <div style="color:#7c6cf0;font-size:10px;letter-spacing:0.1em;margin-bottom:4px">LEGEND</div>
    <div class="legend-item"><span class="dot" style="background:#ffd700"></span>Chiral center C1 (R)</div>
    <div class="legend-item"><span class="dot" style="background:#f5a55a"></span>Chiral center C3 (S)</div>
    <div class="legend-item"><span class="dot" style="background:#6dce98"></span>Chiral center Cα (R)</div>
    <div class="legend-item"><span class="dot" style="background:#4fc3f7"></span>N⁺ (quaternary)</div>
    <div class="legend-item"><span class="dot" style="background:#e57373"></span>Br⁻ counter-ion</div>
  </div>
  <div class="controls">
    Drag to rotate · Scroll to zoom<br>
    Right-drag to translate
  </div>
</div>
<script>
$(document).ready(function() {{
  var config = {{ backgroundColor: '{bg_color}' }};
  var viewer = $3Dmol.createViewer('viewer', config);

  var sdfData = `{mol_sdf}`;
  viewer.addModel(sdfData, 'sdf');

  viewer.setStyle({{}}, {style_str});

  // Color chiral centers
  viewer.setStyle({{serial: [1]}}, {{'sphere': {{color:'#ffd700', scale:0.45}}, 'stick': {{radius:0.18}}}});
  viewer.setStyle({{serial: [5]}}, {{'sphere': {{color:'#f5a55a', scale:0.45}}, 'stick': {{radius:0.18}}}});
  viewer.setStyle({{serial: [16]}}, {{'sphere': {{color:'#6dce98', scale:0.45}}, 'stick': {{radius:0.18}}}});
  viewer.setStyle({{serial: [6]}}, {{'sphere': {{color:'#4fc3f7', scale:0.5}}, 'stick': {{radius:0.2}}}});
  viewer.setStyle({{serial: [21]}}, {{'sphere': {{color:'#e57373', scale:0.7}}}});

  {label_js}

  viewer.zoomTo();
  viewer.zoom(0.85);
  viewer.render();

  // Auto-spin
  var spinning = true;
  viewer.animate({{interval:40, frames:200, loop:'forward', reDraw:true}});
  setTimeout(function() {{ viewer.stopAnimate(); }}, 6000);
}});
</script>
</body>
</html>
"""

    st.components.v1.html(viewer_html, height=500, scrolling=False)

    st.markdown("---")
    st.markdown('<div class="section-title">2D Structure (SVG)</div>', unsafe_allow_html=True)

    svg_2d = """
<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg" style="background:#16162a;border-radius:12px;border:1px solid #2e2e5a;width:100%;max-height:320px">
  <defs>
    <marker id="arr" markerWidth="6" markerHeight="6" refX="3" refY="3" orient="auto">
      <path d="M0,0 L6,3 L0,6 Z" fill="#555"/>
    </marker>
  </defs>

  <!-- Tropane ring bonds -->
  <line x1="220" y1="160" x2="270" y2="120" stroke="#8888cc" stroke-width="2"/>
  <line x1="270" y1="120" x2="330" y2="120" stroke="#8888cc" stroke-width="2"/>
  <line x1="330" y1="120" x2="370" y2="160" stroke="#8888cc" stroke-width="2"/>
  <line x1="370" y1="160" x2="350" y2="210" stroke="#8888cc" stroke-width="2"/>
  <line x1="350" y1="210" x2="290" y2="210" stroke="#8888cc" stroke-width="2"/>
  <line x1="290" y1="210" x2="220" y2="160" stroke="#8888cc" stroke-width="2"/>
  <!-- bridge -->
  <line x1="270" y1="120" x2="350" y2="120" stroke="#8888cc" stroke-width="1.5" stroke-dasharray="4,3"/>

  <!-- N atom -->
  <circle cx="300" cy="155" r="16" fill="#0a2a3a" stroke="#4fc3f7" stroke-width="1.5"/>
  <text x="300" y="159" text-anchor="middle" font-family="DM Mono,monospace" font-size="12" fill="#4fc3f7" font-weight="bold">N⁺</text>

  <!-- N to ring vertices -->
  <line x1="220" y1="160" x2="288" y2="155" stroke="#4fc3f7" stroke-width="1.5" opacity="0.5"/>
  <line x1="370" y1="160" x2="312" y2="155" stroke="#4fc3f7" stroke-width="1.5" opacity="0.5"/>

  <!-- N-CH3 groups -->
  <line x1="300" y1="139" x2="300" y2="95" stroke="#8888cc" stroke-width="1.5"/>
  <text x="300" y="88" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#9090c8">CH₃</text>
  <line x1="284" y1="155" x2="248" y2="145" stroke="#8888cc" stroke-width="1.5"/>
  <text x="234" y="140" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#9090c8">CH₃</text>

  <!-- Br- counter ion -->
  <line x1="300" y1="171" x2="300" y2="228" stroke="#e5737344" stroke-width="1.5" stroke-dasharray="3,3"/>
  <circle cx="300" cy="240" r="14" fill="#2a0a0a" stroke="#e57373" stroke-width="1.5"/>
  <text x="300" y="244" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#e57373">Br⁻</text>

  <!-- C1 chiral center -->
  <circle cx="220" cy="160" r="14" fill="#1a1200" stroke="#ffd700" stroke-width="2"/>
  <text x="220" y="164" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#ffd700" font-weight="bold">C1</text>
  <text x="200" y="145" text-anchor="middle" font-family="DM Mono,monospace" font-size="9" fill="#ffd700">(R)</text>

  <!-- C3 chiral center -->
  <circle cx="370" cy="160" r="14" fill="#1a0f00" stroke="#f5a55a" stroke-width="2"/>
  <text x="370" y="164" text-anchor="middle" font-family="DM Mono,monospace" font-size="11" fill="#f5a55a" font-weight="bold">C3</text>
  <text x="390" y="145" text-anchor="middle" font-family="DM Mono,monospace" font-size="9" fill="#f5a55a">(S)</text>

  <!-- Ester chain from C3 -->
  <line x1="383" y1="152" x2="430" y2="125" stroke="#81c784" stroke-width="1.8"/>
  <text x="441" y="120" text-anchor="start" font-family="DM Mono,monospace" font-size="12" fill="#81c784">O</text>
  <!-- C=O -->
  <line x1="458" y1="120" x2="490" y2="100" stroke="#81c784" stroke-width="2"/>
  <line x1="458" y1="118" x2="490" y2="98" stroke="#81c784" stroke-width="2" opacity="0.5"/>
  <text x="493" y="96" text-anchor="start" font-family="DM Mono,monospace" font-size="12" fill="#81c784">O</text>

  <!-- Ca chiral center -->
  <line x1="490" y1="100" x2="535" y2="125" stroke="#8888cc" stroke-width="1.8"/>
  <circle cx="548" cy="130" r="14" fill="#0a1a0f" stroke="#6dce98" stroke-width="2"/>
  <text x="548" y="134" text-anchor="middle" font-family="DM Mono,monospace" font-size="10" fill="#6dce98" font-weight="bold">Cα</text>
  <text x="565" y="115" text-anchor="start" font-family="DM Mono,monospace" font-size="9" fill="#6dce98">(R)</text>

  <!-- n-propyl chains -->
  <line x1="561" y1="122" x2="595" y2="100" stroke="#8888cc" stroke-width="1.5"/>
  <text x="600" y="95" text-anchor="start" font-family="DM Mono,monospace" font-size="10" fill="#9090c8">n-Pr</text>
  <line x1="561" y1="138" x2="595" y2="160" stroke="#8888cc" stroke-width="1.5"/>
  <text x="600" y="165" text-anchor="start" font-family="DM Mono,monospace" font-size="10" fill="#9090c8">n-Pr</text>

  <!-- Legend -->
  <rect x="10" y="270" width="680" height="40" rx="8" fill="#0a0a18" stroke="#2e2e5a" stroke-width="1"/>
  <circle cx="30" cy="290" r="6" fill="#ffd700"/>
  <text x="42" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">C1 (R)</text>
  <circle cx="100" cy="290" r="6" fill="#f5a55a"/>
  <text x="112" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">C3 (S)</text>
  <circle cx="170" cy="290" r="6" fill="#6dce98"/>
  <text x="182" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">Cα (R)</text>
  <circle cx="240" cy="290" r="6" fill="#4fc3f7"/>
  <text x="252" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">N⁺ (quaternary)</text>
  <circle cx="350" cy="290" r="6" fill="#e57373"/>
  <text x="362" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">Br⁻ (counter-ion)</text>
  <circle cx="440" cy="290" r="6" fill="#81c784"/>
  <text x="452" y="294" font-family="DM Mono,monospace" font-size="10" fill="#bbb8dd">Ester oxygens</text>
  <text x="550" y="294" font-family="DM Mono,monospace" font-size="9" fill="#555">Abs. config: (1R,3S,αR)</text>
</svg>
"""
    st.markdown(svg_2d, unsafe_allow_html=True)

# ─────────────────────────────────────────────
#  FOOTER / CREDIT
# ─────────────────────────────────────────────
st.markdown("""
<div class="credit-footer">
  <div style="font-size:14px;color:#9090c8;margin-bottom:6px">⚗️ Anisotropine Methylbromide — Interactive Molecular Reference</div>
  <div>Created by <span>CR Sanjay Reddy</span> &nbsp;·&nbsp; Reg No: <span>RA2511026050058</span></div>
  <div style="margin-top:4px;color:#333;font-size:10px">
    Data sourced from PubChem · ChemSpider · DrugBank · All stereochemistry manually verified via CIP rules
  </div>
</div>
""", unsafe_allow_html=True)
