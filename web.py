import streamlit as st
import pandas as pd
import plotly.express as px
import json
import os
import re

st.set_page_config(
    page_title="Language Preservation Platform",
    page_icon="🌍",
    layout="wide"
)

st.markdown("""
<style>


.main-title{
    text-align:center;
    font-size:42px;
    font-weight:bold;
    color:#2E8B57;
}


.subtitle{
    text-align:center;
    color:gray;
    font-size:18px;
}


.card{
    background:#F8F9FA;
    padding:20px;
    border-radius:15px;
    box-shadow:2px 2px 10px rgba(0,0,0,0.15);
    text-align:center;
    height:170px;
}


.footer{
    text-align:center;
    color:gray;
    font-size:14px;
}


</style>
""", unsafe_allow_html=True)

FILE_NAME = "language_data.json"

def load_data():
    if not os.path.exists(FILE_NAME):
        return []

    try:
        with open(FILE_NAME, "r", encoding="utf-8") as f:
            loaded_data = json.load(f)

        if not isinstance(loaded_data, list):
            return []

        cleaned_data = []

        for record in loaded_data:
            if not isinstance(record, dict):
                continue

            cleaned_record = {
                "Word": record.get("Word", record.get("word", "")),
                "Meaning": record.get("Meaning", record.get("meaning", "")),
                "Language": record.get("Language", record.get("language", "")),
                "Status": record.get("Status", record.get("status", "Pending")),
                "Contributor": record.get(
                    "Contributor",
                    record.get("contributor", "Unknown")
                ),
                "Audio": record.get("Audio", record.get("audio", ""))
            }

            cleaned_data.append(cleaned_record)

        return cleaned_data

    except json.JSONDecodeError:
        st.error("language_data.json contains invalid JSON.")
        return []
    except OSError as error:
        st.error(f"Could not read the data file: {error}")
        return []

