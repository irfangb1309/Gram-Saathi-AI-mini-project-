"""
Gram Saathi AI – Decision-Making Coach for Rural India
Clean, modular entry point orchestrating configuration, state, and domain views.
"""

import importlib
import logging
import sys
from pathlib import Path
import streamlit as st

# Configure logging
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)

# Ensure project root is available on sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Configuration and State Management
import config.settings
import core.state
import utils.translations
import utils.ui
importlib.reload(config.settings)
importlib.reload(core.state)
importlib.reload(utils.translations)
importlib.reload(utils.ui)

from config.settings import APP_ICON, APP_TITLE, IMAGE_ASSETS
from core.state import StateManager
from utils.translations import T
from utils.ui import (
    get_image_base64,
    inject_css,
    render_header,
    render_module_card,
    render_sidebar,
)

# Application Page Setup
st.set_page_config(
    page_title=APP_TITLE,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)

# Initialize Session State Safely
StateManager.initialize()
inject_css()

# Localization Provider
current_lang = StateManager.get_language()
t = T(current_lang)


def navigate(target_page: str) -> None:
    """Safely navigates to a target view using the centralized StateManager."""
    StateManager.navigate_to(target_page)


# Render Global Chrome: Floating Capsule Sidebar & Brand Header
render_sidebar(t, navigate)
render_header(t)

current_page = StateManager.get_current_page()

