import streamlit as st
import google.generativeai as genai
import os
from dotenv import load_dotenv

st.set_page_config(page_title="Sivaneshwaran D R - AI Engineer", layout="wide")

# Load environment variables from .env file
load_dotenv()

# Initialize Gemini client
api_key = os.getenv("GEMINI_API_KEY")
if api_key:
    genai.configure(api_key=api_key)
else:
    st.error("⚠️ GEMINI_API_KEY not found. Please add it to your .env file.")

# Resume data
RESUME_DATA = {
    "name": "Sivaneshwaran D R",
    "title": "AI Engineer — LLM Applications — AI Agents",
    "contact": {
        "phone": "+91 7826954190",
        "email": "sivaneshwarandr@gmail.com",
        "linkedin": "linkedin.com/in/sivaneshwaran-d-r-8a4b23209",
        "github": "github.com/sivanesh63"
    },
    "summary": "AI Engineer experienced in building LLM-powered AI agents, conversational AI systems, and RAG-based knowledge platforms. Skilled in developing scalable AI applications using Python, LangChain, LangGraph, and Model Context Protocol (MCP). Built production AI systems including multilingual voice agents, contextual email automation, and reusable chatbot widgets integrated with Pinecone vector databases and deployed on VM infrastructure.",
    "skills": {
        "Programming": "Python, SQL",
        "Generative AI": "LLMs, RAG, Prompt Engineering, Conversational AI, AI Agents",
        "Frameworks": "LangChain, LangGraph, Model Context Protocol (MCP)",
        "Vector Databases": "Pinecone, ChromaDB",
        "AI Systems": "Voice Agents, Chatbots, Knowledge Base Systems",
        "Backend": "REST APIs, Webhooks, API Integration",
        "Deployment": "Linux VM, AWS EC2, Nginx Reverse Proxy",
        "Tools": "Git, VS Code, Jupyter Notebook, Streamlit, Postman"
    },
    "experience": [
        {
            "title": "AI Engineer",
            "company": "Glasscase.ai",
            "duration": "Nov 2025 – Present",
            "highlights": [
                "Developed and deployed LLM-powered AI agents automating background verification workflows.",
                "Built and deployed MCP-based AI agents on Linux virtual machines, enabling modular tool-based AI systems.",
                "Expanded the voice AI agent from English-only to multilingual Indian language support, increasing successful interaction rates by 60%.",
                "Implemented threaded email conversation architecture, enabling LLMs to maintain context across replies and improving automation efficiency by 40%.",
                "Developed a reusable AI chatbot widget embeddable in webpages using a lightweight script.",
                "Implemented Retrieval-Augmented Generation (RAG) using Pinecone vector database for knowledge-base driven chatbot responses.",
                "Configured Nginx reverse proxy and REST APIs to deploy AI services on VM infrastructure."
            ]
        },
        {
            "title": "GenAI Developer Trainee",
            "company": "Revature",
            "duration": "Jul 2025 – Sept 2025",
            "highlights": [
                "Completed intensive training focused on Generative AI and Big Data systems.",
                "Built multi-agent AI workflows using LangChain, LangGraph, and LangSmith.",
                "Integrated LLMs with external APIs and tools to develop intelligent AI applications.",
                "Gained exposure to Big Data technologies including BigQuery, Data Warehousing, Data Lakes, and Dimensional Modeling."
            ]
        }
    ],
    "projects": [
        {
            "title": "GenAI Resume Builder with Intelligent Job Matching",
            "highlights": [
                "Developed a GenAI-based web application for resume parsing and job recommendation.",
                "Implemented multi-agent orchestration using LangChain and LangGraph.",
                "Used vector embeddings (ChromaDB) to improve candidate-job matching accuracy.",
                "Built an interactive Streamlit interface for real-time workflow visualization."
            ]
        },
        {
            "title": "Driver Drowsiness Detection (1st Prize – SMVEC Science Expo)",
            "highlights": [
                "Built a machine learning system using OpenCV and Dlib to detect driver fatigue.",
                "Implemented eye-blink detection algorithms to identify drowsiness.",
                "Developed audio alert mechanisms to prevent accidents."
            ]
        },
        {
            "title": "Temperature Detection Door Handle (Shortlisted – IEEE CONNECT 2022)",
            "highlights": [
                "Built an IoT-based temperature detection system using Arduino Uno Rev3.",
                "Integrated temperature sensors to detect abnormal body temperature.",
                "Displayed real-time temperature readings using LCD modules."
            ]
        },
        {
            "title": "Environmental Impact Analysis (MCA Final Year Project)",
            "highlights": [
                "Developed predictive models using SVM, KNN, and ANN.",
                "Performed preprocessing including missing value handling and normalization.",
                "Integrated live environmental data (temperature, humidity, wind speed, AQI) for real-time prediction."
            ]
        }
    ],
    "education": [
        {
            "degree": "Master of Computer Applications (MCA)",
            "school": "SRM Arts and Science College",
            "year": "2023 – 2025",
            "cgpa": "8.5"
        },
        {
            "degree": "Bachelor of Computer Applications (BCA)",
            "school": "Sri Manakula Vinayagar Engineering College",
            "year": "2020 – 2023",
            "cgpa": "8.3"
        },
        {
            "degree": "HSC (Computer Science)",
            "school": "E.S. Matric Hr. Sec. School",
            "year": "2019 – 2020",
            "percentage": "74%"
        },
        {
            "degree": "SSLC",
            "school": "E.S. Matric Hr. Sec. School",
            "year": "2017 – 2018",
            "percentage": "79%"
        }
    ],
    "certifications": [
        "OWASP Top 10 for LLM & GenAI Security",
        "OWASP Top 10 Security Threats (SKF100)",
        "Python Basics for Data Science",
        "Blockchain: Understanding Its Uses and Implications (LFS170x)"
    ],
    "languages": [
        {"lang": "Tamil", "level": "Native"},
        {"lang": "English", "level": "Fluent"}
    ]
}

