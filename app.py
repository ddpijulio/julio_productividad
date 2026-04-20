from __future__ import annotations

from pathlib import Path

import pandas as pd
import streamlit as st


BASE_DIR = Path(__file__).resolve().parent
DEFAULT_EXCEL_PATH = BASE_DIR / "Sistema_Productividad_JC_PRO.xlsx"


def inject_styles() -> None:
    st.markdown(
        """
        <style>
            @import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&display=swap');

            :root {
                --bg-top: #eef4f1;
                --bg-bottom: #f7f8f4;
                --panel: rgba(255, 255, 255, 0.9);
                --panel-strong: #fffefb;
                --line: rgba(15, 23, 42, 0.08);
                --ink: #17212b;
                --muted: #5f6b76;
                --accent: #0f766e;
                --accent-soft: #14b8a6;
                --accent-dark: #134e4a;
                --danger: #b42318;
                --danger-soft: #fef3f2;
                --success: #166534;
                --warning: #9a6700;
                --warning-soft: #fff7d6;
                --shadow: 0 16px 40px rgba(15, 23, 42, 0.08);
            }

            .stApp {
                background:
                    radial-gradient(circle at top left, rgba(20, 184, 166, 0.14), transparent 26%),
                    radial-gradient(circle at top right, rgba(15, 118, 110, 0.08), transparent 22%),
                    linear-gradient(180deg, var(--bg-top) 0%, var(--bg-bottom) 42%);
                color: var(--ink);
                font-family: "Manrope", sans-serif;
            }

            .block-container {
                padding-top: 2rem;
                padding-bottom: 2rem;
                max-width: 1280px;
            }

            h1, h2, h3, [data-testid="stMetricLabel"], [data-testid="stMarkdownContainer"] {
                font-family: "Manrope", sans-serif;
            }

            [data-testid="stSidebar"] {
                background: linear-gradient(180deg, #f8fcfb 0%, #f4f6f8 100%);
                border-right: 1px solid var(--line);
            }

            [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
            [data-testid="stSidebar"] label {
                color: var(--ink);
            }

            .hero-card {
                background:
                    linear-gradient(135deg, rgba(247, 255, 252, 0.95), rgba(255, 255, 255, 0.98)),
                    linear-gradient(135deg, rgba(15, 118, 110, 0.05), rgba(20, 184, 166, 0.02));
                border: 1px solid rgba(15, 118, 110, 0.12);
                border-radius: 26px;
                padding: 1.75rem 1.8rem;
                box-shadow: var(--shadow);
                margin-bottom: 1.1rem;
                position: relative;
                overflow: hidden;
            }

            .hero-card::after {
                content: "";
                position: absolute;
                top: -32px;
                right: -24px;
                width: 180px;
                height: 180px;
                border-radius: 50%;
                background: radial-gradient(circle, rgba(20, 184, 166, 0.14), transparent 68%);
            }

            .hero-kicker {
                text-transform: uppercase;
                letter-spacing: 0.12em;
                font-size: 0.76rem;
                font-weight: 800;
                color: var(--accent);
                margin-bottom: 0.55rem;
            }

            .hero-title {
                font-size: 2.35rem;
                line-height: 1.05;
                font-weight: 800;
                color: #0f172a;
                margin: 0;
                max-width: 820px;
            }

            .hero-copy {
                font-size: 1.02rem;
                color: var(--muted);
                margin: 0.8rem 0 0 0;
                max-width: 740px;
            }

            .hero-band {
                display: inline-flex;
                gap: 0.55rem;
                flex-wrap: wrap;
                margin-top: 1rem;
            }

            .hero-pill {
                border-radius: 999px;
                padding: 0.38rem 0.72rem;
                font-size: 0.8rem;
                font-weight: 700;
                color: var(--accent-dark);
                background: rgba(15, 118, 110, 0.08);
                border: 1px solid rgba(15, 118, 110, 0.12);
            }

            .section-card {
                background: var(--panel);
                border: 1px solid rgba(255, 255, 255, 0.72);
                border-radius: 22px;
                padding: 1rem 1rem 0.6rem 1rem;
                box-shadow: var(--shadow);
                backdrop-filter: blur(10px);
                margin-bottom: 1rem;
            }

            .section-title {
                display: flex;
                align-items: center;
                justify-content: space-between;
                gap: 1rem;
                margin-bottom: 0.75rem;
            }

            .section-title h3 {
                margin: 0;
                font-size: 1.08rem;
                color: #0f172a;
            }

            .section-caption {
                margin: 0;
                color: var(--muted);
                font-size: 0.92rem;
            }

            .priority-card {
                background: linear-gradient(180deg, #fcfffe 0%, #ffffff 100%);
                border: 1px solid rgba(15, 118, 110, 0.1);
                border-left: 5px solid var(--accent);
                border-radius: 18px;
                padding: 1rem 1rem;
                margin-bottom: 0.8rem;
            }

            .priority-meta {
                font-size: 0.82rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: var(--accent);
                font-weight: 800;
                margin-bottom: 0.4rem;
            }

            .priority-task {
                font-size: 1.02rem;
                color: #111827;
                font-weight: 700;
                margin-bottom: 0.3rem;
            }

            .priority-next {
                font-size: 0.94rem;
                color: var(--muted);
                margin: 0;
            }

            .priority-chip {
                display: inline-block;
                border-radius: 999px;
                padding: 0.18rem 0.56rem;
                margin-left: 0.4rem;
                font-size: 0.76rem;
                font-weight: 800;
                background: rgba(20, 184, 166, 0.12);
                color: var(--accent-dark);
            }

            .stMetric {
                background: rgba(255, 255, 255, 0.8);
                border: 1px solid rgba(255, 255, 255, 0.85);
                border-radius: 18px;
                padding: 0.72rem 0.9rem;
                box-shadow: 0 12px 28px rgba(15, 23, 42, 0.06);
            }

            [data-testid="stMetricLabel"] {
                font-size: 0.9rem;
                font-weight: 700;
                color: var(--muted);
            }

            [data-testid="stMetricValue"] {
                color: #0f172a;
                font-weight: 800;
            }

            [data-testid="stDataFrame"] {
                border-radius: 16px;
                overflow: hidden;
            }

            .status-strip {
                display: grid;
                grid-template-columns: repeat(4, minmax(0, 1fr));
                gap: 0.85rem;
                margin: 0.25rem 0 1rem 0;
            }

            .status-card {
                border-radius: 18px;
                padding: 0.9rem 1rem;
                background: rgba(255, 255, 255, 0.78);
                border: 1px solid rgba(255, 255, 255, 0.86);
                box-shadow: 0 10px 24px rgba(15, 23, 42, 0.05);
            }

            .status-card.urgent {
                background: linear-gradient(180deg, var(--danger-soft), #ffffff);
            }

            .status-card.warning {
                background: linear-gradient(180deg, var(--warning-soft), #ffffff);
            }

            .status-card.focus {
                background: linear-gradient(180deg, rgba(20, 184, 166, 0.08), #ffffff);
            }

            .status-label {
                font-size: 0.82rem;
                font-weight: 800;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: var(--muted);
                margin-bottom: 0.3rem;
            }

            .status-value {
                font-size: 1.9rem;
                font-weight: 800;
                color: #0f172a;
                line-height: 1;
            }

            .status-note {
                margin-top: 0.35rem;
                font-size: 0.88rem;
                color: var(--muted);
            }

            @media (max-width: 900px) {
                .status-strip {
                    grid-template-columns: 1fr 1fr;
                }
            }
        </style>
        """,
        unsafe_allow_html=True,
    )


