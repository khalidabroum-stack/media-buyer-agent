import streamlit as st
import pandas as pd
import re
import time
import urllib.request

st.set_page_config(page_title="Media Buyer Agent", page_icon="🤖", layout="wide")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap');
html, body, [class*="css"] {font-family: 'Cairo', sans-serif !important; font-size: 18px !important;}
.stApp {background: #eef2f7 !important; color: #0f172a !important;}
.block-container {max-width: 1220px; padding-top: 1rem; padding-bottom: 3rem;}
#MainMenu, footer, header {visibility: hidden;}
.hero {direction: rtl; background: linear-gradient(135deg, #020617, #0f172a 58%, #052e16); border-radius: 28px; padding: 36px 28px; text-align: center; color: white; margin-bottom: 18px;}
.hero h1 {font-size: 48px; font-weight: 900; margin: 0; color: #ffffff !important;}
.hero p {font-size: 17px; color: #cbd5e1 !important; line-height: 1.9;}
div[data-testid="stTabs"] {direction: rtl; background: white !important; border: 1px solid #e2e8f0; border-radius: 26px; padding: 18px 22px 28px;}
div[data-testid="stTabs"] p, div[data-testid="stTabs"] h1, div[data-testid="stTabs"] h2,
div[data-testid="stTabs"] h3, div[data-testid="stTabs"] label, div[data-testid="stTabs"] li,
div[data-testid="stTabs"] span {color: #0f172a !important; font-size: 17px !important; line-height: 1.9 !important;}
div[data-testid="stTabs"] h2 {font-size: 30px !important;}
div[data-testid="stTabs"] h3 {font-size: 25px !important;}
div[data-testid="stTabs"] button[role="tab"] {font-weight: 900; font-size: 17px !important; color: #475569 !important; background: #f1f5f9 !important; border-radius: 999px; padding: 13px 18px !important; margin-left: 5px;}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: white !important;}
div[data-testid="stTabs"] button[role="tab"][aria-selected="true"] p {color: white !important;}
div[data-testid="stMarkdownContainer"] {direction: rtl; text-align: right;}
div[data-testid="stTabs"] input, div[data-testid="stTabs"] textarea,
div[data-testid="stTabs"] div[data-baseweb="select"] > div,
div[data-testid="stTabs"] div[data-baseweb="input"] {background: #f8fafc !important; color: #0f172a !important; border: 1px solid #cbd5e1 !important; border-radius: 13px !important; font-size: 17px !important;}
div[data-testid="stAlert"], div[data-testid="stAlert"] > div {background: #ffffff !important; border: 1px solid #93c5fd !important; border-radius: 16px !important; direction: rtl;}
div[data-testid="stAlert"] * {color: #1e3a8a !important; background: transparent !important;}
div[data-testid="stMetric"] {background: linear-gradient(180deg, #f0fdf4, #dcfce7) !important; border: 1px solid #86efac; border-radius: 18px; padding: 16px; text-align: center;}
div[data-testid="stMetric"] * {color: #14532d !important;}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {font-size: 30px !important;}
div[data-testid="stMetric"] [data-testid="stMetricLabel"] {font-size: 16px !important;}
div[data-testid="stCaptionContainer"] p {color: #14532d !important; font-weight: 700; text-align: center;}
div[data-testid="stCode"], div[data-testid="stCode"] pre {background: #0f172a !important; border-radius: 16px !important;}
div[data-testid="stCode"] * {color: #e2e8f0 !important;}
.stButton > button {width: 100%; border-radius: 15px; font-weight: 900; font-size: 18px !important; padding: 16px !important; border: none;}
.stButton > button[kind="primary"] {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: white !important;}
.stButton > button[kind="primary"] p {color: white !important;}
div[data-testid="stFileUploader"] {background: #f8fafc !important; border: 2px dashed #86efac !important; border-radius: 18px !important; padding: 12px !important;}
div[data-testid="stFileUploader"] section {background: #ffffff !important; border: 1px solid #cbd5e1 !important; border-radius: 16px !important;}
div[data-testid="stFileUploader"] * {color: #0f172a !important;}
div[data-testid="stFileUploader"] button {background: linear-gradient(90deg, #16a34a, #22c55e) !important; color: #ffffff !important; border: none !important; border-radius: 12px !important; font-weight: 900 !important;}
div[data-testid="stFileUploader"] button * {color: #ffffff !important;}
div[data-testid="stNumberInput"] button {background: #e2e8f0 !important; color: #0f172a !important; border: 1px solid #cbd5e1 !important;}
div[data-baseweb="popover"], div[data-baseweb="menu"], ul[data-baseweb="menu"] {background: #ffffff !important;}
div[data-baseweb="popover"] *, div[data-baseweb="menu"] * {color: #0f172a !important;}
div[data-testid="stExpander"] {direction: rtl; background: white !important; border: 1px solid #e2e8f0; border-radius: 18px; margin-bottom: 14px;}
div[data-testid="stExpander"] * {color: #0f172a !important;}
@media (max-width: 700px) {.hero h1 {font-size: 40px;} .hero p {font-size: 17px;} div[data-testid="stTabs"] {padding: 16px;}}
</style>
<div class="hero">
<h1>🤖 Media Buyer <span style="color:#22c55e;">Agent</span></h1>
<p>قبل الإطلاق: 1 الفيديو + 2 الستور<br>كل نهار: 3 الحملة | آخر النهار: 4 COD والربح<br>مرة في السيمانة: 5 مشاكل الستور | ملي تحتاج كرياتيف: 6 Hooks وواتساب</p>
</div>
""", unsafe_allow_html=True)

with st.expander("🧭 كيفاش تستعمل التطبيق بالترتيب؟"):
    st.write("**قبل ما تطلق:** 1 الفيديو، من بعد 2 الستور. إلا بجوج مزيانين عاد أطلق.")
    st.write("**كل نهار:** من بعد ما تصرف 25-35 $، دخل لـ 3 الحملة وحط ملف Meta وخود القرار.")
    st.write("**آخر النهار:** 4 COD + الربح، دخل Leads وConfirmés وDelivered وشوف الربح الحقيقي.")
    st.write("**مرة في السيمانة:** 5 مشاكل الستور، حط الشيت Excel وشوف فين كيضيعو الزوار.")
    st.write("**ملي تحتاج كرياتيف جديد:** 6 Hooks + واتساب.")

tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
    "🎬 1. الفيديو", "🌐 2. الستور", "📊 3. الحملة",
    "🩺 4. COD + الربح", "🏪 5. مشاكل الستور", "✨ 6. Hooks + واتساب"
])# ================= TAB 1 - VIDEO =================
with tab1:
    st.subheader("🎬 1. الفيديو - قبل ما تطلق")
    st.info("عمر الأجوبة على الفيديو قبل ما تصرف. غادي يعطيك نقطة من 10، شنو تصلح، سكريبت بالدارجة، 3 Hooks، وAd Copy واجد.")
    c1, c2 = st.columns(2)
    with c1:
        product = st.text_input("شنو المنتج؟", placeholder="مثال: مكمل ألم المفاصل", key="t2_prod")
        problem_product = st.text_input("شنو المشكل اللي كيحل؟", placeholder="مثال: ألم الركبة ملي تنوض الصباح", key="t2_prob")
        benefice = st.text_input("شنو النتيجة اللي كتبان؟", placeholder="مثال: كنتمشى ونطلع الدروج بلا ألم", key="t2_benef")
        audience = st.selectbox("شكون الجمهور؟", ["نساء 35-65", "رجال 35-65", "نساء 18-35", "رجال 18-35", "الأمهات", "رجال + نساء 35-65"], key="t2_aud")
        prix_video = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="t2_prix")
    with c2:
        video_length = st.number_input("طول الفيديو (ثواني)", min_value=5, value=30, key="t2_len")
        has_price = st.selectbox("واش الثمن كاين فالفيديو؟", ["لا", "إيه فاللخر", "إيه قبل 15 ثانية"], key="t2_price")
        has_offer = st.selectbox("واش كاين عرض؟", ["لا", "توصيل فابور", "تخفيض", "1+1", "توصيل فابور + الدفع عند التوصيل"], key="t2_offer")
        has_demo = st.selectbox("واش المنتج كيبان كيخدم؟", ["لا، غير هضرة", "إيه، كنوريه في يدي", "إيه، كنوري قبل / بعد"], key="t2_demo")
        has_face = st.selectbox("شكون كيهضر؟", ["حتى واحد، غير تصاور", "صوت بلا وجه", "وجه حقيقي UGC بالدارجة"], key="t2_face")
        has_subtitles = st.selectbox("واش كاينين Subtitles؟", ["لا", "إيه"], key="t2_sub")
        has_proof = st.selectbox("واش كاين دليل / Reviews؟", ["لا", "إيه، كنقول أكثر من 500 واحد جربوه", "إيه، كنوري Reviews / تصاور كليان"], key="t2_proof")
        has_cta = st.selectbox("واش كاين CTA واضح في اللخر؟", ["لا", "كنقول كليكي دابا", "كنقول كليكي دابا + العرض كيسالي اليوم"], key="t2_cta")
    hook_text = st.text_area("شنو قلتي فأول 3 ثواني بالضبط؟", placeholder="مثال: واش ركبتك كتضرك ملي تنوض الصباح؟", key="t2_hook")
    ad_copy = st.text_area("Ad Copy كامل", key="t2_copy")
    video_file = st.file_uploader("Upload الفيديو (اختياري)", type=["mp4", "mov"], key="vid")
    if video_file:
        st.video(video_file)
    if st.button("🤖 حلل الفيديو وعطيني السكريبت", type="primary", key="ana2"):
        prod = product or "المنتج"; prob = problem_product or "المشكل ديالك"; ben = benefice or "النتيجة كتبان"
        score = 0; good, bad = [], []
        hook_low = hook_text.strip()
        if len(hook_low) < 10 or "سلام" in hook_low or "اليوم جبت" in hook_low or "مرحبا" in hook_low:
            bad.append("🔴 Hook ميت: بديتي بالسلام ولا بالمقدمة. أول 3 ثواني خاصهم يكونو المشكل نيشان.")
        else:
            score += 2; good.append("✅ Hook: بديتي بالمشكل نيشان.")
        if 20 <= video_length <= 35:
            score += 1; good.append(f"✅ الطول: {video_length} ثانية مزيان.")
        elif video_length > 35:
            bad.append(f"⚠️ الطول: {video_length} ثانية طويل. قصرو لـ 25-30 ثانية.")
        else:
            bad.append(f"⚠️ الطول: {video_length} ثانية قصير بزاف.")
        if has_demo.startswith("إيه"):
            score += 1.5; good.append("✅ Demo: المنتج كيبان كيخدم.")
        else:
            bad.append("🔴 Demo ما كاينش: وري المنتج في يدك، ولا قبل / بعد.")
        if has_face == "وجه حقيقي UGC بالدارجة":
            score += 1; good.append("✅ UGC: وجه حقيقي بالدارجة.")
        elif has_face == "صوت بلا وجه":
            score += 0.5; bad.append("⚠️ صوت بلا وجه: وجه حقيقي كيجيب ثقة أكثر.")
        else:
            bad.append("🔴 غير تصاور: صور وجه حقيقي كيهضر بالدارجة.")
        if has_price == "إيه قبل 15 ثانية":
            score += 1; good.append("✅ الثمن باين بكري.")
        elif has_price == "إيه فاللخر":
            score += 0.5; bad.append("⚠️ الثمن في اللخر: قدمو قبل 15 ثانية.")
        else:
            bad.append("🔴 الثمن ما كاينش: غادي يقولو غالي ويطيح CONF.")
        if has_offer != "لا":
            score += 1; good.append(f"✅ العرض: {has_offer}.")
        else:
            bad.append("⚠️ ما كاينش عرض: زيد توصيل فابور + الدفع عند التوصيل.")
        if has_proof.startswith("إيه"):
            score += 1; good.append("✅ الدليل كاين.")
        else:
            bad.append("⚠️ ما كاينش دليل: قول أكثر من 500 واحد جربوه.")
        if has_cta.startswith("كنقول كليكي دابا +"):
            score += 1; good.append("✅ CTA واضح وفيه الاستعجال.")
        elif has_cta.startswith("كنقول كليكي"):
            score += 0.5; bad.append("⚠️ CTA بلا استعجال: زيد العرض كيسالي اليوم.")
        else:
            bad.append("🔴 CTA ما كاينش: قول كليكي على الزر دابا.")
        if has_subtitles == "إيه":
            score += 0.5; good.append("✅ Subtitles كاينين.")
        else:
            bad.append("⚠️ Subtitles ما كاينينش: 80% كيتفرجو بلا صوت.")
        if len(ad_copy) >= 80 and ("فابور" in ad_copy or "عند التوصيل" in ad_copy):
            score += 0.5; good.append("✅ Ad Copy فيه العرض.")
        elif len(ad_copy) < 50:
            bad.append("⚠️ Ad Copy قصير: خاصو المشكل + العرض + الدفع عند التوصيل + CTA + الثمن.")
        else:
            bad.append("⚠️ Ad Copy ناقصو العرض.")
        score = min(round(score * 10 / 11, 1), 10)
        st.divider(); m1, m2 = st.columns(2)
        m1.metric("نقطة الفيديو", f"{score}/10")
        if score >= 8:
            m2.metric("القرار", "🚀 أطلق"); st.success("🚀 الفيديو واجد. دوز لـ 2 الستور.")
        elif score >= 5:
            m2.metric("القرار", "🔧 صلح عاد أطلق"); st.warning("🔧 صلح الحوايج الحمرين عاد أطلق.")
        else:
            m2.metric("القرار", "🛑 ما تطلقش"); st.error("🛑 صلح Hook وDemo والثمن وCTA أولا.")
        st.subheader("✅ شنو مزيان")
        for g in good: st.write(g)
        if not good: st.write("باقي ما كاين حتى حاجة مزيانة باينة.")
        st.subheader("🔧 شنو خاصك تصلح بالترتيب")
        for i, b in enumerate(bad, 1): st.write(f"{i}. {b}")
        if not bad: st.write("ما كاين حتى مشكل كبير.")
        st.divider(); st.subheader("🎬 3 Hooks واجدين للتصوير")
        st.write(f"**Hook 1 - الألم:** واش {prob}؟ شوف هادي قبل ما تزيد تصبر...")
        st.write(f"**Hook 2 - النتيجة:** {ben}، بلا ما تدير حتى حاجة صعيبة. شوف كيفاش...")
        st.write(f"**Hook 3 - الغلط:** كتدير هاد الغلط وهو اللي زايد عليك {prob}...")
        st.write("صور نفس الفيديو بـ 3 Hooks. اللي جاب Hook Rate فوق 25% هو الرابح.")
        st.subheader("📝 سكريبت كامل بالدارجة")
        st.code(f"""[0-3 ثواني] واش {prob}؟ شوف هادي...
[3-8 ثواني] جربتي بزاف ديال الحوايج ووالو؟ المشكل ماشي فيك، المشكل هو أنك ما لقيتيش الحل الصحيح.
[8-18 ثانية] هادا {prod}. شوف كيفاش كيخدم... {ben}.
[18-23 ثانية] أكثر من 500 واحد في المغرب جربوه، وشوف شنو قالو...
[23-30 ثانية] اليوم فقط: {prix_video:.0f} درهم، التوصيل فابور، والدفع عند التوصيل.
كليكي على الزر لتحت دابا، العرض كيسالي اليوم وStock قليل.""", language="text")
        st.subheader("✍️ Ad Copy واجد")
        st.code(f"""كتعاني من {prob}؟ 😩
{prod} كيعاونك: {ben}.
أكثر من 500 واحد في المغرب جربوه.
✅ التوصيل فابور اليوم فقط
✅ الدفع عند التوصيل
✅ {prix_video:.0f} درهم فقط
👉 كليكي على الزر دابا، العرض كيسالي اليوم!""", language="text")
        st.subheader("✅ Checklist قبل ما تطلق")
        for x in ["أول 3 ثواني: المشكل نيشان، بلا سلام", "المنتج كيبان كيخدم قبل 10 ثواني", f"الثمن {prix_video:.0f} درهم باين في الفيديو وAd Copy والستور", "التوصيل فابور + الدفع عند التوصيل باينين", "CTA في اللخر + العرض كيسالي اليوم", "Subtitles كاينين", "نفس الوعد ديال الفيديو في أول الصفحة ديال الستور"]:
            st.write("- " + x)

# ================= TAB 2 - STORE =================
with tab2:
    st.subheader("🌐 2. الستور - قبل ما تطلق")
    st.info("حط اللين ديال صفحة المنتج، وغادي يشوف السرعة والثمن وCTA والدفع عند التوصيل وReviews وBundle.")
    url_site = st.text_input("حط اللين ديال الستور", placeholder="https://example.store", key="lp_url")
    lp_imgs = st.file_uploader("ولا حط تصاور Landing Page", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key="lp_imgs")
    if lp_imgs:
        cols = st.columns(3)
        for i, f in enumerate(lp_imgs):
            with cols[i % 3]: st.image(f, caption=f"تصويرة {i+1}", use_container_width=True)
        st.write("الترتيب: 1 المنتج+الثمن+CTA، 2 قبل بعد، 3 العلبة، 4 فيديو، 5 Reviews، 6 Bundle+زر الشراء.")
    if st.button("🤖 شوف الستور من اللين", type="primary", key="btn_lp"):
        if not url_site.startswith("http"):
            st.error("حط اللين كامل كيبدا بـ https://")
        else:
            try:
                t0 = time.time()
                req = urllib.request.Request(url_site, headers={"User-Agent": "Mozilla/5.0"})
                html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")
                load = time.time() - t0; low = html.lower()
                nb_img = len(re.findall(r"<img", low)); nb_inputs = len(re.findall(r"<input", low))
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
                if score >= 8: st.success("✅ الستور واجد. أطلق الحملة.")
                elif score >= 5: st.warning("⚠️ الستور متوسط، صلح الناقص عاد أطلق.")
                else: st.error("🛑 ما تطلقش إعلانات دابا، صلح الستور أولا.")
            except Exception as e:
                st.error(f"ما قدرتش ندخل للستور: {e}")# ================= TAB 1 - VIDEO =================
with tab1:
    st.subheader("🎬 1. الفيديو - قبل ما تطلق")
    st.info("عمر الأجوبة على الفيديو قبل ما تصرف. غادي يعطيك نقطة من 10، شنو تصلح، سكريبت بالدارجة، 3 Hooks، وAd Copy واجد.")
    c1, c2 = st.columns(2)
    with c1:
        product = st.text_input("شنو المنتج؟", placeholder="مثال: مكمل ألم المفاصل", key="t2_prod")
        problem_product = st.text_input("شنو المشكل اللي كيحل؟", placeholder="مثال: ألم الركبة ملي تنوض الصباح", key="t2_prob")
        benefice = st.text_input("شنو النتيجة اللي كتبان؟", placeholder="مثال: كنتمشى ونطلع الدروج بلا ألم", key="t2_benef")
        audience = st.selectbox("شكون الجمهور؟", ["نساء 35-65", "رجال 35-65", "نساء 18-35", "رجال 18-35", "الأمهات", "رجال + نساء 35-65"], key="t2_aud")
        prix_video = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="t2_prix")
    with c2:
        video_length = st.number_input("طول الفيديو (ثواني)", min_value=5, value=30, key="t2_len")
        has_price = st.selectbox("واش الثمن كاين فالفيديو؟", ["لا", "إيه فاللخر", "إيه قبل 15 ثانية"], key="t2_price")
        has_offer = st.selectbox("واش كاين عرض؟", ["لا", "توصيل فابور", "تخفيض", "1+1", "توصيل فابور + الدفع عند التوصيل"], key="t2_offer")
        has_demo = st.selectbox("واش المنتج كيبان كيخدم؟", ["لا، غير هضرة", "إيه، كنوريه في يدي", "إيه، كنوري قبل / بعد"], key="t2_demo")
        has_face = st.selectbox("شكون كيهضر؟", ["حتى واحد، غير تصاور", "صوت بلا وجه", "وجه حقيقي UGC بالدارجة"], key="t2_face")
        has_subtitles = st.selectbox("واش كاينين Subtitles؟", ["لا", "إيه"], key="t2_sub")
        has_proof = st.selectbox("واش كاين دليل / Reviews؟", ["لا", "إيه، كنقول أكثر من 500 واحد جربوه", "إيه، كنوري Reviews / تصاور كليان"], key="t2_proof")
        has_cta = st.selectbox("واش كاين CTA واضح في اللخر؟", ["لا", "كنقول كليكي دابا", "كنقول كليكي دابا + العرض كيسالي اليوم"], key="t2_cta")
    hook_text = st.text_area("شنو قلتي فأول 3 ثواني بالضبط؟", placeholder="مثال: واش ركبتك كتضرك ملي تنوض الصباح؟", key="t2_hook")
    ad_copy = st.text_area("Ad Copy كامل", key="t2_copy")
    video_file = st.file_uploader("Upload الفيديو (اختياري)", type=["mp4", "mov"], key="vid")
    if video_file:
        st.video(video_file)
    if st.button("🤖 حلل الفيديو وعطيني السكريبت", type="primary", key="ana2"):
        prod = product or "المنتج"; prob = problem_product or "المشكل ديالك"; ben = benefice or "النتيجة كتبان"
        score = 0; good, bad = [], []
        hook_low = hook_text.strip()
        if len(hook_low) < 10 or "سلام" in hook_low or "اليوم جبت" in hook_low or "مرحبا" in hook_low:
            bad.append("🔴 Hook ميت: بديتي بالسلام ولا بالمقدمة. أول 3 ثواني خاصهم يكونو المشكل نيشان.")
        else:
            score += 2; good.append("✅ Hook: بديتي بالمشكل نيشان.")
        if 20 <= video_length <= 35:
            score += 1; good.append(f"✅ الطول: {video_length} ثانية مزيان.")
        elif video_length > 35:
            bad.append(f"⚠️ الطول: {video_length} ثانية طويل. قصرو لـ 25-30 ثانية.")
        else:
            bad.append(f"⚠️ الطول: {video_length} ثانية قصير بزاف.")
        if has_demo.startswith("إيه"):
            score += 1.5; good.append("✅ Demo: المنتج كيبان كيخدم.")
        else:
            bad.append("🔴 Demo ما كاينش: وري المنتج في يدك، ولا قبل / بعد.")
        if has_face == "وجه حقيقي UGC بالدارجة":
            score += 1; good.append("✅ UGC: وجه حقيقي بالدارجة.")
        elif has_face == "صوت بلا وجه":
            score += 0.5; bad.append("⚠️ صوت بلا وجه: وجه حقيقي كيجيب ثقة أكثر.")
        else:
            bad.append("🔴 غير تصاور: صور وجه حقيقي كيهضر بالدارجة.")
        if has_price == "إيه قبل 15 ثانية":
            score += 1; good.append("✅ الثمن باين بكري.")
        elif has_price == "إيه فاللخر":
            score += 0.5; bad.append("⚠️ الثمن في اللخر: قدمو قبل 15 ثانية.")
        else:
            bad.append("🔴 الثمن ما كاينش: غادي يقولو غالي ويطيح CONF.")
        if has_offer != "لا":
            score += 1; good.append(f"✅ العرض: {has_offer}.")
        else:
            bad.append("⚠️ ما كاينش عرض: زيد توصيل فابور + الدفع عند التوصيل.")
        if has_proof.startswith("إيه"):
            score += 1; good.append("✅ الدليل كاين.")
        else:
            bad.append("⚠️ ما كاينش دليل: قول أكثر من 500 واحد جربوه.")
        if has_cta.startswith("كنقول كليكي دابا +"):
            score += 1; good.append("✅ CTA واضح وفيه الاستعجال.")
        elif has_cta.startswith("كنقول كليكي"):
            score += 0.5; bad.append("⚠️ CTA بلا استعجال: زيد العرض كيسالي اليوم.")
        else:
            bad.append("🔴 CTA ما كاينش: قول كليكي على الزر دابا.")
        if has_subtitles == "إيه":
            score += 0.5; good.append("✅ Subtitles كاينين.")
        else:
            bad.append("⚠️ Subtitles ما كاينينش: 80% كيتفرجو بلا صوت.")
        if len(ad_copy) >= 80 and ("فابور" in ad_copy or "عند التوصيل" in ad_copy):
            score += 0.5; good.append("✅ Ad Copy فيه العرض.")
        elif len(ad_copy) < 50:
            bad.append("⚠️ Ad Copy قصير: خاصو المشكل + العرض + الدفع عند التوصيل + CTA + الثمن.")
        else:
            bad.append("⚠️ Ad Copy ناقصو العرض.")
        score = min(round(score * 10 / 11, 1), 10)
        st.divider(); m1, m2 = st.columns(2)
        m1.metric("نقطة الفيديو", f"{score}/10")
        if score >= 8:
            m2.metric("القرار", "🚀 أطلق"); st.success("🚀 الفيديو واجد. دوز لـ 2 الستور.")
        elif score >= 5:
            m2.metric("القرار", "🔧 صلح عاد أطلق"); st.warning("🔧 صلح الحوايج الحمرين عاد أطلق.")
        else:
            m2.metric("القرار", "🛑 ما تطلقش"); st.error("🛑 صلح Hook وDemo والثمن وCTA أولا.")
        st.subheader("✅ شنو مزيان")
        for g in good: st.write(g)
        if not good: st.write("باقي ما كاين حتى حاجة مزيانة باينة.")
        st.subheader("🔧 شنو خاصك تصلح بالترتيب")
        for i, b in enumerate(bad, 1): st.write(f"{i}. {b}")
        if not bad: st.write("ما كاين حتى مشكل كبير.")
        st.divider(); st.subheader("🎬 3 Hooks واجدين للتصوير")
        st.write(f"**Hook 1 - الألم:** واش {prob}؟ شوف هادي قبل ما تزيد تصبر...")
        st.write(f"**Hook 2 - النتيجة:** {ben}، بلا ما تدير حتى حاجة صعيبة. شوف كيفاش...")
        st.write(f"**Hook 3 - الغلط:** كتدير هاد الغلط وهو اللي زايد عليك {prob}...")
        st.write("صور نفس الفيديو بـ 3 Hooks. اللي جاب Hook Rate فوق 25% هو الرابح.")
        st.subheader("📝 سكريبت كامل بالدارجة")
        st.code(f"""[0-3 ثواني] واش {prob}؟ شوف هادي...
[3-8 ثواني] جربتي بزاف ديال الحوايج ووالو؟ المشكل ماشي فيك، المشكل هو أنك ما لقيتيش الحل الصحيح.
[8-18 ثانية] هادا {prod}. شوف كيفاش كيخدم... {ben}.
[18-23 ثانية] أكثر من 500 واحد في المغرب جربوه، وشوف شنو قالو...
[23-30 ثانية] اليوم فقط: {prix_video:.0f} درهم، التوصيل فابور، والدفع عند التوصيل.
كليكي على الزر لتحت دابا، العرض كيسالي اليوم وStock قليل.""", language="text")
        st.subheader("✍️ Ad Copy واجد")
        st.code(f"""كتعاني من {prob}؟ 😩
{prod} كيعاونك: {ben}.
أكثر من 500 واحد في المغرب جربوه.
✅ التوصيل فابور اليوم فقط
✅ الدفع عند التوصيل
✅ {prix_video:.0f} درهم فقط
👉 كليكي على الزر دابا، العرض كيسالي اليوم!""", language="text")
        st.subheader("✅ Checklist قبل ما تطلق")
        for x in ["أول 3 ثواني: المشكل نيشان، بلا سلام", "المنتج كيبان كيخدم قبل 10 ثواني", f"الثمن {prix_video:.0f} درهم باين في الفيديو وAd Copy والستور", "التوصيل فابور + الدفع عند التوصيل باينين", "CTA في اللخر + العرض كيسالي اليوم", "Subtitles كاينين", "نفس الوعد ديال الفيديو في أول الصفحة ديال الستور"]:
            st.write("- " + x)

# ================= TAB 2 - STORE =================
with tab2:
    st.subheader("🌐 2. الستور - قبل ما تطلق")
    st.info("حط اللين ديال صفحة المنتج، وغادي يشوف السرعة والثمن وCTA والدفع عند التوصيل وReviews وBundle.")
    url_site = st.text_input("حط اللين ديال الستور", placeholder="https://example.store", key="lp_url")
    lp_imgs = st.file_uploader("ولا حط تصاور Landing Page", type=["png", "jpg", "jpeg", "webp"], accept_multiple_files=True, key="lp_imgs")
    if lp_imgs:
        cols = st.columns(3)
        for i, f in enumerate(lp_imgs):
            with cols[i % 3]: st.image(f, caption=f"تصويرة {i+1}", use_container_width=True)
        st.write("الترتيب: 1 المنتج+الثمن+CTA، 2 قبل بعد، 3 العلبة، 4 فيديو، 5 Reviews، 6 Bundle+زر الشراء.")
    if st.button("🤖 شوف الستور من اللين", type="primary", key="btn_lp"):
        if not url_site.startswith("http"):
            st.error("حط اللين كامل كيبدا بـ https://")
        else:
            try:
                t0 = time.time()
                req = urllib.request.Request(url_site, headers={"User-Agent": "Mozilla/5.0"})
                html = urllib.request.urlopen(req, timeout=20).read().decode("utf-8", errors="ignore")
                load = time.time() - t0; low = html.lower()
                nb_img = len(re.findall(r"<img", low)); nb_inputs = len(re.findall(r"<input", low))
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
                if score >= 8: st.success("✅ الستور واجد. أطلق الحملة.")
                elif score >= 5: st.warning("⚠️ الستور متوسط، صلح الناقص عاد أطلق.")
                else: st.error("🛑 ما تطلقش إعلانات دابا، صلح الستور أولا.")
            except Exception as e:
                st.error(f"ما قدرتش ندخل للستور: {e}")# ================= TAB 3 - CAMPAIGN =================
with tab3:
    st.subheader("📊 3. الحملة - كل نهار")
    st.info("من بعد ما تصرف 25-35 $، حط ملف Export من Meta Ads، ودخل Confirmation وDelivered. غادي يقول ليك واش رابح ولا خاسر.")
    c1, c2 = st.columns(2)
    with c1: taux = st.number_input("التحويل AreMedia (DH)", min_value=0.0, value=10.80, step=0.10, key="taux_tab1")
    with c2: fees = st.number_input("Fees AreMedia (%)", min_value=0.0, value=10.0, step=1.0, key="fees_tab1")
    uploaded = st.file_uploader("Upload CSV / Excel من Meta Ads", type=["csv", "xlsx", "xls"], key="exp")
    data = {}
    if uploaded is not None:
        df = pd.read_csv(uploaded) if uploaded.name.endswith(".csv") else pd.read_excel(uploaded)
        if len(df) == 0 or "No data available" in str(df.values):
            st.error("🚨 الفايل خاوي! دير Last 30 days ولا Lifetime عاد Export"); st.stop()
        df.columns = [str(c).strip() for c in df.columns]
        def find_col(possibles):
            lower = {c.lower(): c for c in df.columns}
            for p in possibles:
                if p.lower() in lower: return lower[p.lower()]
            for c in df.columns:
                for p in possibles:
                    if p.lower() in c.lower(): return c
            return None
        def get(row, col):
            try:
                if col is None or pd.isna(row[col]): return 0.0
                txt = str(row[col]).replace(",", "").replace(" ", "").replace("%", "").replace("$", "").replace("MAD", "").replace("DH", "")
                return float(txt)
            except Exception: return 0.0
        col_name = find_col(["Ad name", "Ad set name", "Campaign name"])
        if col_name and df[col_name].dropna().nunique() > 0:
            selected = st.selectbox("ختار الإعلان", df[col_name].dropna().unique().tolist(), key="selected_ad")
            row = df[df[col_name] == selected].iloc[0]
        else:
            row = df.iloc[0]
        data = {
            "spend_usd": get(row, find_col(["Amount spent"])), "results": get(row, find_col(["Results"])),
            "cost_per_result": get(row, find_col(["Cost per result"])), "impressions": get(row, find_col(["Impressions"])),
            "reach": get(row, find_col(["Reach"])), "frequency": get(row, find_col(["Frequency"])),
            "cpm": get(row, find_col(["CPM (cost per 1,000 impressions)", "CPM"])),
            "ctr_link": get(row, find_col(["CTR (link click-through rate)"])),
            "cpc_link": get(row, find_col(["CPC (cost per link click)"])),
            "clicks_link": get(row, find_col(["Link clicks"])), "hook": get(row, find_col(["Hook rate"])),
            "hold": get(row, find_col(["Hold Rate"])), "v25": get(row, find_col(["Video 25% Rate"])),
            "v50": get(row, find_col(["Video 50% Rate"])), "v75": get(row, find_col(["Video 75% Rate"])),
            "v95": get(row, find_col(["Video 95% Rate"])), "v100": get(row, find_col(["Video 100% Rate"])),
            "engagements": get(row, find_col(["Post engagements"])), "comments": get(row, find_col(["Post comments"])),
            "reactions": get(row, find_col(["Post reactions"])), "saves": get(row, find_col(["Post saves"])),
            "shares": get(row, find_col(["Post shares"])),
            "page_speed": get(row, find_col(["page speede rate", "page speed rate", "page speed"])),
            "bounce": get(row, find_col(["Bounce Rate"])),
        }
        st.success(f"✅ قريت الملف: {len(df)} سطر و {len(df.columns)} عمود")
    else:
        st.info("باقي ما حطيتي ملف. دخل الأرقام بيدك لتحت.")
    c1, c2, c3 = st.columns(3)
    with c1:
        spend_usd = st.number_input("Amount spent ($)", min_value=0.0, value=float(data.get("spend_usd", 0)), step=1.0, key="m_spend")
        impressions = st.number_input("Impressions", min_value=0.0, value=float(data.get("impressions", 0)), step=100.0, key="m_impr")
        reach = st.number_input("Reach", min_value=0.0, value=float(data.get("reach", 0)), step=100.0, key="m_reach")
    with c2:
        leads = st.number_input("Results / Leads", min_value=0.0, value=float(data.get("results", 0)), step=1.0, key="m_leads")
        clicks_link = st.number_input("Link clicks", min_value=0.0, value=float(data.get("clicks_link", 0)), step=1.0, key="m_link")
        frequency_input = st.number_input("Frequency", min_value=0.0, value=float(data.get("frequency", 0)), step=0.1, key="m_freq")
    with c3:
        engagements = st.number_input("Post engagements", min_value=0.0, value=float(data.get("engagements", 0)), step=1.0, key="m_eng")
        comments = st.number_input("Comments", min_value=0.0, value=float(data.get("comments", 0)), step=1.0, key="m_com")
        reactions = st.number_input("Reactions", min_value=0.0, value=float(data.get("reactions", 0)), step=1.0, key="m_react")
        saves_shares = st.number_input("Saves + Shares", min_value=0.0, value=float(data.get("saves", 0) + data.get("shares", 0)), step=1.0, key="m_saves")
    st.write("**الفيديو والصفحة**")
    c1, c2, c3, c4 = st.columns(4)
    with c1:
        hook = st.number_input("Hook rate (%)", min_value=0.0, value=float(data.get("hook", 0)), step=0.1, key="m_hook")
        hold = st.number_input("Hold Rate (%)", min_value=0.0, value=float(data.get("hold", 0)), step=0.1, key="m_hold")
    with c2:
        v25 = st.number_input("Video 25% Rate (%)", min_value=0.0, value=float(data.get("v25", 0)), step=0.1, key="m_v25")
        v50 = st.number_input("Video 50% Rate (%)", min_value=0.0, value=float(data.get("v50", 0)), step=0.1, key="m_v50")
    with c3:
        v75 = st.number_input("Video 75% Rate (%)", min_value=0.0, value=float(data.get("v75", 0)), step=0.1, key="m_v75")
        v95 = st.number_input("Video 95% Rate (%)", min_value=0.0, value=float(data.get("v95", 0)), step=0.1, key="m_v95")
        v100 = st.number_input("Video 100% Rate (%)", min_value=0.0, value=float(data.get("v100", 0)), step=0.1, key="m_v100")
    with c4:
        page_speed = st.number_input("Page speed", min_value=0.0, value=float(data.get("page_speed", 0)), step=0.1, key="m_speed")
        bounce = st.number_input("Bounce Rate (%)", min_value=0.0, value=float(data.get("bounce", 0)), step=0.1, key="m_bounce")
    cpl_usd = spend_usd / leads if leads > 0 else float(data.get("cost_per_result", 0))
    cpm = float(data.get("cpm", 0)) or (spend_usd / impressions * 1000 if impressions > 0 else 0)
    ctr_link = float(data.get("ctr_link", 0)) or (clicks_link / impressions * 100 if impressions > 0 else 0)
    cpc_link = float(data.get("cpc_link", 0)) or (spend_usd / clicks_link if clicks_link > 0 else 0)
    frequency = frequency_input or (impressions / reach if reach > 0 else 0)
    click_to_lead = leads / clicks_link * 100 if clicks_link > 0 else 0
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Amount Spent", f"{spend_usd:.2f} $"); m2.metric("Results / Leads", f"{leads:.0f}")
    m3.metric("CPL", f"{cpl_usd:.2f} $"); m4.metric("CPM", f"{cpm:.2f} $")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Hook Rate", f"{hook:.1f}%"); m2.metric("Hold Rate", f"{hold:.1f}%")
    m3.metric("CTR Link", f"{ctr_link:.2f}%"); m4.metric("CPC Link", f"{cpc_link:.2f} $")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Frequency", f"{frequency:.2f}"); m2.metric("Click → Lead", f"{click_to_lead:.1f}%")
    m3.metric("Bounce Rate", f"{bounce:.0f}%"); m4.metric("Engagements", f"{engagements:.0f}")
    m4.caption(f"Comments {comments:.0f} | Reactions {reactions:.0f} | Saves+Shares {saves_shares:.0f}")
    st.write(f"Video: 25% {v25:.1f}% | 50% {v50:.1f}% | 75% {v75:.1f}% | 95% {v95:.1f}% | 100% {v100:.1f}% | Page speed {page_speed}")
    if spend_usd > 0 and leads == 0: st.warning("⚠️ صرفتي وباقي 0 Lead. شوف Hook وCTR والستور.")
    if hook > 0 and hook < 25: st.warning("⚠️ Hook ضعيف، بدل أول 3 ثواني.")
    if hold > 0 and hold < 30: st.warning("⚠️ Hold ضعيف، قصر الفيديو وقدم العرض.")
    if impressions > 0 and ctr_link < 1: st.warning("⚠️ CTR Link ضعيف، المشكل في CTA ولا العرض.")
    if frequency >= 3: st.warning("⚠️ Frequency طالعة، الكرياتيف بدا كيعيا.")
    if bounce > 70: st.warning("⚠️ Bounce طالع، الصفحة ما مطابقةش الفيديو.")
    if clicks_link > 0 and click_to_lead < 20: st.warning("⚠️ الناس كيكليكيو وما كيعمروش، راجع الستور.")
    st.divider(); st.subheader("💰 القرار بالدولار - واش رابح ولا خاسر؟")
    c1, c2, c3, c4 = st.columns(4)
    with c1: conf_m = st.number_input("Confirmation CONF (%)", min_value=1.0, max_value=100.0, value=50.0, key="conf_m")
    with c2: deliv_m = st.number_input("Delivered DELIV (%)", min_value=1.0, max_value=100.0, value=40.0, key="deliv_m")
    with c3:
        prix_m = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="prix_m")
        cout_m = st.number_input("ثمن الشراء (DH)", min_value=0.0, value=49.0, key="cout_m")
    with c4:
        livraison_m = st.number_input("Space Seller (DH)", min_value=0.0, value=63.0, key="livraison_m")
        retour_m = st.number_input("الرجوع (DH)", min_value=0.0, value=0.0, key="retour_m")
    marge_m = prix_m - cout_m - livraison_m
    conf_r, deliv_r = conf_m / 100, deliv_m / 100
    retours_par_deliv = (1 - deliv_r) / deliv_r if deliv_r > 0 else 0
    marge_reelle = marge_m - retours_par_deliv * retour_m
    max_cpl_dh = marge_reelle * conf_r * deliv_r - 2
    max_cpl_usd = max_cpl_dh / (taux * (1 + fees / 100)) if taux > 0 else 0
    target_cpl = max_cpl_usd * 0.65
    pub_par_deliv_usd = cpl_usd / (conf_r * deliv_r) if conf_r > 0 and deliv_r > 0 else 0
    profit_par_deliv_usd = (marge_reelle / (taux * (1 + fees / 100))) - pub_par_deliv_usd if taux > 0 else 0
    profit_par_lead_usd = profit_par_deliv_usd * conf_r * deliv_r
    profit_attendu_usd = profit_par_lead_usd * leads
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Breakeven CPL", f"{max_cpl_usd:.2f} $"); m1.caption("فوق هادا راك خاسر")
    m2.metric("Target CPL", f"{target_cpl:.2f} $"); m2.caption(f"65% من Breakeven {max_cpl_usd:.2f} $")
    m3.metric("الربح في بياسة موصلة", f"{profit_par_deliv_usd:.2f} $")
    m4.metric("الربح في كل Lead", f"{profit_par_lead_usd:.2f} $")
    st.write(f"الإعلان في بياسة موصلة: **{pub_par_deliv_usd:.2f} $**")
    if leads > 0 and cpl_usd > 0:
        if cpl_usd <= target_cpl: st.success(f"🚀 SCALE قوي - CPL {cpl_usd:.2f} $ تحت Target {target_cpl:.2f} $. الربح المتوقع: {profit_attendu_usd:.2f} $")
        elif cpl_usd < max_cpl_usd: st.warning(f"🐢 SCALE بشوية +10% - CPL {cpl_usd:.2f} $ بين Target وBreakeven {max_cpl_usd:.2f} $.")
        else: st.error(f"🛑 راك خاسر - CPL {cpl_usd:.2f} $ فايت Breakeven {max_cpl_usd:.2f} $. ما تسكيليش.")
    else:
        st.info(f"Target ديالك {target_cpl:.2f} $ وBreakeven {max_cpl_usd:.2f} $.")
    st.divider(); st.subheader("🩺 التشخيص - فين كاين المشكل؟")
    if spend_usd == 0 and impressions == 0: st.info("باقي ما كاين حتى رقم. رفع ملف Export.")
    elif spend_usd < 13: st.info(f"⏳ صرفتي غير {spend_usd:.2f} $. خليها حتى 25-35 $.")
    elif hook > 0 and hook < 25:
        st.error("🔴 المشكل: الفيديو - Hook"); st.write(f"Hook {hook:.1f}%، خاصو فوق 25%. بدل أول 3 ثواني، بدا بالمشكل نيشان.")
    elif hold > 0 and hold < 30:
        st.error("🔴 المشكل: الفيديو - Hold"); st.write(f"Hold {hold:.1f}%، خاصو فوق 30%. قصر الفيديو وقدم الثمن والعرض.")
    elif impressions > 0 and ctr_link < 1:
        st.error("🟠 المشكل: CTA / Ad Copy / العرض"); st.write(f"CTR {ctr_link:.2f}%، خاصو فوق 1%. بين الثمن والعرض وقول كليكي دابا.")
    elif frequency >= 3:
        st.warning("🟠 الكرياتيف عيا"); st.write(f"Frequency {frequency:.1f}. دخل فيديو جديد ولا وسع الجمهور.")
    elif bounce > 70 or (clicks_link > 0 and click_to_lead < 20):
        st.error("🟠 المشكل: الستور"); st.write(f"Bounce {bounce:.0f}% وClick → Lead {click_to_lead:.1f}%. راجع أول الصفحة والثمن والفورم.")
    elif leads > 0 and cpl_usd > max_cpl_usd:
        st.error("🛑 CPL غالي على Breakeven"); st.write(f"CPL {cpl_usd:.2f} $ وBreakeven {max_cpl_usd:.2f} $. زيد الثمن ولا Bundle ولا حسن CONF وDELIV.")
    elif leads > 0 and cpl_usd <= target_cpl:
        st.success("🚀 الحملة رابحة"); st.write(f"Hook {hook:.1f}% | CTR {ctr_link:.2f}% | CPL {cpl_usd:.2f} $. سكيلي +20% بشوية.")
    else:
        st.warning("⚠️ الحملة قريبة"); st.write(f"Hook {hook:.1f}% | Hold {hold:.1f}% | CTR {ctr_link:.2f}% | CPL {cpl_usd:.2f} $ | Target {target_cpl:.2f} $")
    st.divider(); st.subheader("📦 تشخيص COD")
    if conf_m < 50 and deliv_m < 45:
        st.error("🔴 المشكل في Confirmation والتوصيل بجوج"); st.write(f"CONF {conf_m:.0f}% وDELIV {deliv_m:.0f}%. عيط في أقل من 5 دقايق من نمرة 06، أكد الثمن والمدينة والفلوس واجدين. ما تسكيليش.")
    elif conf_m < 50:
        st.error("🔴 المشكل غالبا في Confirmation"); st.write(f"CONF {conf_m:.0f}%، خاصو فوق 55%. عيط بكري، عاود 3 مرات، وأكد الثمن من الأول.")
    elif deliv_m < 45:
        st.warning("🟠 المشكل غالبا في التوصيل"); st.write(f"DELIV {deliv_m:.0f}%، خاصو فوق 50%. أكد العنوان والفلوس واجدين وقول للكليان يشد التليفون.")
    elif leads > 0 and cpl_usd > max_cpl_usd:
        st.error("🛑 المشكل في الإعلان ولا المنتج"); st.write(f"CPL {cpl_usd:.2f} $ وBreakeven {max_cpl_usd:.2f} $. بدل Hook ولا زيد الثمن.")
    elif leads > 0 and cpl_usd <= target_cpl:
        st.success("🚀 COD مزيان - تقدر تسكيلي"); st.write(f"CONF {conf_m:.0f}% | DELIV {deliv_m:.0f}% | CPL {cpl_usd:.2f} $. سكيلي +20%.")
    else:
        st.info("⚠️ COD قريب"); st.write(f"CONF {conf_m:.0f}% | DELIV {deliv_m:.0f}% | CPL {cpl_usd:.2f} $ | Target {target_cpl:.2f} $")
    st.divider(); c1, c2 = st.columns(2)
    with c1:
        st.metric("Target CPL", f"{target_cpl:.2f} $"); st.caption(f"65% من Breakeven {max_cpl_usd:.2f} $")
    with c2:
        current_budget = st.number_input("Budget دابا ($/نهار)", min_value=0.0, value=20.0, key="bud")
        days = st.number_input("شحال من نهار خدامة؟", min_value=1, value=3, key="days")
    if st.button("🤖 Analyze - نطفي، نصلح، ولا نسكيلي؟", type="primary", key="ana1"):
        if spend_usd < 13: st.info(f"⏳ WAIT - صرفتي غير {spend_usd:.2f} $. خليها حتى 25-35 $.")
        elif leads > 0 and cpl_usd > 0 and cpl_usd <= target_cpl:
            st.success(f"🚀 SCALE +20%: {current_budget:.0f} $ -> {current_budget*1.2:.0f} $ -> {current_budget*1.44:.0f} $")
        elif leads > 0 and cpl_usd > 0 and cpl_usd < max_cpl_usd:
            st.warning(f"🐢 SCALE +10%: {current_budget:.0f} $ -> {current_budget*1.1:.0f} $ -> {current_budget*1.21:.0f} $")
        elif hook < 20 and ctr_link < 0.8 and cpl_usd > max_cpl_usd * 1.3 and days >= 3:
            st.error("🛑 KILL IT - حبسها وبدل الكرياتيف.")
        elif leads > 0 and cpl_usd >= max_cpl_usd:
            st.error(f"🛑 راك خاسر، ما تسكيليش - CPL {cpl_usd:.2f} $ فايت Breakeven {max_cpl_usd:.2f} $.")
        else: st.warning("🔧 FIX IT - صلح المشكل، ما تحبس ما تسكيلي.")
        st.write(f"Hook: {hook:.1f}% | Hold: {hold:.1f}% | CTR: {ctr_link:.2f}% | CPL: {cpl_usd:.2f} $ | Target: {target_cpl:.2f} $ | Breakeven: {max_cpl_usd:.2f} $ | CPM: {cpm:.2f} $ | CPC: {cpc_link:.2f} $")# ================= TAB 4 - COD =================
with tab4:
    st.subheader("🩺 4. COD + الربح - آخر النهار")
    st.info("دخل Leads وConfirmation وDelivered وCPL والثمن والتكلفة. غادي يحسب CONF وDELIV والربح الصافي.")
    choix_taux = st.radio("ختار التحويل:", ["AreMedia - 10.80 DH", "السوق - 9.20 DH", "رقم آخر - كتبو أنا"], horizontal=True, key="choix_taux4")
    if choix_taux == "AreMedia - 10.80 DH": taux4 = 10.80
    elif choix_taux == "السوق - 9.20 DH": taux4 = 9.20
    else: taux4 = st.number_input("كتب التحويل (DH)", min_value=0.0, value=10.80, step=0.10, key="taux4_custom")
    periode = st.radio("الأرقام ديال شنو؟", ["نهار واحد", "سيمانة", "شهر كامل"], horizontal=True, key="periode")
    jours = {"نهار واحد": 1, "سيمانة": 7, "شهر كامل": 30}[periode]
    c1, c2, c3 = st.columns(3)
    with c1:
        fees4 = st.number_input("Fees AreMedia (%)", min_value=0.0, value=10.0, key="fees4")
        location_mois = st.number_input("كراء الحساب في الشهر (DH)", min_value=0.0, value=700.0, key="loc4")
    with c2:
        leads4 = st.number_input("عدد Leads", min_value=0, value=100, key="leads4")
        confirmes4 = st.number_input("عدد Confirmés", min_value=0, value=55, key="conf4")
        delivered4 = st.number_input("عدد Delivered", min_value=0, value=28, key="deliv4")
        cpl_usd4 = st.number_input("CPL بالدولار ($)", min_value=0.0, value=0.40, step=0.05, key="cpl4")
    with c3:
        prix4 = st.number_input("ثمن البيع (DH)", min_value=0.0, value=269.0, key="prix4")
        cout4 = st.number_input("ثمن الشراء (DH)", min_value=0.0, value=49.0, key="cout4")
        livraison4 = st.number_input("Space Seller إلا وصلات (DH)", min_value=0.0, value=63.0, key="liv4")
        retour4 = st.number_input("Space Seller إلا رجعات (DH)", min_value=0.0, value=0.0, key="ret4")
    st.success(f"✅ خدام بـ: 1$ = {taux4:.2f} DH + {fees4:.0f}% Fees + {location_mois:.0f} DH كراء في الشهر")
    st.write("**Upsell 1**"); c1, c2, c3 = st.columns(3)
    with c1: nb_up1 = st.number_input("عدد Upsell 1", min_value=0, value=0, key="nb_up1")
    with c2: prix_up1 = st.number_input("ثمن بيع Upsell 1 (DH)", min_value=0.0, value=0.0, key="prix_up1")
    with c3: cout_up1 = st.number_input("ثمن شراء Upsell 1 (DH)", min_value=0.0, value=0.0, key="cout_up1")
    st.write("**Upsell 2**"); c1, c2, c3 = st.columns(3)
    with c1: nb_up2 = st.number_input("عدد Upsell 2", min_value=0, value=0, key="nb_up2")
    with c2: prix_up2 = st.number_input("ثمن بيع Upsell 2 (DH)", min_value=0.0, value=0.0, key="prix_up2")
    with c3: cout_up2 = st.number_input("ثمن شراء Upsell 2 (DH)", min_value=0.0, value=0.0, key="cout_up2")
    st.write("**رسوم Space Seller**"); c1, c2 = st.columns(2)
    with c1: frais_lead = st.number_input("رسوم كل Lead (DH)", min_value=0.0, value=2.0, key="frais_lead")
    with c2: frais_upsell = st.number_input("رسوم كل Upsell (DH)", min_value=0.0, value=10.0, key="frais_upsell")
    if confirmes4 > leads4: st.error("⚠️ Confirmés كبر من Leads")
    if delivered4 > confirmes4: st.error("⚠️ Delivered كبر من Confirmés")
    retours = max(confirmes4 - delivered4, 0)
    conf_rate = confirmes4 / leads4 * 100 if leads4 else 0
    deliv_rate = delivered4 / confirmes4 * 100 if confirmes4 else 0
    deliv_leads_rate = delivered4 / leads4 * 100 if leads4 else 0
    location = location_mois * jours / 30
    ads_usd = cpl_usd4 * leads4; ads_dh = ads_usd * taux4
    frais_fees = ads_dh * fees4 / 100; frais_aremedia = location + frais_fees
    frais_spec = delivered4 * livraison4 + retours * retour4
    frais_plateforme = leads4 * frais_lead + (nb_up1 + nb_up2) * frais_upsell
    ca_principal = delivered4 * prix4; cout_produits = delivered4 * cout4
    ca_upsell = nb_up1 * prix_up1 + nb_up2 * prix_up2
    cout_upsell = nb_up1 * cout_up1 + nb_up2 * cout_up2
    profit_upsell = ca_upsell - cout_upsell
    ca = ca_principal + ca_upsell
    cout_total = cout_produits + cout_upsell + ads_dh + frais_aremedia + frais_spec + frais_plateforme
    profit = ca - cout_total; marge = prix4 - cout4 - livraison4
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("CONF", f"{conf_rate:.1f}%"); m1.caption(f"{confirmes4} من {leads4} Lead")
    m2.metric("DELIV", f"{deliv_rate:.1f}%"); m2.caption(f"{delivered4} من {confirmes4} Confirmé")
    m3.metric("Delivered / Leads", f"{deliv_leads_rate:.1f}%"); m4.metric("الرجوع", f"{retours}")
    st.write(f"**CPL الحقيقي:** {cpl_usd4:.2f} $ × {taux4:.2f} = **{cpl_usd4 * taux4:.2f} DH** بلا Fees")
    st.divider(); st.subheader("🧾 تفصيل المصاريف")
    st.write(f"**1. الإشهار:** {cpl_usd4:.2f} $ × {leads4} = **{ads_usd:.2f} $** = **{ads_dh:.0f} DH**")
    st.write(f"**2. Fees AreMedia {fees4:.0f}%:** **{frais_fees:.0f} DH**")
    st.write(f"**3. كراء الحساب ديال {periode}:** **{location:.0f} DH**")
    st.write(f"**4. Space Seller تسليم:** {livraison4:.0f} × {delivered4} + رجوع {retour4:.0f} × {retours} = **{frais_spec:.0f} DH**")
    st.write(f"**5. رسوم Space Seller:** Leads {leads4} × {frais_lead:.0f} = {leads4 * frais_lead:.0f} DH + Upsell {nb_up1 + nb_up2} × {frais_upsell:.0f} = {(nb_up1 + nb_up2) * frais_upsell:.0f} DH")
    st.write(f"**6. ثمن المنتجات:** {cout4:.0f} × {delivered4} = **{cout_produits:.0f} DH**")
    if profit_upsell: st.write(f"**7. ربح Upsell:** **{profit_upsell:.0f} DH**")
    st.warning(f"💰 **خاصك تشارجي في Balance:** {ads_dh + frais_fees:.0f} DH، بلا الكراء")
    m1, m2, m3 = st.columns(3)
    m1.metric("Chiffre d'Affaires", f"{ca:.0f} DH"); m2.metric("Total Coûts", f"{cout_total:.0f} DH")
    m3.metric("Profit Net", f"{profit:.0f} DH"); m3.caption(f"منهم Upsell: {profit_upsell:.0f} DH")
    st.write(f"**التكلفة الكاملة ديال طلبية وحدة:** {cout_total / delivered4 if delivered4 else 0:.2f} DH")
    st.write(f"**الربح في كل Delivered:** {profit / delivered4 if delivered4 else 0:.2f} DH")
    st.write(f"**المارج قبل الإعلانات:** {marge:.0f} DH")
    if profit > 0: st.success(f"🎉 رابح {profit:.0f} DH في {periode}")
    elif profit < 0: st.error(f"🛑 راك خاسر {abs(profit):.0f} DH في {periode}. ما تسكيليش حتى تصلح.")
    if leads4:
        be_usd = (delivered4 * marge - retours * retour4 + profit_upsell - location - frais_plateforme) / (leads4 * taux4 * (1 + fees4/100))
        st.metric("Breakeven CPL", f"{be_usd:.2f} $ = {be_usd * taux4:.2f} DH"); st.caption(f"CPL ديالك دابا: {cpl_usd4:.2f} $")
        if cpl_usd4 < be_usd: st.success("✅ راك رابح، CPL أقل من Breakeven")
        elif cpl_usd4 > be_usd: st.error("⛔ راك خاسر، CPL فايت Breakeven")
        else: st.info("⚖️ متعادل")
    if conf_rate < 60 and leads4: st.warning("⚠️ CONF طايح: عيط في أقل من 5 دقايق من نمرة 06.")
    if deliv_rate < 65 and confirmes4: st.warning("⚠️ DELIV طايح: أكد الثمن والمدينة، وقول للكليان يشد التليفون.")
    st.divider(); st.subheader("🎯 الهدف الشهري")
    c1, c2 = st.columns(2)
    with c1:
        objectif = st.number_input("شحال بغيتي تربح صافي في الشهر؟ (DH)", min_value=0.0, value=10000.0, key="obj")
        nb_jours = st.number_input("شحال من يوم غادي تخدم؟", min_value=1, value=30, key="obj_jours")
    with c2:
        obj_conf = st.number_input("CONF ديالك (%)", min_value=1.0, max_value=100.0, value=50.0, key="obj_conf")
        obj_deliv = st.number_input("DELIV ديالك (%)", min_value=1.0, max_value=100.0, value=50.0, key="obj_deliv")
    upsell_par_delivered = st.number_input("متوسط ربح Upsell في كل Delivered (DH)", min_value=0.0, value=0.0, key="obj_upsell")
    if st.button("🤖 حسب ليا شحال خاصني نجيب في النهار", type="primary", key="btn_obj"):
        conf, deliv = obj_conf/100, obj_deliv/100
        retours_par_deliv = (1-deliv)/deliv if deliv else 0
        marge_avant = marge - retours_par_deliv * retour4 + upsell_par_delivered
        pub_par_deliv = cpl_usd4 * taux4 * (1+fees4/100) / (conf*deliv)
        profit_par_deliv = marge_avant - pub_par_deliv
        if profit_par_deliv <= 0:
            st.error(f"🚨 كتخسر {abs(profit_par_deliv):.0f} DH في كل Delivered، ما تسكيليش.")
        else:
            deliv_mois = (objectif + location_mois) / profit_par_deliv
            confirm_mois = deliv_mois / deliv; leads_mois = confirm_mois / conf
            ads_usd_mois = leads_mois * cpl_usd4; ads_dh_mois = ads_usd_mois * taux4
            fees_mois = ads_dh_mois * fees4 / 100; charge_mois = ads_dh_mois + fees_mois
            st.subheader(f"🏆 باش تربح {objectif:.0f} DH في الشهر، خاصك في النهار:")
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("LEAD في النهار", f"{leads_mois/nb_jours:.0f}")
            m2.metric("CONFIRM في النهار", f"{confirm_mois/nb_jours:.0f}")
            m3.metric("DELIVERED في النهار", f"{deliv_mois/nb_jours:.1f}")
            m4.metric("تشارجي في النهار", f"{charge_mois/nb_jours:.0f} DH")
            st.write(f"**في الشهر:** LEAD {leads_mois:.0f} | CONFIRM {confirm_mois:.0f} | DELIVERED {deliv_mois:.0f}")
            st.write(f"**المارج قبل الإعلان:** {marge_avant:.0f} DH - **الإعلان في البياسة:** {pub_par_deliv:.0f} DH = **الربح: {profit_par_deliv:.0f} DH**")
            st.write(f"**الإشهار في الشهر:** {ads_usd_mois:.0f} $ = {ads_dh_mois:.0f} DH + Fees {fees_mois:.0f} DH = **تشارجي {charge_mois:.0f} DH** + كراء {location_mois:.0f} DH")
            st.success(f"✅ غير {leads_mois/nb_jours:.0f} Lead في النهار وتوصل لـ {objectif:.0f} DH")

# ================= TAB 5 - STORE PROBLEMS =================
with tab5:
    st.subheader("🏪 5. مشاكل الستور - مرة في السيمانة")
    st.info("حمل الشيت كامل Excel من Google Sheet وحطو هنا. غادي يقرا traks وOrders وprobleme.")
    st.write("من Google Sheet: Fichier ثم Télécharger ثم Microsoft Excel (.xlsx)، ماشي CSV.")
    store_file = st.file_uploader("حط ملف الشيت Excel هنا", type=["xlsx", "xls", "csv"], key="store_sheet")
    if store_file is not None:
        try:
            sheets = {"traks": pd.read_csv(store_file)} if store_file.name.endswith(".csv") else pd.read_excel(store_file, sheet_name=None)
        except Exception as e:
            st.error(f"ما قدرتش نقرا الملف: {e}"); sheets = {}
        for name in sheets: sheets[name].columns = [str(c).strip() for c in sheets[name].columns]
        def find_sheet(keywords):
            for name, sdf in sheets.items():
                if any(k in name.lower() for k in keywords): return sdf
            return None
        def clean_num(v):
            try:
                if pd.isna(v): return 0.0
                return float(str(v).replace("%", "").replace(",", "").replace(" ", "").replace("DH", "").replace("MAD", ""))
            except Exception: return 0.0
        def is_yes(v): return str(v).strip() in ["آه", "اه", "نعم", "True", "TRUE", "true", "1", "1.0"]
        traks_df = find_sheet(["trak", "track"]); orders_df = find_sheet(["order", "commande"]); probleme_df = find_sheet(["probleme", "problem", "مشكل"])
        if traks_df is None:
            for sdf in sheets.values():
                if "هبط %" in sdf.columns or "آخر بلاصة" in sdf.columns: traks_df = sdf
        if orders_df is None:
            for sdf in sheets.values():
                if "sku" in [c.lower() for c in sdf.columns] or "date_order" in [c.lower() for c in sdf.columns]: orders_df = sdf
        st.write("الأوراق اللي لقيت: " + " | ".join(sheets.keys()))
        if traks_df is not None and len(traks_df) > 0:
            st.divider(); st.subheader("👀 traks - فين كيضيعو الزوار؟")
            tdf = traks_df.dropna(how="all"); visitors = len(tdf)
            scrolls, times, sections, stopped = [], [], [], []
            form_started = ordered = 0
            for _, row in tdf.iterrows():
                s = clean_num(row.get("هبط %", 0))
                if 0 < s <= 1: s *= 100
                scrolls.append(s); times.append(clean_num(row.get("بقى ثانية", 0)))
                sec = str(row.get("آخر بلاصة", "")).strip()
                if sec and sec != "nan": sections.append(sec)
                stop = str(row.get("وقف عند", "")).strip()
                if stop and stop != "nan": stopped.append(stop)
                if is_yes(row.get("بدا الفورم", "")): form_started += 1
                if is_yes(row.get("طلب", "")): ordered += 1
            avg_scroll = sum(scrolls) / len(scrolls) if scrolls else 0
            avg_time = sum(times) / len(times) if times else 0
            form_rate = form_started / visitors * 100 if visitors else 0
            order_rate = ordered / visitors * 100 if visitors else 0
            form_to_order = ordered / form_started * 100 if form_started else 0
            m1, m2, m3, m4 = st.columns(4)
            m1.metric("الزوار", visitors); m2.metric("متوسط السكرول", f"{avg_scroll:.0f}%")
            m3.metric("متوسط الوقت", f"{avg_time:.0f}s"); m4.metric("طلبو", ordered)
            m1, m2, m3 = st.columns(3)
            m1.metric("بداو الفورم", f"{form_started} ({form_rate:.0f}%)")
            m2.metric("نسبة الطلب", f"{order_rate:.1f}%"); m3.metric("من الفورم للطلب", f"{form_to_order:.0f}%")
            if visitors < 30: st.info(f"⏳ الزوار قلال ({visitors}). صبر حتى 30-50 زائر.")
            if sections:
                st.write("**فين وقفو الناس؟**")
                sec_counts = pd.Series(sections).value_counts()
                for name, total in sec_counts.items(): st.write(f"- **{name}**: {total} واحد ({total/visitors*100:.0f}%)")
                if visitors >= 30 and sec_counts.iloc[0] / visitors >= 0.4:
                    st.error(f"🔴 المشكل هنا: {sec_counts.index[0]} - {sec_counts.iloc[0]/visitors*100:.0f}% وقفو تما.")
            if stopped:
                st.write("**وقفو عند شنو خانة؟**")
                for name, total in pd.Series(stopped).value_counts().items(): st.write(f"- **{name}**: {total} واحد")
            if visitors >= 30 and form_rate < 10: st.warning("⚠️ قلال اللي كيبداو الفورم. المشكل قبل الفورم.")
            if form_started >= 10 and form_to_order < 40: st.warning("⚠️ الناس كيبداو الفورم وما كيكملوش. قصرو الفورم.")
        if orders_df is not None and len(orders_df) > 0:
            st.divider(); st.subheader("📦 Orders - شحال كتبيع؟")
            odf = orders_df.dropna(how="all")
            lower_cols = {c.lower(): c for c in odf.columns}
            col_price, col_sku = lower_cols.get("price"), lower_cols.get("sku")
            col_phone, col_address = lower_cols.get("phone"), lower_cols.get("address")
            nb_orders = len(odf)
            prices = [clean_num(v) for v in odf[col_price]] if col_price else []
            revenue = sum(prices); aov = revenue / nb_orders if nb_orders else 0
            m1, m2, m3 = st.columns(3)
            m1.metric("الطلبات", nb_orders); m2.metric("المداخيل", f"{revenue:.0f} DH"); m3.metric("AOV", f"{aov:.0f} DH")
            if col_sku:
                st.write("**شنو كيتباع أكثر؟**")
                for name, total in odf[col_sku].dropna().astype(str).value_counts().items():
                    st.write(f"- **{name}**: {total} طلب ({total/nb_orders*100:.0f}%)")
            if col_phone:
                dup = int(odf[col_phone].dropna().astype(str).str.strip().duplicated().sum())
                if dup > 0: st.warning(f"⚠️ {dup} طلب مكرر بنفس النمرة.")
            if col_address:
                missing = int(odf[col_address].isna().sum() + (odf[col_address].astype(str).str.strip() == "").sum())
                if missing > 0: st.warning(f"⚠️ {missing} طلب ناقصو العنوان.")
            st.info("ℹ️ Confirmation وDelivered كتدخلهم في 4 COD + الربح.")
        if probleme_df is not None and len(probleme_df) > 0:
            st.divider(); st.subheader("💬 probleme - شنو قالو الكليان؟")
            pdf = probleme_df.dropna(how="all")
            counts, examples = {}, {}
            for c in [c for c in pdf.columns if "date" not in c.lower() and "تاريخ" not in c]:
                vals = [str(v).strip() for v in pdf[c] if pd.notna(v) and str(v).strip() and str(v).strip() != "nan"]
                if vals: counts[c] = len(vals); examples[c] = vals[:3]
            total_problems = sum(counts.values())
            if total_problems == 0:
                st.info("باقي ما كاينة حتى حالة في probleme.")
            else:
                for name, total in sorted(counts.items(), key=lambda x: -x[1]):
                    st.write(f"- **{name}**: {total} مرة ({total/total_problems*100:.0f}%)")
                    for ex in examples[name]: st.write(f"  - {ex}")
                if total_problems < 20:
                    st.info(f"⏳ الحالات قلال ({total_problems}). صبر حتى 20-30 حالة.")
                else:
                    top_problem = max(counts, key=counts.get)
                    st.subheader(f"🔧 صلح هادا أولا: {top_problem}")
                    if "غالي" in top_problem: st.write("بين القيمة قبل الثمن، دير Bundle، وقول الثمن فيه التوصيل والدفع عند التوصيل.")
                    elif "نفكر" in top_problem: st.write("زيد العرض كيسالي اليوم، Stock قليل، وعاود عيط من بعد ساعتين.")
                    elif "فهمتش" in top_problem or "شرح" in top_problem: st.write("وري المنتج كيخدم، قبل / بعد، وكيفاش كيستعمل في 3 خطوات.")
                    elif "خايف" in top_problem or "يوصلنيش" in top_problem: st.write("كبر الدفع عند التوصيل، زيد Reviews، وقول ما تخلص حتى يوصلك.")
                    elif "الموقع" in top_problem or "مشكل آخر" in top_problem: st.write("جرب تطلب بنفسك من التليفون وشوف فين كتوقف.")
                    else: st.write("هادا هو المشكل اللي كيتعاود أكثر، صلحو في الفيديو والصفحة والسكريبت.")
        if traks_df is None and orders_df is None and probleme_df is None:
            st.warning("ما لقيت لا traks لا Orders لا probleme. تأكد حملتي الشيت كامل Excel.")

# ================= TAB 6 =================
with tab6:
    st.subheader("✨ 6. Hooks + واتساب")
    st.info("دخل المنتج والمشكل والثمن، وخود 5 Hooks وسكريبت واتساب للتأكيد.")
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