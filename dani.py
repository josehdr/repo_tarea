import streamlit as st

st.title('Inicio de Sesion')



contraseñas= {
    'Daniel': 9999,
    'Mariana': 5678,
    'Jose': 9012,
    'Freda': 9481,
    'Viviana':6767,
    'Geidi': 6666
}
nombre = st.text_input("Ingrese su nombre: ")
contraseña = st.number_input("Ingrese su contraseña: ", step=1, value=0)

if nombre in contraseñas and contraseñas[nombre] == contraseña:
    st.success(f"Bienvenido, {nombre}!")
else:
    st.error('Contraseña incorrecta o usuario no encontrado')

