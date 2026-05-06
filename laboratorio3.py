"""
DataInsight Analytics – Laboratorio 3
Ejercicio 6: Exploración y Análisis de Múltiples Conjuntos de Datos

Curso       : CC2005 – Algoritmos y Programación Básica, Universidad del Valle de Guatemala
              Ingeniería – Departamento de Ciencias de la Computación

Colaboradores:
    - Santiago André Luján Reyes
    - Juan Manuel Cerezo Flores
    

Descripción:
    Programa de análisis de datos desarrollado con Streamlit para cuatro
    conjuntos de datos simultáneos: Vehículos Eléctricos, Gimnasio,
    Videojuegos y Netflix. Incluye exploración inicial, filtrado
    interactivo, visualizaciones y preguntas clave de análisis.


Fecha de entrega: 05/05/2026
================================================================================
"""

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os

st.set_page_config(page_title="DataInsight Analytics", layout="wide")
st.title("DataInsight Analytics – Laboratorio 3")


BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PATHS = {
    "ev":      os.path.join(BASE_DIR, "Electric_Vehicle_Population.csv"),
    "gym":     os.path.join(BASE_DIR, "GymExerciseTracking.csv"),
    "steam":   os.path.join(BASE_DIR, "steam_store_data_2024.csv"),
    "netflix": os.path.join(BASE_DIR, "netflix_titles.csv"),
}


@st.cache_data
def load_data():
   
    ev = pd.read_csv(PATHS["ev"])
    ev.columns = ev.columns.str.strip()
    ev = ev.rename(columns={"VIN (1-10)": "VIN", "Model Year": "Model_Year",
                             "Electric Utility": "Electric_Utility"})
    ev["Model_Year"]     = pd.to_numeric(ev["Model_Year"],     errors="coerce")
    ev["Electric_Range"] = pd.to_numeric(ev["Electric_Range"], errors="coerce")
    ev["Base_MSRP"]      = pd.to_numeric(ev["Base_MSRP"],      errors="coerce")

    
    gym = pd.read_csv(PATHS["gym"])
    gym.columns = gym.columns.str.strip()
    gym = gym.rename(columns={
        "Session_Duration (hours)":      "Session_Duration",
        "Workout_Frequency (days/week)": "Workout_Frequency",
        "Weight (kg)":                   "Weight_kg",
        "Height (m)":                    "Height_m",
        "Water_Intake (liters)":         "Water_Intake",
    })

    
    steam = pd.read_csv(PATHS["steam"])
    steam.columns = steam.columns.str.strip()
    steam["price"] = (steam["price"].astype(str)
                      .str.replace("$", "", regex=False)
                      .str.strip()
                      .replace({"Free": "0", "free": "0"}))
    steam["price"] = pd.to_numeric(steam["price"], errors="coerce")
    steam["salePercentage"] = (steam["salePercentage"].astype(str)
                               .str.replace("%", "", regex=False)
                               .str.replace("-", "", regex=False)
                               .str.strip())
    steam["salePercentage"] = pd.to_numeric(steam["salePercentage"], errors="coerce")

    
    netflix = pd.read_csv(PATHS["netflix"])
    netflix.columns = netflix.columns.str.strip()
    netflix["date_added"]  = netflix["date_added"].astype(str).str.strip()
    netflix["year_added"]  = pd.to_datetime(netflix["date_added"], errors="coerce").dt.year
    netflix["duration_num"] = netflix["duration"].str.extract(r"(\d+)")[0].astype(float)

    return ev, gym, steam, netflix


ev_orig, gym_orig, steam_orig, netflix_orig = load_data()

for key, df in [("ev", ev_orig), ("gym", gym_orig),
                ("steam", steam_orig), ("netflix", netflix_orig)]:
    if key not in st.session_state:
        st.session_state[key] = df.copy()

ev      = st.session_state["ev"]
gym     = st.session_state["gym"]
steam   = st.session_state["steam"]
netflix = st.session_state["netflix"]


st.header("Sección 1 – Lectura y Exploración Inicial")

