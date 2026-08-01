import streamlit as st
import os
from dotenv import load_dotenv
from groq import Groq
from fpdf import FPDF
from fpdf import FPDF

class PDF(FPDF):
    def header(self):
        self.set_font('Arial', 'B', 15)
        self.cell(0, 10, 'NEXUS UNIVERSITY STUDENT HANDBOOK', 0, 1, 'C')
        self.ln(10)

pdf = PDF()
pdf.add_page()
pdf.set_font("Arial", size=11)

content = """
1. ATTENDANCE POLICY (Minimum Requirement)
- Every student must maintain a minimum of 75% attendance in each subject.
- A relaxation of up to 10% (i.e., 65% minimum) may be granted on medical grounds.
- Unauthorized absence for more than 15 consecutive days will result in removal from rolls.

2. SCHOLARSHIP SCHEMES
- Academic Excellence Scholarship: SGPA of 9.5 or above gets a 50% tuition fee waiver.
- Merit-cum-Means Scholarship: Family income less than INR 3,00,000 gets up to 100% waiver.
- Sports Quota Scholarship: State or National level players get a flat 30% discount.

3. GRADING SYSTEM AND CGPA CALCULATION
- Outstanding (O): 10 Points, Excellent (A+): 9 Points, Very Good (A): 8 Points.
- Cumulative Grade Point Average (CGPA) is calculated at the end of every academic year.

4. CAMPUS CODE OF CONDUCT
- Ragging is strictly prohibited. Violators face immediate suspension and legal action.
- Carrying a valid Student Identity Card (ID) is mandatory at all times.
- The campus is a plastic-free zone. Littering attracts a fine of INR 500.

5. CONTACT & STUDENT SUPPORT
- Academic Queries: academic.support@nexusuniv.edu
- Fee and Financial Aid: accounts@nexusuniv.edu
- Helpline Number: +91-11-23456789 (9 AM to 5 PM, Mon-Fri)
"""

for line in content.split('\n'):
    pdf.cell(0, 8, line, 0, 1)

pdf.output("University_Handbook.pdf")
print("PDF successfully created as 'University_Handbook.pdf'!")

# Load environment variables from .env file
load_dotenv()

# Fetch Groq API Key from environment
GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize Groq Client
try:
    if GROQ_API_KEY:
        client = Groq(api_key=GROQ_API_KEY)
    else:
        st.error("Error: GROQ_API_KEY is missing from the .env file! Please check.")
except Exception as e:
    st.error(f"Initialization Error: {e}")

# Page configuration
st.set_page_config(page_title="CampusAI - Intelligent Student Support System", page_icon="🎓")
st.title("🎓 CampusAI")
st.subheader("Your Intelligent Student Support System")
st.write("👋 Welcome! I'm CampusAI, your AI-powered campus assistant. I can help you with academic questions, course information, attendance, exams, timetables, college policies, and much more.")
# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display previous chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Handle user input
if prompt := st.chat_input("Ask your question here..."):
    with st.chat_message("user"):
        st.markdown(prompt)
    st.session_state.messages.append({"role": "user", "content": prompt})

    try:
        # Using Llama 3.3 70B via Groq
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are CampusAI, an intelligent AI Student Support Assistant for a university. "
     "You help students with course information, timetables, attendance, exam schedules, leave procedures, admissions, scholarships, college rules, and general academic questions. "
"Always provide accurate, friendly, and easy-to-understand answers in a professional manner. "
"If you don't know the answer, politely ask the student to contact the appropriate college department."
                    ),
                },
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        
        response_text = chat_completion.choices[0].message.content
        
        # Display assistant response in chat
        with st.chat_message("assistant"):
            st.markdown(response_text)
        st.session_state.messages.append({"role": "assistant", "content": response_text})
        
    except Exception as e:
        st.error(f"An error occurred: {e}")

        