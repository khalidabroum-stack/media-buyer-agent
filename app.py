import streamlit as st
import pandas as pd
import re
import time
import urllib.request
from urllib.parse import urlparse, parse_qs

st.set_page_config(page_title="Media Buyer Agent", page_icon="🤖", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap');
html, body, [class*="css"] {font-family: 'Cairo', sans-serif !important;}
.stApp {background: #eef2f7 !important; color: #0f172a !important;}
.block-container {max-width: 1220px; padding-top: 1rem; padding-bottom: 3rem;}
#MainMenu, footer, header {visibility: hidden;}
.hero {direction: rtl; background: linear-gradient(135deg, #020617, #0f172a 58%, #052e16); border-radius: 28px; padding: 36px 28px; text-align: center; color: white; margin-bottom: 18px;}
.hero h1 {font-size: 48px; font-weight: 900; margin: 0; color: #ffffff !important;}
.hero p {font-size: 16px; color: #cbd5e1 !important; line-height: 1.9;}
div[data-testid="stTabs"] {direction: rtl; background: white !important; border: 1px solid #e2e8f0; border-radius: 26px; padding: 18px 22px 28px;}
div[data-testid="stTabs"] p, div[data-testid="stTabs"] h1, div[data-testid="stTabs"] h2,
div[data-testid="stTabs"] h3, div[data-testid="stTabs"] label, div[data-testid="stTabs"] li,
div[data-testid="stTabs"] span {color: #0f172a !important;}
div[data-testid="stTabs"] button[role="tab"] {font-weight: 900; color: #475569 !important; background: #f1f5f9 !important; border-radius: 999px; padding: 10px 16px; margin-left: 5px;}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: white !important;}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] p {color: white !important;}
div[data-testid="stMarkdownContainer"] {direction: rtl; text-align: right;}
div[data-testid="stTabs"] input, div[data-testid="stTabs"] textarea,
div[data-testid="stTabs"] div[data-baseweb="select"] > div,
div[data-testid="stTabs"] div[data-baseweb="input"] {background: #f8fafc !important; color: #0f172a !important; border: 1px solid #cbd5e1 !important; border-radius: 13px !important;}
div[data-testid="stAlert"], div[data-testid="stAlert"] > div {background: #ffffff !important; border: 1px solid #93c5fd !important; border-radius: 16px !important; direction: rtl;}
div[data-testid="stAlert"] * {color: #1e3a8a !important; background: transparent !important;}
div[data-testid="stMetric"] {background: linear-gradient(180deg, #f0fdf4, #dcfce7) !important; border: 1px solid #86efac; border-radius: 18px; padding: 16px; text-align: center;}
div[data-testid="stMetric"] * {color: #14532d !important;}
div[data-testid="stCode"], div[data-testid="stCode"] pre {background: #0f172a !important; border-radius: 16px !important;}
div[data-testid="stCode"] * {color: #e2e8f0 !important;}
.stButton > button {width: 100%; border-radius: 15px; font-weight: 900; font-size: 16px; padding: 14px; border: none;}
.stButton > button[kind="primary"] {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: white !important;}
.stButton > button[kind="primary"] p {color: white !important;}
div[data-testid="stFileUploader"] {background: #f8fafc !important; border: 2px dashed #86efac !important; border-radius: 18px !important; padding: 12px !important;}
div[data-testid="stFileUploader"] section {background: #ffffff !important; background-color: #ffffff !important; border: 1px solid #cbd5e1 !important; border-radius: 16px !important;}
div[data-testid="stFileUploader"] * {color: #0f172a !important;}
div[data-testid="stFileUploader"] button {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: #ffffff !important; border: none !important; border-radius: 12px !important; font-weight: 900 !important;}
div[data-testid="stFileUploader"] button * {color: #ffffff !important;}
div[data-testid="stMetricDelta"], div[data-testid="stMetricDelta"] > div {background: #ffffff !important; background-color: #ffffff !important; border: 1px solid #86efac !important; border-radius: 999px !important; padding: 2px 10px !important;}
div[data-testid="stMetricDelta"] * {color: #14532d !important; background: transparent !important;}
div[data-testid="stNumberInput"] button {background: #e2e8f0 !important; background-color: #e2e8f0 !important; color: #0f172a !important; border: 1px solid #cbd5e1 !important;}
div[data-testid="stNumberInput"] button * {color: #0f172a !important; fill: #0f172a !important;}
div[data-baseweb="popover"], div[data-baseweb="menu"], ul[data-baseweb="menu"] {background: #ffffff !important;}
div[data-baseweb="popover"] *, div[data-baseweb="menu"] * {color: #0f172a !important;}
@media (max-width: 700px) {.hero h1 {font-size: 32px;} div[data-testid="stTabs"] {padding: 14px;}}
</style>
<div class="hero">
<h1>🤖 Media Buyer <span style="color:#22c55e;">Agent</span></h1>
<p>منصة وحدة للحملة، الفيديو، الكوبي، COD، comptable، السكيلينغ ومشاكل الستور.<br>دخل الأرقام ديالك، وخود القرار: نطفي، نصلح، ولا نسكيلي.</p>
</div>
""", unsafe_allow_html=True)

tab0, tab1, tab2, tab3, tab4, tab5, tab6, tab7 = st.tabs([
    "🟢 0. ابدا هنا", "📊 1. Metrics Media Buyer", "🎬 2. تحليل الفيديو",
    "✨ 3. Hooks + واتساب", "🩺 4. COD + Comptable", "🌐 5. Landing Page",
    "🕵️ 6. Spy", "🏪 7. مشاكل الستور"
])

# ================= TAB 0 =================
with tab0:
    st.subheader("🟢 قبل ما تطلق أي حملة")
    c1, c2 = st.columns(2)
    with c1:
        first_time = st.selectbox("1. واش أول مرة تحل Ad Account؟", ["إيه، أول مرة", "لا، عندي واحد قديم وخدام", "لا، تبانا / تقيد"], key="t0_first")
        produit0 = st.text_input("2. شنو المنتج؟", placeholder="مثال: كريم المفاصل", key="t0_prod")
        probleme0 = st.text_input("3. شنو المشكل اللي كيحل؟", placeholder="مثال: ألم الركبة", key="t0_prob")
        prix_vente0 = st.number_input("4. ثمن البيع (DH)", min_value=0.0, value=269.0, key="t0_prix")
        prix_cout0 = st.number_input("5. ثمن الشراء + التوصيل (DH)", min_value=0.0, value=114.0, key="t0_cout")
    with c2:
        budget0 = st.number_input("6. Budget التيست (DH/نهار)", min_value=0.0, value=150.0, key="t0_bud")
        nb_videos0 = st.number_input("7. شحال عندك من فيديو؟", min_value=1, value=3, key="t0_vid")
        target0 = st.selectbox("8. شكون Target؟", ["نساء 35-65", "رجال 35-65", "نساء 18-35", "رجال 18-35", "الأمهات", "رجال + نساء 35-65"], key="t0_target")
        page0 = st.selectbox("9. الصفحة؟", ["جديدة - 0 متابع", "قديمة وفيها تفاعل", "قديمة وميتة"], key="t0_page")
        ville0 = st.selectbox("10. فين غادي تبيع؟", ["المغرب كامل", "كازا + الرباط + طنجة", "مدينة وحدة"], key="t0_ville")
    if st.button("🤖 عطيني الاستراتيجية كاملة", type="primary", key="btn_t0"):
        marge0 = prix_vente0 - prix_cout0
        cpl_min, cpl_max, cpl_bad = (10, 18, 30) if prix_vente0 <= 180 else (12, 22, 45) if prix_vente0 <= 280 else (18, 32, 55)
        st.divider()
        st.subheader(f"📋 استراتيجية {produit0 or 'المنتج ديالك'}")
        if first_time == "إيه، أول مرة":
            st.warning("⚠️ أول مرة؟ أول 3 أيام Warm-up: صفحة فيها 3 بوستات، عاد أطلق بـ 150-200 DH/نهار.")
        elif first_time == "لا، تبانا / تقيد":
            st.error("🚨 الحساب تبانا؟ بدل الفيديو والصفحة، وسخن الحساب الجديد بـ 50 DH/نهار لمدة يومين.")
        else:
            st.success("✅ حساب قديم وخدام، تقدر تطلق نيشان.")
        st.write(f"**المارج:** {marge0:.0f} DH في البياسة")
        if marge0 < 80:
            st.error("🚨 المارج قليل. زيد الثمن، ولا دير Bundle، ولا نقص ثمن الشراء.")
        elif marge0 < 120:
            st.warning("⚠️ المارج متوسط. خدم بـ Bundle باش تطلع AOV.")
        else:
            st.success("✅ المارج مزيان، تقدر تسكيلي.")
        st.write(f"**Structure:** Campaign Sales/Leads، 3 Ad Sets، كل واحد فيديو، {target0}، {ville0}، Broad بلا اهتمامات ضيقة، Advantage+ Placements.")
        st.write(f"**CPL مزيان:** {cpl_min}-{cpl_max} DH | **CPL خايب:** فوق {cpl_bad} DH لمدة يومين = طفي")
        st.write("- صرفتي 50 DH و0 Lead = طفي Ad Set، المشكل في Hook")
        st.write("- صرفتي 100 DH وCTR أقل من 1% = المشكل في الفيديو/CTA")
        st.write("- جبتي Leads و0 تأكيد = المشكل في Call Center/Offer")
        st.code(f"""كتعاني من {probleme0 or 'المشكل ديالك'}؟ 😩
{produit0 or 'المنتج'} كيعاونك، وأكثر من 500 واحد في المغرب جربوه.
✅ التوصيل فابور اليوم فقط
✅ الدفع عند التوصيل - ما تخلص حتى يوصلك
👉 كليكي على الزر دابا، العرض كيسالي اليوم!
الثمن: {prix_vente0:.0f} DH فقط""", language="text")

# ================= TAB 1 - METRICS =================
with tab1:
    st.subheader("📊 Metrics ديال Media Buyer")
    st.write("حط ملف CSV من حساب Media Buyer، ولا دخل الأرقام بيدك إلا باقي ما عندك Result. Spend كيجي بالدولار وكيتحول لدرهم حقيقي.")
    c1, c2 = st.columns(2)
    with c1:
        taux = st.number_input("التحويل AreMedia (DH)", min_value=0.0, value=10.80, step=0.10, key="taux_tab1")
    with c2:
        fees = st.number_input("Fees AreMedia (%)", min_value=0.0, value=10.0, step=1.0, key="fees_tab1")
    uploaded = st.file_uploader("Upload CSV / Excel من Meta Ads", type=["csv", "xlsx", "xls"], key="exp")
    data = {}
    if uploaded is not None:
        df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
        if len(df) == 0 or "No data available" in str(df.values):
            st.error("🚨 الفايل خاوي! تأكد راك في حساب Media Buyer، دير Last 30 days ولا Lifetime، وتأكد Spend وResults باينين عاد Export")
            st.stop()
        def find_col(possibles):
            for c in df.columns:
                for p in possibles:
                    if p.lower() in c.lower():
                        return c
            return None
        def get(row, col):
            try:
                if col is None or pd.isna(row[col]):
                    return 0.0
                return float(str(row[col]).replace(",", "").replace(" ", ""))
            except Exception:
                return 0.0
        col_campaign = find_col(["campaign name"])
        if col_campaign and df[col_campaign].dropna().nunique() > 0:
            selected = st.selectbox("Campaign Name", df[col_campaign].dropna().unique().tolist())
            row = df[df[col_campaign] == selected].iloc[0]
        else:
            row = df.iloc[0]
        data = {
            "spend_usd": get(row, find_col(["amount spent"])),
            "impressions": get(row, find_col(["impressions"])),
            "reach": get(row, find_col(["reach"])),
            "frequency": get(row, find_col(["frequency"])),
            "clicks_link": get(row, find_col(["link clicks"])),
            "clicks_all": get(row, find_col(["clicks (all)"])),
            "landing": get(row, find_col(["landing page views"])),
            "leads": get(row, find_col(["leads"])) or get(row, find_col(["results"])),
            "engagements": get(row, find_col(["post engagements"])),
            "comments": get(row, find_col(["post comments"])),
            "reactions": get(row, find_col(["post reactions"])),
            "saves": get(row, find_col(["post saves"])),
            "shares": get(row, find_col(["post shares"])),
        }
        st.success("✅ قريت الملف. الأرقام لتحت جايين من Media Buyer، تقدر تبدلهم بيدك إلا بغيتي.")
    else:
        st.info("باقي ما حطيتي ملف. دخل الأرقام بيدك لتحت، ولا خليهم 0 حتى تطلق الحملة.")
    c1, c2, c3 = st.columns(3)
    with c1:
        spend_usd = st.number_input("Amount spent ($)", min_value=0.0, value=float(data.get("spend_usd", 0)), step=1.0, key="m_spend")
        impressions = st.number_input("Impressions", min_value=0.0, value=float(data.get("impressions", 0)), step=100.0, key="m_impr")
        reach = st.number_input("Reach", min_value=0.0, value=float(data.get("reach", 0)), step=100.0, key="m_reach")
    with c2:
        leads = st.number_input("Results / Leads", min_value=0.0, value=float(data.get("leads", 0)), step=1.0, key="m_leads")
        clicks_link = st.number_input("Link clicks", min_value=0.0, value=float(data.get("clicks_link", 0)), step=1.0, key="m_link")
        clicks_all = st.number_input("Clicks (all)", min_value=0.0, value=float(data.get("clicks_all", 0)), step=1.0, key="m_clicks")
    with c3:
        landing = st.number_input("Landing page views", min_value=0.0, value=float(data.get("landing", 0)), step=1.0, key="m_landing")
        engagements = st.number_input("Post engagements", min_value=0.0, value=float(data.get("engagements", 0)), step=1.0, key="m_eng")
        comments = st.number_input("Comments", min_value=0.0, value=float(data.get("comments", 0)), step=1.0, key="m_com")
        reactions = st.number_input("Reactions", min_value=0.0, value=float(data.get("reactions", 0)), step=1.0, key="m_react")
        saves_shares = st.number_input("Saves + Shares", min_value=0.0, value=float(data.get("saves", 0) + data.get("shares", 0)), step=1.0, key="m_saves")
    spend_dh = spend_usd * taux * (1 + fees / 100)
    cpl_usd = spend_usd / leads if leads > 0 else 0
    cpl_dh = spend_dh / leads if leads > 0 else 0
    cpm = spend_usd / impressions * 1000 if impressions > 0 else 0
    ctr_link = clicks_link / impressions * 100 if impressions > 0 else 0
    ctr_all = clicks_all / impressions * 100 if impressions > 0 else 0
    cpc_link = spend_usd / clicks_link if clicks_link > 0 else 0
    cpc_all = spend_usd / clicks_all if clicks_all > 0 else 0
    frequency = impressions / reach if reach > 0 else float(data.get("frequency", 0))
    click_to_lead = leads / clicks_link * 100 if clicks_link > 0 else 0
    lead_rate = leads / landing * 100 if landing > 0 else 0
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Amount Spent", f"{spend_usd:.2f} $", f"{spend_dh:.0f} DH مع Fees")
    m2.metric("Results / Leads", f"{leads:.0f}")
    m3.metric("CPL", f"{cpl_usd:.2f} $", f"{cpl_dh:.2f} DH حقيقي" if leads > 0 else "باقي ما كاين Lead")
    m4.metric("CPM", f"{cpm:.2f} $")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("CTR Link", f"{ctr_link:.2f}%")
    m2.metric("CPC Link", f"{cpc_link:.2f} $")
    m3.metric("CTR All", f"{ctr_all:.2f}%")
    m4.metric("CPC All", f"{cpc_all:.2f} $")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Frequency", f"{frequency:.2f}")
    m2.metric("Click → Lead", f"{click_to_lead:.1f}%")
    m3.metric("Lead Rate", f"{lead_rate:.1f}%")
    m4.metric("Engagements", f"{engagements:.0f}", f"Comments {comments:.0f} | Reactions {reactions:.0f} | Saves+Shares {saves_shares:.0f}")
    if spend_usd > 0 and leads == 0:
        st.warning("⚠️ صرفتي وباقي 0 Lead. شوف CTR: إلا ضعيف المشكل في الفيديو، إلا مزيان والكليك كاين المشكل في الستور.")
    if frequency >= 3:
        st.warning("⚠️ Frequency طالعة، نفس الناس شافو الإعلان بزاف والكرياتيف بدا كيعيا.")
    if impressions > 0 and ctr_link < 1:
        st.warning("⚠️ CTR Link ضعيف، المشكل في Hook ولا الكرياتيف.")
    if clicks_link > 0 and click_to_lead < 20:
        st.warning("⚠️ الناس كيكليكيو وما كيعمروش، راجع الستور والثمن والفورم.")

    st.divider()
    st.subheader("💰 Metrics ديال القرار - واش رابح ولا خاسر؟")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        conf_m = st.number_input("CONF ديالك (%)", min_value=1.0, max_value=100.0, value=55.0, key="conf_m")
    with c2:
        deliv_m = st.number_input("DELIV ديالك (%)", min_value=1.0, max_value=100.0, value=50.0, key="deliv_m")
    with c3:
        prix_m = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="prix_m")
        cout_m = st.number_input("ثمن الشراء (DH)", min_value=0.0, value=49.0, key="cout_m")
    with c4:
        livraison_m = st.number_input("التوصيل Specsellers (DH)", min_value=0.0, value=65.0, key="livraison_m")
        retour_m = st.number_input("الرجوع (DH)", min_value=0.0, value=0.0, key="retour_m")
    marge_m = prix_m - cout_m - livraison_m
    conf_r, deliv_r = conf_m / 100, deliv_m / 100
    retours_par_deliv = (1 - deliv_r) / deliv_r if deliv_r > 0 else 0
    marge_reelle = marge_m - retours_par_deliv * retour_m
    max_cpl_dh = marge_reelle * conf_r * deliv_r
    max_cpl_usd = max_cpl_dh / (taux * (1 + fees / 100)) if taux > 0 else 0
    pub_par_deliv = cpl_dh / (conf_r * deliv_r) if conf_r > 0 and deliv_r > 0 else 0
    profit_par_deliv = marge_reelle - pub_par_deliv
    profit_par_lead = profit_par_deliv * conf_r * deliv_r
    profit_attendu = profit_par_lead * leads
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("أقصى CPL تقدر تخلص", f"{max_cpl_usd:.2f} $", f"{max_cpl_dh:.2f} DH")
    m2.metric("الإعلان في بياسة موصلة", f"{pub_par_deliv:.0f} DH")
    m3.metric("الربح في بياسة موصلة", f"{profit_par_deliv:.0f} DH")
    m4.metric("الربح في كل Lead", f"{profit_par_lead:.2f} DH")
    if leads > 0 and cpl_dh > 0:
        if cpl_dh < max_cpl_dh * 0.7:
            st.success(f"🚀 SCALE - CPL {cpl_dh:.2f} DH وأقصى CPL {max_cpl_dh:.2f} DH. الربح المتوقع: {profit_attendu:.0f} DH قبل كراء الحساب")
        elif cpl_dh < max_cpl_dh:
            st.warning(f"⚠️ رابح ولكن قريب للخطر - CPL {cpl_dh:.2f} DH وأقصى CPL {max_cpl_dh:.2f} DH")
        else:
            st.error(f"🛑 خاسر - CPL {cpl_dh:.2f} DH فايت أقصى CPL {max_cpl_dh:.2f} DH. ما تسكيليش")
    else:
        st.info(f"باقي ما عندك Lead. إلا فات CPL ديالك {max_cpl_usd:.2f} $، راك خاسر بهاد الثمن وCONF وDELIV.")

    st.divider()
    st.write("**الفيديو - من Ad بوحدو**")
    c1, c2 = st.columns(2)
    with c1:
        views_3s = st.number_input("3-Second Video Views", min_value=0, value=0, key="v3")
        views_15s = st.number_input("15-Second Video Views", min_value=0, value=0, key="v15")
    with c2:
        target_cpl = st.number_input("Target CPL (DH)", min_value=0.0, value=20.0, key="tcpl")
        current_budget = st.number_input("Budget دابا (DH/نهار)", min_value=0.0, value=200.0, key="bud")
        days = st.number_input("شحال من نهار خدامة؟", min_value=1, value=3, key="days")
    if st.button("🤖 Analyze - نطفي، نصلح، ولا نسكيلي؟", type="primary", key="ana1"):
        hook = views_3s / impressions * 100 if impressions > 0 else 0
        hold = views_15s / views_3s * 100 if views_3s > 0 else 0
        if spend_dh < 150:
            st.info(f"⏳ WAIT - صرفتي غير {spend_dh:.0f} DH حقيقية. خليها حتى 300-400 DH عاد حكم.")
        elif hook >= 25 and ctr_link >= 1 and 0 < cpl_dh <= target_cpl:
            st.success(f"🚀 SCALE - سكيلي +20%: {current_budget:.0f} -> {current_budget*1.2:.0f} -> {current_budget*1.44:.0f} DH")
        elif hook < 20 and ctr_link < 0.8 and cpl_dh > 40 and days >= 3:
            st.error("🛑 KILL IT - Hook وCTR وCPL كاملين طايحين.")
        else:
            st.warning("🔧 FIX IT - صلح المشكل، ما تحبس ما تسكيلي.")
        st.write(f"Hook: {hook:.1f}% | Hold: {hold:.1f}% | CTR: {ctr_link:.2f}% | CPL: {cpl_usd:.2f} $ = {cpl_dh:.2f} DH | CPM: {cpm:.2f} $ | CPC: {cpc_link:.2f} $")

# ================= TAB 2 =================
with tab2:
    st.subheader("🎬 تحليل الفيديو + Ad Copy")
    product = st.text_input("شنو المنتج؟", key="t2_prod")
    problem_product = st.text_input("شنو المشكل اللي كيحل؟", key="t2_prob")
    audience = st.selectbox("شكون الجمهور؟", ["نساء 18-35", "نساء 35-55", "رجال 18-35", "رجال 35-55", "الأمهات"], key="t2_aud")
    video_length = st.number_input("طول الفيديو (ثواني)", min_value=5, value=30, key="t2_len")
    hook_text = st.text_area("شنو قلتي فأول 3 ثواني؟", key="t2_hook")
    ad_copy = st.text_area("Ad Copy كامل", key="t2_copy")
    has_price = st.selectbox("واش الثمن كاين فالفيديو؟", ["لا", "إيه فاللخر", "إيه فاللول"], key="t2_price")
    has_offer = st.selectbox("واش كاين عرض؟", ["لا", "توصيل فابور", "تخفيض", "1+1"], key="t2_offer")
    video_file = st.file_uploader("Upload الفيديو (اختياري)", type=["mp4", "mov"], key="vid")
    if video_file:
        st.video(video_file)
    if st.button("🤖 حلل الفيديو والكوبي", type="primary", key="ana2"):
        if "سلام" in hook_text or "اليوم جبت" in hook_text or len(hook_text) < 10:
            st.error("🔴 Hook ميت. بدا بالمشكل نيشان، ماشي بالسلام.")
        else:
            st.success("✅ Hook مزيان.")
        if video_length > 40:
            st.warning("⚠️ الفيديو طويل، قصرو لـ 25-30 ثانية.")
        if has_price == "لا":
            st.error("🔴 الثمن ما كاينش فالفيديو.")
        if has_offer == "لا":
            st.warning("⚠️ ما كاينش عرض، زيد توصيل فابور ولا Bundle.")
        if len(ad_copy) < 50:
            st.warning("⚠️ Ad Copy قصير بزاف.")
        st.write(f"**0-3s:** كتعاني من {problem_product}؟ شوف هادي...")
        st.write("**3-10s:** جربتي بزاف ووالو؟ حيت المشكل هو...")
        st.write(f"**10-20s:** {product} كيحلها، وري المنتج كيخدم والنتيجة")
        st.write("**20-25s:** أكثر من 500 واحد جربوه + Reviews")
        st.write("**25-30s:** كليكي دابا، العرض كيسالي اليوم، التوصيل فابور + الثمن واضح")
        st.write("UGC بالدارجة هو اللي خدام في المغرب. دير Subtitles حيت 80% كيتفرجو بلا صوت.")

# ================= TAB 3 =================
with tab3:
    st.subheader("✨ Hooks + سكريبت واتساب")
    p3 = st.text_input("شنو المنتج؟", key="t3_prod")
    prob3 = st.text_input("شنو المشكل؟", key="t3_prob")
    prix3 = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="t3_prix")
    if st.button("🤖 عطيني Hooks + واتساب", type="primary", key="btn_t3"):
        st.write(f"**1. الألم:** واش {prob3} كتضرك ملي تنوض الصباح؟")
        st.write(f"**2. النتيجة:** شوف النتيجة في 7 أيام مع {p3}")
        st.write(f"**3. الغلط:** كتدير هاد الغلط وهو اللي زايد عليك {prob3}")
        st.write("**4. العرض:** التوصيل فابور اليوم فقط + الدفع عند التوصيل")
        st.write(f"**5. القصة:** كنت كنعاني من {prob3} حتى جربت هادي")
        st.code(f"""سلام عليكم، معاك من {p3} 🙂
واش نتا اللي طلبتي {p3}؟
الثمن: {prix3:.0f} DH، التوصيل فابور، الدفع عند التوصيل.
باش نأكد الطلب: سميتك الكاملة؟ المدينة؟ واش الفلوس واجدين؟
إلا أكدتي دابا، كنصيفطو اليوم وكيوصلك غدا ولا بعد غدا.""", language="text")
        st.write("**قال غالي:** ما تنقصش الثمن، قول الثمن فيه التوصيل والدفع عند التوصيل.")
        st.write("**قال نشاور:** قول نحجز ليك واحد؟ Stock كيسالي اليوم، ونعاود نعيط من بعد ساعتين.")

# ================= TAB 4 - COD + COMPTABLE =================
with tab4:
    st.subheader("🩺 COD + Comptable AreMedia")
    periode = st.radio("الأرقام ديال شنو؟", ["نهار واحد", "سيمانة", "شهر كامل"], horizontal=True, key="periode")
    jours = {"نهار واحد": 1, "سيمانة": 7, "شهر كامل": 30}[periode]
    c1, c2, c3 = st.columns(3)
    with c1:
        taux4 = st.number_input("التحويل (DH)", min_value=0.0, value=10.80, step=0.10, key="taux4")
        fees4 = st.number_input("Fees (%)", min_value=0.0, value=10.0, key="fees4")
        location_mois = st.number_input("كراء الحساب في الشهر (DH)", min_value=0.0, value=700.0, key="loc4")
    with c2:
        leads4 = st.number_input("عدد Leads", min_value=0, value=100, key="leads4")
        confirmes4 = st.number_input("عدد Confirmés", min_value=0, value=55, key="conf4")
        delivered4 = st.number_input("عدد Delivered", min_value=0, value=28, key="deliv4")
        cpl_usd4 = st.number_input("CPL بالدولار ($)", min_value=0.0, value=0.40, step=0.05, key="cpl4")
    with c3:
        prix4 = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="prix4")
        cout4 = st.number_input("ثمن الشراء (DH)", min_value=0.0, value=49.0, key="cout4")
        livraison4 = st.number_input("Specsellers إلا وصلات (DH)", min_value=0.0, value=65.0, key="liv4")
        retour4 = st.number_input("Specsellers إلا رجعات (DH)", min_value=0.0, value=0.0, key="ret4")
    st.write("**Upsell موصل وتخلص بالصح**")
    c1, c2, c3 = st.columns(3)
    with c1:
        nb_up = st.number_input("عدد Upsell", min_value=0, value=0, key="nb_up")
    with c2:
        prix_up = st.number_input("ثمن بيع Upsell (DH)", min_value=0.0, value=0.0, key="prix_up")
    with c3:
        cout_up = st.number_input("ثمن شراء Upsell (DH)", min_value=0.0, value=0.0, key="cout_up")
    if confirmes4 > leads4:
        st.error("⚠️ Confirmés كبر من Leads")
    if delivered4 > confirmes4:
        st.error("⚠️ Delivered كبر من Confirmés")
    retours = max(confirmes4 - delivered4, 0)
    conf_rate = confirmes4 / leads4 * 100 if leads4 else 0
    deliv_rate = delivered4 / confirmes4 * 100 if confirmes4 else 0
    location = location_mois * jours / 30
    ads_usd = cpl_usd4 * leads4
    ads_dh = ads_usd * taux4
    frais_fees = ads_dh * fees4 / 100
    frais_spec = delivered4 * livraison4 + retours * retour4
    ca = delivered4 * prix4 + nb_up * prix_up
    cout_total = delivered4 * cout4 + nb_up * cout_up + ads_dh + frais_fees + location + frais_spec
    profit = ca - cout_total
    marge = prix4 - cout4 - livraison4
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("CONF", f"{conf_rate:.1f}%")
    m2.metric("DELIV", f"{deliv_rate:.1f}%")
    m3.metric("CPL حقيقي", f"{cpl_usd4 * taux4 * (1 + fees4/100):.2f} DH")
    m4.metric("الرجوع", f"{retours}")
    st.write(f"الإشهار: {ads_usd:.2f} $ = {ads_dh:.0f} DH + Fees {frais_fees:.0f} DH | تشارجي Balance: **{ads_dh + frais_fees:.0f} DH**")
    st.write(f"الكراء ديال {periode}: {location:.0f} DH | Specsellers: {frais_spec:.0f} DH | المنتجات: {delivered4 * cout4:.0f} DH")
    m1, m2, m3 = st.columns(3)
    m1.metric("Chiffre d'Affaires", f"{ca:.0f} DH")
    m2.metric("Total Coûts", f"{cout_total:.0f} DH")
    m3.metric("Profit Net", f"{profit:.0f} DH")
    if delivered4:
        st.write(f"الربح في كل Delivered: **{profit/delivered4:.2f} DH** | المارج قبل الإعلان: **{marge:.0f} DH**")
    if profit > 0:
        st.success(f"🎉 رابح {profit:.0f} DH في {periode}")
    elif profit < 0:
        st.error(f"📉 خاسر {abs(profit):.0f} DH في {periode}")
    if leads4:
        be_usd = (delivered4 * marge - retours * retour4 + nb_up * (prix_up - cout_up) - location) / (leads4 * taux4 * (1 + fees4/100))
        st.metric("Breakevent CPL", f"{be_usd:.2f} $", f"CPL ديالك: {cpl_usd4:.2f} $")
    if conf_rate < 60 and leads4:
        st.warning("⚠️ CONF طايح: عيط في أقل من 5 دقايق، من نمرة 06، وسول واش الفلوس واجدين.")
    if deliv_rate < 65 and confirmes4:
        st.warning("⚠️ DELIV طايح: أكد الثمن والمدينة، وقول للكليان يشد التليفون ملي يوصل التوصيل.")
    st.divider()
    st.subheader("🎯 الهدف الشهري")
    c1, c2 = st.columns(2)
    with c1:
        objectif = st.number_input("بغيتي تربح في الشهر (DH)", min_value=0.0, value=10000.0, key="obj")
        nb_jours = st.number_input("شحال من يوم غادي تخدم؟", min_value=1, value=30, key="obj_jours")
    with c2:
        obj_conf = st.number_input("CONF (%)", min_value=1.0, max_value=100.0, value=50.0, key="obj_conf")
        obj_deliv = st.number_input("DELIV (%)", min_value=1.0, max_value=100.0, value=50.0, key="obj_deliv")
    if st.button("🤖 حسب ليا الهدف", type="primary", key="btn_obj"):
        conf, deliv = obj_conf/100, obj_deliv/100
        retours_par_deliv = (1-deliv)/deliv if deliv else 0
        marge_avant = marge - retours_par_deliv * retour4
        pub_par_deliv = cpl_usd4 * taux4 * (1+fees4/100) / (conf*deliv)
        profit_par_deliv = marge_avant - pub_par_deliv
        if profit_par_deliv <= 0:
            st.error(f"🚨 كتخسر {abs(profit_par_deliv):.0f} DH في كل Delivered، ما تسكيليش.")
        else:
            deliv_mois = (objectif + location_mois) / profit_par_deliv
            leads_mois = deliv_mois / deliv / conf
            m1, m2, m3 = st.columns(3)
            m1.metric("Leads في النهار", f"{leads_mois/nb_jours:.0f}")
            m2.metric("Delivered في النهار", f"{deliv_mois/nb_jours:.1f}")
            m3.metric("الربح في البياسة", f"{profit_par_deliv:.0f} DH")

# ================= TAB 5 =================
with tab5:
    st.subheader("🌐 Landing Page")
    url_site = st.text_input("حط اللين ديال الستور", placeholder="https://example.store", key="lp_url")
    lp_imgs = st.file_uploader("ولا حط تصاور Landing Page", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key="lp_imgs")
    if lp_imgs:
        cols = st.columns(3)
        for i, f in enumerate(lp_imgs):
            with cols[i % 3]:
                st.image(f, caption=f"تصويرة {i+1}", use_container_width=True)
        st.write("الترتيب الصحيح: 1 المنتج+الثمن+CTA، 2 المنتج كيخدم/قبل بعد، 3 العلبة، 4 فيديو، 5 Reviews، 6 Bundle+زر الشراء.")
    if st.button("🤖 شوف الستور من اللين", type="primary", key="btn_lp"):
        if not url_site.startswith("http"):
            st.error("حط اللين كامل كيبدا بـ https://")
        else:
            try:
                t0 = time.time()
                req = urllib.request.Request(url_site, headers={"User-Agent": "Mozilla/5.0"})
                html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")
                load = time.time() - t0
                low = html.lower()
                nb_img = len(re.findall(r"<img", low))
                nb_inputs = len(re.findall(r"<input", low))
                checks = {
                    "الثمن": any(x in low for x in ["dh", "درهم", "mad"]),
                    "CTA": any(x in low for x in ["اطلب", "add to cart", "buy now", "commander", "order"]),
                    "الدفع عند التوصيل": any(x in low for x in ["الدفع عند التوصيل", "cash on delivery", "عند الاستلام", "حتى توصلك"]),
                    "التوصيل فابور": any(x in low for x in ["فابور", "free shipping", "gratuit", "مجاني", "بالمجان"]),
                    "Reviews": any(x in low for x in ["review", "avis", "تقييم", "آراء", "الزبناء"]),
                    "Bundle": any(x in low for x in ["1+1", "2+1", "bundle", "pack"]),
                    "فيديو/GIF": any(x in low for x in ["<video", "youtube", ".mp4", ".gif"]),
                }
                score = sum(checks.values()) + (1 if nb_img >= 3 else 0) + (1 if load <= 2 else 0) + (1 if 1 <= nb_inputs <= 3 else 0)
                st.write(f"السرعة: **{load:.1f}s** | التصاور: **{nb_img}** | خانات الفورم: **{nb_inputs}**")
                for name, ok in checks.items():
                    st.write(f"{'✅' if ok else '🚨'} {name}: {'كاين' if ok else 'ما لقيتوش واضح'}")
                st.subheader(f"التقييم: {score}/10")
                if score >= 8:
                    st.success("✅ الستور واجد، أطلق وسكيلي.")
                elif score >= 5:
                    st.warning("⚠️ الستور متوسط، صلح الناقص عاد أطلق.")
                else:
                    st.error("🛑 ما تطلقش إعلانات دابا، صلح الستور أولا.")
            except Exception as e:
                st.error(f"ما قدرتش ندخل للستور: {e}")

# ================= TAB 6 =================
with tab6:
    st.subheader("🕵️ Spy على منافس")
    spy_url = st.text_input("حط lien ديال المنافس", placeholder="https://example.com/products/...", key="spy_url")
    if st.button("🤖 حلل هاد السيت", type="primary", key="btn_spy"):
        raw = spy_url.strip()
        if not raw:
            st.error("حط lien صحيح")
        else:
            if not raw.startswith("http"):
                raw = "https://" + raw
            u = urlparse(raw)
            qs = parse_qs(u.query)
            domain = u.netloc.replace("www.", "")
            is_paid = bool(qs.get("fbclid")) or "paid" in str(qs.get("utm_medium", "")) or "fb" in str(qs.get("utm_source", ""))
            st.write(f"🌐 الدومين: **{domain}**")
            st.write(f"📦 الصفحة: **{u.path or '/'}**")
            st.write("💰 خدام بـ Paid Ads" if is_paid else "🌱 ما باينش Paid من اللين")
            if qs.get("utm_campaign"):
                st.write(f"🎯 Campaign: {qs['utm_campaign'][0]}")
            st.markdown(f"[SimilarWeb](https://www.similarweb.com/website/{domain}/) | [Hypestat](https://hypestat.com/info/{domain}) | [Meta Ad Library MA](https://www.facebook.com/ads/library/?active_status=active&ad_type=all&country=MA&q={domain})")
            st.write("إلا الإعلان خدام 2-3 سيمانات وما حبسش، غالبا كيبيع. إلا إعلان واحد وFollowers قلال، باقي كيجرب.")

# ================= TAB 7 =================
with tab7:
    st.subheader("🏪 مشاكل الستور - التراكر + شنو قالو الكليان")
    st.write("من Google Sheet: Fichier ثم Télécharger ثم Microsoft Excel (.xlsx)، ماشي CSV.")
    store_file = st.file_uploader("حط ملف الشيت Excel هنا", type=["xlsx", "xls", "csv"], key="store_sheet")
    if store_file is not None:
        try:
            sheets = {"traks": pd.read_csv(store_file)} if store_file.name.endswith(".csv") else pd.read_excel(store_file, sheet_name=None)
        except Exception as e:
            st.error(f"ما قدرتش نقرا الملف: {e}")
            sheets = {}
        trackers, problems_list = [], []
        for sheet_name, sdf in sheets.items():
            sdf.columns = [str(c).strip() for c in sdf.columns]
            if "هبط %" in sdf.columns or "آخر بلاصة" in sdf.columns:
                for _, row in sdf.iterrows():
                    def val(name, default=""):
                        return row[name] if name in sdf.columns and pd.notna(row[name]) else default
                    try:
                        scroll = float(str(val("هبط %", "0")).replace("%", "").strip() or 0)
                    except Exception:
                        scroll = 0
                    if 0 < scroll <= 1:
                        scroll *= 100
                    trackers.append({
                        "scroll": scroll,
                        "last_section": str(val("آخر بلاصة", "بلا قسم")) or "بلا قسم",
                        "form_started": str(val("بدا الفورم", "")).strip() in ["آه", "اه", "نعم", "True", "TRUE", "1"],
                        "ordered": str(val("طلب", "")).strip() in ["آه", "اه", "نعم", "True", "TRUE", "1"],
                    })
            if "probleme" in sheet_name.lower() or "مشكل" in sheet_name:
                for _, row in sdf.iterrows():
                    cells = [str(v).strip() for v in row.values if pd.notna(v) and str(v).strip()]
                    if cells:
                        problems_list.append(" | ".join(cells))
        if not trackers and not problems_list:
            st.warning("ما لقيت لا traks لا probleme. تأكد حملتي الشيت كامل Excel.")
            st.write("الأوراق اللي لقيت: " + " | ".join(sheets.keys()))
        if trackers:
            tdf = pd.DataFrame(trackers)
            visitors = len(tdf)
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("الزوار", visitors)
            m2.metric("متوسط السكرول", f"{tdf['scroll'].mean():.0f}%")
            m3.metric("بداو الفورم", int(tdf["form_started"].sum()))
            m4.metric("طلبو", int(tdf["ordered"].sum()))
            st.subheader("🔍 فين وقفو الناس؟")
            for name, total in tdf["last_section"].value_counts().items():
                st.write(f"- **{name}**: {total} واحد ({total/visitors*100:.0f}%)")
            top = tdf["last_section"].value_counts()
            if visitors >= 10 and top.iloc[0] / visitors >= 0.4:
                st.error(f"🔴 المشكل هنا: {top.index[0]} - {top.iloc[0]/visitors*100:.0f}% وقفو تما. بدل هاد القسم ولا قصرو.")
            elif visitors < 10:
                st.info("باقي الزوار قلال، صبر حتى 30 زائر عاد حكم.")
        if problems_list:
            st.subheader("💬 شنو قالو الكليان؟")
            for p in problems_list[:30]:
                st.write(f"- {p}")
