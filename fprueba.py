import streamlit as st

# ─── Configuración de página ───────────────────────────────────────────────────
st.set_page_config(
    page_title="La Flor de Oro | Florería",
    page_icon="🌸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Estilos CSS personalizados ────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:ital,wght@0,400;0,700;1,400&family=Lato:wght@300;400;700&display=swap');

/* Reset & base */
*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background-color: #fdf6f0 !important;
    font-family: 'Lato', sans-serif;
    color: #2d1f1a;
}

/* Esconder elementos de Streamlit */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
[data-testid="stSidebar"] { display: none; }

/* Contenedor principal */
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ─── HERO ──────────────────────────────────────────────────────────────────── */
.hero {
    background: linear-gradient(135deg, #3d1c13 0%, #7a2e1e 50%, #c4614a 100%);
    padding: 80px 60px 60px;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute; inset: 0;
    background: url("data:image/svg+xml,%3Csvg width='60' height='60' viewBox='0 0 60 60' xmlns='http://www.w3.org/2000/svg'%3E%3Cg fill='none' fill-rule='evenodd'%3E%3Cg fill='%23ffffff' fill-opacity='0.04'%3E%3Cpath d='M36 34v-4h-2v4h-4v2h4v4h2v-4h4v-2h-4zm0-30V0h-2v4h-4v2h4v4h2V6h4V4h-4zM6 34v-4H4v4H0v2h4v4h2v-4h4v-2H6zM6 4V0H4v4H0v2h4v4h2V6h4V4H6z'/%3E%3C/g%3E%3C/g%3E%3C/svg%3E");
    pointer-events: none;
}
.hero-title {
    font-family: 'Playfair Display', serif;
    font-size: 4.5rem;
    color: #f9e8d8;
    margin: 0 0 8px;
    letter-spacing: 2px;
    text-shadow: 0 4px 20px rgba(0,0,0,0.3);
}
.hero-subtitle {
    font-size: 1.2rem;
    color: #f0c4a8;
    letter-spacing: 6px;
    text-transform: uppercase;
    font-weight: 300;
    margin-bottom: 24px;
}
.hero-desc {
    max-width: 520px;
    margin: 0 auto 36px;
    color: #f5d8c4;
    font-size: 1.05rem;
    line-height: 1.8;
}
.hero-badge {
    display: inline-block;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.3);
    color: #fff;
    padding: 10px 28px;
    border-radius: 50px;
    font-size: 0.9rem;
    letter-spacing: 3px;
    text-transform: uppercase;
    backdrop-filter: blur(4px);
}

/* ─── NAV PILLS ─────────────────────────────────────────────────────────────── */
.nav-bar {
    background: #fff;
    border-bottom: 2px solid #f0e0d4;
    padding: 0 40px;
    display: flex;
    gap: 4px;
    position: sticky;
    top: 0;
    z-index: 100;
    box-shadow: 0 2px 12px rgba(0,0,0,0.05);
}
.nav-item {
    padding: 18px 24px;
    font-size: 0.85rem;
    letter-spacing: 2px;
    text-transform: uppercase;
    font-weight: 700;
    color: #9a7060;
    cursor: pointer;
    border-bottom: 3px solid transparent;
    transition: all 0.2s;
}
.nav-item:hover, .nav-item.active {
    color: #c4614a;
    border-bottom-color: #c4614a;
}