def save_data(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

data = load_data()
df = pd.DataFrame(
    data,
    columns=[
        "Word",
        "Meaning",
        "Language",
        "Status",
        "Contributor",
        "Audio"
    ]
)

st.sidebar.title("🌍 Navigation")

page = st.sidebar.radio(
    "Select Page",
    (
        "🏠 Welcome",
        "➕ Add Word",
        "📚 Dictionary",
        "🔍 Search",
        "📊 Analytics",
        "👤 Contributor Report"
    )
)

if page == "🏠 Welcome":

    st.markdown(
        '<div class="main-title">🌍 Language Preservation Platform</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="subtitle">'
        'Preserving endangered languages through digital documentation.'
        '</div>',
        unsafe_allow_html=True
    )

    st.write("")

    st.info(
        """
This platform allows communities and contributors to digitally preserve
language words, meanings, pronunciation references and cultural knowledge.
        """
    )

    st.write("")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
<div class="card">

# 📚 Dictionary

Browse all preserved language words.

</div>
""", unsafe_allow_html=True)

    with col2:
        st.markdown("""
<div class="card">

# ➕ Contribute

Add new words to the digital archive.

</div>
""", unsafe_allow_html=True)

    with col3:
        st.markdown("""
<div class="card">

# 📊 Analytics

Visualize language statistics.

</div>
""", unsafe_allow_html=True)

    st.write("")
    st.write("")

    st.subheader("📈 Quick Statistics")

    total = len(df)

    if len(df) > 0:
        approved = int((df["Status"] == "Approved").sum())
        pending = int((df["Status"] == "Pending").sum())
        languages = df["Language"].replace("", pd.NA).nunique()
    else:
        approved = 0
        pending = 0
        languages = 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Words", total)
    c2.metric("Approved", approved)
    c3.metric("Pending", pending)
    c4.metric("Languages", languages)

    st.divider()

    st.subheader("🛠 Technologies Used")

    tech1, tech2, tech3, tech4 = st.columns(4)

    tech1.success("Python")
    tech2.success("Streamlit")
    tech3.success("Pandas")
    tech4.success("Plotly")

    st.divider()

    st.subheader("📢 Recent Activity")

    if len(df) == 0:
        st.warning("No language entries available.")
    else:
        recent = df.tail(5)
        st.dataframe(
            recent,
            width="stretch"
        )

    st.divider()

    st.markdown(
        '<div class="footer">'
        'Advanced Python Laboratory Project'
        '</div>',
        unsafe_allow_html=True
    )

elif page == "➕ Add Word":

    st.title("➕ Add Language Entry")

    st.write("Fill in the details below to preserve a new language word.")

    with st.form("add_word_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            word = st.text_input("Word")
            meaning = st.text_input("Meaning")
            contributor = st.text_input("Contributor Name")

        with col2:
            language = st.selectbox(
                "Language",
                [
                    "Kannada",
                    "Tulu",
                    "Kodava",
                    "Tamil",
                    "Malayalam",
                    "Telugu",
                    "Other"
                ]
            )

            status = st.radio(
                "Status",
                [
                    "Pending",
                    "Approved"
                ],
                horizontal=True
            )

            audio = st.file_uploader(
                "Upload Audio (Optional)",
                type=["mp3", "wav"]
            )

        submitted = st.form_submit_button("➕ Add Word")

    if submitted:

        errors = []

        word = word.strip()
        meaning = meaning.strip()
        contributor = contributor.strip()

        if word == "":
            errors.append("Word cannot be empty.")

        if meaning == "":
            errors.append("Meaning cannot be empty.")

        if contributor == "":
            errors.append("Contributor name cannot be empty.")

        if word != "" and not re.fullmatch(r"[A-Za-z ]+", word):
            errors.append("Word should contain only alphabets.")

        if contributor != "" and not re.fullmatch(r"[A-Za-z ]+", contributor):
            errors.append("Contributor name should contain only alphabets.")

        duplicate = False

        for row in data:
            existing_word = str(row.get("Word", "")).strip()

            if existing_word.lower() == word.lower():
                duplicate = True
                break

        if duplicate:
            errors.append("Word already exists.")

        if len(errors) > 0:

            for error in errors:
                st.error(error)

        else:

            filename = ""

            if audio is not None:
                filename = audio.name

            new_record = {
                "Word": word,
                "Meaning": meaning,
                "Language": language,
                "Status": status,
                "Contributor": contributor,
                "Audio": filename
            }

            data.append(new_record)
            save_data(data)

            st.success("Language entry added successfully!")
            st.balloons()

            st.subheader("Recently Added Entry")
            st.json(new_record)

    st.divider()

    st.subheader("Preview Current Dataset")

    if len(data) == 0:
        st.warning("Dataset is empty.")
    else:
        preview = pd.DataFrame(data)
        st.dataframe(
            preview.tail(5),
            width="stretch"
        )

        csv = preview.to_csv(index=False).encode()
        st.download_button(
            "⬇ Download Dataset",
            csv,
            "language_dictionary.csv",
            "text/csv"
        )


elif page == "📚 Dictionary":

    st.title("📚 Digital Dictionary")

    if len(data) == 0:
        st.warning("No language entries available.")
    else:
        dictionary_df = pd.DataFrame(data)

        col1, col2, col3 = st.columns(3)

        with col1:
            search = st.text_input(
                "Search Word"
            )

        with col2:
            language_filter = st.selectbox(
                "Filter by Language",
                ["All"] + sorted(
                    dictionary_df["Language"].unique().tolist()
                )
            )

        with col3:
            status_filter = st.selectbox(
                "Filter by Status",
                ["All", "Approved", "Pending"]
            )

        filtered = dictionary_df.copy()

        if search != "":
            filtered = filtered[
                filtered["Word"]
                .str.contains(
                    search,
                    case=False,
                    na=False
                )
            ]

        if language_filter != "All":
            filtered = filtered[
                filtered["Language"]
                == language_filter
            ]

        if status_filter != "All":
            filtered = filtered[
                filtered["Status"]
                == status_filter
            ]

        st.write(
            f"### Total Records : {len(filtered)}"
        )

        st.dataframe(
            filtered,
            width="stretch"
        )

        st.download_button(
            "⬇ Download Filtered CSV",
            filtered.to_csv(
                index=False
            ).encode(),
            "dictionary.csv",
            "text/csv"
        )

        st.divider()

        st.subheader("Detailed View")

        for index, row in filtered.iterrows():
            with st.expander(row["Word"]):
                c1, c2 = st.columns(2)

                with c1:
                    st.write(
                        "**Meaning :**",
                        row["Meaning"]
                    )
                    st.write(
                        "**Language :**",
                        row["Language"]
                    )
                    st.write(
                        "**Contributor :**",
                        row["Contributor"]
                    )

                with c2:
                    st.write(
                        "**Status :**",
                        row["Status"]
                    )
                    st.write(
                        "**Audio :**",
                        row["Audio"]
                    )


elif page == "🔍 Search":

    st.title("🔍 Search Language Word")

    if len(data) == 0:
        st.warning(
            "Dictionary is empty."
        )
    else:
        keyword = st.text_input(
            "Enter Word"
        )

        search_button = st.button(
            "Search"
        )

        if search_button:

            if keyword.strip() == "":
                st.warning(
                    "Please enter a word."
                )
            else:

                found = False

                for record in data:
                    record_word = str(record.get("Word", "")).strip()

                    if record_word.lower() == keyword.strip().lower():
                        found = True
                        st.success(
                            "Word Found"
                        )

                        c1, c2 = st.columns(2)

                        with c1:
                            st.metric(
                                "Word",
                                record.get("Word", "")
                            )
                            st.metric(
                                "Meaning",
                                record.get("Meaning", "")
                            )
                            st.metric(
                                "Language",
                                record.get("Language", "")
                            )

                        with c2:
                            st.metric(
                                "Status",
                                record.get("Status", "Pending")
                            )
                            st.metric(
                                "Contributor",
                                record.get("Contributor", "Unknown")
                            )
                            st.metric(
                                "Audio",
                                record.get("Audio", "")
                            )

                        break

                if not found:
                    st.error(
                        "Word not found."
                    )

        st.divider()

        st.subheader(
            "Quick Search Tips"
        )

        st.info(
            """
• Search is case insensitive.

• Example:
    mane
    mara
    amma
            """
        )



elif page == "📊 Analytics":

    st.title("📊 Language Analytics Dashboard")

    if len(data) == 0:
        st.warning("No records available.")
    else:
        analytics_df = pd.DataFrame(data)

        total = len(analytics_df)
        approved = int((analytics_df["Status"] == "Approved").sum())
        pending = int((analytics_df["Status"] == "Pending").sum())
        languages = analytics_df["Language"].nunique()

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("Total Words", total)
        c2.metric("Approved", approved)
        c3.metric("Pending", pending)
        c4.metric("Languages", languages)

        st.divider()

        left, right = st.columns(2)

        with left:
            st.subheader("Words per Language")

            language_chart = analytics_df.groupby(
                "Language"
            ).size().reset_index(name="Count")

            fig = px.bar(
                language_chart,
                x="Language",
                y="Count",
                text="Count",
                color="Language"
            )

            st.plotly_chart(
                fig,
                width="stretch"
            )

        with right:
            st.subheader("Approval Status")

            status_chart = analytics_df.groupby(
                "Status"
            ).size().reset_index(name="Count")

            fig2 = px.pie(
                status_chart,
                values="Count",
                names="Status",
                hole=0.45
            )

            st.plotly_chart(
                fig2,
                width="stretch"
            )

        st.divider()

        st.subheader("Top Contributors")

        contributor_chart = analytics_df.groupby(
            "Contributor"
        ).size().reset_index(name="Entries")

        fig3 = px.bar(
            contributor_chart,
            x="Contributor",
            y="Entries",
            text="Entries",
            color="Contributor"
        )

        st.plotly_chart(
            fig3,
            width="stretch"
        )

        st.divider()

        st.subheader("Dataset Summary")

        st.write(
            analytics_df.describe(
                include="all"
            )
        )



elif page == "👤 Contributor Report":

    st.title("👤 Contributor Activity Report")

    if len(data) == 0:
        st.warning("No contributor data available.")
    else:
        contributor_df = pd.DataFrame(data)

        report = []

        contributors = contributor_df["Contributor"].unique()

        for person in contributors:
            temp = contributor_df[
                contributor_df["Contributor"] == person
            ]

            total_entries = len(temp)
            approved_entries = int((temp["Status"] == "Approved").sum())
            pending_entries = int((temp["Status"] == "Pending").sum())

            if total_entries >= 10:
                activity = "Highly Active"
            elif total_entries >= 5:
                activity = "Active"
            else:
                activity = "Beginner"

            report.append({
                "Contributor": person,
                "Total Entries": total_entries,
                "Approved": approved_entries,
                "Pending": pending_entries,
                "Activity": activity
            })

        report_df = pd.DataFrame(report)

        st.dataframe(
            report_df,
            width="stretch"
        )

        st.divider()

        st.subheader("Contributor Performance")

        fig4 = px.bar(
            report_df,
            x="Contributor",
            y="Total Entries",
            color="Activity",
            text="Total Entries"
        )

        st.plotly_chart(
            fig4,
            width="stretch"
        )

        st.divider()

        selected = st.selectbox(
            "View Contributor",
            report_df["Contributor"]
        )

        details = report_df[
            report_df["Contributor"] == selected
        ].iloc[0]

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Entries",
            details["Total Entries"]
        )
        col2.metric(
            "Approved",
            details["Approved"]
        )
        col3.metric(
            "Pending",
            details["Pending"]
        )

        st.success(
            f"{selected} is currently classified as '{details['Activity']}'."
        )