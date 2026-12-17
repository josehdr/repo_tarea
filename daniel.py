import streamlit as st

st.title('Inicio de Sesion')



contraseñas= {
    'Daniel': 1234,
    'Mariana': 1111,
    'Jose': 2512,
    'Fredo': 3333,
    'Viviana':6767,
    'Viviana': 5555,
    'Geidi': 6666
}
nombre = st.text_input("Ingrese su nombre: ")
contraseña = st.number_input("Ingrese su contraseña: ", step=1, value=0)

if nombre in contraseñas and contraseñas[nombre] == contraseña:
    st.success(f"Bienvenido, {nombre}!")
else:
    st.error('Contraseña incorrecta o usuario no encontrado')