/* ─── SECCIÓN ────────────────────────────────────────────────────────────────── */
.section {
    padding: 64px 60px;
}
.section-alt {
    background: #fff5ee;
}
.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 2.4rem;
    color: #3d1c13;
    text-align: center;
    margin-bottom: 6px;
}
.section-line {
    width: 60px; height: 3px;
    background: linear-gradient(90deg, #c4614a, #e8a485);
    margin: 0 auto 40px;
    border-radius: 2px;
}
.section-intro {
    text-align: center;
    color: #7a5c52;
    max-width: 540px;
    margin: -28px auto 44px;
    font-size: 1.05rem;
    line-height: 1.7;
}

/* ─── TARJETAS PRODUCTO ──────────────────────────────────────────────────────── */
.product-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(260px, 1fr));
    gap: 28px;
    margin-top: 8px;
}
.product-card {
    background: #fff;
    border-radius: 16px;
    overflow: hidden;
    box-shadow: 0 4px 20px rgba(61,28,19,0.08);
    transition: transform 0.3s, box-shadow 0.3s;
    border: 1px solid #f0e0d4;
}
.product-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 12px 36px rgba(196,97,74,0.18);
}
.product-img {
    font-size: 5rem;
    background: linear-gradient(135deg, #fff0e8, #fcd5bb);
    text-align: center;
    padding: 32px 0 24px;
}
.product-body {
    padding: 20px 22px 22px;
}
.product-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.2rem;
    color: #3d1c13;
    margin-bottom: 6px;
}
.product-desc {
    font-size: 0.88rem;
    color: #9a7060;
    line-height: 1.6;
    margin-bottom: 14px;
}
.product-price {
    font-size: 1.4rem;
    font-weight: 700;
    color: #c4614a;
    letter-spacing: 1px;
}
.product-badge {
    display: inline-block;
    background: #fde8df;
    color: #c4614a;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 10px;
}

