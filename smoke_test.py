import os, streamlit as st, pandas as pd

st.title("Smoke test")
st.caption("Prueba mínima para validar entorno en Streamlit Cloud.")

st.write("Python:", os.popen("python --version").read().strip())
st.write("Archivos en raíz:", os.listdir("."))

csv_name = "CLV.csv"
if csv_name in os.listdir("."):
    try:
        df = pd.read_csv(csv_name, delimiter=";")
        st.success(f"{csv_name} leído correctamente")
        st.write("Filas:", len(df), "Columnas:", len(df.columns))
    except Exception as e:
        st.error(f"Error leyendo {csv_name}: {e}")
else:
    st.warning(f"No se encuentra {csv_name} en la raíz del repo")
