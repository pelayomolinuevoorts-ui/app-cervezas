from datetime import datetime
import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="Registro de Cervezas", page_icon="🍺")
st.title("🍺 Registro de Cervezas")

WEBHOOK_URL = "https://script.google.com/macros/s/AKfycbyXSoMLrGTNAGZyErgM4WAB9NSbB14L5oG7xQkZkR9a6K97PA9IwcomWUx9_WMhGFyd/exec"

# Lo ponemos fuera del form para que el selector de personas aparezca al instante al elegir Litrona
formato = st.selectbox(
    "Formato",
    [
        "Quinto / Botellín (200ml)",
        "Caña (200ml)",
        "Tercio (330ml)",
        "Pinta (500ml)",
        "Lata (330ml)",
        "Litrona (1000ml)",
    ],
)

personas_litrona = 1
if formato == "Litrona (1000ml)":
  personas_litrona = st.number_input(
      "¿Entre cuántos compartís la litrona? (1 = entera para ti)",
      min_value=1,
      max_value=10,
      value=1,
      step=1,
  )

with st.form("registro_form", clear_on_submit=True):
  estilo = st.text_input("Estilo o marca (opcional)", placeholder="Ej. IPA, Lager")
  notas = st.text_input("Contexto / Lugar (opcional)")
  enviado = st.form_submit_button("Guardar cerveza")

  if enviado:
    # Si es litrona compartida, añadimos el dato en las notas para no romper las columnas del Sheet
    nota_final = notas
    if formato == "Litrona (1000ml)" and personas_litrona > 1:
      info_compartida = f"Entre {personas_litrona}"
      nota_final = f"{info_compartida} - {notas}" if notas else info_compartida

    datos = {
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "formato": formato,
        "estilo": estilo,
        "notas": nota_final,
    }
    respuesta = requests.post(WEBHOOK_URL, json=datos, timeout=10)
    if respuesta.status_code == 200:
      st.success("¡Cerveza registrada!")
    else:
      st.error("Error al guardar.")

# Mostrar últimos registros
try:
  filas = requests.get(WEBHOOK_URL, timeout=5).json()
  if len(filas) > 1:
    df = pd.DataFrame(filas[1:], columns=filas[0])
    st.subheader("Últimos registros")
    st.dataframe(df.tail(5), use_container_width=True)
except Exception:
  pass
