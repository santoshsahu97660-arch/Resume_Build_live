import streamlit as st
from docx import Document
from fpdf import FPDF
from PIL import Image
import io
import uuid

st.set_page_config(page_title="PRO Resume Builder v3", layout="wide")

st.markdown("""
<style>
.section-box {
    border: 1px solid #ddd;
    padding: 15px;
    border-radius: 12px;
    margin-bottom: 15px;
    background: #fafafa;
}
.resume-preview {
    border: 2px solid #ccc;
    padding: 25px;
    border-radius: 12px;
    background: white;
}
</style>
""", unsafe_allow_html=True)


# -----------------------------------------------------------
#   SESSION STATE INIT (For dynamic sections)
# -----------------------------------------------------------

if "experience" not in st.session_state:
    st.session_state.experience = []

if "projects" not in st.session_state:
    st.session_state.projects = []

if "section_order" not in st.session_state:
    st.session_state.section_order = ["summary", "education", "experience", "skills", "projects"]


def move_section(section, direction):
    idx = st.session_state.section_order.index(section)
    if direction == "up" and idx > 0:
        st.session_state.section_order[idx], st.session_state.section_order[idx-1] = \
            st.session_state.section_order[idx-1], st.session_state.section_order[idx]
    if direction == "down" and idx < len(st.session_state.section_order) - 1:
        st.session_state.section_order[idx], st.session_state.section_order[idx+1] = \
            st.session_state.section_order[idx+1], st.session_state.section_order[idx]


# -----------------------------------------------------------
#   LEFT SIDE – INPUT FORM
# -----------------------------------------------------------

left, right = st.columns([1, 1.3])

with left:
    st.title("🚀 PRO Resume Builder v3")

    st.subheader("👤 Personal Info")
    name = st.text_input("Full Name")
    headline = st.text_input("Headline (e.g., Data Analyst | Python | SQL)")
    email = st.text_input("Email")
    phone = st.text_input("Phone")
    address = st.text_input("Address")
    linkedin = st.text_input("LinkedIn")
    github = st.text_input("GitHub")
    photo = st.file_uploader("Upload Profile Photo", type=["jpg", "jpeg", "png"])

    st.subheader("🎨 Theme Settings")
    title_color = st.color_picker("Title Color", "#00329E")
    accent_color = st.color_picker("Accent Color", "#0056ff")
    body_color = st.color_picker("Body Text Color", "#222222")

    st.subheader("📝 Professional Summary")
    summary = st.text_area("Write a short summary")

    st.subheader("🎓 Education")
    edu_degree = st.text_input("Degree")
    edu_school = st.text_input("School / College")
    edu_year = st.text_input("Year")

    st.subheader("💼 Experience")

    if st.button("➕ Add Experience"):
        st.session_state.experience.append({
            "title": "",
            "company": "",
            "year": "",
            "desc": ""
        })

    for i, exp in enumerate(st.session_state.experience):
        with st.container():
            st.markdown(f"### Experience {i+1}")
            exp["title"] = st.text_input(f"Role {i+1}", key=f"exp_title_{i}")
            exp["company"] = st.text_input(f"Company {i+1}", key=f"exp_company_{i}")
            exp["year"] = st.text_input(f"Duration {i+1}", key=f"exp_year_{i}")
            exp["desc"] = st.text_area(f"Description {i+1}", key=f"exp_desc_{i}")

            if st.button(f"❌ Delete Experience {i+1}"):
                st.session_state.experience.pop(i)
                st.experimental_rerun()

    st.subheader("🛠 Skills")
    skills = st.text_area("Enter skills separated by commas")

    st.subheader("📂 Projects")
    if st.button("➕ Add Project"):
        st.session_state.projects.append({"title": "", "desc": ""})

    for i, pr in enumerate(st.session_state.projects):
        pr["title"] = st.text_input(f"Project Title {i+1}", key=f"proj_title_{i}")
        pr["desc"] = st.text_area(f"Project Description {i+1}", key=f"proj_desc_{i}")

        if st.button(f"❌ Delete Project {i+1}"):
            st.session_state.projects.pop(i)
            st.experimental_rerun()


# -----------------------------------------------------------
#   RIGHT PANEL – PREVIEW + EXPORT
# -----------------------------------------------------------

