import os
import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Historical Jesus & NT Textual Criticism Explorer",
    layout="wide"
)

@st.cache_data
def load_data():
    manuscripts_data = [
        {"ID": "P52", "Name": "Rylands Library Papyrus P52", "Category": "Papyrus", "Century": 2, "Approx_Year": 125, "Contents": "John 18:31-33, 37-38", "Text_Type": "Alexandrian", "Location": "John Rylands Library (Manchester, UK)", "Significance": "Oldest known surviving New Testament fragment."},
        {"ID": "P46", "Name": "Chester Beatty II (P46)", "Category": "Papyrus", "Century": 2, "Approx_Year": 200, "Contents": "Pauline Epistles & Hebrews", "Text_Type": "Alexandrian", "Location": "Chester Beatty Library (Dublin) & Univ. of Michigan", "Significance": "Earliest extensive collection of Paul's letters (omits Pastorals)."},
        {"ID": "P66", "Name": "Bodmer Papyrus II (P66)", "Category": "Papyrus", "Century": 2, "Approx_Year": 200, "Contents": "Gospel of John (nearly complete)", "Text_Type": "Alexandrian / Mixed", "Location": "Bodmer Library (Cologny, Switzerland)", "Significance": "Near-complete early copy of John; omits Pericope Adulterae (John 7:53-8:11)."},
        {"ID": "P75", "Name": "Bodmer Papyrus XIV-XV (P75)", "Category": "Papyrus", "Century": 3, "Approx_Year": 225, "Contents": "Gospels of Luke and John", "Text_Type": "Alexandrian", "Location": "Vatican Library (Vatican City)", "Significance": "Remarkably close textually to Codex Vaticanus, proving early stability of the Alexandrian text."},
        {"ID": "P45", "Name": "Chester Beatty I (P45)", "Category": "Papyrus", "Century": 3, "Approx_Year": 250, "Contents": "Four Gospels and Acts", "Text_Type": "Caesarean / Alexandrian", "Location": "Chester Beatty Library (Dublin, Ireland)", "Significance": "Earliest manuscript containing all four Gospels and Acts in one codex."},
        {"ID": "01 (Aleph)", "Name": "Codex Sinaiticus", "Category": "Uncial", "Century": 4, "Approx_Year": 350, "Contents": "Complete NT, LXX, Barnabas, Hermas", "Text_Type": "Alexandrian", "Location": "British Library (London, UK)", "Significance": "Earliest surviving complete copy of the New Testament; ends Mark at 16:8."},
        {"ID": "03 (B)", "Name": "Codex Vaticanus", "Category": "Uncial", "Century": 4, "Approx_Year": 325, "Contents": "OT and NT (up to Hebrews 9:14)", "Text_Type": "Alexandrian", "Location": "Vatican Library (Vatican City)", "Significance": "Widely regarded by textual critics as one of the most reliable witnesses to the NT text."},
        {"ID": "02 (A)", "Name": "Codex Alexandrinus", "Category": "Uncial", "Century": 5, "Approx_Year": 425, "Contents": "OT, NT, 1-2 Clement", "Text_Type": "Byzantine (Gospels) / Alexandrian", "Location": "British Library (London, UK)", "Significance": "Earliest major witness showing the Byzantine text-type in the Gospels."},
        {"ID": "05 (D)", "Name": "Codex Bezae", "Category": "Uncial", "Century": 5, "Approx_Year": 400, "Contents": "Four Gospels and Acts (Greek/Latin)", "Text_Type": "Western", "Location": "Cambridge University Library (UK)", "Significance": "Primary representative of the Western text-type; Acts is ~8.5% longer than Alexandrian."},
        {"ID": "33", "Name": "Minuscule 33 ('Queen of the Cursives')", "Category": "Minuscule", "Century": 9, "Approx_Year": 850, "Contents": "OT Prophets and NT (except Revelation)", "Text_Type": "Alexandrian", "Location": "Bibliotheque nationale de France (Paris)", "Significance": "Best minuscule witness to the Alexandrian text-type."}
    ]

    variants_data = [
        {
            "Passage": "Mark 16:9-20 (The Longer Ending of Mark)",
            "Book": "Mark",
            "Category": "Major Interpolation",
            "Earliest_Reading": "Gospel ends abruptly at Mark 16:8 ('...for they were afraid').",
            "Later_Reading": "Adds 12 verses (16:9-20) describing resurrection appearances, snake handling, and Ascension.",
            "Earliest_Witnesses": "Codex Sinaiticus (Aleph), Codex Vaticanus (B), Syriac Sinaiticus, Clement, Origen",
            "Later_Witnesses": "Codex Alexandrinus (A), Codex Bezae (D), Majority Byzantine Text",
            "Scholarly_Consensus": "Nearly universal consensus among textual critics that 16:9-20 was added by later scribes to supply a more satisfying narrative conclusion."
        },
        {
            "Passage": "John 7:53-8:11 (Pericope Adulterae)",
            "Book": "John",
            "Category": "Major Interpolation",
            "Earliest_Reading": "Story of the woman caught in adultery is absent; text flows directly from 7:52 to 8:12.",
            "Later_Reading": "Includes the story of Jesus writing on the ground and saying 'Let him who is without sin cast the first stone.'",
            "Earliest_Witnesses": "P66, P75, Sinaiticus (Aleph), Vaticanus (B), Alexandrinus (A)",
            "Later_Witnesses": "Codex Bezae (D), Majority Byzantine Text (placed after Luke 21:38 in Family 13)",
            "Scholarly_Consensus": "Absent from all Greek manuscripts prior to the 5th century; widely viewed as an authentic early oral Jesus tradition inserted later into John."
        },
        {
            "Passage": "1 John 5:7-8 (Comma Johanneum)",
            "Book": "1 John",
            "Category": "Theological Expansion",
            "Earliest_Reading": "'For there are three that testify: the Spirit and the water and the blood...'",
            "Later_Reading": "Adds '...in heaven: the Father, the Word, and the Holy Spirit, and these three are one. And there are three that testify on earth...'",
            "Earliest_Witnesses": "Every Greek manuscript prior to the 14th century, Vulgate (earliest copies), Church Fathers",
            "Later_Witnesses": "Minuscule 61 (16th c.), Erasmus's 3rd edition (1522), Textus Receptus / KJV",
            "Scholarly_Consensus": "Originated as a Latin marginal gloss in North Africa/Spain and entered the Greek tradition very late; omitted from virtually all modern translations."
        },
        {
            "Passage": "John 1:18 ('Only Begotten God' vs. 'Only Begotten Son')",
            "Book": "John",
            "Category": "Christological Variant",
            "Earliest_Reading": "monogenes theos ('the only begotten God' / 'God the only Son')",
            "Later_Reading": "ho monogenes huios ('the only begotten Son')",
            "Earliest_Witnesses": "P66, P75, Sinaiticus (Aleph), Vaticanus (B), Ephraemi (C*)",
            "Later_Witnesses": "Alexandrinus (A), Majority Byzantine Text, Latin Vulgate",
            "Scholarly_Consensus": "'Only begotten God' has overwhelming early Alexandrian support and represents the harder reading that scribes likely softened to match John 3:16."
        }
    ]
    lectures_data = [
        {
            "Topic": "New Testament Textual Criticism",
            "Title": "Intro to New Testament Textual Criticism (Yale Open Courses)",
            "Scholar": "Dale B. Martin (Yale University)",
            "Focus": "How scribes copied manuscripts, types of scribal errors, and how scholars reconstruct earlier readings.",
            "Video_URL": "https://youtube.com"
        },
        {
            "Topic": "Historical Jesus",
            "Title": "The Historical Jesus & Criteria of Authenticity",
            "Scholar": "Dale B. Martin (Yale University)",
            "Focus": "How historians distinguish the Jesus of history from the Christ of theological faith using historical methods.",
            "Video_URL": "https://youtube.com"
        }
    ]

    df_ms = pd.DataFrame(manuscripts_data)
    df_var = pd.DataFrame(variants_data)
    df_lec = pd.DataFrame(lectures_data)

    if not os.path.exists("manuscripts.csv"):
        df_ms.to_csv("manuscripts.csv", index=False)
    if not os.path.exists("variants.csv"):
        df_var.to_csv("variants.csv", index=False)
    if not os.path.exists("lectures.csv"):
        df_lec.to_csv("lectures.csv", index=False)

    return pd.read_csv("manuscripts.csv"), pd.read_csv("variants.csv"), pd.read_csv("lectures.csv")

