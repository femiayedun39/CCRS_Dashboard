# File: ccrs_dashboard.py
import streamlit as st
import pandas as pd
import io

# ---------- Sample CCRS Data ----------
ccrs_data = [
    {
        "CCRS_ID": "CCRS-2022-0001",
        "Name": "Ajayi Oluwafemi",
        "Gender": "Male",
        "Total_Cases": 1,
        "Total_Offences": 2,
        "Repeat_Offender": True,
        "Cases": [
            {
                "Case_Number": "IGO/CMC/09/2022",
                "Court": "Magistrates’ Court, Igbara Odo",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Break and Enter",
                "Law_Sections": "Sec 326 Criminal Code",
                "Date_Charged": "09 Jun 2022",
                "Date_of_Judgment": "20 Jul 2022",
                "Sentence": "2 Years",
                "Sentence_Structure": "Concurrent"
            },
            {
                "Case_Number": "IGO/CMC/09/2022",
                "Court": "Magistrates’ Court, Igbara Odo",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Stealing",
                "Law_Sections": "Sec 302 Criminal Code",
                "Date_Charged": "09 Jun 2022",
                "Date_of_Judgment": "20 Jul 2022",
                "Sentence": "2 Years",
                "Sentence_Structure": "Concurrent"
            },
        ],
        "Notes": "Previous conviction mentioned in court: community service for stealing."
    },
    {
        "CCRS_ID": "CCRS-2021-0002",
        "Name": "Lucky Obere",
        "Gender": "Male",
        "Total_Cases": 1,
        "Total_Offences": 2,
        "Repeat_Offender": False,
        "Cases": [
            {
                "Case_Number": "MIL/9C/2021",
                "Court": "Magistrate Court, Ilawe",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Conspiracy to Commit Felony",
                "Law_Sections": "Sec 516(A) Criminal Code",
                "Date_Charged": "19 Nov 2021",
                "Date_of_Judgment": "14 Dec 2021",
                "Sentence": "3 Years",
                "Sentence_Structure": "Concurrent"
            },
            {
                "Case_Number": "MIL/9C/2021",
                "Court": "Magistrate Court, Ilawe",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Assault Occasioning Harm",
                "Law_Sections": "Sec 516 Criminal Code",
                "Date_Charged": "19 Nov 2021",
                "Date_of_Judgment": "14 Dec 2021",
                "Sentence": "3 Years",
                "Sentence_Structure": "Concurrent"
            }
        ],
        "Notes": "Joint case with Emmanuel Samson."
    },
    {
        "CCRS_ID": "CCRS-2021-0003",
        "Name": "Emmanuel Samson",
        "Gender": "Male",
        "Total_Cases": 1,
        "Total_Offences": 2,
        "Repeat_Offender": False,
        "Cases": [
            {
                "Case_Number": "MIL/9C/2021",
                "Court": "Magistrate Court, Ilawe",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Conspiracy to Commit Felony",
                "Law_Sections": "Sec 516(A) Criminal Code",
                "Date_Charged": "19 Nov 2021",
                "Date_of_Judgment": "14 Dec 2021",
                "Sentence": "3 Years",
                "Sentence_Structure": "Concurrent"
            },
            {
                "Case_Number": "MIL/9C/2021",
                "Court": "Magistrate Court, Ilawe",
                "Judicial_Officer": "Magistrate Olufemi B. Ayedun",
                "Offences": "Assault Occasioning Harm",
                "Law_Sections": "Sec 516 Criminal Code",
                "Date_Charged": "19 Nov 2021",
                "Date_of_Judgment": "14 Dec 2021",
                "Sentence": "3 Years",
                "Sentence_Structure": "Concurrent"
            }
        ],
        "Notes": "Joint case with Lucky Obere."
    }
]

# ---------- Streamlit App ----------
st.set_page_config(page_title="CCRS Dashboard", layout="wide")
st.title("Court Conviction Records System (CCRS)")
st.subheader("Ekiti State Magistrates’ Courts – Conviction Registry")

# --- Sidebar Filters ---
st.sidebar.header("Search / Filter")
search_term = st.sidebar.text_input("Search by Name, CCRS ID, or Case Number")
repeat_filter = st.sidebar.selectbox("Repeat Offender Filter", ["All", "Yes", "No"])

# --- Overview Table ---
overview_data = []
for convict in ccrs_data:
    overview_data.append({
        "CCRS ID": convict["CCRS_ID"],
        "Name": convict["Name"],
        "Gender": convict["Gender"],
        "Total Cases": convict["Total_Cases"],
        "Total Offences": convict["Total_Offences"],
        "Repeat Offender": "Yes" if convict["Repeat_Offender"] else "No"
    })

df_overview = pd.DataFrame(overview_data)
if search_term:
    df_overview = df_overview[df_overview.apply(lambda x: search_term.lower() in str(x.values).lower(), axis=1)]
