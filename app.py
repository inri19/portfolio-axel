import streamlit as st
from streamlit_option_menu import option_menu

st.set_page_config(
    page_title="Portfolio | Axel",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def inject_css() -> None:
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

        html, body, [class*="css"]  {
            font-family: 'Inter', sans-serif;
        }

        .stApp {
            background: linear-gradient(180deg, #0b1020 0%, #111827 45%, #0f172a 100%);
        }

        section.main > div {
            padding-top: 1.2rem;
            padding-bottom: 2rem;
            max-width: 1200px;
        }

        div[data-testid="stHorizontalBlock"] {
            align-items: stretch;
        }

        .block-container {
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }

        .hero {
            padding: 3.5rem 2rem;
            border-radius: 28px;
            background:
                radial-gradient(circle at top right, rgba(96,165,250,.22), transparent 28%),
                radial-gradient(circle at bottom left, rgba(168,85,247,.18), transparent 30%),
                rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 18px 50px rgba(0,0,0,0.25);
            backdrop-filter: blur(10px);
        }

        .eyebrow {
            display: inline-block;
            padding: 0.35rem 0.8rem;
            border-radius: 999px;
            font-size: 0.84rem;
            color: #dbeafe;
            background: rgba(59,130,246,0.18);
            border: 1px solid rgba(147,197,253,0.18);
            margin-bottom: 1rem;
        }

        .hero h1 {
            color: white;
            font-size: 3rem;
            line-height: 1.05;
            margin: 0 0 0.8rem 0;
            font-weight: 800;
        }

        .hero p {
            color: #cbd5e1;
            font-size: 1.06rem;
            line-height: 1.8;
            max-width: 760px;
            margin-bottom: 1.4rem;
        }

        .cta-row {
            display: flex;
            gap: 0.8rem;
            flex-wrap: wrap;
            margin-top: 1rem;
        }

        .cta-primary, .cta-secondary {
            text-decoration: none;
            padding: 0.9rem 1.15rem;
            border-radius: 14px;
            font-weight: 600;
            display: inline-block;
        }

        .cta-primary {
            background: linear-gradient(135deg, #3b82f6, #8b5cf6);
            color: white !important;
            box-shadow: 0 10px 24px rgba(59,130,246,0.25);
        }

        .cta-secondary {
            background: rgba(255,255,255,0.06);
            color: #e5e7eb !important;
            border: 1px solid rgba(255,255,255,0.08);
        }

        .section-title {
            color: white;
            font-size: 2rem;
            font-weight: 800;
            margin-bottom: 0.35rem;
        }

        .section-subtitle {
            color: #94a3b8;
            margin-bottom: 1.35rem;
        }

        .glass-card {
            height: 100%;
            padding: 1.35rem;
            border-radius: 24px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
            box-shadow: 0 15px 35px rgba(0,0,0,0.18);
        }

        .glass-card h3 {
            color: white;
            margin: 0 0 0.7rem 0;
            font-size: 1.15rem;
        }

        .glass-card p, .glass-card li {
            color: #cbd5e1;
            line-height: 1.75;
            font-size: 0.98rem;
        }

        .stats {
            display: grid;
            grid-template-columns: repeat(3, minmax(0, 1fr));
            gap: 1rem;
            margin-top: 1.25rem;
        }

        .stat-box {
            padding: 1rem;
            background: rgba(255,255,255,0.045);
            border: 1px solid rgba(255,255,255,0.06);
            border-radius: 18px;
        }

        .stat-number {
            font-size: 1.8rem;
            font-weight: 800;
            color: white;
        }

        .stat-label {
            color: #94a3b8;
            font-size: 0.93rem;
        }

        .project-card {
            background: linear-gradient(180deg, rgba(255,255,255,0.055), rgba(255,255,255,0.04));
            border: 1px solid rgba(255,255,255,0.08);
            padding: 1.15rem;
            border-radius: 22px;
            margin-top: 0.8rem;
            min-height: 160px;
        }

        .project-title {
            font-size: 1.15rem;
            font-weight: 700;
            color: #ffffff;
            margin-bottom: 0.55rem;
        }

        .project-description {
            color: #cbd5e1;
            line-height: 1.7;
            font-size: 0.96rem;
        }

        .tag-row {
            display: flex;
            gap: 0.5rem;
            flex-wrap: wrap;
            margin-top: 0.9rem;
        }

        .tag {
            font-size: 0.8rem;
            color: #dbeafe;
            background: rgba(59,130,246,0.15);
            border: 1px solid rgba(147,197,253,0.15);
            padding: 0.28rem 0.6rem;
            border-radius: 999px;
        }

        .contact-box {
            padding: 1.4rem;
            border-radius: 24px;
            background: rgba(255,255,255,0.05);
            border: 1px solid rgba(255,255,255,0.08);
        }

        .contact-box h3 {
            color: white;
            margin-top: 0;
        }

        .contact-box p {
            color: #cbd5e1;
            line-height: 1.75;
        }

        input[type=text], input[type=email], textarea {
            width: 100%;
            padding: 14px 16px;
            margin-top: 8px;
            margin-bottom: 14px;
            border-radius: 14px;
            border: 1px solid rgba(255,255,255,0.08);
            background: rgba(255,255,255,0.06);
            color: white;
            box-sizing: border-box;
        }

        input::placeholder, textarea::placeholder {
            color: #cbd5e1;
        }

        button[type=submit] {
            width: 100%;
            border: none;
            border-radius: 14px;
            padding: 14px 18px;
            background: linear-gradient(135deg, #3b82f6, #8b5cf6);
            color: white;
            font-size: 1rem;
            font-weight: 700;
            cursor: pointer;
            box-shadow: 0 10px 24px rgba(59,130,246,0.25);
        }

        div[data-testid="stImage"] img {
            border-radius: 20px;
            border: 1px solid rgba(255,255,255,0.08);
        }

        @media (max-width: 900px) {
            .hero h1 { font-size: 2.2rem; }
            .stats { grid-template-columns: 1fr; }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def navbar() -> str:
    return option_menu(
        menu_title=None,
        options=["Accueil", "Projets", "Contact"],
        icons=["house", "grid", "envelope"],
        orientation="horizontal",
        default_index=0,
        styles={
            "container": {
                "padding": "0!important",
                "background-color": "rgba(255,255,255,0.02)",
                "border-radius": "16px",
                "border": "1px solid rgba(255,255,255,0.06)",
                "margin-bottom": "1rem",
            },
            "icon": {"color": "#cbd5e1", "font-size": "16px"},
            "nav-link": {
                "font-size": "15px",
                "font-weight": "600",
                "color": "#e5e7eb",
                "text-align": "center",
                "margin": "0px",
                "padding": "12px 16px",
                "border-radius": "12px",
            },
            "nav-link-selected": {
                "background": "linear-gradient(135deg, #3b82f6, #8b5cf6)",
                "color": "white",
            },
        },
    )


def hero_section() -> None:
    st.markdown(
        """
        <div class="hero">
            <div class="eyebrow">Portfolio créatif</div>
            <h1>Axel — Graphiste & Designer visuel</h1>
            <p>
                Je crée des identités visuelles modernes, des affiches percutantes et des univers de marque
                qui laissent une impression forte. Mon approche combine esthétique, clarté et impact.
            </p>
            <div class="cta-row">
                <a class="cta-primary" href="#projets">Voir mes projets</a>
                <a class="cta-secondary" href="#contact">Me contacter</a>
            </div>
            <div class="stats">
                <div class="stat-box">
                    <div class="stat-number">3+</div>
                    <div class="stat-label">Projets mis en avant</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number">100%</div>
                    <div class="stat-label">Design sur mesure</div>
                </div>
                <div class="stat-box">
                    <div class="stat-number">360°</div>
                    <div class="stat-label">Vision créative</div>
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def accueil_page() -> None:
    hero_section()

    st.write("")
    left, right = st.columns([1.25, 1])

    with left:
        st.markdown('<div class="section-title">À propos</div>', unsafe_allow_html=True)
        st.markdown(
            '<div class="section-subtitle">Un design pensé pour valoriser ton image.</div>',
            unsafe_allow_html=True,
        )
        st.markdown(
            """
            <div class="glass-card">
                <h3>Je transforme les idées en visuels impactants</h3>
                <p>
                    J’accompagne les marques, entrepreneurs et créateurs dans la conception de logos,
                    supports de communication, visuels pour les réseaux sociaux et directions artistiques cohérentes.
                    Mon objectif : créer une image forte, élégante et mémorable.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with right:
        st.image("img/working.png", use_container_width=False, width=360)

    st.write("")
    col1, col2 = st.columns(2)

    with col1:
        st.markdown(
            """
            <div class="glass-card">
                <h3>Mes compétences</h3>
                <ul>
                    <li>Identité visuelle & branding</li>
                    <li>Création de logos</li>
                    <li>Affiches & flyers publicitaires</li>
                    <li>Design pour réseaux sociaux</li>
                    <li>Retouche & composition visuelle</li>
                    <li>Mise en page professionnelle</li>
                </ul>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            """
            <div class="glass-card">
                <h3>Pourquoi travailler avec moi ?</h3>
                <p>
                    Chaque projet est conçu avec soin, cohérence et sens du détail. Je privilégie des visuels
                    modernes, lisibles et adaptés à ta cible, pour que ton image inspire confiance dès le premier regard.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")
    st.markdown('<div id="projets" class="section-title">Projets en vedette</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Une sélection de réalisations récentes.</div>',
        unsafe_allow_html=True,
    )

    p1, p2 = st.columns(2)
    with p1:
        st.image("img/project_1.jpg", use_container_width=True)
        st.markdown(
            """
            <div class="project-card">
                <div class="project-title">Black and Proud</div>
                <div class="project-description">
                    Un projet éditorial à forte personnalité, centré sur l’identité, la culture et l’expression visuelle.
                </div>
                <div class="tag-row">
                    <span class="tag">Direction artistique</span>
                    <span class="tag">Éditorial</span>
                    <span class="tag">Affiche</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with p2:
        st.image("img/project_2.jpg", use_container_width=True)
        st.markdown(
            """
            <div class="project-card">
                <div class="project-title">Nella's Pastries</div>
                <div class="project-description">
                    Une identité visuelle chaleureuse et gourmande pensée pour une marque de pâtisserie moderne.
                </div>
                <div class="tag-row">
                    <span class="tag">Branding</span>
                    <span class="tag">Packaging</span>
                    <span class="tag">Social media</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    p3, p4 = st.columns(2)
    with p3:
        st.image("img/project_3.jpg", use_container_width=True)
        st.markdown(
            """
            <div class="project-card">
                <div class="project-title">Matthias Photography</div>
                <div class="project-description">
                    Un design sobre et élégant destiné à renforcer l’image d’un photographe et valoriser son univers.
                </div>
                <div class="tag-row">
                    <span class="tag">Portfolio</span>
                    <span class="tag">Minimalisme</span>
                    <span class="tag">Image de marque</span>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with p4:
        st.markdown(
            """
            <div class="glass-card" style="display:flex; align-items:center; justify-content:center; min-height: 100%;">
                <div>
                    <h3>Envie d’un univers visuel fort ?</h3>
                    <p>Parcourir la page <strong>Projets</strong> pour découvrir plus de réalisations et de descriptions.</p>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def projets_page() -> None:
    st.markdown('<div class="section-title">Mes projets</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Voici une sélection de travaux pensés pour marquer les esprits.</div>',
        unsafe_allow_html=True,
    )

    cols = st.columns(3)
    projects = [
        ("img/project_1.jpg", "Black and Proud", "Direction artistique éditoriale avec un message fort et une identité visuelle assumée."),
        ("img/project_2.jpg", "Nella's Pastries", "Création d’un univers de marque chaleureux, raffiné et attractif pour une activité gourmande."),
        ("img/project_3.jpg", "Matthias Photography", "Conception d’un style visuel minimaliste pour mettre en valeur le travail photographique."),
    ]

    for col, (img_path, title, desc) in zip(cols, projects):
        with col:
            st.image(img_path, use_container_width=True)
            st.markdown(
                f"""
                <div class="project-card">
                    <div class="project-title">{title}</div>
                    <div class="project-description">{desc}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )


def contact_page() -> None:
    st.markdown('<div id="contact" class="section-title">Contact</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="section-subtitle">Parlons de ton projet, de ton idée ou de ta future identité visuelle.</div>',
        unsafe_allow_html=True,
    )

    contact_form = """
    <form action="https://formsubmit.co/amouzoupaulaxel@gmail.com" method="POST">
        <input type="hidden" name="_captcha" value="false">
        <input type="hidden" name="_subject" value="Nouveau message depuis ton portfolio">
        <input type="text" name="name" placeholder="Nom" required>
        <input type="email" name="email" placeholder="Email" required>
        <textarea name="message" placeholder="Votre message" rows="7" required></textarea>
        <button type="submit">Envoyer le message</button>
    </form>
    """

    left, right = st.columns([1.3, 1])

    with left:
        st.markdown(contact_form, unsafe_allow_html=True)

    with right:
        st.markdown(
            """
            <div class="contact-box">
                <h3>Restons en contact</h3>
                <p>
                    Tu as besoin d’un logo, d’une affiche, d’une identité visuelle ou d’un accompagnement créatif ?
                    Écris-moi et décris rapidement ton besoin.
                </p>
                <p>
                    <strong>Email :</strong> amouzoupaulaxel@gmail.com<br>
                    <strong>Réponse :</strong> dès que possible
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


inject_css()
page = navbar()

if page == "Accueil":
    accueil_page()
elif page == "Projets":
    projets_page()
else:
    contact_page()