# Router Execution
if current_page == "Home":
    # Hero Section with Photograph Overlay
    hero_b64 = get_image_base64(IMAGE_ASSETS["hero_bg"])
    hero_bg_style = (
        f"background: linear-gradient(135deg, rgba(23, 76, 53, 0.92) 0%, "
        f"rgba(40, 107, 73, 0.85) 100%), url('{hero_b64}') center/cover no-repeat;"
        if hero_b64
        else "background: linear-gradient(135deg, #174C35 0%, #286B49 100%);"
    )

    st.markdown(
        f"""
        <div class="hero-photo-banner" style="{hero_bg_style}">
          <div class="hero-photo-content">
            <span class="hero-kicker-pill">🌾 {t("hero_kicker")}</span>
            <h1 class="hero-title-white" style="color: #FFFFFF !important; -webkit-text-fill-color: #FFFFFF !important;">{t("hero_title")}</h1>
            <p style="color: #F0F6F2 !important; -webkit-text-fill-color: #F0F6F2 !important;">{t("hero_subtitle")}</p>
            <a href="#services-section" class="hero-cta-btn">{t("explore_services")}</a>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # About the Project
    st.markdown(
        f"""
        <div class="about-section">
          <div class="section-badge">{t("intro_badge")}</div>
          <h2>{t("intro_heading")}</h2>
          <p class="about-lead">{t("intro_lead")}</p>
          <div class="about-grid">
            <div class="about-box">
              <div class="about-box-icon">💡</div>
              <h3>{t("intro_what_title")}</h3>
              <p>{t("intro_what_desc")}</p>
            </div>
            <div class="about-box">
              <div class="about-box-icon">🎯</div>
              <h3>{t("intro_why_title")}</h3>
              <p>{t("intro_why_desc")}</p>
            </div>
            <div class="about-box">
              <div class="about-box-icon">👥</div>
              <h3>{t("intro_who_title")}</h3>
              <p>{t("intro_who_desc")}</p>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Five Service Cards Header
    st.markdown(
        f"""
        <div id="services-section" class="services-header">
          <div class="section-badge">SERVICES · ಸೇವೆಗಳು</div>
          <h3>{t("services_heading")}</h3>
          <p>{t("services_subheading")}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Consistent 2-Row Framing (Row 1: 3 modules, Row 2: 2 modules)
    modules_row1 = [
        ("🌱", "Agriculture", "agriculture_desc", IMAGE_ASSETS["agriculture"]),
        ("🎓", "Education", "education_desc", IMAGE_ASSETS["education"]),
        ("💼", "Employment", "employment_desc", IMAGE_ASSETS["employment"]),
    ]
    r1_cols = st.columns(3, gap="medium")
    for idx, (emoji, name, desc_key, img_path) in enumerate(modules_row1):
        with r1_cols[idx]:
            render_module_card(
                emoji=emoji,
                title=t(name),
                description=t(desc_key),
                button_text=t("open_module_action"),
                key=f"card_r1_{idx}",
                image_rel_path=img_path,
                route_name=name,
                callback=lambda n=name: navigate(n),
            )

    st.write("")

    modules_row2 = [
        ("🏛️", "Government Schemes", "schemes_desc", IMAGE_ASSETS["schemes"]),
        ("💰", "Financial Awareness", "finance_desc", IMAGE_ASSETS["finance"]),
        ("🤖", "AI Assistant", "assistant_desc", IMAGE_ASSETS["assistant"]),
    ]
    r2_cols = st.columns([1, 1, 1], gap="medium")
    for idx, (emoji, name, desc_key, img_path) in enumerate(modules_row2):
        with r2_cols[idx]:
            render_module_card(
                emoji=emoji,
                title=t(name),
                description=t(desc_key),
                button_text=t("open_module_action"),
                key=f"card_r2_{idx}",
                image_rel_path=img_path,
                route_name=name,
                callback=lambda n=name: navigate(n),
            )

    # How It Works (3-Step Section)
    st.markdown(
        f"""
        <div class="how-it-works-section">
          <div class="section-badge">{t("how_it_works_badge")}</div>
          <h3>{t("how_it_works_title")}</h3>
          <div class="how-it-works-grid">
            <div class="step-card">
              <span class="step-num-pill">STEP 01</span>
              <h4>{t("step1_title")}</h4>
              <p>{t("step1_desc")}</p>
            </div>
            <div class="step-card">
              <span class="step-num-pill">STEP 02</span>
              <h4>{t("step2_title")}</h4>
              <p>{t("step2_desc")}</p>
            </div>
            <div class="step-card">
              <span class="step-num-pill">STEP 03</span>
              <h4>{t("step3_title")}</h4>
              <p>{t("step3_desc")}</p>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Project Vision & Community Benefits Section
    st.markdown(
        f"""
        <div class="vision-section">
          <div class="section-badge">{t("vision_badge")}</div>
          <h3>{t("vision_title")}</h3>
          <p style="color:#25372D;font-size:0.98rem;line-height:1.65;max-width:920px;margin-bottom:1.3rem;font-weight:500;">{t("vision_desc")}</p>
          <div class="vision-grid">
            <div class="vision-card">
              <h4>🌱 {t("benefit1_title")}</h4>
              <p>{t("benefit1_desc")}</p>
            </div>
            <div class="vision-card">
              <h4>🌐 {t("benefit2_title")}</h4>
              <p>{t("benefit2_desc")}</p>
            </div>
            <div class="vision-card">
              <h4>🤝 {t("benefit3_title")}</h4>
              <p>{t("benefit3_desc")}</p>
            </div>
          </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Trust Badges Strip
    st.markdown(
        f"""
        <div class="info-strip">
          <div><strong>🌐 {t('simple_language')}</strong><span>{t('simple_language_desc')}</span></div>
          <div><strong>🧭 {t('clear_guidance')}</strong><span>{t('clear_guidance_desc')}</span></div>
          <div><strong>🔎 {t('transparent_info')}</strong><span>{t('transparent_info_desc')}</span></div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.write("")
    st.caption(t("prototype_note"))

else:
    # Safe Dynamic Module Loading with Comprehensive Error Handling
    MODULE_ROUTER = {
        "Agriculture": ("modules.agriculture", "render"),
        "Education": ("modules.education", "render"),
        "Employment": ("modules.employment", "render"),
        "Government Schemes": ("modules.schemes", "render"),
        "Financial Awareness": ("modules.finance", "render"),
        "AI Assistant": ("modules.assistant", "render"),
    }

    if current_page in MODULE_ROUTER:
        module_path, render_func = MODULE_ROUTER[current_page]
        try:
            mod = importlib.import_module(module_path)
            getattr(mod, render_func)(t, navigate)
        except Exception as err:
            logger.error(f"Error rendering module '{current_page}': {err}", exc_info=True)
            st.error(f"An unexpected error occurred while loading {current_page}. Please return to Home.")
            if st.button("Return to Home"):
                navigate("Home")
    else:
        st.warning(f"Page '{current_page}' not found.")
        if st.button("Return to Home"):
            navigate("Home")