# Sidebar navigation
with st.sidebar:
    st.title("Navigation")
    page = st.radio(
        "Select Section:",
        ["Profile", "Experience", "Projects", "Education", "Ask AI Assistant"]
    )

# Header
col1, col2 = st.columns([3, 1])
with col1:
    st.title(RESUME_DATA["name"])
    st.markdown(f"### {RESUME_DATA['title']}")
with col2:
    st.markdown("### Contact")
    st.markdown(f"📧 {RESUME_DATA['contact']['email']}")
    st.markdown(f"📱 {RESUME_DATA['contact']['phone']}")
    st.markdown(f"🔗 [LinkedIn](https://{RESUME_DATA['contact']['linkedin']})")
    st.markdown(f"🐙 [GitHub](https://{RESUME_DATA['contact']['github']})")

st.divider()

# Page: Profile
if page == "Profile":
    st.header("Professional Summary")
    st.write(RESUME_DATA["summary"])

    st.header("Technical Skills")
    cols = st.columns(2)
    for idx, (category, skills) in enumerate(RESUME_DATA["skills"].items()):
        with cols[idx % 2]:
            st.markdown(f"**{category}**")
            st.markdown(skills)

    st.header("Languages")
    for lang_info in RESUME_DATA["languages"]:
        st.markdown(f"- **{lang_info['lang']}** – {lang_info['level']}")

# Page: Experience
elif page == "Experience":
    st.header("Experience")
    for exp in RESUME_DATA["experience"]:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"### {exp['title']}")
                st.markdown(f"**{exp['company']}**")
            with col2:
                st.caption(exp['duration'])

            for highlight in exp['highlights']:
                st.markdown(f"• {highlight}")

# Page: Projects
elif page == "Projects":
    st.header("Projects")
    for project in RESUME_DATA["projects"]:
        with st.container(border=True):
            st.markdown(f"### {project['title']}")
            for highlight in project['highlights']:
                st.markdown(f"• {highlight}")

# Page: Education
elif page == "Education":
    st.header("Education")
    for edu in RESUME_DATA["education"]:
        with st.container(border=True):
            col1, col2 = st.columns([3, 1])
            with col1:
                st.markdown(f"### {edu['degree']}")
                st.markdown(f"{edu['school']}")
            with col2:
                st.caption(edu['year'])
                if 'cgpa' in edu:
                    st.caption(f"CGPA: {edu['cgpa']}")
                elif 'percentage' in edu:
                    st.caption(f"{edu['percentage']}")

    st.header("Certifications")
    for cert in RESUME_DATA["certifications"]:
        st.markdown(f"✓ {cert}")

# Page: AI Assistant
elif page == "Ask AI Assistant":
    st.header("💬 Ask AI Assistant")
    st.markdown("Ask questions about my background, skills, projects, or experience. Get tailored insights powered by AI!")

    # Initialize session state for conversation
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # System prompt with resume context
    system_prompt = f"""You are an AI assistant representing Sivaneshwaran D R, an AI Engineer specializing in LLM applications and AI agents.

Here's the resume information:
{str(RESUME_DATA)}

Answer questions about the person's background, skills, projects, and experience. Be helpful, professional, and provide specific examples from the resume when relevant.

If asked to generate cover letters, tailor them to the user's request while highlighting relevant experience and skills.

Be conversational and helpful."""

    # Display conversation history
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # User input
    user_input = st.chat_input("Ask me anything about my background, skills, or projects...")

    if user_input:
        # Add user message to history
        st.session_state.messages.append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.markdown(user_input)

        # Get AI response
        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                try:
                    model = genai.GenerativeModel(
                        model_name="gemini-2.5-flash",
                        system_instruction=system_prompt
                    )
                    response = model.generate_content(user_input)
                    assistant_message = response.text
                    st.markdown(assistant_message)

                    # Add assistant response to history
                    st.session_state.messages.append({"role": "assistant", "content": assistant_message})
                except Exception as e:
                    st.error(f"Error: {str(e)}")
                    st.info("Make sure you have set the GEMINI_API_KEY in your .env file.")
