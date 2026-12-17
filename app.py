"""Descriptif Numérique — CV en ligne d'Arsène Gaby Mbabeh Meye.

Site Streamlit moderne, clair, esprit data/tech :
accueil, compétences, projets (SYDESL, analyse de survie,
reporting Vélib', CODM) et contact.
"""

import base64
import os

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Arsène Gaby Mbabeh Meye — Data Analyst & BI",
    page_icon=None,
    layout="wide",
)

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


def load_css() -> None:
    path = os.path.join(ASSETS, "style.css")
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)


def animated_background() -> None:
    """Motifs animés VRAIMENT visibles en arrière-plan (blanc + vert clair).

    Trois couches, toutes en position fixe, pointer-events:none, z-index 0
    (le contenu Streamlit reste au-dessus) :
    1. Halos verts flottants + courbes SVG en pointillés qui défilent (CSS).
    2. Canvas JS plein écran : nœuds verts reliés par des lignes, en dérive
       lente — injecté dans le document parent via components.html.
    3. Grille verte qui défile + vagues en bas de page (style.css).
    Respecte prefers-reduced-motion.
    """
    st.markdown(
        """
        <div class="bg-blob b1"></div><div class="bg-blob b2"></div>
        <div class="bg-blob b3"></div>
        <svg class="bg-curves" viewBox="0 0 1440 900" preserveAspectRatio="none">
          <path d="M-40,180 C260,60 520,300 820,180 S1280,80 1500,200"/>
          <path d="M-40,520 C300,400 560,640 880,520 S1300,420 1500,540"/>
          <path d="M-40,780 C280,680 600,860 920,760 S1320,680 1500,800"/>
        </svg>
        """,
        unsafe_allow_html=True,
    )
    components.html(
        """
        <script>
        (function () {
          const doc = window.parent.document;
          if (doc.getElementById('bg-nodes-canvas')) return;
          const cv = doc.createElement('canvas');
          cv.id = 'bg-nodes-canvas';
          cv.style.cssText = 'position:fixed;inset:0;width:100%;height:100%;' +
            'pointer-events:none;z-index:0;opacity:.85';
          doc.body.prepend(cv);
          const ctx = cv.getContext('2d');
          const reduced = window.parent.matchMedia(
            '(prefers-reduced-motion: reduce)').matches;
          let W, H, pts = [];
          function resize() {
            W = cv.width = window.parent.innerWidth;
            H = cv.height = window.parent.innerHeight;
            const n = Math.min(70, Math.floor(W * H / 26000));
            pts = Array.from({length: n}, () => ({
              x: Math.random() * W, y: Math.random() * H,
              vx: (Math.random() - .5) * .45, vy: (Math.random() - .5) * .45,
              r: 1.6 + Math.random() * 2.4
            }));
          }
          function frame() {
            ctx.clearRect(0, 0, W, H);
            for (const p of pts) {
              p.x += p.vx; p.y += p.vy;
              if (p.x < 0 || p.x > W) p.vx *= -1;
              if (p.y < 0 || p.y > H) p.vy *= -1;
            }
            for (let i = 0; i < pts.length; i++) {
              for (let j = i + 1; j < pts.length; j++) {
                const a = pts[i], b = pts[j];
                const d = Math.hypot(a.x - b.x, a.y - b.y);
                if (d < 150) {
                  ctx.strokeStyle = 'rgba(34,163,90,' +
                    (0.34 * (1 - d / 150)).toFixed(3) + ')';
                  ctx.lineWidth = 1.2;
                  ctx.beginPath(); ctx.moveTo(a.x, a.y);
                  ctx.lineTo(b.x, b.y); ctx.stroke();
                }
              }
            }
            for (const p of pts) {
              ctx.fillStyle = 'rgba(23,114,69,.55)';
              ctx.beginPath(); ctx.arc(p.x, p.y, p.r, 0, 6.283); ctx.fill();
            }
            if (!reduced) requestAnimationFrame(frame);
          }
          window.parent.addEventListener('resize', resize);
          resize(); frame();
        })();
        </script>
        """,
        height=0,
    )


def photo_data_uri() -> str | None:
    """Petite photo de profil (en haut, jamais en plein milieu)."""
    path = os.path.join(ASSETS, "photo.jpg")
    if os.path.exists(path):
        with open(path, "rb") as f:
            return "data:image/jpeg;base64," + base64.b64encode(f.read()).decode()
    return None


load_css()
animated_background()

# ============================== ACCUEIL ==============================
photo = photo_data_uri()
avatar = (
    f'<img class="avatar" src="{photo}" alt="Photo d\'Arsène Gaby Mbabeh Meye">'
    if photo
    else '<div class="avatar-fallback">AM</div>'
)

