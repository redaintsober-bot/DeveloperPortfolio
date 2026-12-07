from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, HRFlowable,
    KeepTogether
)

OUTPUT = "Portfolio/resume.pdf"

doc = SimpleDocTemplate(
    OUTPUT,
    pagesize=A4,
    rightMargin=18*mm,
    leftMargin=18*mm,
    topMargin=15*mm,
    bottomMargin=15*mm
)

navy = colors.HexColor("#17243A")
accent = colors.HexColor("#A3B86C")
muted = colors.HexColor("#586477")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="Name", parent=styles["Title"], fontName="Helvetica-Bold",
    fontSize=25, leading=29, textColor=navy, alignment=TA_LEFT,
    spaceAfter=3
))
styles.add(ParagraphStyle(
    name="Role", parent=styles["Normal"], fontSize=10,
    leading=14, textColor=accent, spaceAfter=5
))
styles.add(ParagraphStyle(
    name="Contact", parent=styles["Normal"], fontSize=8.5,
    leading=12, textColor=muted, spaceAfter=8
))
styles.add(ParagraphStyle(
    name="Section", parent=styles["Heading2"], fontName="Helvetica-Bold",
    fontSize=11, leading=14, textColor=navy, spaceBefore=8,
    spaceAfter=4
))
styles.add(ParagraphStyle(
    name="BodyCustom", parent=styles["BodyText"], fontSize=8.6,
    leading=12, textColor=colors.HexColor("#263244"), spaceAfter=3
))
styles.add(ParagraphStyle(
    name="Project", parent=styles["BodyText"], fontName="Helvetica-Bold",
    fontSize=9, leading=12, textColor=navy, spaceBefore=4, spaceAfter=2
))
styles.add(ParagraphStyle(
    name="BulletCustom", parent=styles["BodyText"], fontSize=8.3,
    leading=11, leftIndent=10, firstLineIndent=-7,
    textColor=colors.HexColor("#263244"), spaceAfter=1
))

story = []

def section(title):
    story.append(Paragraph(title.upper(), styles["Section"]))
    story.append(HRFlowable(width="100%", thickness=0.7, color=accent))
    story.append(Spacer(1, 3))

def para(text, style="BodyCustom"):
    story.append(Paragraph(text, styles[style]))

def bullet(text):
    para("&#8226;&nbsp; " + text, "BulletCustom")

para("VEDANSH KAUSHIK", "Name")
para("Robotics &amp; AI Undergraduate | Technology Enthusiast | Independent Builder", "Role")
para(
    "Delhi, India &nbsp; | &nbsp; +91 8527165455 &nbsp; | &nbsp; "
    '<link href="mailto:redaintsober@gmail.com" color="#586477">redaintsober@gmail.com</link><br/>'
    '<link href="https://github.com/redaintsober-bot" color="#586477">GitHub</link>'
    ' &nbsp; | &nbsp; '
    '<link href="https://www.linkedin.com/in/red-undefined-21551b425/" color="#586477">LinkedIn</link>',
    "Contact"
)

section("Profile")
para(
    "An inquisitive first-year Computer Science undergraduate specialising in "
    "Robotics and Artificial Intelligence, driven by a fascination with how "
    "technology works and what it can become. Interested in the intersection "
    "of software, electronics, robotics and creative thinking — from connected "
    "hardware systems and Linux to a physical Raspberry Pi cyberdeck with "
    "offline access to knowledge. Also interested in storytelling, filmmaking, "
    "sketching, debating and unconventional ideas."
)

section("Education")
para("<b>B.Tech — Computer Science &amp; Engineering (Robotics &amp; AI)</b><br/>"
     "K.R. Mangalam University | 2026 – Present")
para("<b>Class XII — PCMB</b><br/>National Institute of Open Schooling (NIOS) | 70%")

section("Selected Projects")

projects = [
    ("Offline Raspberry Pi Cyberdeck — Personal Hardware Project", [
        "Built a portable computing device using a Raspberry Pi 4.",
        "Repurposed an old Android display, integrated a wireless keyboard and set up an offline Wikipedia library."
    ]),
    ("SmartGuard — Wi-Fi-Based Smart Safety System", [
        "Developed a sensor-based room monitoring and hazard-alert system using ESP32.",
        "Integrated motion, flame, gas/smoke and environmental sensors, buzzer alerts and a Wi-Fi monitoring dashboard."
    ]),
    ("Emergency Alert System — Offline Wired Prototype", [
        "Built an Arduino Uno-based emergency alert system with a 4×4 keypad and buzzer.",
        "Designed for standalone operation without requiring Wi-Fi."
    ]),
    ("Ultrasonic Radar System — ECE Project", [
        "Explored object detection and distance measurement using an HC-SR04 ultrasonic sensor.",
        "Designed a servo-based scanning mechanism for radar-style object visualisation."
    ]),
    ("Custom Linux-Based Operating System Environment", [
        "Experimented with Linux customisation, system configuration and personal computing workflows."
    ]),
    ("Independent Product Concepts", [
        "Explore original hardware and technology product concepts focused on practical engineering and real-world problem-solving."
    ])
]

for name, points in projects:
    block = [Paragraph(name, styles["Project"])]
    for point in points:
        block.append(Paragraph("&#8226;&nbsp; " + point, styles["BulletCustom"]))
    story.append(KeepTogether(block))

section("Technical Skills")
para("<b>Programming:</b> Python, C, C++")
para("<b>Operating Systems &amp; Tools:</b> Linux, Git, GitHub, Bash, Docker")
para("<b>Hardware &amp; Embedded Systems:</b> Arduino, ESP32, Raspberry Pi, sensors, microcontrollers")
para("<b>Development:</b> HTML, CSS, JavaScript, APIs, JSON")
para("<b>Other:</b> Hardware prototyping, basic networking")

section("Workshops &amp; Exposure")
bullet("Drone Technology Workshop — September 2026")
bullet("Startup Workshop — October 2026")

section("Achievements &amp; Extracurricular Activities")
bullet("Participated in interstate swimming competitions.")
bullet("Participated in interstate debate competitions.")
bullet("Interested in sketching, creative writing, storytelling and short-film concepts.")

section("Areas of Interest")
para("Robotics · Artificial Intelligence · Aerospace · Drone Technology · Defence Technology · "
     "Software Development · Embedded Systems · Product Innovation · Filmmaking · Storytelling")

doc.build(story)
print(f"Resume created: {OUTPUT}")
