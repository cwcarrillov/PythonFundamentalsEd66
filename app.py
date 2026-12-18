import streamlit as st

st.title("Especialización en python for Analytics")
st.sidebar.title("Parámetros")
st.write("Elaborado por: Carlos Carrillo ")

modulo = st.sidebar.selectbox("Seleccione un módulo", ["Listas", "Arreglos", "Funciones", "POO"])

if modulo == "Listas":
  st.write("Te encuentras en el módulo de Listas")
elif modulo == "Arreglos":
  st.write("Te encuentras en el módulo de Arreglos")
elif modulo == "Funciones":
  st.write("Te encuentras en el módulo de Funciones")
else:
  st.write("Te encuentras en el módulo de POO")
  
