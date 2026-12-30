
import streamlit as st
import sys
import tempfile
import html
from pathlib import Path
from io import BytesIO

import pymupdf

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)


# ==========================================
# 1. CONFIGURE PROJECT PATHS
# ==========================================

PROJECT_ROOT = Path(__file__).resolve().parent.parent
BACKEND_PATH = PROJECT_ROOT / "backend"

if str(BACKEND_PATH) not in sys.path:
    sys.path.insert(0, str(BACKEND_PATH))

from compare_skills import analyze_resume
from resume_improver import improve_resume_bullet
from ats_checker import check_resume_ats
from resume_builder import generate_resume_summary


# ==========================================
# 2. HELPER FUNCTIONS
# ==========================================

def extract_pdf_text(pdf_bytes):

    with pymupdf.open(
        stream=pdf_bytes,
        filetype="pdf"
    ) as document:

        return "\n".join(
            page.get_text()
            for page in document
        ).strip()


def create_pdf_report(results, match_percentage, resume_filename):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=0.65 * inch,
        leftMargin=0.65 * inch,
        topMargin=0.65 * inch,
        bottomMargin=0.65 * inch
    )

    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        name="ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        leading=27,
        textColor=colors.HexColor("#102a43"),
        alignment=TA_CENTER,
        spaceAfter=8
    ))

    styles.add(ParagraphStyle(
        name="SectionHeading",
        parent=styles["Heading2"],
        fontSize=13,
        textColor=colors.HexColor("#176b70"),
        spaceBefore=14,
        spaceAfter=7
    ))

    styles.add(ParagraphStyle(
        name="SmallBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=5
    ))

    styles.add(ParagraphStyle(
        name="TableText",
        parent=styles["BodyText"],
        fontSize=8,
        leading=11
    ))

    def safe(value):
        return html.escape(str(value))

    story = []

    story.append(Paragraph(
        "AI Resume Gap Analyzer",
        styles["ReportTitle"]
    ))

    story.append(Paragraph(
        "Professional Resume-to-Job Description Analysis",
        styles["Heading2"]
    ))

    story.append(Spacer(1, 10))

    story.append(Paragraph(
        f"<b>Resume File:</b> {safe(resume_filename)}",
        styles["SmallBody"]
    ))

    story.append(Paragraph(
        f"<b>Overall Skill Match:</b> {float(match_percentage):.1f}%",
        styles["SmallBody"]
    ))

    story.append(Paragraph(
        "1. Analysis Summary",
        styles["SectionHeading"]
    ))

    summary = [
        ["Analysis Item", "Count"],
        ["Matched Skills", str(len(results.get("matched_skills", [])))],
        ["Missing Skills", str(len(results.get("missing_skills", [])))],
        ["Resume Skills Detected", str(len(results.get("resume_skills", [])))],
        ["JD Skills Detected", str(len(results.get("jd_skills", [])))]
    ]

    summary_table = Table(
        summary,
        colWidths=[4.6 * inch, 1.5 * inch],
        repeatRows=1
    )

    summary_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#102a43")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d8e1e8")),
        ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f6f8fb")),
        ("PADDING", (0, 0), (-1, -1), 8)
    ]))

    story.append(summary_table)

    def add_skill_section(title, skills):

        story.append(Paragraph(
            title,
            styles["SectionHeading"]
        ))

        if skills:

            for skill in skills:

                story.append(Paragraph(
                    "&#8226; " + safe(skill),
                    styles["SmallBody"]
                ))

        else:

            story.append(Paragraph(
                "None identified.",
                styles["SmallBody"]
            ))

    add_skill_section(
        "2. Matched Skills",
        results.get("matched_skills", [])
    )

    add_skill_section(
        "3. Missing Skills",
        results.get("missing_skills", [])
    )

    add_skill_section(
        "4. Resume Skills",
        results.get("resume_skills", [])
    )

    add_skill_section(
        "5. Job Description Skills",
        results.get("jd_skills", [])
    )

    story.append(Paragraph(
        "6. Detailed Skill Matching",
        styles["SectionHeading"]
    ))

    match_details = results.get("match_details", [])

    if match_details:

        matching_data = [[
            "Job Skill",
            "Resume Skill",
            "Method",
            "Similarity"
        ]]

        for item in match_details:

            similarity = item.get("similarity")

            if similarity is not None:
                similarity = f"{float(similarity):.4f}"
            else:
                similarity = "N/A"

            matching_data.append([
                Paragraph(safe(item.get("jd_skill", "")), styles["TableText"]),
                Paragraph(safe(item.get("resume_skill", "")), styles["TableText"]),
                Paragraph(safe(item.get("method", "")), styles["TableText"]),
                Paragraph(similarity, styles["TableText"])
            ])

        matching_table = Table(
            matching_data,
            colWidths=[
                1.65 * inch,
                1.65 * inch,
                1.45 * inch,
                1.0 * inch
            ],
            repeatRows=1
        )

        matching_table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#176b70")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#d8e1e8")),
            ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f6f8fb")),
            ("PADDING", (0, 0), (-1, -1), 6),
            ("VALIGN", (0, 0), (-1, -1), "TOP")
        ]))

        story.append(matching_table)

    else:

        story.append(Paragraph(
            "No detailed matching information is available.",
            styles["SmallBody"]
        ))

    story.append(Paragraph(
        "7. Personalized Learning Plan",
        styles["SectionHeading"]
    ))

    recommendations = results.get("recommendations", [])

    if recommendations:

        for number, item in enumerate(recommendations, start=1):

            story.append(Paragraph(
                f"<b>{number}. {safe(item.get('skill', 'Skill'))}</b> | "
                f"<b>Priority:</b> {safe(item.get('priority', 'Medium'))}",
                styles["SmallBody"]
            ))

            story.append(Paragraph(
                f"<b>Recommendation:</b> "
                f"{safe(item.get('recommendation', 'Not available'))}",
                styles["SmallBody"]
            ))

            story.append(Paragraph(
                f"<b>Suggested Project:</b> "
                f"{safe(item.get('project', 'Not available'))}",
                styles["SmallBody"]
            ))

            resource = str(item.get("resource", "Not available"))

            if resource.startswith(("https://", "http://")):

                safe_url = html.escape(resource, quote=True)

                resource_text = (
                    f'<link href="{safe_url}" color="#176b70">'
                    '<u>Open Learning Resource</u></link>'
                )

            else:

                resource_text = safe(resource)

            story.append(Paragraph(
                f"<b>Learning Resource:</b> {resource_text}",
                styles["SmallBody"]
            ))

            story.append(Spacer(1, 8))

    else:

        story.append(Paragraph(
            "No missing recognized skills were found.",
            styles["SmallBody"]
        ))

    story.append(Spacer(1, 12))

    story.append(Paragraph(
        "<b>Important Note:</b> This report provides skill-gap analysis "
        "based on recognized keywords and semantic similarity. "
        "It is not a guaranteed ATS score or hiring prediction.",
        styles["SmallBody"]
    ))

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# 3. RESUME BUILDER PDF GENERATOR
# ==========================================