df_ms, df_var, df_lec = load_data()

st.sidebar.title("Explorer Navigation")
page = st.sidebar.radio(
    "Select a Section:",
    (
        "1. Manuscript Explorer",
        "2. Textual Variant Comparator",
        "3. Historical Jesus & Lecture Hub",
        "4. Non-Christian Historical Sources",
        "5. Synoptic Gospels Comparator"
    )
)

st.sidebar.divider()
st.sidebar.info(
    "**About this Project:**\n"
    "An interactive study tool exploring early New Testament manuscripts, "
    "major textual variants, and Historical Jesus scholarship."
)

if page == "1. Manuscript Explorer":
    st.title("Early New Testament Manuscript Explorer")
    st.markdown("Filter and analyze key Greek New Testament papyri, uncials, and minuscules across centuries and text-types.")

    col_f1, col_f2 = st.columns(2)
    with col_f1:
        selected_categories = st.multiselect("Filter by Manuscript Category:", options=df_ms["Category"].unique(), default=df_ms["Category"].unique())
    with col_f2:
        selected_text_types = st.multiselect("Filter by Text-Type:", options=df_ms["Text_Type"].unique(), default=df_ms["Text_Type"].unique())

    filtered_ms = df_ms[(df_ms["Category"].isin(selected_categories)) & (df_ms["Text_Type"].isin(selected_text_types))]

    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Cataloged Witnesses Shown", len(filtered_ms))
    k2.metric("Earliest Witness Date", f"c. {filtered_ms['Approx_Year'].min()} CE" if not filtered_ms.empty else "N/A")
    k3.metric("Papyri Count", len(filtered_ms[filtered_ms["Category"] == "Papyrus"]))
    k4.metric("Great Uncials Count", len(filtered_ms[filtered_ms["Category"] == "Uncial"]))

    st.divider()
    c1, c2 = st.columns(2)
    with c1:
        fig_cat = px.bar(filtered_ms.groupby(["Century", "Category"]).size().reset_index(name="Count"), x="Century", y="Count", color="Category", title="Manuscripts by Century & Category")
        st.plotly_chart(fig_cat, use_container_width=True)
    with c2:
        fig_tt = px.pie(filtered_ms, names="Text_Type", title="Distribution by Text-Type", hole=0.4)
        st.plotly_chart(fig_tt, use_container_width=True)

    st.subheader("Where These Manuscripts Are Housed Today")
    if not filtered_ms.empty and "lat" in filtered_ms.columns:
        fig_map = px.scatter_geo(
            filtered_ms,
            lat="lat",
            lon="lon",
            hover_name="Name",
            hover_data={"ID": True, "Location": True, "Approx_Year": True, "lat": False, "lon": False},
            color="Category",
            projection="natural earth",
            title="Modern Repository Locations of Filtered Witnesses"
        )
        fig_map.update_traces(marker=dict(size=12, line=dict(width=1, color="DarkSlateGrey")))
        fig_map.update_layout(height=420, margin=dict(l=0, r=0, t=40, b=0))
        st.plotly_chart(fig_map, use_container_width=True)

    st.subheader("Manuscript Catalog Details")
    st.dataframe(filtered_ms, use_container_width=True, hide_index=True)

