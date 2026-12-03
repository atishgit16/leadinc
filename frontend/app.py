
import os
import requests
import streamlit as st

# =========================================================
# 1. CONFIGURATION
# =========================================================

try:
    API = st.secrets["API_BASE_URL"].rstrip("/")
except Exception:
    API = os.getenv(
        "API_BASE_URL",
        "http://127.0.0.1:8000"
    ).rstrip("/")
    
st.set_page_config(
    page_title="Leadinc | Business Workspace",
    page_icon="L",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================================================
# 2. SESSION STATE
# =========================================================

if "navigation" not in st.session_state:
    st.session_state["navigation"] = "Business Overview"

if "lead_result" not in st.session_state:
    st.session_state["lead_result"] = None

if "lead_contact" not in st.session_state:
    st.session_state["lead_contact"] = None

if "generated_email" not in st.session_state:
    st.session_state["generated_email"] = ""

if "email_editor" not in st.session_state:
    st.session_state["email_editor"] = ""

# =========================================================
# 3. PROFESSIONAL CSS
# =========================================================

st.markdown("""
<style>

.stApp {
    background: #f4f6fa;
    color: #263445;
}

/* Main content */

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #ffffff;
    border-right: 1px solid #e5eaf0;
}

[data-testid="stSidebar"] .block-container {
    padding-top: 2rem;
}

.brand {
    font-size: 30px;
    font-weight: 800;
    color: #17345c;
    letter-spacing: -1.2px;
}

.brand-subtitle {
    font-size: 12px;
    color: #8491a3;
    margin-top: -5px;
    margin-bottom: 30px;
}

.sidebar-label {
    font-size: 11px;
    font-weight: 700;
    color: #96a0af;
    letter-spacing: 1px;
    margin-top: 20px;
    margin-bottom: 10px;
}

/* Navigation */

[data-testid="stSidebar"] div[role="radiogroup"] {
    gap: 8px;
}

[data-testid="stSidebar"] div[role="radiogroup"] label {
    padding: 10px 12px;
    border-radius: 8px;
}

/* Headings */

.page-title {
    color: #17345c;
    font-size: 31px;
    font-weight: 750;
    letter-spacing: -0.8px;
    margin-bottom: 3px;
}

.page-description {
    color: #7c899a;
    font-size: 14px;
    margin-bottom: 27px;
}

.section-title {
    color: #17345c;
    font-size: 19px;
    font-weight: 700;
}

/* Metrics */

[data-testid="stMetric"] {
    background: #ffffff;
    border: 1px solid #e6ebf1;
    padding: 18px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #748195;
    font-size: 13px;
}

[data-testid="stMetricValue"] {
    color: #17345c;
    font-weight: 750;
}

/* Cards */

[data-testid="stVerticalBlockBorderWrapper"] {
    background: #ffffff;
    border-radius: 12px;
}

/* Forms */

[data-testid="stForm"] {
    background: #ffffff;
    border: 1px solid #e6ebf1;
    border-radius: 12px;
    padding: 22px;
}

/* Inputs */

.stTextInput input,
.stTextArea textarea {
    border-radius: 7px;
}

.stSelectbox div[data-baseweb="select"] {
    border-radius: 7px;
}

/* Buttons */

.stButton button,
.stDownloadButton button {
    border-radius: 8px;
    font-weight: 650;
    min-height: 42px;
}

.stButton button[kind="primary"],
.stFormSubmitButton button[kind="primary"] {
    background: #1d4d82;
    border: 1px solid #1d4d82;
}

/* Progress */

.stProgress > div > div > div {
    background-color: #1d6baf;
}

/* Dividers */

hr {
    border-color: #e6ebf1;
}

/* Footer */

.footer {
    color: #97a1af;
    font-size: 12px;
    text-align: center;
    padding-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# 4. API HELPER
# =========================================================

def api_post(endpoint, payload):

    try:
        response = requests.post(
            f"{API}/{endpoint}",
            json=payload,
            timeout=90
        )

        response.raise_for_status()

        return response.json(), None

    except requests.exceptions.Timeout:
        return None, "The request timed out. Please try again."

    except requests.exceptions.ConnectionError:
        return None, (
            "Unable to connect to the backend. "
            "Please make sure FastAPI is running."
        )

    except requests.exceptions.HTTPError:

        try:
            detail = response.json().get(
                "detail",
                "The server returned an error."
            )
        except ValueError:
            detail = "The server returned an invalid error response."

        return None, str(detail)

    except (ValueError, KeyError, TypeError):
        return None, "Invalid response received from the server."

# =========================================================
# 5. NAVIGATION CALLBACK
# =========================================================

def change_page(page):
    st.session_state["navigation"] = page

# =========================================================
# 6. SIDEBAR
# =========================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">Leadinc</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-subtitle">'
        'Business Management Workspace'
        '</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    page = st.radio(
        "Navigation",
        [
            "Business Overview",
            "Lead Assessment",
            "Email Composer"
        ],
        key="navigation",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown(
        '<div class="sidebar-label">ACCOUNT</div>',
        unsafe_allow_html=True
    )

    st.caption("Leadinc Business Workspace")
    st.caption("Version 1.0")

    st.divider()

    st.markdown(
        '<div class="status-text">'
        'Business tools and services'
        '</div>',
        unsafe_allow_html=True
    )

# =========================================================
# 7. BUSINESS OVERVIEW
# =========================================================

if page == "Business Overview":

    st.markdown(
        '<div class="page-title">Business Overview</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-description">'
        'Manage business opportunities and communication '
        'from one central workspace.'
        '</div>',
        unsafe_allow_html=True
    )

    # Dashboard metrics

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Available Services",
            "02",
            help="Two business services are available."
        )

    with col2:
        st.metric(
            "Lead Assessment",
            "Available"
        )

    with col3:
        st.metric(
            "Email Composer",
            "Available"
        )

    st.write("")

    st.markdown(
        '<div class="section-title">Workspace Services</div>',
        unsafe_allow_html=True
    )

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.markdown("### Lead Assessment")

            st.write(
                "Evaluate business contacts, understand "
                "their relevance, identify opportunities "
                "and determine suitable next steps."
            )

            st.button(
                "Open Lead Assessment",
                key="open_lead",
                use_container_width=True,
                on_click=change_page,
                args=("Lead Assessment",)
            )

    with col2:

        with st.container(border=True):

            st.markdown("### Email Composer")

            st.write(
                "Prepare personalized business emails "
                "for introductions, meetings, partnerships "
                "and professional follow-ups."
            )

            st.button(
                "Open Email Composer",
                key="open_email",
                use_container_width=True,
                on_click=change_page,
                args=("Email Composer",)
            )

    st.write("")
    st.divider()

    st.markdown(
        '<div class="section-title">Getting Started</div>',
        unsafe_allow_html=True
    )

    st.write("1. Open Lead Assessment.")
    st.write("2. Enter the business contact information.")
    st.write("3. Review the lead score and opportunities.")
    st.write("4. Prepare a personalized business email.")
    st.write("5. Review and download your email draft.")

# =========================================================
# 8. LEAD ASSESSMENT
# =========================================================

elif page == "Lead Assessment":

    st.markdown(
        '<div class="page-title">Lead Assessment</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-description">'
        'Evaluate business contacts and identify potential '
        'business opportunities.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("lead_form"):

        st.markdown("### Contact Information")

        col1, col2 = st.columns(2)

        with col1:

            name = st.text_input(
                "Contact Name",
                placeholder="Enter contact name"
            )

            industry = st.text_input(
                "Industry",
                placeholder="e.g. Information Technology"
            )

        with col2:

            company = st.text_input(
                "Company Name",
                placeholder="Enter company name"
            )

            country = st.text_input(
                "Country",
                placeholder="Enter country"
            )

        submitted = st.form_submit_button(
            "Assess Business Lead",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not all([
            name.strip(),
            company.strip(),
            industry.strip(),
            country.strip()
        ]):

            st.warning(
                "Please complete all required fields."
            )

        else:

            payload = {
                "name": name.strip(),
                "company": company.strip(),
                "industry": industry.strip(),
                "country": country.strip()
            }

            with st.spinner(
                "Reviewing business information..."
            ):

                data, error = api_post(
                    "classify-lead",
                    payload
                )

            if error:

                st.error(error)

            else:

                result = data.get("analysis")

                if not isinstance(result, dict):
                    st.error("The backend returned an invalid assessment.")
                else:
                    st.session_state["lead_result"] = result
                    st.session_state["lead_contact"] = payload
                    st.success("Lead assessment completed.")

    # Assessment result

    result = st.session_state.get("lead_result")

    if result:

        st.divider()

        st.markdown("### Assessment Summary")

        col1, col2, col3 = st.columns(3)

        score = int(result.get("score", 0))
        score = max(0, min(100, score))

        with col1:
            st.metric(
                "Lead Score",
                f"{score}/100"
            )

        with col2:
            st.metric(
                "Lead Quality",
                result.get("quality", "Not available")
            )

        with col3:
            st.metric(
                "Business Relevance",
                result.get("relevance", "Not available")
            )

        st.progress(score / 100)

        contact = st.session_state.get("lead_contact")

        if contact:
            st.caption(
                f"Assessment for {contact['name']} | "
                f"{contact['company']}"
            )

        st.divider()

        st.markdown("### Assessment Details")

        st.write(
            result.get(
                "relevance_reason",
                "No relevance explanation available."
            )
        )

        col1, col2 = st.columns(2)

        with col1:

            with st.container(border=True):

                st.markdown("**Business Opportunities**")

                opportunities = result.get("opportunities", [])

                if opportunities:
                    for item in opportunities:
                        st.markdown(f"- {item}")
                else:
                    st.caption("No opportunities identified.")

        with col2:

            with st.container(border=True):

                st.markdown("**Positive Factors**")

                factors = result.get("positive_factors", [])

                if factors:
                    for item in factors:
                        st.markdown(f"- {item}")
                else:
                    st.caption("No positive factors identified.")

        with st.container(border=True):

            st.markdown("**Information to Verify**")

            unknown = result.get("unknown_factors", [])

            if unknown:
                for item in unknown:
                    st.markdown(f"- {item}")
            else:
                st.caption("No additional information listed.")

        st.markdown("### Recommended Next Step")

        st.info(
            result.get(
                "next_action",
                "No recommendation available."
            )
        )

        with st.expander("View Assessment Explanation"):

            st.write(
                result.get(
                    "reason",
                    "No explanation available."
                )
            )

        st.download_button(
            "Download Lead Assessment",
            data=str(result),
            file_name="lead_assessment.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.button(
            "Clear Assessment",
            key="clear_assessment",
            on_click=lambda: st.session_state.update({
                "lead_result": None,
                "lead_contact": None
            })
        )

# =========================================================
# 9. EMAIL COMPOSER
# =========================================================

elif page == "Email Composer":

    st.markdown(
        '<div class="page-title">Email Composer</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="page-description">'
        'Create professional and personalized business '
        'communication.'
        '</div>',
        unsafe_allow_html=True
    )

    with st.form("email_form"):

        st.markdown("### Recipient Information")

        col1, col2 = st.columns(2)

        with col1:

            recipient = st.text_input(
                "Recipient Name",
                placeholder="Enter recipient name"
            )

        with col2:

            company_name = st.text_input(
                "Company Name",
                placeholder="Enter company name"
            )

        sector = st.text_input(
            "Business Industry",
            placeholder="Enter industry"
        )

        purpose = st.text_area(
            "Purpose of Email",
            placeholder=(
                "Describe why you want to contact this person. "
                "For example: meeting request, partnership, "
                "business introduction or follow-up."
            ),
            height=140
        )

        submitted = st.form_submit_button(
            "Prepare Email",
            type="primary",
            use_container_width=True
        )

    if submitted:

        if not all([
            recipient.strip(),
            company_name.strip(),
            sector.strip(),
            purpose.strip()
        ]):

            st.warning(
                "Please complete all required fields."
            )

        else:

            payload = {
                "name": recipient.strip(),
                "company": company_name.strip(),
                "industry": sector.strip(),
                "purpose": purpose.strip()
            }

            with st.spinner(
                "Preparing your business email..."
            ):

                data, error = api_post(
                    "generate-email",
                    payload
                )

            if error:

                st.error(error)

            else:

                email = data.get("email", "")

                if not isinstance(email, str) or not email.strip():

                    st.error(
                        "No email content was returned."
                    )

                else:

                    st.session_state["generated_email"] = email
                    st.session_state["email_editor"] = email

                    st.success(
                        "Email prepared successfully."
                    )

    # Email editor

    if st.session_state["generated_email"]:

        st.divider()

        st.markdown("### Email Draft")

        edited_email = st.text_area(
            "Review and edit your email",
            height=320,
            key="email_editor"
        )

        st.download_button(
            "Download Email Draft",
            data=edited_email,
            file_name="business_email.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.caption(
            "Review the recipient, company details and content "
            "before sending the email."
        )

# =========================================================
# 10. FOOTER
# =========================================================

st.markdown(
    """
    <div class="footer">
        Leadinc Business Workspace · Version 1.0
    </div>
    """,
    unsafe_allow_html=True
)