with right:
    st.title("📄 Live Resume Preview")

    st.markdown("<div class='resume-preview'>", unsafe_allow_html=True)

    st.markdown(f"""
        <h1 style='color:{title_color}; margin-bottom:0;'>{name}</h1>
        <p style='font-size:18px; color:{accent_color}'>{headline}</p>
        <hr>
        <p>📧 {email} | 📞 {phone} | 📍 {address}</p>
        <p>🔗 {linkedin} | 🐙 {github}</p>
        <hr>
    """, unsafe_allow_html=True)

    # Render sections in selected order
    for section in st.session_state.section_order:

        # MOVE BUTTONS
        colA, colB, colC = st.columns([6, 1, 1])
        with colA:
            st.subheader(section.upper())

        with colB:
            if st.button("⬆️", key=f"{section}_up"):
                move_section(section, "up")

        with colC:
            if st.button("⬇️", key=f"{section}_down"):
                move_section(section, "down")

        st.write("")

        if section == "summary":
            st.markdown(f"<p style='color:{body_color}'>{summary}</p>", unsafe_allow_html=True)

        elif section == "education":
            st.markdown(f"""
                <b style='color:{accent_color}'>{edu_degree}</b> — {edu_school} ({edu_year})
            """, unsafe_allow_html=True)

        elif section == "experience":
            for exp in st.session_state.experience:
                st.markdown(f"""
                    <b style='color:{accent_color}'>{exp['title']}</b> — {exp['company']} ({exp['year']})
                    <br><span style='color:{body_color}'>{exp['desc']}</span><br><br>
                """, unsafe_allow_html=True)

        elif section == "skills":
            sk_list = [s.strip() for s in skills.split(",") if s.strip()]
            st.markdown(" ".join([f"<span style='padding:6px 12px; background:{accent_color}; color:white; border-radius:6px; margin-right:5px;'>{s}</span>" for s in sk_list]), unsafe_allow_html=True)

        elif section == "projects":
            for pr in st.session_state.projects:
                st.markdown(f"""
                    <b style='color:{accent_color}'>{pr['title']}</b><br>
                    <span style='color:{body_color}'>{pr['desc']}</span><br><br>
                """, unsafe_allow_html=True)

    st.markdown("</div>", unsafe_allow_html=True)


# -----------------------------------------------------------
#   PDF EXPORT FUNCTION
# -----------------------------------------------------------

def generate_pdf():
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)

    pdf.set_font("Arial", "B", 20)
    pdf.set_text_color(0, 50, 160)
    pdf.cell(0, 10, name, ln=True)

    pdf.set_font("Arial", "", 12)
    pdf.set_text_color(0, 0, 0)
    pdf.multi_cell(0, 6, f"{email} | {phone} | {address}")
    pdf.ln(4)

    for sec in st.session_state.section_order:
        pdf.set_font("Arial", "B", 16)
        pdf.set_text_color(0, 50, 160)
        pdf.cell(0, 10, sec.upper(), ln=True)

        pdf.set_font("Arial", "", 12)
        pdf.set_text_color(0, 0, 0)

        if sec == "summary":
            pdf.multi_cell(0, 6, summary)

        elif sec == "education":
            pdf.multi_cell(0, 6, f"{edu_degree} — {edu_school} ({edu_year})")

        elif sec == "experience":
            for exp in st.session_state.experience:
                pdf.multi_cell(0, 6, f"{exp['title']} — {exp['company']} ({exp['year']})")
                pdf.multi_cell(0, 6, exp["desc"])
                pdf.ln(3)

        elif sec == "skills":
            sk = ", ".join([s.strip() for s in skills.split(",")])
            pdf.multi_cell(0, 6, sk)

        elif sec == "projects":
            for pr in st.session_state.projects:
                pdf.multi_cell(0, 6, f"{pr['title']}: {pr['desc']}")
                pdf.ln(3)

    return pdf.output(dest="S").encode("latin1")


# -----------------------------------------------------------
#   DOCX EXPORT
# -----------------------------------------------------------

def generate_docx():
    doc = Document()
    doc.add_heading(name, level=1)
    doc.add_paragraph(f"{email} | {phone} | {address}")

    for sec in st.session_state.section_order:
        doc.add_heading(sec.upper(), level=2)

        if sec == "summary":
            doc.add_paragraph(summary)

        elif sec == "education":
            doc.add_paragraph(f"{edu_degree} — {edu_school} ({edu_year})")

        elif sec == "experience":
            for e in st.session_state.experience:
                doc.add_paragraph(f"{e['title']} — {e['company']} ({e['year']})")
                doc.add_paragraph(e["desc"])

        elif sec == "skills":
            for s in skills.split(","):
                doc.add_paragraph(f"• {s.strip()}")

        elif sec == "projects":
            for p in st.session_state.projects:
                doc.add_paragraph(f"{p['title']} — {p['desc']}")

    bio = io.BytesIO()
    doc.save(bio)
    bio.seek(0)
    return bio


# -----------------------------------------------------------
#   EXPORT BUTTONS
# -----------------------------------------------------------

st.subheader("📦 Export Your Resume")

col1, col2 = st.columns(2)

with col1:
    if st.button("📄 Download PDF"):
        pdf_file = generate_pdf()
        st.download_button("Click to Download PDF", pdf_file, "resume.pdf")

with col2:
    if st.button("📘 Download DOCX"):
        docx_file = generate_docx()
        st.download_button("Click to Download DOCX", docx_file, "resume.docx")