def create_resume_pdf(
    name,
    email,
    phone,
    location,
    linkedin,
    github,
    portfolio,
    summary,
    education,
    skills,
    experience,
    projects,
    certifications
):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=40,
        bottomMargin=40
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ResumeTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        fontSize=20,
        leading=25,
        textColor=colors.HexColor("#102a43"),
        spaceAfter=8
    )

    contact_style = ParagraphStyle(
        "ResumeContact",
        parent=styles["BodyText"],
        alignment=TA_CENTER,
        fontSize=8,
        leading=12,
        spaceAfter=5
    )

    heading_style = ParagraphStyle(
        "ResumeHeading",
        parent=styles["Heading2"],
        fontSize=11,
        leading=14,
        textColor=colors.HexColor("#176b70"),
        spaceBefore=12,
        spaceAfter=5
    )

    body_style = ParagraphStyle(
        "ResumeBody",
        parent=styles["BodyText"],
        fontSize=9,
        leading=13,
        spaceAfter=5
    )

    story = []

    def add_section(title, content):

        if content and content.strip():

            story.append(
                Paragraph(
                    html.escape(title.upper()),
                    heading_style
                )
            )

            safe_content = html.escape(content)
            safe_content = safe_content.replace("\n", "<br/>")

            story.append(
                Paragraph(
                    safe_content,
                    body_style
                )
            )

    # NAME

    story.append(
        Paragraph(
            html.escape(name),
            title_style
        )
    )

    # CONTACT DETAILS

    contact = " | ".join(
        item for item in [
            email,
            phone,
            location
        ] if item
    )

    if contact:

        story.append(
            Paragraph(
                html.escape(contact),
                contact_style
            )
        )

    # PROFILE LINKS

    links = " | ".join(
        item for item in [
            linkedin,
            github,
            portfolio
        ] if item
    )

    if links:

        story.append(
            Paragraph(
                html.escape(links),
                contact_style
            )
        )

    story.append(Spacer(1, 8))

    add_section("Professional Summary", summary)
    add_section("Education", education)
    add_section("Technical Skills", skills)
    add_section("Experience", experience)
    add_section("Projects", projects)
    add_section("Certifications", certifications)

    document.build(story)

    buffer.seek(0)

    return buffer.getvalue()


