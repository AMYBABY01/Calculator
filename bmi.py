"""BMI calculator: a single-file Streamlit app.

Run with:  streamlit run bmi_calculator.py
Only Streamlit is required. Styling is done with inline CSS, so no extra files are needed.
"""
import streamlit as st

st.set_page_config(page_title="BMI Calculator", page_icon="⚖️", layout="centered")

# ---------- Styling (forces a light look so it renders the same in any Streamlit theme) ----------
st.markdown(
    """
<style>
:root {
  --ink: #14303A;
  --muted: #5B7480;
  --line: #D5E0DE;
  --card: #FFFFFF;
  --bg: #EEF3F1;
  --under: #4C8FBF;
  --normal: #2F9E7A;
  --over: #E0A526;
  --obese: #D4583F;
  --display: "Avenir Next", "Segoe UI", "Helvetica Neue", system-ui, sans-serif;
  color-scheme: light;
}

html, body, .stApp { font-family: system-ui, "Segoe UI", "Helvetica Neue", sans-serif; color: var(--ink); }
.stApp { background: var(--bg); }
header[data-testid="stHeader"], footer, #MainMenu { display: none; }
.block-container { max-width: 680px; padding-top: 3rem; padding-bottom: 4rem; }

h1.title {
  font-family: var(--display); font-weight: 800; font-size: 2.7rem; line-height: 1.05;
  letter-spacing: -0.03em; margin: 0 0 .5rem 0; color: var(--ink);
}
p.lede { color: var(--muted); font-size: 1.05rem; margin: 0 0 2rem 0; max-width: 46ch; }

/* Inputs */
.stNumberInput label p, .stRadio label p, .stRadio div[role="radiogroup"] p {
  color: var(--ink) !important; font-weight: 500;
}
.stNumberInput div[data-baseweb="input"] {
  border: 1px solid var(--line); border-radius: 10px; background: var(--card);
}
.stNumberInput div[data-baseweb="input"]:focus-within {
  border-color: var(--normal); box-shadow: 0 0 0 3px rgba(47,158,122,.2);
}
.stNumberInput input { background: var(--card) !important; color: var(--ink) !important; font-size: 1.1rem; }
.stNumberInput button { background: var(--card) !important; color: var(--ink) !important; }
.stRadio div[role="radiogroup"] { gap: .25rem 1rem; }

/* Result card */
.result { background: var(--card); border-radius: 18px; padding: 2rem 2rem 1.6rem; margin-top: 1.5rem;
  border: 1px solid var(--line); }
.bmi-row { display: flex; align-items: baseline; gap: 1rem; flex-wrap: wrap; }
.bmi-num { font-family: var(--display); font-weight: 800; font-size: 5.5rem;
  line-height: .95; letter-spacing: -0.05em; color: var(--accent); }
.bmi-cat { font-family: var(--display); font-weight: 600; font-size: 1.6rem; color: var(--ink); }
.bmi-note { color: var(--muted); margin: .8rem 0 2.2rem; max-width: 52ch; }

.gauge { position: relative; display: flex; height: 14px; }
.gauge .seg { height: 100%; }
.gauge .seg:first-child { border-radius: 7px 0 0 7px; }
.gauge .seg:nth-child(4) { border-radius: 0 7px 7px 0; }
.marker { position: absolute; top: -9px; width: 4px; height: 32px; margin-left: -2px;
  background: var(--ink); border-radius: 2px; box-shadow: 0 0 0 3px var(--card); }

.legend { display: grid; grid-template-columns: repeat(4, 1fr); gap: .5rem; margin-top: 1.4rem; }
.legend div { font-size: .85rem; color: var(--muted); padding-top: .55rem; border-top: 3px solid var(--c); }
.legend b { display: block; color: var(--ink); font-weight: 700; }

.healthy { margin-top: 1.8rem; padding-top: 1.2rem; border-top: 1px solid var(--line); color: var(--muted); }
.healthy b { color: var(--ink); }

.empty { border: 2px dashed var(--line); border-radius: 18px; padding: 2rem; margin-top: 1.5rem;
  color: var(--muted); text-align: center; }

.fine { color: var(--muted); font-size: .8rem; margin-top: 2rem; max-width: 60ch; }

@media (max-width: 560px) {
  h1.title { font-size: 2.1rem; }
  .bmi-num { font-size: 4.2rem; }
  .legend { grid-template-columns: repeat(2, 1fr); }
}
</style>
""",
    unsafe_allow_html=True,
)


def html(block: str) -> str:
    """Strip indentation and blank lines so Markdown never treats the HTML as a code block."""
    return "\n".join(line.strip() for line in block.splitlines() if line.strip())