if repeat_filter != "All":
    df_overview = df_overview[df_overview["Repeat Offender"] == repeat_filter]

def highlight_repeat_offender(row):
    color = "background-color: #f28b82" if row["Repeat Offender"] == "Yes" else "background-color: #ccff90"
    return [color]*len(row)

df_overview_display = df_overview.copy()
df_overview_display.index = df_overview_display.index + 1
df_overview_display.index.name = "#"

st.subheader("Convict Overview")
st.dataframe(df_overview_display.style.apply(highlight_repeat_offender, axis=1))

# --- Session state ---
if "selected_co_defendant_id" not in st.session_state:
    st.session_state.selected_co_defendant_id = ""

# --- Select Convict Profile ---
selected_ccrs_id = st.selectbox("Select a convict to view profile", [""] + df_overview["CCRS ID"].tolist())
if st.session_state.selected_co_defendant_id:
    selected_ccrs_id = st.session_state.selected_co_defendant_id

if selected_ccrs_id:
    convict = next(c for c in ccrs_data if c["CCRS_ID"] == selected_ccrs_id)
    
    st.header(f"{convict['Name']} – {convict['CCRS_ID']}")
    st.subheader(f"Gender: {convict['Gender']}")
    if convict["Repeat_Offender"]:
        st.markdown('<p style="color:red; font-weight:bold;">⚠ Repeat Offender</p>', unsafe_allow_html=True)
    
    # --- Personal Details ---
    personal_details = pd.DataFrame({
        "Field": ["Full Name", "Known Aliases", "Gender", "Total Cases", "Total Offences"],
        "Information": [convict["Name"], "None", convict["Gender"], convict["Total_Cases"], convict["Total_Offences"]]
    })
    personal_details.index = range(1, len(personal_details)+1)
    personal_details.index.name = "#"
    st.subheader("Personal Details")
    st.table(personal_details)
    
    # --- Case History (sorted by Date of Judgment) ---
    st.subheader("Case History")
    df_cases = pd.DataFrame(convict["Cases"])
    df_cases["Date_of_Judgment"] = pd.to_datetime(df_cases["Date_of_Judgment"], dayfirst=True)
    df_cases = df_cases.sort_values(by="Date_of_Judgment", ascending=False)
    df_cases.index = range(1, len(df_cases)+1)
    df_cases.index.name = "#"
    st.table(df_cases)
    
    # --- Co-Defendants ---
    st.subheader("Co-Defendants")
    co_defendants = []
    for c in ccrs_data:
        if c["CCRS_ID"] != convict["CCRS_ID"]:
            for case in c["Cases"]:
                for my_case in convict["Cases"]:
                    if case["Case_Number"] == my_case["Case_Number"]:
                        co_defendants.append(c["CCRS_ID"])
    co_defendants = list(set(co_defendants))
    if co_defendants:
        co_def_names = [(next(c["Name"] for c in ccrs_data if c["CCRS_ID"] == cc), cc) for cc in co_defendants]
        st.markdown("**Select a co-defendant to view profile:**")
        for name, ccrs_id in co_def_names:
            if st.button(f"🟦 {name}", key=f"{ccrs_id}_{convict['CCRS_ID']}"):
                st.session_state.selected_co_defendant_id = ccrs_id
    else:
        st.write("None")
    
    # --- Notes ---
    st.subheader("Notes")
    st.write(convict["Notes"])

# --- Download CCRS as Excel (robust) ---
st.subheader("Download CCRS Data")
export_rows = []
for convict in ccrs_data:
    for case in convict["Cases"]:
        export_rows.append({
            "CCRS_ID": convict["CCRS_ID"],
            "Name": convict["Name"],
            "Gender": convict["Gender"],
            "Repeat_Offender": "Yes" if convict["Repeat_Offender"] else "No",
            "Case_Number": case["Case_Number"],
            "Court": case["Court"],
            "Judicial_Officer": case["Judicial_Officer"],
            "Offences": case["Offences"],
            "Law_Sections": case["Law_Sections"],
            "Date_Charged": case["Date_Charged"],
            "Date_of_Judgment": case["Date_of_Judgment"],
            "Sentence": case["Sentence"],
            "Sentence_Structure": case["Sentence_Structure"],
            "Notes": convict["Notes"]
        })

df_export = pd.DataFrame(export_rows)
output = io.BytesIO()

try:
    with pd.ExcelWriter(output, engine='xlsxwriter') as writer:
        df_export.to_excel(writer, index=False, sheet_name='CCRS_Data')
except ModuleNotFoundError:
    with pd.ExcelWriter(output, engine='openpyxl') as writer:
        df_export.to_excel(writer, index=False, sheet_name='CCRS_Data')

excel_data = output.getvalue()
st.download_button(
    label="📥 Download CCRS as Excel",
    data=excel_data,
    file_name="CCRS_Export.xlsx",
    mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
)