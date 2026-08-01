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