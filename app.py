from datetime import datetime
import pandas as pd
import requests
import streamlit as st

st.set_page_config(page_title="Registro de Cervezas", page_icon="🍺")
st.title("🍺 Registro de Cervezas")

WEBHOOK_URL = "https://script.google.com/macros/s/AKfycby2K3W6uVtUQAOwY8muwItOihvR4DlaEtyd-6scgL-bMDd-ahNdD101WUbCXCJzjCKp/exec"

with st.form("registro_form", clear_on_submit=True):
  formato = st.selectbox(
      "Formato",
      ["Caña (200ml)", "Tercio / Botellín (330ml)", "Pinta (500ml)", "Lata"],
  )
  estilo = st.text_input("Estilo o marca (opcional)", placeholder="Ej. IPA, Lager")
  notas = st.text_input("Contexto / Lugar (opcional)")
  enviado = st.form_submit_button("Guardar cerveza")

  if enviado:
    datos = {
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "formato": formato,
        "estilo": estilo,
        "notas": notas,
    }
    respuesta = requests.post(WEBHOOK_URL, json=datos)
    if respuesta.status_code == 200:
      st.success("¡Cerveza registrada!")
    else:
      st.error("Error al guardar.")

# Mostrar últimos registros
try:
  filas = requests.get(WEBHOOK_URL).json()
  if len(filas) > 1:
    df = pd.DataFrame(filas[1:], columns=filas[0])
    st.subheader("Últimos registros")
    st.dataframe(df.tail(5), use_container_width=True)
except Exception:
  pass