/* ─── SERVICIOS ──────────────────────────────────────────────────────────────── */
.services-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(220px, 1fr));
    gap: 24px;
}
.service-card {
    text-align: center;
    padding: 36px 24px;
    background: #fff;
    border-radius: 16px;
    border: 1px solid #f0e0d4;
    box-shadow: 0 2px 12px rgba(61,28,19,0.05);
    transition: transform 0.25s;
}
.service-card:hover { transform: translateY(-4px); }
.service-icon { font-size: 2.8rem; margin-bottom: 16px; }
.service-name {
    font-family: 'Playfair Display', serif;
    font-size: 1.15rem;
    color: #3d1c13;
    margin-bottom: 8px;
}
.service-desc { font-size: 0.88rem; color: #9a7060; line-height: 1.6; }

/* ─── STATS ──────────────────────────────────────────────────────────────────── */
.stats-bar {
    background: linear-gradient(135deg, #3d1c13, #7a2e1e);
    padding: 40px 60px;
    display: flex;
    justify-content: space-around;
    flex-wrap: wrap;
    gap: 24px;
}
.stat-item { text-align: center; }
.stat-num {
    font-family: 'Playfair Display', serif;
    font-size: 2.8rem;
    color: #f9e8d8;
    font-weight: 700;
    line-height: 1;
}
.stat-label {
    font-size: 0.8rem;
    color: #f0c4a8;
    letter-spacing: 3px;
    text-transform: uppercase;
    margin-top: 6px;
}

/* ─── TESTIMONIOS ────────────────────────────────────────────────────────────── */
.testimonials-grid {
    display: grid;
    grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
    gap: 24px;
}
.testimonial-card {
    background: #fff;
    border-radius: 14px;
    padding: 28px 28px 24px;
    border-left: 4px solid #c4614a;
    box-shadow: 0 2px 16px rgba(61,28,19,0.07);
}
.testimonial-text {
    font-style: italic;
    color: #5a3d35;
    line-height: 1.75;
    margin-bottom: 16px;
    font-size: 0.95rem;
}
.testimonial-author {
    font-weight: 700;
    color: #c4614a;
    font-size: 0.88rem;
    letter-spacing: 1px;
}
.stars { color: #e8a440; margin-bottom: 10px; font-size: 1.1rem; }

/* ─── FORMULARIO PEDIDO ──────────────────────────────────────────────────────── */
.form-container {
    background: #fff;
    border-radius: 20px;
    padding: 40px 44px;
    max-width: 640px;
    margin: 0 auto;
    box-shadow: 0 8px 40px rgba(61,28,19,0.1);
    border: 1px solid #f0e0d4;
}
.form-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.8rem;
    color: #3d1c13;
    margin-bottom: 6px;
}
.form-subtitle { color: #9a7060; font-size: 0.92rem; margin-bottom: 28px; }

/* Streamlit inputs */
div[data-baseweb="input"] input,
div[data-baseweb="textarea"] textarea,
div[data-baseweb="select"] div {
    border-color: #f0d0c0 !important;
    border-radius: 10px !important;
    background: #fdf6f0 !important;
    font-family: 'Lato', sans-serif !important;
}
div[data-baseweb="input"] input:focus,
div[data-baseweb="textarea"] textarea:focus {
    border-color: #c4614a !important;
    box-shadow: 0 0 0 2px rgba(196,97,74,0.15) !important;
}
.stButton > button {
    background: linear-gradient(135deg, #c4614a, #e87d5f) !important;
    color: white !important;
    border: none !important;
    border-radius: 50px !important;
    padding: 14px 40px !important;
    font-size: 1rem !important;
    font-weight: 700 !important;
    letter-spacing: 1px !important;
    width: 100% !important;
    transition: all 0.3s !important;
    box-shadow: 0 6px 20px rgba(196,97,74,0.35) !important;
    font-family: 'Lato', sans-serif !important;
    text-transform: uppercase !important;
}
.stButton > button:hover {
    background: linear-gradient(135deg, #a84e3a, #c4614a) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 10px 28px rgba(196,97,74,0.45) !important;
}
label, .stSelectbox label, .stTextInput label, .stTextArea label {
    color: #5a3d35 !important;
    font-weight: 600 !important;
    font-family: 'Lato', sans-serif !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.5px !important;
}

/* ─── MAPA / CONTACTO ────────────────────────────────────────────────────────── */
.contact-grid {
    display: grid;
    grid-template-columns: 1fr 1fr;
    gap: 40px;
    align-items: start;
}
.contact-info h3 {
    font-family: 'Playfair Display', serif;
    font-size: 1.6rem;
    color: #3d1c13;
    margin-bottom: 20px;
}
.contact-item {
    display: flex;
    align-items: flex-start;
    gap: 14px;
    margin-bottom: 18px;
}
.contact-icon { font-size: 1.4rem; margin-top: 2px; }
.contact-detail strong { display: block; color: #3d1c13; font-size: 0.88rem; letter-spacing: 1px; text-transform: uppercase; margin-bottom: 2px; }
.contact-detail span { color: #7a5c52; font-size: 0.95rem; }
.map-placeholder {
    background: linear-gradient(135deg, #f5e8df, #fcd5bb);
    border-radius: 16px;
    height: 280px;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    font-size: 3rem;
    color: #c4614a;
    border: 2px dashed #e8b49a;
}
.map-placeholder p { font-size: 0.9rem; color: #9a7060; margin-top: 12px; font-family: 'Lato', sans-serif; }

/* ─── FOOTER ─────────────────────────────────────────────────────────────────── */
.footer {
    background: #2d1f1a;
    color: #c8a090;
    text-align: center;
    padding: 36px 40px;
    font-size: 0.9rem;
    letter-spacing: 1px;
}
.footer strong { color: #f9e8d8; }
.footer-divider { width: 40px; height: 2px; background: #c4614a; margin: 16px auto; border-radius: 1px; }

/* Misc */
hr { border-color: #f0e0d4 !important; }
.stAlert { border-radius: 12px !important; }
</style>
""", unsafe_allow_html=True)

# ─── HERO ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-title">🌸 La Flor de Oro</div>
    <div class="hero-subtitle">Florería & Eventos</div>
    <div class="hero-desc">
        Llevamos belleza a cada momento especial de tu vida.
        Arreglos artesanales hechos con amor y las flores más frescas del mercado.
    </div>
    <div class="hero-badge">✦ Envíos a domicilio disponibles ✦</div>
</div>
""", unsafe_allow_html=True)

# ─── STATS ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="stats-bar">
    <div class="stat-item"><div class="stat-num">12+</div><div class="stat-label">Años de Experiencia</div></div>
    <div class="stat-item"><div class="stat-num">3K+</div><div class="stat-label">Clientes Felices</div></div>
    <div class="stat-item"><div class="stat-num">200+</div><div class="stat-label">Variedades de Flores</div></div>
    <div class="stat-item"><div class="stat-num">98%</div><div class="stat-label">Satisfacción</div></div>
</div>
""", unsafe_allow_html=True)

# ─── MENÚ DE NAVEGACIÓN (tabs) ─────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs(["🌺 Catálogo", "💐 Servicios", "⭐ Reseñas", "📦 Pedido & Contacto"])

# ══════════════════════════════════════════════════════════════════════════════
# TAB 1: CATÁLOGO
# ══════════════════════════════════════════════════════════════════════════════
with tab1:
    # ── Inicializar estado de fotos ──────────────────────────────────────────
    if "fotos_productos" not in st.session_state:
        st.session_state.fotos_productos = {}

    st.markdown("""
    <div style="padding: 48px 40px 0;">
        <h2 class="section-title">Nuestro Catálogo</h2>
        <div class="section-line"></div>
        <p class="section-intro">Cada arreglo es único, creado con pasión y las mejores flores de la región de Puno.</p>
    </div>
    """, unsafe_allow_html=True)

    productos = [
        {
            "id": "p1", "emoji": "🌹",
            "nombre": "Bouquet de Rosas Rojas",
            "desc": "12 rosas rojas premium importadas, con follaje italiano y lazo de raso. Presentación en papel kraft con cinta dorada.",
            "precio": "S/ 50.00", "precio_antes": "S/ 70.00",
            "cat": "Rosas", "badge": "Más Vendido", "rating": 5, "reviews": 48,
            "disponible": True,
        },
        {
            "id": "p2", "emoji": "🌸",
            "nombre": "Arreglo Primaveral",
            "desc": "Mix vibrante de flores de temporada: gerberas amarillas, claveles rosados y lisianthus blancos. Ideal para alegrar cualquier espacio.",
            "precio": "S/ 50.00", "precio_antes": "s/ 65.00",
            "cat": "Bouquets", "badge": "Nuevo", "rating": 5, "reviews": 12,
            "disponible": True,
        },
        {
            "id": "p3", "emoji": "🌻",
            "nombre": "Girasoles & Alegría",
            "desc": "9 girasoles gigantes recién cortados con hojas verdes naturales y envoltura rústica en papel kraft. Entrega el mismo día.",
            "precio": "S/ 30.00", "precio_antes": "s/ 50.00",
            "cat": "Bouquets", "badge": "", "rating": 4, "reviews": 27,
            "disponible": True,
        },
        {
            "id": "p6", "emoji": "🌷",
            "nombre": "Tulipanes Holandeses",
            "desc": "10 tulipanes importados de Holanda en colores a elección: rojo, rosado, morado o blanco. Presentación de lujo con lazo.",
            "precio": "S/ 90.00", "precio_antes": "s/ 100.00",
            "cat": "Rosas", "badge": "Importado", "rating": 4, "reviews": 22,
            "disponible": True,
        },
        {
            "id": "p7", "emoji": "🎀",
            "nombre": "Caja de Flores Dulces",
            "desc": "Caja sombrero premium con orquídeas lila y rosas pastel, acompañada de chocolates Sublime y tarjeta manuscrita. Sorpresa garantizada.",
            "precio": "S/ 30.00", "precio_antes": "S/ 45.00",
            "cat": "Eventos", "badge": "Oferta", "rating": 5, "reviews": 41,
            "disponible": True,
        },
        {
            "id": "p8", "emoji": "🌿",
            "nombre": "Centro de Mesa",
            "desc": "Composición baja en verdes tropicales: helechos, monstera y flores blancas. Ideal para decorar salas, comedores o recepciones.",
            "precio": "S/ 30.00", "precio_antes": "s/ 40.00",
            "cat": "Decoración", "badge": "", "rating": 4, "reviews": 16,
            "disponible": True,
        },
        {
            "id": "p9", "emoji": "🌺",
            "nombre": "Corona Floral",
            "desc": "Corona artesanal con flores silvestres y follaje andino. Perfecta para quinceañeros, bodas o fotografías artísticas.",
            "precio": "S/ 60.00", "precio_antes": "s/ 70.00",
            "cat": "Eventos", "badge": "Artesanal", "rating": 5, "reviews": 9,
            "disponible": True,
        },
        {
            "id": "p10", "emoji": "🌼",
            "nombre": "Margaritas Silvestres",
            "desc": "Ramo campestre de margaritas blancas y amarillas recogidas de los campos de Puno. Frescura natural incomparable.",
            "precio": "S/ 25.00", "precio_antes": "s/ 30.00",
            "cat": "Bouquets", "badge": "Local", "rating": 5, "reviews": 30,
            "disponible": True,
        },
        {
            "id": "p11", "emoji": "🪻",
            "nombre": "Arreglo en Canasta",
            "desc": "Canasta de mimbre rellena con flores mixtas de colores vivos: rosas, crisantemos y flores silvestres. Con moño decorativo.",
            "precio": "S/ 60.00", "precio_antes": "s/ 75.00",
            "cat": "Decoración", "badge": "", "rating": 4, "reviews": 14,
            "disponible": True,
        },
    ]

    # ── Barra de filtros y búsqueda ──────────────────────────────────────────
    col_search, col_cat, col_sort = st.columns([3, 2, 2])
    with col_search:
        busqueda = st.text_input("🔍 Buscar producto...", placeholder="Ej: rosas, girasoles...")
    with col_cat:
        categorias = ["Todos", "Rosas", "Bouquets", "Decoración", "Eventos", "Plantas"]
        cat_sel = st.selectbox("📂 Categoría", categorias)
    with col_sort:
        orden = st.selectbox("↕️ Ordenar por", ["Destacados", "Precio: menor a mayor", "Precio: mayor a menor", "Más reseñas"])

    # Filtrar
    filtrados = productos
    if cat_sel != "Todos":
        filtrados = [p for p in filtrados if p["cat"] == cat_sel]
    if busqueda:
        busqueda_lower = busqueda.lower()
        filtrados = [p for p in filtrados if busqueda_lower in p["nombre"].lower() or busqueda_lower in p["desc"].lower()]

    # Ordenar
    if orden == "Precio: menor a mayor":
        filtrados = sorted(filtrados, key=lambda p: float(p["precio"].replace("S/ ","").replace(",","")))
    elif orden == "Precio: mayor a menor":
        filtrados = sorted(filtrados, key=lambda p: float(p["precio"].replace("S/ ","").replace(",","")), reverse=True)
    elif orden == "Más reseñas":
        filtrados = sorted(filtrados, key=lambda p: p["reviews"], reverse=True)

    st.markdown(f"<p style='color:#9a7060; font-size:0.9rem; padding: 0 8px 8px;'>Mostrando <strong>{len(filtrados)}</strong> productos</p>", unsafe_allow_html=True)

    # ── Grid de productos ────────────────────────────────────────────────────
    cols = st.columns(3)
    for i, p in enumerate(filtrados):
        with cols[i % 3]:
            badge_html = f'<div class="product-badge">{p["badge"]}</div>' if p["badge"] else '<div style="height:24px"></div>'
            precio_antes_html = f'<span style="text-decoration:line-through; color:#c0a098; font-size:0.85rem; margin-right:8px">{p["precio_antes"]}</span>' if p["precio_antes"] else ""
            estrellas = "★" * p["rating"] + "☆" * (5 - p["rating"])
            disp_color = "#2d9e6b" if p["disponible"] else "#c0392b"
            disp_txt = "✓ Disponible" if p["disponible"] else "✗ Agotado"

            # Mostrar foto subida o emoji por defecto
            foto = st.session_state.fotos_productos.get(p["id"])

            st.markdown(f"""
            <div class="product-card">
                <div class="product-body" style="padding-bottom:14px;">
                    {badge_html}
                    <div class="product-name">{p['nombre']}</div>
                    <div style="color:#e8a440; font-size:0.9rem; margin-bottom:4px;">{estrellas}
                        <span style="color:#b09080; font-size:0.8rem;">({p['reviews']} reseñas)</span>
                    </div>
                    <div class="product-desc">{p['desc']}</div>
                    <div style="display:flex; align-items:center; gap:10px; margin-bottom:10px;">
                        {precio_antes_html}
                        <div class="product-price">{p['precio']}</div>
                    </div>
                    <div style="font-size:0.78rem; font-weight:700; color:{disp_color}; letter-spacing:0.5px;">{disp_txt}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

            # Foto del producto
            if foto:
                st.image(foto, use_container_width=True, caption=p["nombre"])
            else:
                st.markdown(f"""
                <div style="background:linear-gradient(135deg,#fff0e8,#fcd5bb); text-align:center;
                     font-size:4rem; padding:24px 0; border-radius:0 0 12px 12px; 
                     border:1px solid #f0e0d4; border-top:none; margin-bottom:4px;">
                    {p['emoji']}
                </div>
                """, unsafe_allow_html=True)

            # Uploader de foto por producto
            with st.expander("📷 Subir foto del producto"):
                foto_nueva = st.file_uploader(
                    f"Imagen para {p['nombre']}", type=["jpg","jpeg","png","webp"],
                    key=f"upload_{p['id']}", label_visibility="collapsed"
                )
                if foto_nueva:
                    st.session_state.fotos_productos[p["id"]] = foto_nueva
                    st.success("✅ Foto guardada")
                    st.rerun()
                if foto:
                    if st.button("🗑️ Quitar foto", key=f"del_{p['id']}"):
                        del st.session_state.fotos_productos[p["id"]]
                        st.rerun()

    # ── Subir fotos en masa ──────────────────────────────────────────────────
    st.markdown("---")
    st.markdown("""
    <div style="background:#fff; border-radius:16px; padding:28px 32px; border:1px solid #f0e0d4; margin:8px 0 24px;">
        <div style="font-family:'Playfair Display',serif; font-size:1.4rem; color:#3d1c13; margin-bottom:6px;">📁 Galería de Imágenes</div>
        <p style="color:#9a7060; font-size:0.9rem; margin-bottom:0;">Sube fotos de tu florería para mostrar tus arreglos más recientes.</p>
    </div>
    """, unsafe_allow_html=True)

    if "galeria" not in st.session_state:
        st.session_state.galeria = []

    fotos_galeria = st.file_uploader(
        "Sube fotos a tu galería (múltiples imágenes permitidas)",
        type=["jpg","jpeg","png","webp"],
        accept_multiple_files=True,
        key="galeria_upload"
    )
    if fotos_galeria:
        st.session_state.galeria = fotos_galeria

    if st.session_state.galeria:
        st.markdown(f"<p style='color:#7a5c52; font-size:0.88rem; margin-bottom:12px;'>📸 {len(st.session_state.galeria)} foto(s) en galería</p>", unsafe_allow_html=True)
        gcols = st.columns(4)
        for j, gfoto in enumerate(st.session_state.galeria):
            with gcols[j % 4]:
                st.image(gfoto, use_container_width=True, caption=f"Foto {j+1}")

# ══════════════════════════════════════════════════════════════════════════════
# TAB 2: SERVICIOS
# ══════════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("""
    <div class="section section-alt">
        <h2 class="section-title">Nuestros Servicios</h2>
        <div class="section-line"></div>
        <p class="section-intro">Desde un ramo sencillo hasta la decoración completa de tu evento especial.</p>
        <div class="services-grid">
            <div class="service-card">
                <div class="service-icon">💍</div>
                <div class="service-name">Bodas & Eventos</div>
                <div class="service-desc">Decoración floral completa: ramos nupciales, centros de mesa, arcos florales y más.</div>
            </div>
            <div class="service-card">
                <div class="service-icon">🚚</div>
                <div class="service-name">Envío a Domicilio</div>
                <div class="service-desc">Entregamos el mismo día en Lima Metropolitana. Programa tu entrega para la hora exacta.</div>
            </div>
            <div class="service-card">
                <div class="service-icon">🎨</div>
                <div class="service-name">Arreglos Personalizados</div>
                <div class="service-desc">Diseñamos el arreglo perfecto según tu estilo, presupuesto y ocasión.</div>
            </div>
            <div class="service-card">
                <div class="service-icon">🏢</div>
                <div class="service-name">Suscripción Empresarial</div>
                <div class="service-desc">Flores frescas cada semana para tu oficina o local comercial. Planes desde S/ 150/mes.</div>
            </div>
            <div class="service-card">
                <div class="service-icon">🎓</div>
                <div class="service-name">Graduaciones</div>
                <div class="service-desc">Ramos especiales para ese día tan importante. Personaliza con los colores de tu promoción.</div>
            </div>
            <div class="service-card">
                <div class="service-icon">💝</div>
                <div class="service-name">Cajas Sorpresa</div>
                <div class="service-desc">Combos de flores + chocolates + peluches. El regalo perfecto para cualquier ocasión.</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 3: RESEÑAS
# ══════════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("""
    <div class="section">
        <h2 class="section-title">Lo que dicen nuestros clientes</h2>
        <div class="section-line"></div>
        <div class="testimonials-grid">
            <div class="testimonial-card">
                <div class="stars">★★★★★</div>
                <p class="testimonial-text">"Las flores para mi boda fueron absolutamente hermosas. El equipo entendió exactamente lo que quería y superaron mis expectativas. ¡Gracias La Flor de Oro!"</p>
                <div class="testimonial-author">— María Fernández · Novia feliz</div>
            </div>
            <div class="testimonial-card">
                <div class="stars">★★★★★</div>
                <p class="testimonial-text">"Pedí un bouquet de emergencia y llegó en menos de 2 horas, fresco y precioso. El servicio de delivery es impecable. Ya soy cliente frecuente."</p>
                <div class="testimonial-author">— Carlos Mendoza · Miraflores</div>
            </div>
            <div class="testimonial-card">
                <div class="stars">★★★★★</div>
                <p class="testimonial-text">"Tenemos suscripción semanal para nuestra oficina y el ambiente ha cambiado completamente. Los empleados están más felices y los clientes lo notan."</p>
                <div class="testimonial-author">— Lucía Vargas · Empresa Innova SAC</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# TAB 4: PEDIDO & CONTACTO
# ══════════════════════════════════════════════════════════════════════════════
with tab4:
    col_form, col_contact = st.columns([3, 2], gap="large")

    with col_form:
        st.markdown("""
        <div style="padding: 40px 20px 0;">
            <h2 class="section-title" style="text-align:left;">Hacer un Pedido</h2>
            <div class="section-line" style="margin-left:0;"></div>
            <p style="color:#9a7060; margin-bottom:28px;">Completa el formulario y te contactamos en menos de 30 minutos.</p>
        </div>
        """, unsafe_allow_html=True)

        with st.form("pedido_form"):
            nombre = st.text_input("👤 Tu nombre completo")
            telefono = st.text_input("📱 Teléfono / WhatsApp")
            email = st.text_input("📧 Correo electrónico (opcional)")

            producto_sel = st.selectbox("🌸 Producto de interés", [
                "Bouquet de Rosas Rojas — S/ 85",
                "Arreglo Primaveral — S/ 65",
                "Girasoles & Alegría — S/ 70",
                "Bouquet Romántico — S/ 110",
                "Tulipanes Holandeses — S/ 90",
                "Caja de Flores Dulces — S/ 145",
                "Arreglo Personalizado (cotizar)",
            ])

            ocasion = st.selectbox("🎉 Ocasión", [
                "Cumpleaños", "Aniversario", "Boda", "Graduación",
                "San Valentín", "Día de la Madre", "Solo porque sí 💕", "Otro"
            ])

            fecha = st.date_input("📅 Fecha de entrega")
            direccion = st.text_input("📍 Dirección de entrega")
            notas = st.text_area("📝 Notas especiales (colores, mensajes, etc.)", height=100)

            enviado = st.form_submit_button("✉️ Enviar Pedido")
            if enviado:
                if nombre and telefono and direccion:
                    st.success(f"¡Gracias, {nombre}! 🌸 Hemos recibido tu pedido. Te contactaremos al {telefono} muy pronto.")
                    st.balloons()
                else:
                    st.warning("Por favor completa tu nombre, teléfono y dirección de entrega.")

    with col_contact:
        st.markdown("""
        <div style="padding: 40px 20px 0;">
            <h2 class="section-title" style="text-align:left;">Encuéntranos</h2>
            <div class="section-line" style="margin-left:0;"></div>
            <div class="contact-item">
                <div class="contact-icon">📍</div>
                <div class="contact-detail">
                    <strong>Dirección</strong>
                    <span>Jr. 1ro de Mayo s/n, Puno</span>
                </div>
            </div>
            <div class="contact-item">
                <div class="contact-icon">🕐</div>
                <div class="contact-detail">
                    <strong>Horario</strong>
                    <span>Lun–Sab: 8am – 8pm<br>Dom: 9am – 3pm</span>
                </div>
            </div>
            <div class="contact-item">
                <div class="contact-icon">📞</div>
                <div class="contact-detail">
                    <strong>Teléfono</strong>
                    <span>+51 987 654 321</span>
                </div>
            </div>
            <div class="contact-item">
                <div class="contact-icon">💬</div>
                <div class="contact-detail">
                    <strong>WhatsApp</strong>
                    <span>+51 987 654 321</span>
                </div>
            </div>
            <div class="contact-item">
                <div class="contact-icon">📸</div>
                <div class="contact-detail">
                    <strong>Instagram</strong>
                    <span>@laflordeoro_puno</span>
                </div>
            </div>
            <div class="map-placeholder" style="margin-top:24px; border-radius:16px; background:linear-gradient(135deg,#f5e8df,#fcd5bb); height:200px; display:flex; flex-direction:column; align-items:center; justify-content:center; border: 2px dashed #e8b49a;">
                <div style="font-size:3rem;">🗺️</div>
                <p style="color:#9a7060; font-size:0.88rem; margin-top:10px; text-align:center; font-family:'Lato',sans-serif;">
                    Jr. 1ro de Mayo s/n<br>Puno, Perú
                </p>
            </div>
        </div>
        """, unsafe_allow_html=True)

# ─── FOOTER ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="footer">
    <strong>🌸 La Flor de Oro</strong> — Florería & Eventos
    <div class="footer-divider"></div>
    © 2025 La Flor de Oro · Jr. 1ro de Mayo s/n, Puno · Todos los derechos reservados<br>
    <span style="font-size:0.8rem; color:#8a6a60;">Hecho con 💕 para quienes aman las flores</span>
</div>
""", unsafe_allow_html=True)
