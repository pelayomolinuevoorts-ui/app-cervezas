from datetime import datetime
import pandas as pd
import streamlit as st
from streamlit_gsheets import GSheetsConnection

st.set_page_config(page_title="Registro de Cervezas", page_icon="🍺")
st.title("🍺 Registro de Cervezas")

# Conexión con Google Sheets
conn = st.connection("gsheets", type=GSheetsConnection)

# Leer datos existentes (ttl=0 evita que guarde caché antigua)
df_existente = conn.read(ttl=0)

with st.form("registro_form", clear_on_submit=True):
  formato = st.selectbox(
      "Formato",
      ["Caña (200ml)", "Tercio / Botellín (330ml)", "Pinta (500ml)", "Lata"],
  )
  estilo = st.text_input("Estilo o marca (opcional)", placeholder="Ej. IPA, Lager")
  notas = st.text_input("Contexto / Lugar (opcional)")
  enviado = st.form_submit_button("Guardar cerveza")

  if enviado:
    nuevo_registro = pd.DataFrame([{
        "fecha_hora": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "formato": formato,
        "estilo": estilo,
        "notas": notas,
    }])
    df_actualizado = pd.concat(
        [df_existente, nuevo_registro], ignore_index=True
    )
    conn.update(data=df_actualizado)
    st.success("¡Cerveza registrada!")
    st.rerun()

st.subheader("Últimos registros")
st.dataframe(df_existente.tail(5), use_container_width=True)