chips = "".join(
    f'<span class="chip">{t}</span>'
    for t in ["SQL", "PostgreSQL", "Python", "Power BI", "Tableau",
              "Apache Superset", "SAS Viya", "ETL"]
)
bars = "".join(
    f'<i style="height:{h}%"></i>' for h in [35, 52, 44, 66, 58, 80, 72, 96]
)

st.markdown(
    f"""
    <div class="hero">
      <div class="id-row">
        {avatar}
        <div class="who"><b>Arsène Gaby Mbabeh Meye</b>
        <span>Master 2 Mégadonnées &amp; Analyse Sociale · Île-de-France</span></div>
      </div>
      <span class="badge"><span class="dot"></span> Disponible pour de nouvelles opportunités</span>
      <h1 class="name">Arsène Gaby<br><span class="grad">Mbabeh Meye</span></h1>
      <div class="rule"></div>
      <p class="role">Data Analyst &amp; Business Intelligence</p>
      <p class="pitch">Je transforme des données complexes en décisions claires.
      Formé à l'analyse économique puis spécialisé en informatique décisionnelle,
      je construis des architectures de données et des tableaux de bord qui
      pilotent vraiment l'activité.</p>
      <div>{chips}</div>
      <div class="dash">
        <h4>Indicateurs pilotés · qualité data</h4>
        <div class="bars">{bars}</div>
        <div class="legend"><span>Données brutes</span><span>Décisions éclairées</span></div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

cv_path = os.path.join(ASSETS, "CV_Arsene_Mbabeh_Meye.pdf")
if os.path.exists(cv_path):
    with open(cv_path, "rb") as f:
        st.download_button(
            "Télécharger mon CV",
            data=f,
            file_name="CV_Arsene_Mbabeh_Meye.pdf",
            mime="application/pdf",
        )

st.markdown(
    """
    <div class="stats">
      <div class="stat"><b>4 ans</b><p>d'expérience en Data Analyst</p></div>
      <div class="stat"><b>Master 2</b><p>Mégadonnées &amp; Analyse Sociale</p></div>
      <div class="stat"><b>3 SGBD</b><p>PostgreSQL · Oracle · Sybase</p></div>
      <div class="stat"><b>4 outils BI</b><p>Power BI · Tableau · Superset · SAS VA</p></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ============================ COMPÉTENCES ============================
st.markdown(
    """
    <p class="kicker">Expertises</p>
    <h2 class="sec">Ce que je sais faire</h2>
    <p class="sub">De la donnée brute au tableau de bord décisionnel :
    architecture, traitement, restitution et vulgarisation auprès des métiers.</p>
    <div class="cards">
      <div class="card"><div class="icon i-green1 shape-grid"><span class="glyph"></span></div>
        <h3>Bases de données &amp; architecture</h3><ul>
          <li><b>SQL avancé :</b> PostgreSQL, Oracle, Sybase</li>
          <li><b>Modélisation :</b> data warehouse, constellation, étoile</li>
          <li><b>Traitement :</b> ETL, nettoyage, harmonisation de sources hétérogènes</li>
        </ul></div>
      <div class="card"><div class="icon i-green2 shape-bars"><span class="glyph"></span></div>
        <h3>Business Intelligence &amp; dataviz</h3><ul>
          <li><b>Open source :</b> Apache Superset</li>
          <li><b>Propriétaires :</b> Power BI, Tableau, SAS Visual Analytics</li>
          <li><b>Restitution :</b> dashboards dynamiques, KPI, reporting Excel</li>
        </ul></div>
      <div class="card"><div class="icon i-green3 shape-curve"><span class="glyph"></span></div>
        <h3>Programmation &amp; outils</h3><ul>
          <li><b>Python :</b> Pandas, NumPy, Matplotlib, Streamlit</li>
          <li><b>Écosystème SAS :</b> SAS Viya</li>
          <li><b>Autres :</b> R, HTML, CSS, PHP · Git/GitHub · Onyxia</li>
        </ul></div>
      <div class="card"><div class="icon i-green4 shape-points"><span class="glyph"></span></div>
        <h3>Méthodologie &amp; pilotage</h3><ul>
          <li>Statistiques descriptives, inférentielles, régressions</li>
          <li>Gouvernance des données &amp; contrôles qualité</li>
          <li>Documentation et vulgarisation décisionnelle</li>
        </ul></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# ========================= PROJET PHARE SYDESL =========================
st.markdown(
    """
    <div class="project">
      <p class="kicker">Projet phare</p>
      <h2>Business Intelligence au SYDESL</h2>
      <p>Déploiement d'une solution décisionnelle pour les tableaux de bord
      communaux : architecture en constellation implémentée dans PostgreSQL,
      consolidation de la base Oracle métier via foreign tables et des fichiers
      Enedis retraités, restitution sur Apache Superset.</p>
      <div class="tags"><span>PostgreSQL</span><span>Oracle</span>
      <span>Apache Superset</span><span>Modèle en constellation</span>
      <span>Data warehousing</span></div>
      <div class="flow">
        <div>Base métier <span>Oracle</span></div>
        <div>Fichiers externes <span>Enedis</span></div>
        <div class="arrow">↓ &nbsp;ETL · harmonisation&nbsp; ↓</div>
        <div>Data warehouse <span>PostgreSQL</span></div>
        <div class="arrow">↓</div>
        <div>Tableaux de bord <span>Superset</span></div>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

col1, col2 = st.columns(2, gap="medium")
schema = os.path.join(ASSETS, "schema_bdd.png")
rapport = os.path.join(ASSETS, "rapport_sydesl.png")
with col1:
    if os.path.exists(schema):
        st.image(schema, caption="Modèle en constellation du Data Warehouse",
                 use_container_width=True)
with col2:
    if os.path.exists(rapport):
        st.image(rapport, caption="Extrait du tableau de bord interactif",
                 use_container_width=True)

# =============================== PROJETS ===============================
PROJETS = [
    ("shape-grid", "i-green1", "Business Intelligence au SYDESL",
     "Solution décisionnelle pour les tableaux de bord communaux : data "
     "warehouse en constellation sous PostgreSQL, consolidation Oracle "
     "(foreign tables) et fichiers Enedis, restitution Apache Superset.",
     ["PostgreSQL", "Oracle", "Superset", "ETL"],
     "https://github.com/LaPouleFolle/Descriptif-Num-rique"),
    ("shape-curve", "i-green3", "Analyse de survie des dirigeants politiques",
     "Durée de maintien au pouvoir et facteurs qui accélèrent la chute des "
     "dirigeants, avec un focus sur l'Afrique depuis les indépendances : "
     "Kaplan-Meier, test du log-rank, modèle de Cox et risques concurrents "
     "sur données censurées.",
     ["R", "Quarto", "Kaplan-Meier", "Modèle de Cox"],
     "https://github.com/LaPouleFolle/projet-analyse-survie"),
    ("shape-bars", "i-green2", "Reporting automatisé Vélib' Métropole",
     "Système de reporting Python + Excel sur les 1 511 stations Vélib' "
     "(données Paris Open Data) : part de vélos électriques vs mécaniques, "
     "disponibilité et taux d'occupation par commune, dashboard d'aide à "
     "la décision.",
     ["Python", "Open data", "Excel", "Automatisation"],
     "https://github.com/LaPouleFolle/reporting_velib"),
    ("shape-points", "i-green4", "Interface CODM — communauté gabonaise",
     "Interface pensée pour la communauté gabonaise de Call of Duty Mobile, "
     "pour accompagner la progression et le « level up » des joueurs.",
     ["Python", "Interface", "Communauté"],
     "https://github.com/LaPouleFolle/CODM"),
]

cartes = ""
for forme, couleur, titre, desc, tags, lien in PROJETS:
    tag_html = "".join(f"<span>{t}</span>" for t in tags)
    cartes += f"""
      <div class="proj"><div class="icon {couleur} {forme}"><span class="glyph"></span></div>
        <h3>{titre}</h3><p>{desc}</p>
        <div class="tags">{tag_html}</div>
        <a class="gh" href="{lien}" target="_blank" rel="noopener">Voir sur GitHub →</a>
      </div>"""

st.markdown(
    f"""
    <p class="kicker">Portfolio</p>
    <h2 class="sec">Mes projets</h2>
    <p class="sub">Des projets data de bout en bout : collecte, modélisation,
    analyse statistique et restitution, du reporting automatisé à l'analyse
    de survie.</p>
    <div class="cards">{cartes}</div>
    """,
    unsafe_allow_html=True,
)

# =============================== CONTACT ===============================
# Email jamais affiché en clair : bouton mailto uniquement.
st.markdown(
    """
    <div class="contact">
      <h2 class="sec">Un projet, une opportunité ?</h2>
      <p>Je suis ouvert aux échanges autour de la data, de la BI et des
      architectures décisionnelles. Le plus simple : mon CV ci-dessus,
      ou un message direct.</p>
      <a class="btn btn-primary" href="mailto:arsenemeye.mb@gmail.com">M'écrire</a>
      <a class="btn btn-ghost" target="_blank" rel="noopener"
         href="https://www.linkedin.com/in/ars%C3%A8ne-mbabeh-meye-4823a9258">LinkedIn</a>
      <a class="btn btn-ghost" target="_blank" rel="noopener"
         href="https://github.com/LaPouleFolle">GitHub</a>
    </div>
    <div class="footer">
      <span>© 2026 Arsène Gaby Mbabeh Meye — Data Analyst &amp; BI</span>
      <span>Site Streamlit · thème blanc et vert clair, fond animé</span>
    </div>
    """,
    unsafe_allow_html=True,
)
