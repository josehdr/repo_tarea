import streamlit as st

def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def promedio(numeros):
    return sum(numeros) / len(numeros)

st.title("Calculadora")

opcion = st.selectbox("Que quieres hacer", ["Sumar", "Restar", "Promedio"])

if opcion == "Promedio":
    texto = st.text_input("Numeros separados por coma", "10, 20, 30")
    if texto:
        numeros = [float(n) for n in texto.split(",") if n.strip()]
        st.write("Promedio:", promedio(numeros))
else:
    a = st.number_input("Primer numero", value=0.0)
    b = st.number_input("Segundo numero", value=0.0)
    if opcion == "Sumar":
        st.write("Resultado:", suma(a, b))
    else:
        st.write("Resultado:", resta(a, b))