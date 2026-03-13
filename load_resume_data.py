import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'portfolio_site.settings')
django.setup()

from portfolio.models import Profile, Education, SkillCategory, Project, Experience

def load_data():
    Profile.objects.all().delete()
    Education.objects.all().delete()
    SkillCategory.objects.all().delete()
    Project.objects.all().delete()
    Experience.objects.all().delete()

    Profile.objects.create(
        name="Nandish Kumar",
        location="Mysuru, India",
        phone="+91-9036960724",
        email="nandishkumar01122005@gmail.com",
        summary="Energetic BE undergraduate student in Information Science Engineering with a solid foundation in programming and web development. Passionate about continuous learning and applying skills in impactful projects. Proven ability to work collaboratively and deliver results on time through effective problem-solving and initiative.",
        linkedin="https://www.linkedin.com/in/nandish-kumar-43b27829b?utm_source=share&utm_campaign=share_via&utm_content=profile&utm_medium=android_app",  
        github="https://github.com/NandishKumar2005"  
    )

    Education.objects.create(
        degree="BE Information Science and Engineering",
        institution="The National Institute Of Engineering, Mysuru",
        date_range="Aug 2027",
        score="CGPA: 8.0",
        order=1
    )
    Education.objects.create(
        degree="Higher Secondary Education (2 PUC) - PCMB",
        institution="Sri Sai Angels PU College, Chikkamagaluru",
        date_range="Mar 2023",
        score="Percentage: 95%",
        order=2
    )
    Education.objects.create(
        degree="SSLC (10th Grade)",
        institution="Vasavi Vidyalaya School, Chikkamagaluru",
        date_range="July 2021",
        score="Percentage: 99.68%",
        order=3
    )

    SkillCategory.objects.create(
        name="Programming Languages",
        skills="C, Python, Java(OOP)",
        order=1
    )
    SkillCategory.objects.create(
        name="Database",
        skills="SQL, NOSQL(MONGO DB)",
        order=2
    )
    SkillCategory.objects.create(
        name="Full Stack",
        skills="HTML, CSS, Javascript, MERN(Mongodb, Expressjs, Reactjs, Nodejs), Django",
        order=3
    )
    SkillCategory.objects.create(
        name="Tools & IDEs",
        skills="VS Code, IntelliJ IDEA, MySQL, Postman API, Version Control with Git/Github, Linux",
        order=4
    )

    Project.objects.create(
        name="Currency Converter",
        tagline="Real-Time currency conversion of different countries",
        description="Developed a responsive web application to convert currencies between different countries using real time exchange APIs.\nImplemented dynamic UI with HTML,CSS for a clean user friendly interface.\nIntegrated Javascript logic(fetch/async-await), DOM manipulation and API Integration.",
        date="Aug 2024",
        order=1
    )
    Project.objects.create(
        name="Pocket Money Manager",
        tagline="A Full-Stack solution for smarter budgeting & finance",
        description="Designed and developed a full stack web application using MERN stack(Mongodb, Expressjs,Reactjs, Nodejs) to help users track pocket money, manage expenses and visualize expense patterns.\nImplemented a intelligent 'Spending Bot' feature that helps to navigate through the dashboard, analyzes the spending patterns of users and provides the better financial management suggestion.\nIntegrated secure authentication and responsive UI, strengthening skills in API development and database schema.",
        date="Aug 2024",
        order=2
    )

    Experience.objects.create(
        title="Web Development Internship",
        company="My Job Grow in collab with Techfest, IIT Bombay",
        date_range="Mar 2025",
        description="Completed Web Development Internship (Virtual)",
        link="",
        order=1
    )
    Experience.objects.create(
        title="Micro-internship",
        company="Deloitte",
        date_range="Jan 2025 - Jan 2026",
        description="Cyber security, Technology(Coding, Development) & Data Analytics(Data Analysis. Forensic technology)-Virtual",
        link="",
        order=2
    )

if __name__ == '__main__':
    load_data()
    print("Database populated successfully.")