elif page == "2. Textual Variant Comparator":
    st.title("Textual Variant & Passage Comparator")
    book_filter = st.selectbox("Filter by Book:", ["All Books"] + list(df_var["Book"].unique()))
    var_subset = df_var if book_filter == "All Books" else df_var[df_var["Book"] == book_filter]

    selected_passage = st.selectbox("Select a Textual Variant Passage:", var_subset["Passage"].tolist())
    row = var_subset[var_subset["Passage"] == selected_passage].iloc[0]

    st.subheader(f"{row['Passage']}  |  Category: {row['Category']}")
    col_left, col_right = st.columns(2)
    with col_left:
        st.success("### Earliest Manuscript Reading")
        st.write(row["Earliest_Reading"])
        st.markdown(f"**Key Early Witnesses:** {row['Earliest_Witnesses']}")
    with col_right:
        st.warning("### Later / Majority Reading")
        st.write(row["Later_Reading"])
        st.markdown(f"**Key Later Witnesses:** {row['Later_Witnesses']}")

    st.divider()
    st.info(f"**Scholarly Consensus & Text-Critical Notes:**\n\n{row['Scholarly_Consensus']}")

elif page == "3. Historical Jesus & Lecture Hub":
    st.title("Historical Jesus & Academic Lecture Hub")
    topic_choice = st.selectbox("Filter Lectures by Topic:", ["All Topics"] + list(df_lec["Topic"].unique()))
    lec_subset = df_lec if topic_choice == "All Topics" else df_lec[df_lec["Topic"] == topic_choice]

    for _, lec in lec_subset.iterrows():
        with st.container():
            v_col, t_col = st.columns([1, 1])
            with v_col:
                st.video(lec["Video_URL"])
            with t_col:
                st.subheader(lec["Title"])
                st.markdown(f"**Speaker / Institution:** {lec['Scholar']}")
                st.markdown(f"**Topic:** {lec['Topic']}")
                st.write(lec["Focus"])
            st.divider()