# ==========================================
# 4. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AI Resume Gap Analyzer",
    page_icon="📄",
    layout="wide"
)


# ==========================================
# 5. DASHBOARD STYLING
# ==========================================

st.markdown(
    """
    <style>

    .stApp {
        background-color: #f6f8fb;
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
        max-width: 1200px;
    }

    .hero {
        padding: 1.8rem 2rem;
        border-radius: 18px;
        background: linear-gradient(115deg, #102a43, #176b70);
        color: white;
        margin-bottom: 1.2rem;
    }

    .hero h1 {
        color: white;
        margin-bottom: 0.4rem;
        font-size: 2.2rem;
    }

    .hero p {
        color: #e4f3f4;
        font-size: 1.05rem;
        margin-bottom: 0;
    }

    div[data-testid="stMetric"] {
        background: white;
        border: 1px solid #e3eaf1;
        padding: 1rem 1.1rem;
        border-radius: 14px;
        box-shadow: 0 3px 12px rgba(16, 42, 67, 0.04);
    }

    div[data-testid="stMetricLabel"] {
        color: #526579;
    }

    div[data-testid="stMetricValue"] {
        color: #102a43;
    }

    .section-note {
        color: #526579;
        font-size: 0.95rem;
    }

    .skill-pill {
        display: inline-block;
        padding: 0.38rem 0.7rem;
        margin: 0.2rem 0.25rem 0.2rem 0;
        border-radius: 20px;
        font-size: 0.9rem;
        background: #e7f5f2;
        color: #145b55;
        border: 1px solid #c9e9e3;
    }

    .missing-pill {
        display: inline-block;
        padding: 0.38rem 0.7rem;
        margin: 0.2rem 0.25rem 0.2rem 0;
        border-radius: 20px;
        font-size: 0.9rem;
        background: #fff1e8;
        color: #9b4d16;
        border: 1px solid #f7d7c1;
    }

    .footer {
        color: #6b7c8f;
        text-align: center;
        font-size: 0.85rem;
        padding: 0.8rem 0;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 6. APPLICATION HEADER
# ==========================================

st.markdown(
    """
    <div class="hero">
        <h1>📄 AI Resume Gap Analyzer</h1>
        <p>
        Compare your resume with a job description,
        discover skill gaps, and build a focused learning plan.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)


# ==========================================
# 7. RESUME UPLOAD
# ==========================================

st.subheader("1. Upload your resume")

uploaded_resume = st.file_uploader(
    "Choose a resume in PDF format",
    type=["pdf"],
    key="resume_uploader_main"
)

if uploaded_resume is not None:
    st.caption(f"Selected file: {uploaded_resume.name}")


# ==========================================
# 8. JOB DESCRIPTION INPUT
# ==========================================

st.subheader("2. Add the job description")