for nombre, df in [("Vehículos Eléctricos", ev), ("Gimnasio", gym),
                   ("Videojuegos (Steam)", steam), ("Netflix", netflix)]:
    with st.expander(nombre, expanded=False):
        ca, cb = st.columns(2)
        ca.metric("Filas", df.shape[0])
        cb.metric("Columnas", df.shape[1])
        st.write("**Nombres de columnas:**", list(df.columns))
        st.subheader("Primeras 6 filas")
        st.dataframe(df.head(6), use_container_width=True)
        st.subheader("Estadísticas de variables numéricas")
        st.dataframe(df.describe(), use_container_width=True)


st.header("Sección 2 – Ingreso de Nuevos Datos")

with st.expander("Agregar registro – Gimnasio", expanded=False):
    c1, c2, c3 = st.columns(3)
    with c1:
        g_age   = st.number_input("Age",              10,  100,  25,   key="g_age")
        g_gen   = st.selectbox("Gender", ["Male","Female"],             key="g_gen")
        g_wt    = st.number_input("Weight (kg)",  30.0, 200.0, 70.0,   key="g_wt")
        g_ht    = st.number_input("Height (m)",    1.0,   2.5,  1.70,  key="g_ht")
        g_bmi   = st.number_input("BMI",          10.0,  60.0, 24.0,   key="g_bmi")
    with c2:
        g_mbpm  = st.number_input("Max_BPM",       60, 220, 180,       key="g_mbpm")
        g_abpm  = st.number_input("Avg_BPM",       60, 220, 140,       key="g_abpm")
        g_rbpm  = st.number_input("Resting_BPM",   40, 120,  65,       key="g_rbpm")
        g_sd    = st.number_input("Session_Duration (h)", 0.25, 6.0, 1.0, key="g_sd")
        g_cal   = st.number_input("Calories_Burned", 0.0, 3000.0, 500.0, key="g_cal")
    with c3:
        g_wtype = st.selectbox("Workout_Type", ["Cardio","Strength","Yoga","HIIT"], key="g_wtype")
        g_fat   = st.number_input("Fat_Percentage",  0.0, 100.0, 20.0, key="g_fat")
        g_water = st.number_input("Water_Intake (L)", 0.0, 10.0,  2.5, key="g_water")
        g_wfreq = st.number_input("Workout_Frequency (días/sem)", 1, 7, 3, key="g_wfreq")
        g_exp   = st.selectbox("Experience_Level", [1, 2, 3],           key="g_exp")

    if st.button("Agregar al Gimnasio"):
        new_row = {"Age": g_age, "Gender": g_gen, "Weight_kg": g_wt, "Height_m": g_ht,
                   "Max_BPM": g_mbpm, "Avg_BPM": g_abpm, "Resting_BPM": g_rbpm,
                   "Session_Duration": g_sd, "Calories_Burned": g_cal,
                   "Workout_Type": g_wtype, "Fat_Percentage": g_fat,
                   "Water_Intake": g_water, "Workout_Frequency": g_wfreq,
                   "Experience_Level": g_exp, "BMI": g_bmi}
        st.session_state["gym"] = pd.concat(
            [st.session_state["gym"], pd.DataFrame([new_row])], ignore_index=True)
        st.success(f"Registro añadido. Total filas: {len(st.session_state['gym'])}")

with st.expander("Agregar registro – Netflix", expanded=False):
    c1, c2 = st.columns(2)
    with c1:
        n_type = st.selectbox("Type", ["Movie","TV Show"], key="n_type")
        n_title    = st.text_input("Title",     "New Title",         key="n_title")
        n_director = st.text_input("Director",  "Unknown",           key="n_dir")
        n_cast     = st.text_input("Cast",      "Unknown",           key="n_cast")
        n_country  = st.text_input("Country",   "United States",     key="n_country")
        n_date     = st.text_input("Date Added","January 1, 2024",   key="n_date")
    with c2:
        n_year     = st.number_input("Release Year", 1900, 2025, 2024, key="n_year")
        n_rating   = st.selectbox("Rating",
            ["G","PG","PG-13","R","NC-17","TV-Y","TV-Y7","TV-Y7-FV",
             "TV-G","TV-PG","TV-14","TV-MA"],                         key="n_rating")
        n_duration = st.text_input("Duration",  "90 min",            key="n_dur")
        n_listed   = st.text_input("Listed In", "Dramas",            key="n_listed")
        n_desc     = st.text_area("Description","Descripción.",       key="n_desc")

    if st.button("Agregar a Netflix"):
        parts = str(n_duration).split()
        dur_num_val = float(parts[0]) if parts and parts[0].isdigit() else None
        yr_ts = pd.to_datetime(n_date, errors="coerce")
        new_row = {"show_id": f"s{len(st.session_state['netflix'])+1}",
                   "type": n_type, "title": n_title, "director": n_director,
                   "cast": n_cast, "country": n_country, "date_added": n_date,
                   "release_year": n_year, "rating": n_rating,
                   "duration": n_duration, "listed_in": n_listed, "description": n_desc,
                   "year_added": yr_ts.year if not pd.isna(yr_ts) else None,
                   "duration_num": dur_num_val}
        st.session_state["netflix"] = pd.concat(
            [st.session_state["netflix"], pd.DataFrame([new_row])], ignore_index=True)
        st.success(f"Registro añadido. Total filas: {len(st.session_state['netflix'])}")

