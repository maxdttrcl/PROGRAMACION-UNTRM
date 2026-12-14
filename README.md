# WINDPERÚ – Explorador y simulador de energía eólica del Perú

Aplicación web académica desarrollada con **Python y Streamlit** para explorar valores regionales de potencial eólico y simular, de manera didáctica, la generación estimada de un parque eólico.

## Funcionalidades

- Comparación gráfica del potencial eólico regional.
- Selección de región y parámetros de un parque eólico.
- Estimación de potencia y energía anual equivalente.
- Curva de potencia genérica interactiva.
- Descarga de la tabla regional en CSV.
- Fuentes y limitaciones metodológicas documentadas.

## Ejecutar localmente

Requiere Python 3.10 o superior.

```bash
pip install -r requirements.txt
streamlit run app.py
```

La aplicación se abrirá en `http://localhost:8501`.

## Publicar en Streamlit Community Cloud

1. Crea un repositorio público en GitHub.
2. Sube `app.py`, `requirements.txt` y `README.md` a la raíz del repositorio.
3. Entra a [Streamlit Community Cloud](https://share.streamlit.io/).
4. Conecta GitHub y selecciona **Create app**.
5. Selecciona el repositorio, la rama principal y `app.py` como archivo principal.
6. Pulsa **Deploy**.

## Datos y metodología

Los valores regionales de potencial aprovechable se atribuyen al **Atlas Eólico del Perú (MINEM, 2016)**. Se incluyen únicamente las regiones para las que se dispone de un valor explícito en la tabla utilizada; las regiones omitidas no deben interpretarse como potencial cero.

El simulador emplea una curva de potencia genérica simplificada. La energía anual equivalente se calcula usando la potencia estimada para la velocidad de viento seleccionada, 8 760 horas por año y la disponibilidad configurada. Es un escenario ilustrativo, no una predicción basada en mediciones meteorológicas horarias ni una garantía de producción.

Para una evaluación técnica se requieren series de viento validadas a la altura del buje, curva certificada del aerogenerador, pérdidas por estela, disponibilidad real, restricciones ambientales y condiciones de conexión a la red.

## Fuentes

- [Atlas Eólico del Perú – SINIA](https://sinia.minam.gob.pe/documentos/atlas-eolico-peru)
- [Estudio del Atlas Eólico del Perú – PROSEMER](https://mef.gob.pe/prosemer/web/estudio/atlas-e%C3%B3lico-del-per%C3%BA/5)
- [Global Wind Atlas – Perú](https://globalwindatlas.info/es/area/Peru/)

## Estructura

```text
WINDPERU/
├── app.py
├── requirements.txt
└── README.md
```

Proyecto académico. Verifica las fuentes y los parámetros antes de utilizar resultados en un informe técnico.
