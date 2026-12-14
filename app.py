import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title='WINDPERÚ | Simulador eólico', page_icon='🌬️', layout='wide')

# Valores regionales atribuidos al Atlas Eólico del Perú (MINEM, 2016).
# Se incluyen solo las regiones con valores explícitos en la tabla consultada.
datos = pd.DataFrame({
    'Región': ['Piura', 'Lambayeque', 'Ica', 'Arequipa', 'La Libertad', 'Cajamarca', 'Áncash', 'Lima', 'Amazonas'],
    'Potencial aprovechable (MW)': [7098, 7017, 2280, 1020, 921, 891, 708, 429, 129]
})
datos['Participación (%)'] = datos['Potencial aprovechable (MW)'] / datos['Potencial aprovechable (MW)'].sum() * 100

st.title('🌬️ WINDPERÚ')
st.subheader('Explorador del potencial eólico y simulador de generación eléctrica del Perú')
st.caption('Proyecto académico interactivo · Datos regionales y escenarios de simulación claramente diferenciados')

with st.sidebar:
    st.header('Parámetros del escenario')
    region = st.selectbox('Región de referencia', datos['Región'].tolist())
    n_turbinas = st.number_input('Número de aerogeneradores', 1, 500, 10)
    potencia_mw = st.number_input('Potencia nominal por aerogenerador (MW)', 0.1, 15.0, 3.0, 0.1)
    viento = st.slider('Velocidad del viento (m/s)', 0.0, 25.0, 8.0, 0.1)
    v_arranque = st.number_input('Velocidad de arranque (m/s)', 0.1, 10.0, 3.0, 0.1)
    v_nominal = st.number_input('Velocidad nominal (m/s)', 5.0, 20.0, 12.0, 0.1)
    v_parada = st.number_input('Velocidad de parada (m/s)', 15.0, 35.0, 25.0, 0.5)
    disponibilidad = st.slider('Disponibilidad técnica (%)', 50, 100, 97)

if not v_arranque < v_nominal < v_parada:
    st.error('Los parámetros deben cumplir: arranque < nominal < parada.')
    st.stop()

def fraccion_potencia(v):
    if v < v_arranque or v >= v_parada:
        return 0.0
    if v < v_nominal:
        return float(np.clip((v**3 - v_arranque**3) / (v_nominal**3 - v_arranque**3), 0, 1))
    return 1.0

p_instalada = n_turbinas * potencia_mw
p_por_turbina = potencia_mw * fraccion_potencia(viento)
p_total = p_por_turbina * n_turbinas
e_anual = p_total * 8760 * disponibilidad / 100
factor_capacidad = (e_anual / (p_instalada * 8760) * 100) if p_instalada else 0
fila = datos.loc[datos['Región'] == region].iloc[0]

st.info(f"**{region}:** potencial eólico aprovechable reportado en la tabla del Atlas Eólico: **{fila['Potencial aprovechable (MW)']:,.0f} MW**. Este valor no equivale a capacidad instalada ni a producción eléctrica real.")
cols = st.columns(4)
cols[0].metric('Potencia instalada', f'{p_instalada:,.1f} MW')
cols[1].metric('Potencia estimada', f'{p_total:,.2f} MW')
cols[2].metric('Energía anual equivalente', f'{e_anual:,.0f} MWh')
cols[3].metric('Factor de capacidad equivalente', f'{factor_capacidad:.1f}%')

t1, t2, t3, t4 = st.tabs(['Resumen nacional', 'Simulador', 'Datos regionales', 'Fuentes y metodología'])
with t1:
    st.subheader('Potencial eólico aprovechable por región')
    fig = px.bar(datos.sort_values('Potencial aprovechable (MW)'), x='Potencial aprovechable (MW)', y='Región', orientation='h', color='Potencial aprovechable (MW)', color_continuous_scale='Tealgrn')
    fig.update_layout(coloraxis_showscale=False, yaxis_title='', xaxis_title='MW')
    st.plotly_chart(fig, use_container_width=True)
    st.metric('Suma de las regiones mostradas', f"{datos['Potencial aprovechable (MW)'].sum():,.0f} MW")
    st.markdown('[Consultar Global Wind Atlas – Perú](https://globalwindatlas.info/es/area/Peru/)')
with t2:
    st.subheader('Curva de potencia simplificada')
    st.warning('Modelo didáctico: curva genérica cúbica entre velocidad de arranque y nominal; potencia nominal hasta velocidad de parada. No es una curva certificada de fabricante ni un pronóstico horario.')
    velocidades = np.linspace(0, max(30, v_parada + 2), 200)
    curva = [potencia_mw * fraccion_potencia(v) for v in velocidades]
    fig = go.Figure(go.Scatter(x=velocidades, y=curva, mode='lines', name='Potencia por turbina'))
    fig.add_vline(x=viento, line_dash='dash', annotation_text=f'Viento elegido: {viento:.1f} m/s')
    fig.update_layout(xaxis_title='Velocidad del viento (m/s)', yaxis_title='Potencia (MW)', title='Curva de potencia genérica')
    st.plotly_chart(fig, use_container_width=True)
    st.caption('La energía anual equivalente supone que la velocidad seleccionada se mantiene constante durante el año y aplica la disponibilidad configurada. No representa la variabilidad estacional del viento.')
with t3:
    st.dataframe(datos.sort_values('Potencial aprovechable (MW)', ascending=False), use_container_width=True, hide_index=True)
    st.download_button('Descargar tabla CSV', datos.to_csv(index=False).encode('utf-8-sig'), 'potencial_eolico_regional.csv', 'text/csv')
with t4:
    st.markdown('''
### Fuentes
- MINEM, **Atlas Eólico del Perú** (2016): fuente atribuida para los valores regionales reproducidos en esta aplicación.
- [Atlas Eólico del Perú – SINIA](https://sinia.minam.gob.pe/documentos/atlas-eolico-peru)
- [Estudio del Atlas Eólico – PROSEMER](https://mef.gob.pe/prosemer/web/estudio/atlas-e%C3%B3lico-del-per%C3%BA/5)
- [Global Wind Atlas – Perú](https://globalwindatlas.info/es/area/Peru/)

### Limitaciones
- La tabla muestra solo las regiones con un valor explícito en la fuente consultada; las regiones omitidas no equivalen a potencial cero.
- Los valores de potencial no son mediciones en tiempo real ni capacidad actualmente instalada.
- La simulación utiliza una curva genérica y una velocidad elegida por el usuario. Para un estudio técnico se necesitan series de viento validadas a la altura del buje, curva certificada del aerogenerador, pérdidas del parque, disponibilidad real y restricciones de conexión.
''')

st.divider()
st.caption('WINDPERÚ · Herramienta académica de exploración y simulación ilustrativa del recurso eólico.')