ev = st.session_state["ev"]; gym = st.session_state["gym"]
steam = st.session_state["steam"]; netflix = st.session_state["netflix"]


st.header("Sección 3 – Filtrado de Datos")

with st.expander("Filtros – Vehículos Eléctricos", expanded=False):
    st.subheader("Filtro 1: Model_Year anterior al año ingresado")
    year_f = st.slider("Año límite (exclusivo)", 2000, 2025, 2020, key="ev_yr")
    res = ev[ev["Model_Year"] < year_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

    st.subheader("Filtro 2: Base_MSRP inferior al valor ingresado ($)")
    msrp_f = st.slider("Precio máximo ($)", 0, 845000, 50000, step=500, key="ev_msrp")
    res = ev[ev["Base_MSRP"] < msrp_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

with st.expander("Filtros – Gimnasio", expanded=False):
    st.subheader("Filtro 1: Calories_Burned ≥ valor ingresado")
    cal_f = st.number_input("Mínimo de calorías", min_value=0.0, value=500.0, key="gym_cal")
    res = gym[gym["Calories_Burned"] >= cal_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

    st.subheader("Filtro 2: Fat_Percentage ≤ valor ingresado (%)")
    fat_f = st.slider("Porcentaje máximo de grasa (%)", 0.0, 100.0, 25.0, key="gym_fat")
    res = gym[gym["Fat_Percentage"] <= fat_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

with st.expander("Filtros – Videojuegos (Steam)", expanded=False):
    st.subheader("Filtro 1: Precio superior al valor ingresado ($)")
    price_f = st.number_input("Precio mínimo ($)", min_value=0.0, value=20.0, key="st_price")
    res = steam[steam["price"] > price_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

    st.subheader("Filtro 2: Porcentaje de descuento menor al valor ingresado (%)")
    disc_f = st.number_input("Descuento máximo (%)", min_value=0.0, max_value=100.0,
                             value=50.0, key="st_disc")
    res = steam[steam["salePercentage"] < disc_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)

with st.expander("Filtros – Netflix", expanded=False):
    st.subheader("Filtro 1: Películas con duración mayor al valor ingresado (min)")
    dur_f = st.number_input("Duración mínima (minutos)", min_value=0, value=90, key="nf_dur")
    movies = netflix[netflix["type"] == "Movie"]
    res = movies[movies["duration_num"] > dur_f]
    st.write(f"**Películas encontradas:** {len(res)}")
    st.dataframe(res, use_container_width=True)

    st.subheader("Filtro 2: Contenido añadido antes del año ingresado")
    yr_add_f = st.slider("Año límite (exclusivo)", 2000, 2025, 2020, key="nf_yr")
    res = netflix[netflix["year_added"] < yr_add_f]
    st.write(f"**Registros encontrados:** {len(res)}")
    st.dataframe(res, use_container_width=True)


st.header("Sección 4 – Exploración Avanzada")

def ev_rango(r):
    if pd.isna(r): return "Sin dato"
    return "Bajo" if r < 100 else ("Medio" if r <= 250 else "Alto")

def gym_nivel(f):
    if pd.isna(f): return "Sin dato"
    return "Baja" if f < 3 else ("Moderada" if f <= 5 else "Alta")

def steam_gama(p):
    if pd.isna(p): return "Sin precio"
    return "Baja" if p < 10 else ("Media" if p <= 24 else "Alta")

NINOS        = {"G","TV-Y","TV-G","TV-Y7","TV-Y7-FV"}
ADOLESCENTES = {"PG","TV-PG"}
ADU_JOVENES  = {"PG-13","TV-14"}
ADULTOS      = {"R","TV-MA","NC-17"}

def nf_audiencia(r):
    if r in NINOS:          return "Niños"
    if r in ADOLESCENTES:   return "Adolescentes"
    if r in ADU_JOVENES:    return "Adultos Jóvenes"
    if r in ADULTOS:        return "Adultos"
    return "Sin clasificar"

st.session_state["ev"]["RangoCategoria"]    = st.session_state["ev"]["Electric_Range"].apply(ev_rango)
st.session_state["gym"]["NivelFrecuencia"]  = st.session_state["gym"]["Workout_Frequency"].apply(gym_nivel)
st.session_state["steam"]["GamaJuego"]      = st.session_state["steam"]["price"].apply(steam_gama)
st.session_state["netflix"]["TipoAudiencia"]= st.session_state["netflix"]["rating"].apply(nf_audiencia)

ev = st.session_state["ev"]; gym = st.session_state["gym"]
steam = st.session_state["steam"]; netflix = st.session_state["netflix"]

ORDER = {
    "RangoCategoria":  ["Bajo","Medio","Alto","Sin dato"],
    "NivelFrecuencia": ["Baja","Moderada","Alta","Sin dato"],
    "GamaJuego":       ["Baja","Media","Alta","Sin precio"],
    "TipoAudiencia":   ["Niños","Adolescentes","Adultos Jóvenes","Adultos","Sin clasificar"],
}
COLORS = ["#4C72B0","#DD8452","#55A868","#C44E52","#8172B2"]

def bloque_avanzado(df, cat_col, etiqueta, titulo_ds):
    presentes = [c for c in ORDER[cat_col] if c in df[cat_col].unique()]
    conteo = df[cat_col].value_counts().reindex(presentes, fill_value=0)

    st.subheader("Conteo por categoría")
    df_c = conteo.rename("Cantidad").reset_index()
    df_c.columns = [etiqueta, "Cantidad"]
    st.dataframe(df_c, use_container_width=True)

    st.subheader("Gráfico de barras")
    fig, ax = plt.subplots(figsize=(8, 4))
    bars = ax.bar(conteo.index, conteo.values, color=COLORS[:len(conteo)],
                  edgecolor="white", linewidth=0.8)
    ax.set_title(f"Registros por {etiqueta} – {titulo_ds}", fontsize=13, fontweight="bold")
    ax.set_xlabel(etiqueta, fontsize=11)
    ax.set_ylabel("Cantidad de registros", fontsize=11)
    ax.tick_params(axis="x", rotation=15)
    for b in bars:
        ax.annotate(f"{int(b.get_height())}",
                    (b.get_x() + b.get_width()/2, b.get_height()),
                    ha="center", va="bottom", fontsize=10)
    st.pyplot(fig); plt.close(fig)

with st.expander("Exploración Avanzada – Vehículos Eléctricos", expanded=False):
    bloque_avanzado(ev, "RangoCategoria", "Rango Eléctrico", "Vehículos Eléctricos")
    st.subheader("Análisis agrupado por RangoCategoria")
    presentes = [c for c in ORDER["RangoCategoria"] if c in ev["RangoCategoria"].unique()]
    grp = (ev.groupby("RangoCategoria")
             .agg(Media_Base_MSRP=("Base_MSRP","mean"),
                  Media_Model_Year=("Model_Year","mean"),
                  DesvEst_ElecRange=("Electric_Range","std"))
             .reindex(presentes).reset_index())
    st.dataframe(grp, use_container_width=True)

with st.expander("Exploración Avanzada – Gimnasio", expanded=False):
    bloque_avanzado(gym, "NivelFrecuencia", "Nivel de Frecuencia", "Gimnasio")
    st.subheader("Análisis agrupado por NivelFrecuencia")
    presentes = [c for c in ORDER["NivelFrecuencia"] if c in gym["NivelFrecuencia"].unique()]
    grp = (gym.groupby("NivelFrecuencia")
              .agg(Media_Session_Duration=("Session_Duration","mean"),
                   Media_Experience_Level=("Experience_Level","mean"),
                   DesvEst_BMI=("BMI","std"))
              .reindex(presentes).reset_index())
    st.dataframe(grp, use_container_width=True)

with st.expander("Exploración Avanzada – Videojuegos (Steam)", expanded=False):
    bloque_avanzado(steam, "GamaJuego", "Gama del Juego", "Videojuegos (Steam)")
    st.subheader("Análisis agrupado por GamaJuego")
    presentes = [c for c in ORDER["GamaJuego"] if c in steam["GamaJuego"].unique()]
    grp = (steam.groupby("GamaJuego")
               .agg(Media_Precio=("price","mean"),
                    Media_Descuento_pct=("salePercentage","mean"),
                    DesvEst_Precio=("price","std"))
               .reindex(presentes).reset_index())
    st.dataframe(grp, use_container_width=True)

with st.expander("Exploración Avanzada – Netflix", expanded=False):
    bloque_avanzado(netflix, "TipoAudiencia", "Tipo de Audiencia", "Netflix")
    st.subheader("Análisis agrupado por TipoAudiencia")
    presentes = [c for c in ORDER["TipoAudiencia"] if c in netflix["TipoAudiencia"].unique()]
    def tipo_comun(x):
        vc = x.value_counts(); return vc.idxmax() if len(vc) > 0 else "N/A"
    grp = (netflix.groupby("TipoAudiencia")
                  .agg(Tipo_Mas_Comun=("type", tipo_comun),
                       Duracion_Promedio=("duration_num","mean"))
                  .reindex(presentes).reset_index())
    st.dataframe(grp, use_container_width=True)


st.header("Sección 5 – Preguntas Clave")

with st.expander("Preguntas – Vehículos Eléctricos", expanded=False):
    st.subheader("P1: ¿Los vehículos con mayor rango eléctrico pertenecen a los modelos más recientes?")
    corr1 = ev[["Electric_Range","Model_Year"]].corr().loc["Electric_Range","Model_Year"]
    presentes = [c for c in ORDER["RangoCategoria"] if c in ev["RangoCategoria"].unique()]
    st.dataframe(ev.groupby("RangoCategoria")[["Electric_Range","Model_Year"]]
                   .mean().reindex(presentes))
    st.metric("Correlación Electric_Range vs Model_Year", f"{corr1:.4f}")
    if corr1 > 0.3:
        st.success("Correlación positiva moderada/fuerte: los modelos más recientes tienden a tener mayor rango eléctrico.")
    elif corr1 > 0:
        st.info("Correlación positiva débil: la tendencia existe pero no es marcada.")
    else:
        st.warning("Sin correlación clara entre el año del modelo y el rango eléctrico.")

    st.subheader("P2: ¿Los vehículos con mayor precio base tienden a tener mayor rango eléctrico?")
    corr2 = ev[["Base_MSRP","Electric_Range"]].corr().loc["Base_MSRP","Electric_Range"]
    st.dataframe(ev.groupby("RangoCategoria")[["Base_MSRP","Electric_Range"]]
                   .mean().reindex(presentes))
    st.metric("Correlación Base_MSRP vs Electric_Range", f"{corr2:.4f}")
    if corr2 > 0.3:
        st.success("Correlación positiva: los vehículos más caros tienden a tener mayor rango eléctrico.")
    else:
        st.warning("Correlación débil: el precio no predice consistentemente el rango eléctrico.")

with st.expander("Preguntas – Gimnasio", expanded=False):
    st.subheader("P1: ¿Mayor calorías quemadas corresponde a sesiones más largas?")
    corr3 = gym[["Calories_Burned","Session_Duration"]].corr().loc["Calories_Burned","Session_Duration"]
    presentes = [c for c in ORDER["NivelFrecuencia"] if c in gym["NivelFrecuencia"].unique()]
    st.dataframe(gym.groupby("NivelFrecuencia")[["Calories_Burned","Session_Duration"]]
                    .mean().reindex(presentes))
    st.metric("Correlación Calories_Burned vs Session_Duration", f"{corr3:.4f}")
    if corr3 > 0.5:
        st.success("Correlación positiva fuerte: sesiones más largas queman más calorías.")
    elif corr3 > 0.2:
        st.info("Correlación positiva moderada.")
    else:
        st.warning("Correlación débil: la duración no explica bien las calorías quemadas.")

    st.subheader("P2: ¿Menor grasa corporal → mayor nivel de experiencia?")
    corr4 = gym[["Fat_Percentage","Experience_Level"]].corr().loc["Fat_Percentage","Experience_Level"]
    st.dataframe(gym.groupby("Experience_Level")[["Fat_Percentage"]].mean().reset_index())
    st.metric("Correlación Fat_Percentage vs Experience_Level", f"{corr4:.4f}")
    if corr4 < -0.2:
        st.success("Correlación negativa: a mayor experiencia, menor porcentaje de grasa.")
    else:
        st.warning("Correlación débil: la relación no es clara en estos datos.")

with st.expander("Preguntas – Videojuegos (Steam)", expanded=False):
    st.subheader("P1: ¿Son los juegos de gama alta mejor calificados (allReviews)?")
    review_por_gama = (steam.groupby(["GamaJuego","allReviews"]).size()
                            .reset_index(name="Cantidad"))
    st.dataframe(review_por_gama, use_container_width=True)
    top_review = (steam.groupby("GamaJuego")["allReviews"]
                       .agg(lambda x: x.value_counts().idxmax() if len(x.value_counts()) > 0 else "N/A")
                       .reset_index())
    top_review.columns = ["GamaJuego","Reseña más frecuente"]
    st.write("**Reseña más frecuente por gama:**"); st.dataframe(top_review)
    st.info("Compara la columna 'Reseña más frecuente' entre gamas para determinar cuál tiene mejor valoración.")

    st.subheader("P2: ¿Cuál es el rango de precios de los juegos con mejores calificaciones?")
    buenos = steam[steam["allReviews"].astype(str).str.contains("Positive", na=False)]
    if len(buenos) > 0:
        st.write(f"Juegos con reseñas que contienen 'Positive': **{len(buenos)}**")
        col1, col2, col3 = st.columns(3)
        col1.metric("Precio mínimo",   f"${buenos['price'].min():.2f}")
        col2.metric("Precio promedio", f"${buenos['price'].mean():.2f}")
        col3.metric("Precio máximo",   f"${buenos['price'].max():.2f}")
        st.dataframe(buenos[["title","price","salePercentage","allReviews"]]
                     .sort_values("price").reset_index(drop=True), use_container_width=True)
    else:
        st.info("No se encontraron juegos con reseña que contenga 'Positive'.")

with st.expander("Preguntas – Netflix", expanded=False):
    st.subheader("P1: Los 10 títulos más recientes añadidos al catálogo")
    recientes = (netflix.dropna(subset=["year_added"])
                        .sort_values("year_added", ascending=False)
                        [["title","type","year_added","date_added","country"]]
                        .drop_duplicates("title").head(10).reset_index(drop=True))
    st.dataframe(recientes, use_container_width=True)

    st.subheader("P2: Países con más producciones en la plataforma")
    paises = (netflix["country"].dropna().str.split(",").explode()
              .str.strip().value_counts().head(15).reset_index())
    paises.columns = ["País","Cantidad"]
    st.dataframe(paises, use_container_width=True)
    fig2, ax2 = plt.subplots(figsize=(9, 5))
    ax2.barh(paises["País"][::-1], paises["Cantidad"][::-1], color="#4C72B0", edgecolor="white")
    ax2.set_title("Top 15 países con más producciones en Netflix", fontsize=13, fontweight="bold")
    ax2.set_xlabel("Cantidad de títulos")
    st.pyplot(fig2); plt.close(fig2)


st.header("Sección 6 – Guardado de Resultados")
st.write("Presiona el botón para guardar los cuatro CSV actualizados "
         "(con registros añadidos y nuevas columnas categóricas) en la misma carpeta del script.")

if st.button("Guardar los 4 archivos CSV actualizados"):
    for fname, df in [
        ("Electric_Vehicle_Population_Actualizado.csv", st.session_state["ev"]),
        ("GymExerciseTracking_Actualizado.csv",         st.session_state["gym"]),
        ("steam_store_data_2024_Actualizado.csv",       st.session_state["steam"]),
        ("netflix_titles_Actualizado.csv",              st.session_state["netflix"]),
    ]:
        path = os.path.join(BASE_DIR, fname)
        df.to_csv(path, index=False)
        st.success(f"**{fname}** — {len(df)} filas → `{path}`")

st.caption("DataInsight Analytics · CC2005 · Universidad del Valle de Guatemala · Semestre I 2025")