elif page == "4. Non-Christian Historical Sources":
    st.title("Non-Christian Historical Sources on Jesus")
    st.markdown("Examine 1st- and 2nd-century Roman, Jewish, and Stoic references to Jesus outside the New Testament.")

    df_hist = pd.read_csv("historical_sources.csv")
    selected_author = st.selectbox("Select an Ancient Author:", ["All Authors"] + list(df_hist["Author"].unique()))
    hist_subset = df_hist if selected_author == "All Authors" else df_hist[df_hist["Author"] == selected_author]

    for _, src in hist_subset.iterrows():
        with st.container():
            st.subheader(f"{src['Author']} — {src['Work']} (c. {src['Approx_Year']} CE)")
            st.caption(f"Background / Role: {src['Affiliation']}")
            st.info(f"**Primary Text Excerpt:**\n\n> *\"{src['Key_Excerpt']}\"*")
            st.markdown(f"**Historical Significance:** {src['Historical_Significance']}")
            st.divider()

elif page == "5. Synoptic Gospels Comparator":
    st.title("Synoptic Gospels & Q-Source Comparator")
    st.markdown("Compare parallel passages across **Matthew, Mark, and Luke** side-by-side to explore Markan priority, Q-source material, and editorial redaction.")

    df_syn = pd.read_csv("synoptic_parallels.csv")
    src_filter = st.selectbox("Filter by Source Tradition:", ["All Traditions"] + list(df_syn["Source_Type"].unique()))
    syn_subset = df_syn if src_filter == "All Traditions" else df_syn[df_syn["Source_Type"] == src_filter]

    selected_pericope = st.selectbox("Select a Parallel Pericope:", syn_subset["Pericope"].tolist())
    row = syn_subset[syn_subset["Pericope"] == selected_pericope].iloc[0]

    st.subheader(f"{row['Pericope']}  |  Tradition: `{row['Source_Type']}`")
    st.divider()

    col_matt, col_mark, col_luke = st.columns(3)
    with col_matt:
        st.info(f"### Matthew\n**{row['Matthew_Ref']}**")
        st.write(row["Matthew_Text"])

    with col_mark:
        st.success(f"### Mark (Earliest)\n**{row['Mark_Ref']}**")
        st.write(row["Mark_Text"])

    with col_luke:
        st.warning(f"### Luke\n**{row['Luke_Ref']}**")
        st.write(row["Luke_Text"])

    st.divider()
    st.markdown(f"### Editorial & Source-Critical Notes")
    st.write(row["Redaction_Notes"])
