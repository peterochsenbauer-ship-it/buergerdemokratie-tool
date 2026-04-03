# 🏙️ Demokratie-Simulator: Wirtschafts-Check Migration

**Zahlen kennen keine Ideologie.** Dieses interaktive Tool wurde entwickelt, um komplexe gesellschaftspolitische Debatten durch mathematische Modellierung zu versachlichen. Ursprünglich aus der "VS-Waage" (Bürgerplattform Villingen-Schwenningen) entstanden, bietet dieser Simulator eine faktenbasierte Entscheidungshilfe auf nationaler Ebene.

## 🚀 Über das Tool
Der Simulator erlaubt es Nutzern, verschiedene Szenarien der Migrationspolitik (vom Status Quo bis zur vollständigen Remigration) durchzuspielen. Das Programm berechnet in Echtzeit, wie sich diese Änderungen auf zwei entscheidende Säulen auswirken:
1. **Fiskalischer Effekt:** Direkte Einsparungen oder Kosten im Sozialhaushalt.
2. **Wirtschaftlicher Effekt:** Auswirkungen auf das Bruttoinlandsprodukt (BIP), den Arbeitsmarkt und die Rentensicherheit.

## 📊 Szenarien
- **Status Quo (2024):** Aktuelle Datenbasis als Referenzwert.
- **Stopp irreguläre Migration:** Simulation der fiskalischen Entlastung bei Unterbindung des Zuzugs in die Sozialsysteme.
- **Vollständige Remigration:** Analyse der extremen Forderung und deren Konsequenzen für den allgemeinen Wohlstand.

## 🛠️ Technische Umsetzung
Das Tool ist in **Python** geschrieben und nutzt moderne Web-Technologien:
- **Streamlit:** Für das interaktive Web-Interface.
- **Plotly:** Für hochauflösende, dynamische Tacho-Visualisierungen (Gauges).
- **Deployment:** Gehostet via GitHub und Streamlit Cloud für maximale Transparenz.

## 📚 Datenbasis & Quellen
Die Berechnungen basieren auf öffentlich zugänglichen Daten und Studien renommierter Institutionen:
- **Statistisches Bundesamt (Destatis):** Bevölkerungsstruktur und BIP-Daten.
- **IAB (Institut für Arbeitsmarkt- und Berufsforschung):** Studien zur Wertschöpfung durch ausländische Erwerbstätige.
- **Bundesfinanzministerium (BMF):** Haushaltsrechnungen zu fluchtbezogenen Ausgaben.

## 💻 Installation (Lokal)
Falls Sie das Tool auf Ihrem eigenen Rechner testen möchten:

1. Repository klonen oder ZIP herunterladen.
2. Notwendige Bibliotheken installieren:
   ```bash
   pip install streamlit plotly pandas