def clean_text(value: object) -> str:
    if pd.isna(value):
        return ""
    return str(value).strip()


def normalize_yes_no(value: object) -> str:
    text = clean_text(value).lower()
    if text in {"si", "sí", "yes", "true", "1"}:
        return "Sí"
    if text in {"no", "false", "0"}:
        return "No"
    return ""


def normalize_priority(value: object) -> str:
    text = clean_text(value).capitalize()
    if text in {"Alta", "Media", "Baja"}:
        return text
    return "Sin prioridad"


def prepare_planificacion(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data.columns = [clean_text(col) for col in data.columns]
    if "Fecha límite" in data.columns:
        data["Fecha límite"] = pd.to_datetime(data["Fecha límite"], errors="coerce")
    if "Avance %" in data.columns:
        data["Avance %"] = pd.to_numeric(data["Avance %"], errors="coerce").fillna(0)
    if "Prioridad" in data.columns:
        data["Prioridad"] = data["Prioridad"].map(normalize_priority)
    return data.fillna("")


def prepare_tareas(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data = data.loc[:, ~data.columns.isna()]
    data.columns = [clean_text(col) for col in data.columns]
    if "Fecha límite" in data.columns:
        data["Fecha límite"] = pd.to_datetime(data["Fecha límite"], errors="coerce")
    if "Avance %" in data.columns:
        data["Avance %"] = pd.to_numeric(data["Avance %"], errors="coerce").fillna(0)
    if "Prioridad" in data.columns:
        data["Prioridad"] = data["Prioridad"].map(normalize_priority)
    if "Bloqueado" in data.columns:
        data["Bloqueado"] = data["Bloqueado"].map(normalize_yes_no)
    for column in ["Tarea", "Proyecto", "Próxima acción", "Estado"]:
        if column in data.columns:
            data[column] = data[column].map(clean_text)
    return data.fillna("")


def prepare_inbox(df: pd.DataFrame) -> pd.DataFrame:
    data = df.copy()
    data.columns = [clean_text(col) for col in data.columns]
    if "Fecha" in data.columns:
        data["Fecha"] = pd.to_datetime(data["Fecha"], errors="coerce")
    for column in ["Hora", "Entrada", "Tipo", "Urgencia", "Origen", "Acción rápida", "Estado"]:
        if column in data.columns:
            data[column] = data[column].map(clean_text)
    if "¿Pasa a planificación?" in data.columns:
        data["¿Pasa a planificación?"] = data["¿Pasa a planificación?"].map(normalize_yes_no)
    if "Urgencia" in data.columns:
        data["Urgencia"] = data["Urgencia"].map(normalize_priority)
    return data.fillna("")


@st.cache_data(show_spinner=False)
def load_data(excel_path: str) -> dict[str, pd.DataFrame]:
    workbook = pd.read_excel(excel_path, sheet_name=None)
    return {
        "planificacion": prepare_planificacion(workbook.get("Planificación", pd.DataFrame())),
        "tareas": prepare_tareas(workbook.get("Detalle_Tareas", pd.DataFrame())),
        "inbox": prepare_inbox(workbook.get("Inbox_Diario", pd.DataFrame())),
    }


def format_dates(df: pd.DataFrame, columns: list[str]) -> pd.DataFrame:
    styled = df.copy()
    for column in columns:
        if column in styled.columns:
            styled[column] = styled[column].apply(
                lambda value: value.strftime("%Y-%m-%d") if pd.notna(value) and value != "" else ""
            )
    return styled


def filter_tareas(df: pd.DataFrame, project_filter: str, priority_filter: str) -> pd.DataFrame:
    data = df.copy()
    if project_filter != "Todos":
        data = data[data["Proyecto"] == project_filter]
    if priority_filter != "Todas":
        data = data[data["Prioridad"] == priority_filter]
    return data


def score_priorities(df: pd.DataFrame, today: pd.Timestamp) -> pd.Series:
    days_left = (df["Fecha límite"] - today).dt.days
    overdue_bonus = days_left.fillna(999).le(0).astype(int) * 50
    due_soon_bonus = days_left.fillna(999).between(1, 3).astype(int) * 20
    priority_bonus = df["Prioridad"].map({"Alta": 30, "Media": 15, "Baja": 5}).fillna(0)
    blocked_penalty = df["Bloqueado"].eq("Sí").astype(int) * -10
    progress_penalty = pd.to_numeric(df["Avance %"], errors="coerce").fillna(0) * -5
    return overdue_bonus + due_soon_bonus + priority_bonus + blocked_penalty + progress_penalty


def render_section(title: str, df: pd.DataFrame, empty_message: str) -> None:
    st.markdown(
        f"""
        <div class="section-title">
            <div>
                <h3>{title}</h3>
            </div>
            <p class="section-caption">{len(df)} elementos</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if df.empty:
        st.info(empty_message)
        return
    st.dataframe(
        format_dates(df, ["Fecha límite", "Fecha"]),
        use_container_width=True,
        hide_index=True,
    )


def render_priority_cards(df: pd.DataFrame) -> None:
    if df.empty:
        st.info("No hay tareas abiertas para seleccionar prioridades.")
        return

    for _, row in format_dates(df, ["Fecha límite"]).iterrows():
        due_date = row.get("Fecha límite", "")
        due_copy = f"Entrega {due_date}" if due_date else "Sin fecha límite"
        st.markdown(
            f"""
            <div class="priority-card">
                <div class="priority-meta">
                    {row.get("Proyecto", "Sin proyecto")}
                    <span class="priority-chip">{row.get("Prioridad", "Sin prioridad")}</span>
                </div>
                <div class="priority-task">{row.get("Tarea", "Sin tarea")}</div>
                <p class="priority-next">Próxima acción: {row.get("Próxima acción", "No definida")} · {due_copy}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_status_strip(
    active_count: int,
    urgent_count: int,
    blocked_count: int,
    due_soon_count: int,
    inbox_pending_count: int,
) -> None:
    st.markdown(
        f"""
        <div class="status-strip">
            <div class="status-card focus">
                <div class="status-label">Foco activo</div>
                <div class="status-value">{active_count}</div>
                <div class="status-note">Tareas abiertas hoy</div>
            </div>
            <div class="status-card urgent">
                <div class="status-label">Presión inmediata</div>
                <div class="status-value">{urgent_count}</div>
                <div class="status-note">Urgentes o vencidas</div>
            </div>
            <div class="status-card warning">
                <div class="status-label">Riesgos</div>
                <div class="status-value">{blocked_count}</div>
                <div class="status-note">Bloqueadas</div>
            </div>
            <div class="status-card">
                <div class="status-label">Flujo de entrada</div>
                <div class="status-value">{inbox_pending_count}</div>
                <div class="status-note">{due_soon_count} por vencer pronto</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def main() -> None:
    st.set_page_config(page_title="Sistema de Productividad JC", layout="wide")
    inject_styles()
    st.markdown(
        """
        <div class="hero-card">
            <div class="hero-kicker">Tablero diario</div>
            <h1 class="hero-title">Sistema de Productividad Personal</h1>
            <p class="hero-copy">
                Una vista única para decidir rápido, proteger foco y bajar la carga reactiva.
                El tablero prioriza lo urgente, lo bloqueado y lo que vence pronto.
            </p>
            <div class="hero-band">
                <span class="hero-pill">Decisión rápida</span>
                <span class="hero-pill">Máximo 3 prioridades</span>
                <span class="hero-pill">Excel como única fuente</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    excel_path = st.sidebar.text_input("Archivo Excel", value=str(DEFAULT_EXCEL_PATH))
    path = Path(excel_path)

    if not path.exists():
        st.error(f"No se encontró el archivo Excel en: {path}")
        st.stop()

    try:
        data = load_data(str(path))
    except Exception as exc:
        st.error(f"No se pudo leer el Excel: {exc}")
        st.stop()

    tareas = data["tareas"]
    inbox = data["inbox"]
    planificacion = data["planificacion"]
    today = pd.Timestamp.today().normalize()

    project_options = ["Todos"] + sorted(
        {project for project in tareas.get("Proyecto", pd.Series(dtype=str)).tolist() if project}
    )
    priority_options = ["Todas", "Alta", "Media", "Baja", "Sin prioridad"]

    st.sidebar.header("Filtros")
    selected_project = st.sidebar.selectbox("Proyecto", project_options)
    selected_priority = st.sidebar.selectbox("Prioridad", priority_options)

    tareas_filtradas = filter_tareas(tareas, selected_project, selected_priority)

    open_tasks = tareas_filtradas[
        ~tareas_filtradas["Estado"].str.lower().isin(["terminado", "hecho", "completado"])
    ].copy()
    if not open_tasks.empty:
        open_tasks["Puntaje"] = score_priorities(open_tasks, today)
        suggested_priorities = open_tasks.sort_values(
            by=["Puntaje", "Fecha límite"], ascending=[False, True]
        ).head(3)
    else:
        suggested_priorities = open_tasks

    urgent_count = len(
        tareas_filtradas[
            (tareas_filtradas["Prioridad"] == "Alta")
            | (tareas_filtradas["Fecha límite"].notna() & (tareas_filtradas["Fecha límite"] < today))
        ]
    )
    blocked_count = len(tareas_filtradas[tareas_filtradas["Bloqueado"] == "Sí"])
    due_soon_count = len(
        tareas_filtradas[
            tareas_filtradas["Fecha límite"].notna()
            & ((tareas_filtradas["Fecha límite"] - today).dt.days.between(0, 3))
        ]
    )
    inbox_pending_count = len(inbox[inbox["Estado"].str.lower() == "pendiente"])

    render_status_strip(
        active_count=len(open_tasks),
        urgent_count=urgent_count,
        blocked_count=blocked_count,
        due_soon_count=due_soon_count,
        inbox_pending_count=inbox_pending_count,
    )

    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.markdown(
        """
        <div class="section-title">
            <div>
                <h3>Mis 3 prioridades</h3>
                <p class="section-caption">Elige hasta tres tareas clave para sostener el foco del día.</p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    priority_labels = {
        row["ID_Tarea"]: f'{row["Tarea"]} | {row["Proyecto"]} | {row["Próxima acción"]}'
        for _, row in open_tasks.iterrows()
        if row.get("ID_Tarea")
    }
    default_ids = suggested_priorities.get("ID_Tarea", pd.Series(dtype=str)).tolist()
    selected_priority_ids = st.multiselect(
        "Selecciona hasta 3 tareas clave para hoy",
        options=list(priority_labels.keys()),
        default=default_ids,
        format_func=lambda task_id: priority_labels.get(task_id, task_id),
        max_selections=3,
    )

    if selected_priority_ids:
        chosen_priorities = open_tasks[open_tasks["ID_Tarea"].isin(selected_priority_ids)][
            ["Tarea", "Proyecto", "Próxima acción", "Prioridad", "Fecha límite"]
        ]
    else:
        chosen_priorities = suggested_priorities[
            ["Tarea", "Proyecto", "Próxima acción", "Prioridad", "Fecha límite"]
        ]
    render_priority_cards(chosen_priorities)
    st.markdown("</div>", unsafe_allow_html=True)

    urgent = tareas_filtradas[
        (tareas_filtradas["Prioridad"] == "Alta")
        | (tareas_filtradas["Fecha límite"].notna() & (tareas_filtradas["Fecha límite"] < today))
    ][["Proyecto", "Tarea", "Estado", "Prioridad", "Fecha límite", "Próxima acción", "Bloqueado"]]

    blocked = tareas_filtradas[tareas_filtradas["Bloqueado"] == "Sí"][
        ["Proyecto", "Tarea", "Estado", "Fecha límite", "Próxima acción"]
    ]

    due_soon = tareas_filtradas[
        tareas_filtradas["Fecha límite"].notna()
        & ((tareas_filtradas["Fecha límite"] - today).dt.days.between(0, 3))
    ][["Proyecto", "Tarea", "Estado", "Prioridad", "Fecha límite", "Próxima acción"]]

    inbox_pending = inbox[inbox["Estado"].str.lower() == "pendiente"][
        ["Fecha", "Hora", "Entrada", "Tipo", "Urgencia", "Origen", "Acción rápida", "¿Pasa a planificación?"]
    ]

    col1, col2 = st.columns(2)
    with col1:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section("Urgente / crítico", urgent, "No hay tareas urgentes con los filtros actuales.")
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section("Bloqueados", blocked, "No hay tareas bloqueadas con los filtros actuales.")
        st.markdown("</div>", unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section("Por vencer", due_soon, "No hay tareas por vencer en los próximos 3 días.")
        st.markdown("</div>", unsafe_allow_html=True)
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section("Inbox del día", inbox_pending, "No hay entradas pendientes en el inbox.")
        st.markdown("</div>", unsafe_allow_html=True)

    with st.expander("Ver planificación general"):
        st.markdown('<div class="section-card">', unsafe_allow_html=True)
        render_section(
            "Proyectos",
            planificacion[
                ["ID_Proyecto", "Proyecto", "Estado", "Prioridad", "Avance %", "Fecha límite", "Comentario"]
            ],
            "No se encontraron proyectos en la hoja Planificación.",
        )
        st.markdown("</div>", unsafe_allow_html=True)


if __name__ == "__main__":
    main()