jd_text = st.text_area(
    "Paste the job description below",
    height=220,
    placeholder=(
        "Include the role, responsibilities, required skills, "
        "and qualifications."
    ),
    key="job_description_main"
)


# ==========================================
# 9. ANALYZE RESUME
# ==========================================

if st.button(
    "🔍 Analyze Resume",
    type="primary",
    use_container_width=True
):

    if uploaded_resume is None:

        st.error("Please upload your resume PDF.")

    elif not jd_text.strip():

        st.error("Please enter a job description.")

    else:

        try:

            with st.spinner(
                "Analyzing your resume and identifying skill gaps..."
            ):

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(uploaded_resume.getvalue())
                    temp_pdf_path = temp_file.name

                try:

                    with tempfile.NamedTemporaryFile(
                        mode="w",
                        delete=False,
                        suffix=".txt",
                        encoding="utf-8"
                    ) as jd_file:

                        jd_file.write(jd_text)
                        temp_jd_path = jd_file.name

                    try:

                        results = analyze_resume(
                            temp_pdf_path,
                            temp_jd_path
                        )

                    finally:

                        Path(temp_jd_path).unlink(missing_ok=True)

                finally:

                    Path(temp_pdf_path).unlink(missing_ok=True)

            match_percentage = float(results["match_percentage"])

            match_percentage = min(
                max(match_percentage, 0.0),
                100.0
            )

            matched_skills = results["matched_skills"]
            missing_skills = results["missing_skills"]

            st.divider()
            st.header("📊 Your Resume Analysis")

            st.markdown(
                '<p class="section-note">'
                'A quick overview of how your recognized skills '
                'align with the job description.'
                '</p>',
                unsafe_allow_html=True
            )

            col1, col2, col3 = st.columns(3)

            with col1:

                st.metric(
                    "Overall Skill Match",
                    f"{match_percentage:.1f}%"
                )

            with col2:

                st.metric(
                    "Matched Skills",
                    len(matched_skills)
                )

            with col3:

                st.metric(
                    "Skills to Develop",
                    len(missing_skills)
                )

            st.progress(match_percentage / 100)

            if match_percentage >= 75:

                st.success(
                    "Strong skill overlap. Review the remaining gaps "
                    "and tailor your resume to this role."
                )

            elif match_percentage >= 45:

                st.info(
                    "You have a useful starting match. "
                    "Focus on the missing skills listed below."
                )

            else:

                st.warning(
                    "There are several skill gaps to work on. "
                    "Use the recommendations to plan your next steps."
                )

            st.caption(
                "This score measures overlap between recognized resume "
                "skills and recognized job-description skills. "
                "It is not a guaranteed ATS score or hiring prediction."
            )

            # SKILL GAP CHART

            st.subheader("📈 Skill Gap Overview")

            chart_data = {
                "Category": [
                    "Matched skills",
                    "Missing skills"
                ],
                "Count": [
                    len(matched_skills),
                    len(missing_skills)
                ]
            }

            st.bar_chart(
                chart_data,
                x="Category",
                y="Count",
                horizontal=True
            )

            # MATCHED AND MISSING SKILLS

            skill_col1, skill_col2 = st.columns(2)

            with skill_col1:

                st.subheader("✅ Skills you already have")

                if matched_skills:

                    pills = "".join(
                        f'<span class="skill-pill">'
                        f'{html.escape(str(skill))}</span>'
                        for skill in matched_skills
                    )

                    st.markdown(
                        pills,
                        unsafe_allow_html=True
                    )

                else:

                    st.info("No matching skills were recognized.")

            with skill_col2:

                st.subheader("🎯 Skills to focus on")

                if missing_skills:

                    pills = "".join(
                        f'<span class="missing-pill">'
                        f'{html.escape(str(skill))}</span>'
                        for skill in missing_skills
                    )

                    st.markdown(
                        pills,
                        unsafe_allow_html=True
                    )

                else:

                    st.success(
                        "All recognized job-description skills "
                        "were found in your resume."
                    )

            # DETAILED SKILL MATCHING

            st.divider()
            st.subheader("🔍 How Skills Were Matched")

            match_details = results.get("match_details", [])

            if match_details:

                display_details = []

                for item in match_details:

                    similarity = item.get("similarity")

                    if similarity is not None:
                        similarity = f"{similarity:.4f}"
                    else:
                        similarity = "Not applicable"

                    display_details.append({
                        "Job Description Skill": item["jd_skill"],
                        "Resume Skill": item["resume_skill"],
                        "Matching Method": item["method"],
                        "Similarity Score": similarity
                    })

                st.dataframe(
                    display_details,
                    use_container_width=True,
                    hide_index=True
                )

                st.markdown(
                    """
                    **Matching methods:**

                    - **Exact Match:** Both skill names are the same.
                    - **Alias Match:** Different names represent the same skill.
                    - **Semantic Match:** AI identifies related skill names
                      using sentence embeddings.
                    """
                )

                st.caption(
                    "Semantic similarity is an estimate of textual "
                    "relatedness, not proof that two skills are identical."
                )

            else:

                st.info(
                    "No detailed matching information is available."
                )

            # ALL DETECTED SKILLS

            with st.expander("View all skills detected"):

                details_col1, details_col2 = st.columns(2)

                with details_col1:

                    st.markdown("**Skills detected in your resume**")
                    st.write(results["resume_skills"])

                with details_col2:

                    st.markdown(
                        "**Skills detected in the job description**"
                    )

                    st.write(results["jd_skills"])

            # LEARNING RECOMMENDATIONS

            st.divider()
            st.subheader("🧭 Recommended Learning Plan")

            recommendations = results.get("recommendations", [])

            if recommendations:

                for number, item in enumerate(recommendations, start=1):

                    with st.container(border=True):

                        rec_col1, rec_col2 = st.columns([3, 1])

                        with rec_col1:

                            st.markdown(
                                f"**{number}. {item.get('skill', 'Skill')}**"
                            )

                            st.write(
                                item.get(
                                    "recommendation",
                                    "Practise this skill with hands-on exercises."
                                )
                            )

                            project = item.get("project")

                            if project:

                                st.markdown("**🚀 Suggested Project**")
                                st.write(project)

                            resource = item.get("resource")

                            if resource:

                                st.markdown("**📚 Learning Resource**")

                                if str(resource).startswith(
                                    ("http://", "https://")
                                ):

                                    st.link_button(
                                        "Open Learning Resource 🔗",
                                        resource
                                    )

                                else:

                                    st.write(resource)

                        with rec_col2:

                            st.markdown("**Priority**")

                            priority = str(
                                item.get("priority", "Medium")
                            )

                            if priority.lower() == "high":
                                st.error(priority)

                            elif priority.lower() == "low":
                                st.success(priority)

                            else:
                                st.info(priority)

            else:

                st.success(
                    "No missing recognized skills were found. "
                    "Continue strengthening your existing skills."
                )

            st.divider()
            st.success("Analysis completed successfully.")

            # DOWNLOAD PDF REPORT

            try:

                pdf_report = create_pdf_report(
                    results=results,
                    match_percentage=match_percentage,
                    resume_filename=uploaded_resume.name
                )

                st.download_button(
                    label="📄 Download Analysis Report (PDF)",
                    data=pdf_report,
                    file_name="resume_gap_analysis_report.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as pdf_error:

                st.error("Could not generate the PDF report.")
                st.exception(pdf_error)

        except Exception as error:

            st.error(
                "An error occurred during analysis. "
                "Check your backend code and the uploaded PDF."
            )

            st.exception(error)


# ==========================================
# 10. AI RESUME INSIGHTS USING RAG + QWEN3
# ==========================================

st.divider()

st.header("🤖 AI Resume Insights")

st.markdown(
    '<p class="section-note">'
    'Ask questions about the uploaded resume. '
    'The AI retrieves relevant resume information before generating an answer.'
    '</p>',
    unsafe_allow_html=True
)

question = st.text_input(
    "Your question",
    placeholder=(
        "Example: What Machine Learning projects "
        "has the candidate completed?"
    ),
    key="resume_question"
)

if st.button(
    "✨ Generate AI Answer",
    type="primary"
):

    if not question.strip():

        st.warning("Please enter a question.")

    elif uploaded_resume is None:

        st.warning("Please upload a resume PDF first.")

    else:

        try:

            with st.spinner(
                "Reading your resume and generating an answer..."
            ):

                from rag_pipeline import generate_answer

                resume_text = extract_pdf_text(
                    uploaded_resume.getvalue()
                )

                if not resume_text:

                    st.error(
                        "No readable text was found in this PDF. "
                        "Please upload a text-based PDF resume."
                    )

                else:

                    answer = generate_answer(
                        query=question,
                        resume_text=resume_text
                    )

                    st.subheader("💡 AI Answer")

                    if answer and answer.strip():

                        st.success(answer.strip())

                    else:

                        st.warning(
                            "The AI did not generate an answer. "
                            "Please try again."
                        )

        except Exception as error:

            st.error(
                "An error occurred while generating AI insights."
            )

            st.exception(error)


# ==========================================
# 11. AI RESUME IMPROVEMENT
# ==========================================

st.divider()

st.header("✨ AI Resume Improvement")

st.markdown(
    """
    Improve your resume bullet points using AI.

    Enter an existing bullet point and the job description.
    The system will help rewrite it in professional resume language.

    Always verify that the improved statement accurately reflects your experience.
    """
)

resume_bullet = st.text_area(
    "Enter your existing resume bullet point",
    height=120,
    placeholder=(
        "Example: Created a machine learning model using Python."
    ),
    key="resume_bullet_input"
)

if st.button(
    "🚀 Improve Resume Bullet Point",
    type="primary",
    use_container_width=True
):

    if not resume_bullet.strip():

        st.warning("Please enter a resume bullet point.")

    elif not jd_text.strip():

        st.warning(
            "Please enter the job description in Section 2 first."
        )

    else:

        try:

            with st.spinner(
                "AI is improving your resume bullet point..."
            ):

                improved_bullet = improve_resume_bullet(
                    bullet_point=resume_bullet,
                    job_description=jd_text
                )

            if improved_bullet:

                st.subheader("📝 Improved Resume Bullet Point")

                st.success(improved_bullet)

                st.text_area(
                    "Copy your improved bullet point",
                    value=improved_bullet,
                    height=100,
                    key="improved_bullet_output"
                )

                st.download_button(
                    label="📥 Download Improved Bullet Point",
                    data=improved_bullet,
                    file_name="improved_resume_bullet.txt",
                    mime="text/plain",
                    use_container_width=True
                )

                st.caption(
                    "Review the improved sentence before adding it to your resume. "
                    "Make sure it accurately describes your actual experience."
                )

            else:

                st.warning(
                    "Could not improve this bullet point. Please try again."
                )

        except Exception as error:

            st.error("Could not improve the resume bullet point.")
            st.exception(error)


# ==========================================
# 12. ATS RESUME READINESS CHECKER
# ==========================================

st.divider()

st.header("📋 ATS Resume Readiness Checker")

st.markdown(
    """
    Check whether your resume contains important sections and
    basic information commonly expected in an ATS-friendly resume.

    Upload your resume in Section 7 and click the button below.
    """
)

st.caption(
    "This is a rule-based checklist, not a score from an actual ATS platform. "
    "Different ATS systems use different evaluation methods."
)

if st.button(
    "🔎 Check ATS Readiness",
    type="primary",
    use_container_width=True,
    key="check_ats_readiness"
):

    if uploaded_resume is None:

        st.warning("Please upload your resume PDF in Section 7.")

    else:

        try:

            with st.spinner("Checking your resume..."):

                ats_resume_text = extract_pdf_text(
                    uploaded_resume.getvalue()
                )

                if not ats_resume_text:

                    st.error(
                        "No readable text was found in your PDF. "
                        "Please upload a text-based resume PDF."
                    )

                    st.session_state.pop("ats_results", None)

                else:

                    ats_results = check_resume_ats(ats_resume_text)

                    st.session_state["ats_results"] = ats_results

        except Exception as error:

            st.error("An error occurred during the ATS check.")
            st.exception(error)


# DISPLAY ATS RESULTS

if "ats_results" in st.session_state:

    ats_results = st.session_state["ats_results"]

    score = float(ats_results.get("score", 0))
    checks = ats_results.get("checks", {})
    suggestions = ats_results.get("suggestions", [])

    passed_checks = ats_results.get(
        "passed_checks",
        sum(checks.values())
    )

    total_checks = ats_results.get(
        "total_checks",
        len(checks)
    )

    word_count = ats_results.get("word_count", 0)

    st.divider()

    st.subheader("📊 ATS Readiness Results")

    score_col1, score_col2, score_col3 = st.columns(3)

    with score_col1:

        st.metric(
            "ATS Readiness Checklist Score",
            f"{score:.1f}%"
        )

    with score_col2:

        st.metric(
            "Checks Passed",
            f"{passed_checks}/{total_checks}"
        )

    with score_col3:

        st.metric(
            "Resume Word Count",
            word_count
        )

    st.progress(min(max(score / 100, 0.0), 1.0))

    if score >= 80:

        st.success(
            "Your resume passes most checks. Review the remaining suggestions."
        )

    elif score >= 50:

        st.info(
            "Your resume meets some basic checks. "
            "Improve the sections marked below."
        )

    else:

        st.warning(
            "Your resume needs improvement. "
            "Review the checklist and suggestions."
        )

    st.subheader("✅ Resume Checklist")

    for check_name, passed in checks.items():

        if passed:
            st.success(f"PASS — {check_name}")

        else:
            st.warning(f"NEEDS IMPROVEMENT — {check_name}")

    st.subheader("💡 Improvement Suggestions")

    if suggestions:

        for suggestion in suggestions:
            st.write(f"• {suggestion}")

    else:

        st.success(
            "All checklist items passed. Continue maintaining a clear "
            "and well-structured resume."
        )

    report_lines = [
        "AI RESUME GAP ANALYZER",
        "ATS RESUME READINESS REPORT",
        "=" * 40,
        "",
        f"ATS Readiness Checklist Score: {score:.2f}%",
        f"Checks Passed: {passed_checks}/{total_checks}",
        f"Resume Word Count: {word_count}",
        "",
        "CHECKLIST",
        "-" * 40
    ]

    for check_name, passed in checks.items():

        status = "PASS" if passed else "NEEDS IMPROVEMENT"

        report_lines.append(
            f"{check_name}: {status}"
        )

    report_lines.extend([
        "",
        "IMPROVEMENT SUGGESTIONS",
        "-" * 40
    ])

    if suggestions:

        for suggestion in suggestions:
            report_lines.append(f"- {suggestion}")

    else:

        report_lines.append("No suggestions. All checks passed.")

    report_lines.extend([
        "",
        "NOTE: This is a rule-based checklist. It is not a guaranteed "
        "ATS compatibility score or hiring prediction."
    ])

    ats_report = "\n".join(report_lines)

    st.download_button(
        label="📥 Download ATS Readiness Report",
        data=ats_report,
        file_name="ATS_Resume_Readiness_Report.txt",
        mime="text/plain",
        use_container_width=True,
        key="download_ats_report"
    )


# ==========================================
# 13. AI RESUME BUILDER
# ==========================================

st.divider()

st.header("📝 AI Resume Builder")

st.markdown(
    """
    Create a professional resume using your personal,
    academic, technical, and project details.

    Fill in the information below to generate a professional
    summary and download your resume as a PDF.
    """
)

with st.form("resume_builder_form"):

    st.subheader("1. Personal Information")

    name = st.text_input("Full Name")
    email = st.text_input("Email Address")
    phone = st.text_input("Phone Number")
    location = st.text_input("City / Location")

    linkedin = st.text_input("LinkedIn Profile")
    github = st.text_input("GitHub Profile")
    portfolio = st.text_input("Portfolio Website")

    st.divider()

    st.subheader("2. Education")

    education = st.text_area(
        "Education Details",
        height=100,
        placeholder=(
            "B.E. Artificial Intelligence and Machine Learning\n"
            "College Name\n"
            "Graduation Year"
        )
    )

    st.divider()

    st.subheader("3. Technical Skills")

    skills = st.text_area(
        "Enter Your Technical Skills",
        height=100,
        placeholder=(
            "Python, Machine Learning, SQL, Pandas, "
            "NumPy, Scikit-learn, Streamlit"
        )
    )

    st.divider()

    st.subheader("4. Experience")

    experience = st.text_area(
        "Internship / Work Experience",
        height=120,
        placeholder=(
            "Company Name\n"
            "Role\n"
            "Duration\n"
            "Responsibilities and achievements"
        )
    )

    st.divider()

    st.subheader("5. Projects")

    projects = st.text_area(
        "Project Details",
        height=150,
        placeholder=(
            "Project Name:\n"
            "Description:\n"
            "Technologies Used:\n"
            "Your Contribution:"
        )
    )

    st.divider()

    st.subheader("6. Certifications")

    certifications = st.text_area(
        "Certifications and Courses",
        height=100,
        placeholder=(
            "Enter certification names, issuing organizations, "
            "and completion years."
        )
    )

    submit_resume = st.form_submit_button(
        "🚀 Generate My Resume",
        use_container_width=True,
        type="primary"
    )


if submit_resume:

    if not name.strip():

        st.error("Please enter your full name.")

    elif not email.strip():

        st.error("Please enter your email address.")

    elif not education.strip():

        st.error("Please enter your education details.")

    elif not skills.strip():

        st.error("Please enter your technical skills.")

    else:

        with st.spinner(
            "Generating your professional resume summary..."
        ):

            summary = generate_resume_summary(
                name,
                education,
                skills,
                projects,
                experience
            )

        if not summary or summary.startswith(
            "Error generating summary:"
        ):

            st.error(
                "AI summary generation failed. "
                "Please check that Ollama is running "
                "and the qwen3:4b model is available."
            )

            if summary:
                st.write(summary)

        else:

            st.success("Your professional summary is ready!")

            st.subheader("✨ Generated Professional Summary")

            st.write(summary)

            st.divider()

            st.subheader("📄 Resume Preview")

            st.markdown(f"### {name}")

            contact_details = " | ".join(
                item for item in [
                    email,
                    phone,
                    location
                ] if item
            )

            st.caption(contact_details)

            profile_links = " | ".join(
                item for item in [
                    linkedin,
                    github,
                    portfolio
                ] if item
            )

            if profile_links:
                st.caption(profile_links)

            st.markdown("**PROFESSIONAL SUMMARY**")
            st.write(summary)

            st.markdown("**EDUCATION**")
            st.write(education)

            st.markdown("**TECHNICAL SKILLS**")
            st.write(skills)

            if experience.strip():

                st.markdown("**EXPERIENCE**")
                st.write(experience)

            if projects.strip():

                st.markdown("**PROJECTS**")
                st.write(projects)

            if certifications.strip():

                st.markdown("**CERTIFICATIONS**")
                st.write(certifications)

            # GENERATE RESUME PDF

            try:

                resume_pdf = create_resume_pdf(
                    name=name,
                    email=email,
                    phone=phone,
                    location=location,
                    linkedin=linkedin,
                    github=github,
                    portfolio=portfolio,
                    summary=summary,
                    education=education,
                    skills=skills,
                    experience=experience,
                    projects=projects,
                    certifications=certifications
                )

                st.success("Your resume PDF is ready!")

                st.download_button(
                    label="📥 Download Professional Resume (PDF)",
                    data=resume_pdf,
                    file_name="Professional_Resume.pdf",
                    mime="application/pdf",
                    use_container_width=True
                )

            except Exception as error:

                st.error("Could not generate your resume PDF.")
                st.exception(error)


# ==========================================
# 14. FOOTER
# ==========================================

st.divider()

st.markdown(
    '<div class="footer">'
    'AI Resume Gap Analyzer · Skill-gap analysis · '
    'RAG-powered resume insights · AI Resume Improvement · '
    'ATS Resume Checker · AI Resume Builder'
    '</div>',
    unsafe_allow_html=True
)
