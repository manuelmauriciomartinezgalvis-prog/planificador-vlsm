"""Capa visual de la aplicación: estilos y bloques HTML. No contiene lógica de red."""
import streamlit as st

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap');

:root {
  --cyan: #0284C7; --azul: #1D4ED8; --violeta: #6D28D9; --verde: #047857;
  --tinta: #0B1A33; --tenue: #44546F; --borde: #D5DEEA; --tarjeta: #FFFFFF;
}
html, body, [class*="css"], .stMarkdown, .stTextInput, .stTextArea, button, input, textarea {
  font-family: 'Inter', system-ui, -apple-system, sans-serif !important;
}
code, pre, .stCode { font-family: 'JetBrains Mono', ui-monospace, monospace !important; }

/* Fondo claro con un brillo suave */
.stApp {
  background:
    radial-gradient(1100px 520px at 90% -12%, rgba(2, 132, 199, 0.10), transparent 60%),
    radial-gradient(900px 480px at -10% 0%, rgba(109, 40, 217, 0.07), transparent 60%),
    #F4F7FB;
  background-attachment: fixed;
}
.stApp::before {
  content: ""; position: fixed; inset: 0; pointer-events: none; z-index: 0;
  background-image: radial-gradient(rgba(11, 26, 51, 0.07) 1px, transparent 1px);
  background-size: 26px 26px;
  mask-image: linear-gradient(180deg, rgba(0,0,0,.8), transparent 55%);
}
.block-container { padding-top: 2.2rem; max-width: 1280px; position: relative; z-index: 1; }
footer, [data-testid="stDecoration"] { display: none !important; }
header[data-testid="stHeader"] { background: transparent; }
.stApp, .stMarkdown p, label, .stCaption { color: var(--tinta); }
[data-testid="stCaptionContainer"], .stCaption { color: var(--tenue) !important; }

