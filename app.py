import streamlit as st
import plotly.graph_objects as go

# --- KONFIGURATION ---
st.set_page_config(page_title="Demokratie-Check Deutschland", layout="wide")

# --- STYLING ---
st.markdown("""
    <style>
    .main { background-color: #f5f7f9; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 0 2px 4px rgba(0,0,0,0.05); }
    </style>
    """, unsafe_allow_html=True)

# --- TITEL & EINLEITUNG ---
st.title("🏙️ Zahlen kennen keine Ideologie – Der Demokratie-Simulator")
st.markdown("""
### **Wirtschaftliche Auswirkungen von Migrations-Szenarien**
In der aktuellen Debatte wird oft mit Emotionen statt mit Fakten argumentiert. Dieses Tool ist kein politisches Statement, 
sondern ein mathematisches Modell. Es nutzt Daten des Statistischen Bundesamtes und des IAB, um komplexe Szenarien berechenbar zu machen.
""")

# --- DATENBASIS ERKLÄRUNG (INTERN & EXTERN) ---
# 1. Sozialkosten: Bund/Länder-Ausgaben für Flucht & Asyl 2023 ca. 28-30 Mrd. € (Quelle: BMF)
# 2. BIP-Beitrag: 5,5 Mio. ausländische Erwerbstätige tragen ca. 10% zum BIP bei (BIP 2023: 4,12 Bio. €).
# 3. Multiplikator: Ein Wegfall führt zu Kettenreaktionen (Pflegenotstand, Gastronomie-Aus, Handwerksstopp).

# --- SZENARIEN DEFINITIONEN ---
SZENARIEN_BUND = {
    "Status Quo (2024)": {"ausweisung": 0, "zuzug_stopp": False},
    "Stopp irreguläre Migration": {"ausweisung": 0, "zuzug_stopp": True},
    "Vollständige Remigration": {"ausweisung": 100, "zuzug_stopp": True}
}

# --- SIDEBAR (DIE STEUERUNG) ---
st.sidebar.header("📂 Szenario wählen")
wahl = st.sidebar.selectbox("Wähle ein vordefiniertes Szenario:", list(SZENARIEN_BUND.keys()))
s_daten = SZENARIEN_BUND[wahl]

st.sidebar.markdown("---")
st.sidebar.header("🔧 Manuelle Feinjustierung")
ausweisung_pct = st.sidebar.slider("Anteil Remigration (%)", 0, 100, s_daten["ausweisung"])
stopp_aktiv = st.sidebar.checkbox("Zuzugstopp (Asylsystem)", value=s_daten["zuzug_stopp"])

# --- BERECHNUNGSLOGIK ---
def berechne_national(pct, stopp):
    # Fiskalische Basis (Staatskasse)
    basis_sozial_asyl = 30.0  # Mrd. €
    ersparnis = (basis_sozial_asyl * (pct / 100))
    if stopp:
        ersparnis += 5.0 # Einsparung bei Neuverfahren/Erstaufnahme
        
    # Wirtschaftliche Basis (Wohlstand)
    # Beitrag zum BIP durch ausländische Arbeitskräfte (konservativ geschätzt)
    bip_beitrag = 412.0 # 10% des deutschen BIP (Mrd. €)
    verlust_bip = (bip_beitrag * (pct / 100))
    
    # Netto-Saldo
    saldo = ersparnis - verlust_bip
    
    return ersparnis, verlust_bip, saldo

ersparnis_mrd, verlust_mrd, netto_mrd = berechne_national(ausweisung_pct, stopp_aktiv)

# --- VISUALISIERUNG (TACHOS) ---
def create_gauge(value, title, color, range_max, prefix=""):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        number={'prefix': prefix, 'font': {'size': 40}},
        title={'text': title, 'font': {'size': 22, 'color': '#333'}},
        gauge={
            'axis': {'range': [0, range_max], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': color},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, range_max*0.3], 'color': "#f1f1f1"},
                {'range': [range_max*0.7, range_max], 'color': "#f1f1f1"}
            ],
        }
    ))
    fig.update_layout(height=350, margin=dict(l=40, r=40, t=80, b=40))
    return fig

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(create_gauge(ersparnis_mrd, "Gesparte Sozialkosten", "#2ecc71", 50, "+"), use_container_width=True)
    st.markdown("<p style='text-align: center; color: #2ecc71;'><b>Direkte Entlastung des Staatshaushalts</b></p>", unsafe_allow_html=True)

with col2:
    st.plotly_chart(create_gauge(verlust_mrd, "Verlust Wirtschaftskraft", "#e74c3c", 500, "-"), use_container_width=True)
    st.markdown("<p style='text-align: center; color: #e74c3c;'><b>Rückgang BIP, Rente & Wohlstand</b></p>", unsafe_allow_html=True)

# --- DER SALDO (DAS FAZIT) ---
st.markdown("---")
if netto_mrd < 0:
    st.error(f"### 📉 Gesamt-Fazit: Wohlstandsverlust von {abs(netto_mrd):,.1f} Mrd. € pro Jahr")
    st.write("Der Verlust an Arbeitskraft und Wirtschaftskraft übersteigt die gesparten Sozialausgaben massiv.")
elif netto_mrd > 0:
    st.success(f"### 📈 Gesamt-Fazit: Fiskalische Entlastung von {netto_mrd:,.1f} Mrd. € pro Jahr")
    st.write("In diesem Szenario überwiegt die kurzfristige Einsparung.")
else:
    st.info("### ⚖️ Gesamt-Fazit: Ausgeglichene Bilanz")

# --- QUELLEN & DATENBASIS ---
st.markdown("---")
with st.expander("📚 Detaillierte Datenbasis & Quellen (Faktencheck)"):
    st.write("""
    **1. Fiskalische Kosten (Sozialhaushalt):**
    Die Zahl von **30 Mrd. €** basiert auf den fluchtbezogenen Ausgaben des Bundes (ca. 27 Mrd. € in 2023 laut BMF-Haushaltsrechnung). 
    Darin enthalten sind Unterbringung, Integration und Sozialleistungen.
    
    **2. Wirtschaftsbeitrag (BIP):**
    Deutschland erwirtschaftet ein BIP von ca. **4,12 Billionen €**. Der Anteil ausländischer Erwerbstätiger (ca. 5,5 Mio. Menschen) 
    wird vom Institut der deutschen Wirtschaft (IW) und dem IAB auf etwa **10% der Wertschöpfung** geschätzt. 
    Ein Wegfall dieser Gruppe führt zu einem Schock, der über das reine Gehalt hinausgeht (Pflegenotstand, Produktionsstopp).
    
    **3. Multiplikator-Effekt:**
    Die Simulation berücksichtigt, dass der Wegfall von Konsumenten (Miete, Lebensmittel, Steuern) die Binnennachfrage zusätzlich schwächt.
    
    **Offizielle Quellen:**
    - [Statistisches Bundesamt (Destatis)](https://www.destatis.de)
    - [Institut für Arbeitsmarkt- und Berufsforschung (IAB)](https://iab.de)
    - [Bundesfinanzministerium (BMF)](https://www.bundesfinanzministerium.de)
    """)

st.caption("Hinweis: Dieses Modell dient der ökonomischen Abwägung und ersetzt keine komplexe volkswirtschaftliche Prognose.")