# ---------- Logic ----------
LBS_PER_KG = 2.20462

CATEGORIES = [
    # (upper bound, label, colour variable, note)
    (18.5, "Underweight", "--under", "Your BMI is below the healthy range."),
    (25.0, "Healthy weight", "--normal", "Your BMI is in the healthy range."),
    (30.0, "Overweight", "--over", "Your BMI is above the healthy range."),
    (float("inf"), "Obese", "--obese", "Your BMI is well above the healthy range."),
]


def to_kg(weight: float, unit: str) -> float:
    return weight / LBS_PER_KG if unit == "lbs" else weight


def to_m(height: float, unit: str) -> float:
    return height / 100 if unit == "cm" else height


def categorize(bmi: float):
    for upper, label, colour, note in CATEGORIES:
        if bmi < upper:
            return label, colour, note


# ---------- Header ----------
st.markdown('<h1 class="title">Body mass index</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="lede">Enter your weight and height in the units you know. '
    "Your result updates as you type.</p>",
    unsafe_allow_html=True,
)

# ---------- Inputs ----------
col_w, col_h = st.columns(2, gap="large")

with col_w:
    weight_unit = st.radio("Weight unit", ["kg", "lbs"], horizontal=True, key="wu")
    weight = st.number_input(
        f"Weight ({weight_unit})", min_value=0.0, value=None, step=0.5,
        placeholder="e.g. 70" if weight_unit == "kg" else "e.g. 154",
    )

with col_h:
    height_unit = st.radio("Height unit", ["cm", "m"], horizontal=True, key="hu")
    height = st.number_input(
        f"Height ({height_unit})", min_value=0.0, value=None,
        step=1.0 if height_unit == "cm" else 0.01,
        placeholder="e.g. 170" if height_unit == "cm" else "e.g. 1.70",
    )

# ---------- Result ----------
if not weight or not height:
    st.markdown(
        '<div class="empty">Enter your weight and height to see your BMI.</div>',
        unsafe_allow_html=True,
    )
else:
    kg, m = to_kg(weight, weight_unit), to_m(height, height_unit)

    if not (0.5 <= m <= 2.8):
        hint = "between 50 and 280 cm" if height_unit == "cm" else "between 0.5 and 2.8 m"
        st.warning(f"That height looks off. Enter a value {hint}.")
    elif not (2 <= kg <= 500):
        st.warning("That weight looks off. Check the number and the unit you selected.")
    else:
        bmi = kg / (m ** 2)
        label, colour, note = categorize(bmi)

        # The gauge runs from BMI 10 to 40
        lo, hi = 10.0, 40.0
        pos = (min(max(bmi, lo), hi) - lo) / (hi - lo) * 100
        widths = [18.5 - lo, 25 - 18.5, 30 - 25, hi - 30]
        total = sum(widths)
        segs = "".join(
            f'<div class="seg" style="width:{w / total * 100:.2f}%;background:var({c})"></div>'
            for w, c in zip(widths, ["--under", "--normal", "--over", "--obese"])
        )

        ranges = ["Under 18.5", "18.5 to 24.9", "25 to 29.9", "30 and over"]
        legend = "".join(
            f'<div style="--c:var({c[2]})"><b>{c[1]}</b>{r}</div>'
            for c, r in zip(CATEGORIES, ranges)
        )

        # Healthy weight range for this height, in the user's weight unit
        lo_w, hi_w = 18.5 * m ** 2, 24.9 * m ** 2
        if weight_unit == "lbs":
            lo_w, hi_w = lo_w * LBS_PER_KG, hi_w * LBS_PER_KG
        healthy = f"At your height, a healthy weight is <b>{lo_w:.0f} to {hi_w:.0f} {weight_unit}</b>."

        st.markdown(
            html(
                f"""
                <div class="result" style="--accent:var({colour})">
                  <div class="bmi-row">
                    <div class="bmi-num">{bmi:.1f}</div>
                    <div class="bmi-cat">{label}</div>
                  </div>
                  <p class="bmi-note">{note}</p>
                  <div class="gauge">{segs}<div class="marker" style="left:{pos:.2f}%"></div></div>
                  <div class="legend">{legend}</div>
                  <div class="healthy">{healthy}</div>
                </div>
                """
            ),
            unsafe_allow_html=True,
        )

st.markdown(
    '<p class="fine">BMI is a general screening measure. It does not account for muscle mass, '
    "age or body composition. Talk to a health professional about your own situation.</p>",
    unsafe_allow_html=True,
)