/* Hero: bloque de color intenso, texto blanco (máximo contraste con luz fuerte) */
.hero {
  position: relative; overflow: hidden; border-radius: 24px; padding: 34px 38px 30px;
  background:
    radial-gradient(520px 260px at 100% 0%, rgba(56, 189, 248, 0.55), transparent 70%),
    radial-gradient(520px 280px at 0% 110%, rgba(139, 92, 246, 0.55), transparent 70%),
    linear-gradient(135deg, #0B2A6B 0%, #1D4ED8 55%, #0369A1 100%);
  box-shadow: 0 24px 60px -24px rgba(29, 78, 216, 0.55);
  margin-bottom: 26px; color: #FFFFFF;
}
.hero::after {
  content: ""; position: absolute; inset: 0; pointer-events: none;
  background-image: radial-gradient(rgba(255,255,255,0.16) 1px, transparent 1px); background-size: 22px 22px;
  mask-image: linear-gradient(90deg, transparent 35%, rgba(0,0,0,.9));
}
.hero > * { position: relative; z-index: 1; }
.hero .chips { display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 16px; }
.chip {
  font-size: 12px; font-weight: 700; letter-spacing: .05em; text-transform: uppercase;
  padding: 5px 11px; border-radius: 999px; color: #FFFFFF;
  background: rgba(255, 255, 255, 0.16); border: 1px solid rgba(255, 255, 255, 0.45);
}
.chip.v { background: rgba(167, 139, 250, 0.35); }
.chip.g { background: rgba(52, 211, 153, 0.30); }
.hero .ceja { color: #BAE6FD; font-size: 13px; font-weight: 800; letter-spacing: .14em;
  text-transform: uppercase; margin-bottom: 8px; }
.hero h1 {
  font-size: 46px; line-height: 1.08; font-weight: 800; margin: 0 0 10px; letter-spacing: -0.02em;
  color: #FFFFFF !important; text-shadow: 0 2px 18px rgba(0, 0, 0, 0.18);
}
.hero h1 .acento { color: #7DE3FF; }
.hero p.sub { color: #E8F1FF; font-size: 17px; margin: 0 0 22px; max-width: 820px; }
.flujo { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; }
.paso-flujo {
  display: flex; align-items: center; gap: 8px; padding: 9px 14px; border-radius: 12px;
  background: #FFFFFF; color: var(--tinta); font-size: 14px; font-weight: 600;
  box-shadow: 0 6px 18px -8px rgba(0, 0, 0, 0.35);
}
.paso-flujo .t { font-size: 10px; font-weight: 800; letter-spacing: .08em; text-transform: uppercase;
  padding: 3px 7px; border-radius: 6px; color: #FFFFFF; }
.paso-flujo.ia .t { background: var(--violeta); }
.paso-flujo.cod .t { background: var(--azul); }
.paso-flujo.us .t { background: var(--verde); }
.flecha { color: #FFFFFF; font-size: 20px; font-weight: 700; }

/* Encabezados de paso */
.paso { display: flex; align-items: center; gap: 14px; margin: 30px 0 12px; }
.paso .n {
  width: 42px; height: 42px; border-radius: 12px; display: grid; place-items: center;
  font-weight: 800; font-size: 19px; color: #FFFFFF;
  background: linear-gradient(135deg, var(--cyan), var(--azul));
  box-shadow: 0 10px 24px -10px rgba(29, 78, 216, 0.8);
}
.paso h3 { margin: 0 !important; padding: 0 !important; font-size: 25px; font-weight: 800; color: var(--tinta) !important; }
.paso .s { color: var(--tenue); font-size: 15px; margin-top: 2px; }
.paso h3 a, .paso [data-testid="stHeaderActionElements"] { display: none !important; }

.origen {
  display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px; border-radius: 999px;
  font-size: 13px; font-weight: 700; margin-bottom: 10px;
  background: #EDE9FE; border: 1px solid #C4B5FD; color: #4C1D95;
}
.origen.reglas { background: #FEF3C7; border-color: #FCD34D; color: #78350F; }
.origen .punto { width: 8px; height: 8px; border-radius: 50%; background: currentColor; }

/* Tarjetas de métricas */
.kpis { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin: 6px 0 18px; }
.kpi {
  border-radius: 16px; padding: 16px 18px; background: var(--tarjeta); border: 1px solid var(--borde);
  box-shadow: 0 10px 30px -18px rgba(11, 26, 51, 0.35);
}
.kpi .l { color: var(--tenue); font-size: 12px; font-weight: 700; letter-spacing: .06em; text-transform: uppercase; }
.kpi .v { font-size: 27px; font-weight: 800; color: var(--tinta); margin-top: 4px; letter-spacing: -0.01em;
  overflow-wrap: anywhere; line-height: 1.15; }
.kpi .v.c { color: var(--azul); }
.barra { height: 7px; border-radius: 99px; background: #E3EAF3; margin-top: 10px; overflow: hidden; }
.barra > span { display: block; height: 100%; border-radius: 99px;
  background: linear-gradient(90deg, var(--cyan), var(--violeta)); }

/* Controles */
.stButton > button[kind="primary"], .stDownloadButton > button {
  border: 0 !important; border-radius: 12px !important; font-weight: 700 !important;
  padding: .62rem 1.3rem !important;
  background: linear-gradient(135deg, #0369A1 0%, #1D4ED8 100%) !important;
  box-shadow: 0 12px 26px -12px rgba(29, 78, 216, 0.9);
  transition: transform .15s ease, box-shadow .15s ease, filter .15s ease;
}
.stButton > button[kind="primary"] p, .stDownloadButton > button p { color: #FFFFFF !important; font-weight: 700 !important; }
.stDownloadButton > button { background: linear-gradient(135deg, #1D4ED8, #6D28D9) !important; }
.stButton > button[kind="primary"]:hover, .stDownloadButton > button:hover {
  transform: translateY(-1px); filter: brightness(1.08);
}
.stTextArea textarea {
  font-size: 16px !important; line-height: 1.55 !important; border-radius: 14px !important; color: var(--tinta) !important;
  background: #FFFFFF !important; border: 1.5px solid #B9C8DC !important;
  box-shadow: 0 8px 24px -18px rgba(11, 26, 51, 0.4);
}
.stTextArea textarea:focus { border-color: var(--azul) !important; box-shadow: 0 0 0 3px rgba(29, 78, 216, 0.15) !important; }

/* Tablas, pestañas, expanders y código */
[data-testid="stDataFrame"], [data-testid="stDataEditor"] {
  border-radius: 14px; overflow: hidden; border: 1px solid var(--borde); background: #FFFFFF;
  box-shadow: 0 10px 30px -20px rgba(11, 26, 51, 0.35);
}
.stTabs [role="tablist"] {
  gap: 6px; padding: 6px; border-radius: 14px; background: #FFFFFF; border: 1px solid var(--borde) !important;
  box-shadow: 0 8px 24px -18px rgba(11, 26, 51, 0.35);
}
.stTabs [role="tab"] { border-radius: 10px; padding: 8px 14px !important; color: var(--tenue); border: 0 !important; }
.stTabs [role="tab"] p { font-weight: 700; }
.stTabs [role="tab"][aria-selected="true"] {
  background: linear-gradient(135deg, #0369A1, #1D4ED8);
}
.stTabs [role="tab"][aria-selected="true"] p { color: #FFFFFF !important; }
.stTabs [role="tab"]::after { display: none !important; }
.stTabs [data-baseweb="tab-highlight"], .stTabs [data-baseweb="tab-border"] { display: none; }
[data-testid="stExpander"] details { border-radius: 14px !important; border: 1px solid var(--borde) !important;
  background: #FFFFFF; }
.stCode, [data-testid="stCode"] pre { border-radius: 14px !important; }
[data-testid="stImage"] img, [data-testid="stPyplot"] img, .stPyplot img {
  border-radius: 16px; border: 1px solid var(--borde); box-shadow: 0 10px 30px -20px rgba(11, 26, 51, 0.4); }
hr { border-color: var(--borde) !important; }

/* Barra lateral */
section[data-testid="stSidebar"] { background: #FFFFFF; border-right: 1px solid var(--borde); }
section[data-testid="stSidebar"] h2 { font-size: 15px !important; letter-spacing: .03em; color: var(--azul) !important; }
.marca { display: flex; align-items: center; gap: 12px; padding: 4px 0 14px; margin-bottom: 8px;
  border-bottom: 1px solid var(--borde); }
.marca .logo { width: 40px; height: 40px; border-radius: 12px; display: grid; place-items: center; font-size: 20px;
  background: linear-gradient(135deg, var(--cyan), var(--violeta)); box-shadow: 0 8px 20px -8px rgba(29,78,216,.7); }
.marca b { display: block; color: var(--tinta); font-size: 15px; }
.marca span { color: var(--tenue); font-size: 12px; }

.pie { margin: 46px 0 10px; padding-top: 18px; border-top: 1px solid var(--borde);
  color: var(--tenue); font-size: 13px; display: flex; justify-content: space-between; flex-wrap: wrap; gap: 8px; }

@media (max-width: 800px) {
  .hero { padding: 24px 20px; } .hero h1 { font-size: 32px; }
  .kpis { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .kpi .v { font-size: 22px; }
}
</style>
"""


def estilos() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)


def marca_lateral() -> None:
    st.markdown(
        '<div class="marca"><div class="logo">🛰️</div><div><b>Planificador VLSM</b>'
        '<span>VLSM · Cisco IOS · LLM</span></div></div>', unsafe_allow_html=True)


def hero() -> None:
    st.markdown("""
<div class="hero">
  <div class="chips">
    <span class="chip v">✦ IA generativa</span><span class="chip">Cisco IOS</span>
    <span class="chip">VLSM · /30 · /31</span><span class="chip g">OSPF · EIGRP · PPP · HDLC</span>
  </div>
  <div class="ceja">Planificador VLSM en lenguaje natural</div>
  <h1>Diseña tu red hablando.<br>Nosotros calculamos <span class="acento">el resto.</span></h1>
  <p class="sub">Describe la topología en español y obtén el plan VLSM, las operaciones AND/OR, el diagrama,
  el ancho de banda WAN y los scripts Cisco IOS listos para Packet Tracer.</p>
  <div class="flujo">
    <div class="paso-flujo us"><span class="t">Tú</span> Texto en español</div><span class="flecha">→</span>
    <div class="paso-flujo ia"><span class="t">IA</span> Extrae requisitos (JSON)</div><span class="flecha">→</span>
    <div class="paso-flujo us"><span class="t">Tú</span> Confirmas</div><span class="flecha">→</span>
    <div class="paso-flujo cod"><span class="t">Código</span> VLSM · BW · IOS</div>
  </div>
</div>""", unsafe_allow_html=True)


def paso(n: int, titulo: str, sub: str = "") -> None:
    s = f'<div class="s">{sub}</div>' if sub else ""
    st.markdown(f'<div class="paso"><div class="n">{n}</div><div><h3>{titulo}</h3>{s}</div></div>',
                unsafe_allow_html=True)


def origen(texto: str) -> None:
    clase = "origen reglas" if texto.startswith("Reglas") else "origen"
    st.markdown(f'<div class="{clase}"><span class="punto"></span>Extraído con {texto}</div>',
                unsafe_allow_html=True)


def kpis(items: list[tuple[str, str, float | None]]) -> None:
    """items: (etiqueta, valor, fracción 0..1 para barra o None)."""
    html = ['<div class="kpis">']
    for i, (etq, val, frac) in enumerate(items):
        barra = (f'<div class="barra"><span style="width:{max(0, min(1, frac)) * 100:.1f}%"></span></div>'
                 if frac is not None else "")
        html.append(f'<div class="kpi"><div class="l">{etq}</div><div class="v{" c" if i == 0 else ""}">{val}</div>'
                    f'{barra}</div>')
    html.append("</div>")
    st.markdown("".join(html), unsafe_allow_html=True)


def pie() -> None:
    st.markdown(
        '<div class="pie"><span>Telemática II · Miniproyecto TII-2 · Universidad de Pamplona</span>'
        '<span>Manuel Martínez · Diana Carolina Ramírez · Nairy Manuela Muñoz Toloza</span></div>',
        unsafe_allow_html=True)
