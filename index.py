# input () A Fuction that prompts the user to enter data 
#   returns the entered data as string

#name = input("what is your name?")
#age = input("how old are your?")

# import turtle

# t=turtle.Turtle()
# t.speed(0)
# turtle.bgcolor("black")

# colors =("red","yellow","blue","green","orange","purple")

# for i in range(360):
#     t.color(colors[i % 6])

#     t.forward(i * 1.5)
#     t.left(59)
#     t.width(i / 100 + 1)

# Finish drawing and enter the turtle main loop.
# turtle.done()



# portfolio_app.py
import json
import os
import webbrowser
import http.server
import socketserver
import threading
import time
from pathlib import Path

# ==================== DATA MANAGEMENT ====================
DATA_FILE = 'portfolio_data.json'

DEFAULT_DATA = {
    'skills': [
        {'name': 'HTML', 'img': '/images/HTML.png', 'desc': 'Semantic, accessibility, SEO'},
        {'name': 'CSS', 'img': '/images/CSS.png', 'desc': 'Flex, Grid, animations'},
        {'name': 'JavaScript', 'img': '/images/JavaScript-logo.png', 'desc': 'ES6+, DOM, async'},
        {'name': 'Node.js', 'img': '/images/nodejs.png', 'desc': 'Express, APIs'},
        {'name': 'React', 'img': '/images/React.avif', 'desc': 'Hooks, components'},
        {'name': 'MongoDB', 'img': '/images/Mongodb.jpg', 'desc': 'NoSQL, Mongoose'},
        {'name': 'Python', 'img': '/images/python.png', 'desc': 'Data, scripting'},
        {'name': 'Git/GitHub', 'img': '/images/Git.png', 'desc': 'Version control'}
    ],
    'projects': [
        {'title': 'Health Data Dashboard', 'img': '/images/kpi_dashboard_main.png', 'desc': 'Python, Plotly, interactive health stats.'},
        {'title': 'Personal Portfolio', 'img': '/images/personalp.jpg', 'desc': 'Responsive with Tailwind + JS.'},
        {'title': 'BMI Calculator', 'img': '/images/BMI-Chart.webp', 'desc': 'BMI & health tips tool.'}
    ],
    'services': [
        {'title': 'Web Development', 'img': '/images/web.jpg', 'desc': 'Custom responsive websites.'},
        {'title': 'Mobile Apps', 'img': '/images/moble.jpg', 'desc': 'React Native, cross‑platform.'},
        {'title': 'Health Education', 'img': '/images/health.webp', 'desc': 'Community outreach & materials.'},
        {'title': 'Database Design', 'img': '/images/database.jpg', 'desc': 'MongoDB, SQL structuring.'}
    ],
    'blogs': [
        {'title': 'Web Dev essentials', 'img': '/images/blog.jpeg', 'desc': 'HTML, CSS, JS full‑stack ideas.'},
        {'title': 'Health & Wellness', 'img': '/images/blog2.jpg', 'desc': 'Mental wellness, community stories.'},
        {'title': 'Tech for Health', 'img': '/images/blog3.jpeg', 'desc': 'Digital tools for healthcare.'}
    ]
}

def load_data():
    """Load data from JSON file or return default data"""
    if os.path.exists(DATA_FILE):
        try:
            with open(DATA_FILE, 'r') as f:
                return json.load(f)
        except:
            return DEFAULT_DATA.copy()
    return DEFAULT_DATA.copy()

def save_data(data):
    """Save data to JSON file"""
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=2)

# ==================== HTML GENERATION ====================
def generate_html():
    """Generate the complete HTML file with current data"""
    data = load_data()
    
    # Convert data to JSON strings for JavaScript
    skills_json = json.dumps(data['skills'])
    projects_json = json.dumps(data['projects'])
    services_json = json.dumps(data['services'])
    blogs_json = json.dumps(data['blogs'])
    
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Omer Abdulshafi · Portfolio (Canva style)</title>
    <!-- Tailwind CSS -->
    <script src="https://cdn.tailwindcss.com"></script>
    <!-- Font Awesome -->
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css">
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{ font-family: 'Inter', system-ui, sans-serif; background: #faf7f2; }}

        .typed-text {{
            font-size: 2.5rem;
            font-weight: 500;
            border-right: 3px solid #fffcf5;
            display: inline-block;
            white-space: nowrap;
            overflow: hidden;
            color: #3e2c1b;
        }}

        #menu-toggle {{ display: none; }}
        .menu-btn {{ display: none; cursor: pointer; font-size: 1.8em; }}
        @media (max-width: 992px) {{
            .navbarl {{ display: none !important; flex-direction: column; width: 100%; text-align: center; background-color: #2c1e12; position: absolute; top: 65px; left: 0; padding-bottom: 10px; box-shadow: 0 5px 10px rgba(0,0,0,0.2); }}
            .navbarl li {{ width: 100%; border-bottom: 1px solid rgba(255,255,255,0.1); }}
            .menu-btn {{ display: block; color: #fae1c3; }}
            #menu-toggle:checked ~ .navbarl {{ display: flex !important; }}
        }}

        .uniform-card {{
            background: #fffcf5;
            border-radius: 32px;
            overflow: hidden;
            box-shadow: 0 20px 35px -8px rgba(107, 70, 43, 0.15), 0 0 0 1px rgba(255, 245, 235, 0.6) inset;
            transition: all 0.25s ease;
            width: 300px;
            margin: 0.75rem;
            display: flex;
            flex-direction: column;
            border: 1px solid #edd6bc;
        }}
        .uniform-card:hover {{
            transform: translateY(-6px);
            box-shadow: 0 28px 40px -12px #9b7b5e;
        }}
        .uniform-card .card-img {{
            width: 100%;
            height: 180px;
            object-fit: cover;
            border-bottom: 3px solid #dbb48b;
        }}
        .uniform-card .card-content {{
            padding: 1.8rem 1.5rem 1.8rem;
            background: #fffcf5;
        }}
        .uniform-card h3 {{
            color: #7b4f2e;
            font-size: 1.5rem;
            font-weight: 600;
            letter-spacing: -0.02em;
            margin-bottom: 0.4rem;
            font-family: 'Playfair Display', serif;
        }}
        .uniform-card p {{
            color: #5f4e3c;
            font-size: 0.95rem;
            line-height: 1.5;
            font-weight: 400;
        }}
        
        .skill-icon-area {{
            height: 180px;
            background: linear-gradient(145deg, #f7ede1, #fae7d4);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 5.2rem;
            color: #b86b3f;
            border-bottom: 3px solid #e7cbb0;
        }}
        .skill-icon-area img {{
            width: 100%;
            height: 100%;
            object-fit: cover;
        }}

        .section-title {{
            font-size: 3rem;
            font-weight: 600;
            color: #3e2c1b;
            margin-bottom: 2rem;
            text-align: center;
            font-family: 'Playfair Display', serif;
        }}
        .section-title span {{
            color: #b86b3f;
            border-bottom: 3px double #dbb48b;
            padding-bottom: 0.2rem;
        }}

        .dashboard-mode .public-view {{ opacity: 0.3; pointer-events: none; }}
        .dashboard-panel {{
            position: fixed; top: 5%; left: 5%; right: 5%; bottom: 5%;
            background: #fff9ef; border-radius: 2.5rem; box-shadow: 0 30px 60px rgba(96, 60, 30, 0.25);
            z-index: 1000; overflow-y: auto; padding: 2rem;
            display: none;
            border: 1px solid #ebc9a8;
        }}
        .dashboard-mode .dashboard-panel {{ display: block; }}

        .dash-item {{ background: #f5e7d9; border-radius: 40px; padding: 0.8rem 1.5rem; margin-bottom: 0.75rem; display: flex; justify-content: space-between; align-items: center; border: 1px solid #ddb58c; }}
        .dash-item-actions button {{ background: none; border: none; margin: 0 0.25rem; cursor: pointer; color: #7b4f2e; }}
        .dash-item-actions button:hover {{ color: #a1431b; }}
        .add-btn {{ background: #b86b3f; color: white; border: none; padding: 0.5rem 1.5rem; border-radius: 40px; font-weight: 500; cursor: pointer; margin-top: 0.5rem; }}
        .add-btn:hover {{ background: #8f4f2c; }}

        .navigation {{ background: #2c1e12; color: #fae1c3; }}
        .logo a {{ color: #f3c7a5; font-weight: 600; }}

        .social-hover:hover {{ color: #b86b3f !important; transform: scale(1.1); }}

        footer a {{ color: #f3c7a5; }}
        footer a:hover {{ color: #f5d5b0; }}

        input, textarea {{ border: 1px solid #e0cbb6; background: #fffcf5; border-radius: 30px; padding: 0.6rem 1.2rem; }}
    </style>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
</head>
<body id="app-body">
    <button id="dashboardToggle" class="fixed bottom-6 right-6 z-50 bg-[#b86b3f] text-white px-5 py-3 rounded-full shadow-lg hover:bg-[#8f4f2c] transition flex items-center gap-2">
        <i class="fa-solid fa-sliders"></i> Dashboard
    </button>

    <div id="dashboardPanel" class="dashboard-panel">
        <div class="flex justify-between items-center mb-6">
            <h2 class="text-3xl font-bold flex items-center gap-3" style="color:#3e2c1b"><i class="fa-solid fa-pen-ruler text-[#b86b3f]"></i> Manage Cards</h2>
            <button id="closeDashboard" class="text-4xl text-[#7b4f2e] hover:text-black">&times;</button>
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-8">
            <div class="bg-[#f4e4d3] p-5 rounded-3xl border border-[#dbb48b]">
                <h3 class="text-xl font-semibold mb-3" style="color:#5f3e28"><i class="fa-solid fa-code text-[#b86b3f] mr-2"></i>Skills</h3>
                <div id="skillsList" class="space-y-2"></div>
                <div class="flex gap-2 mt-3">
                    <input id="newSkillName" type="text" placeholder="Skill name" class="border p-2 rounded-full flex-1">
                    <input id="newSkillImg" type="text" placeholder="Image path" class="border p-2 rounded-full w-28" value="/images/JavaScript-logo.png">
                    <input id="newSkillDesc" type="text" placeholder="Description" class="border p-2 rounded-full flex-1">
                    <button id="addSkillBtn" class="add-btn">Add</button>
                </div>
            </div>
            
            <div class="bg-[#f4e4d3] p-5 rounded-3xl border border-[#dbb48b]">
                <h3 class="text-xl font-semibold mb-3" style="color:#5f3e28"><i class="fa-solid fa-diagram-project text-[#b86b3f] mr-2"></i>Projects</h3>
                <div id="projectsList" class="space-y-2"></div>
                <div class="flex gap-2 mt-3 flex-wrap">
                    <input id="newProjectName" type="text" placeholder="Title" class="border p-2 rounded-full flex-1">
                    <input id="newProjectImg" type="text" placeholder="img.jpg" class="border p-2 rounded-full w-20" value="/images/project.jpg">
                    <input id="newProjectDesc" type="text" placeholder="Desc" class="border p-2 rounded-full flex-1">
                    <button id="addProjectBtn" class="add-btn">Add</button>
                </div>
            </div>
            
            <div class="bg-[#f4e4d3] p-5 rounded-3xl border border-[#dbb48b]">
                <h3 class="text-xl font-semibold mb-3" style="color:#5f3e28"><i class="fa-solid fa-briefcase text-[#b86b3f] mr-2"></i>Services</h3>
                <div id="servicesList" class="space-y-2"></div>
                <div class="flex gap-2 mt-3 flex-wrap">
                    <input id="newServiceTitle" type="text" placeholder="Service" class="border p-2 rounded-full flex-1">
                    <input id="newServiceImg" type="text" placeholder="Image path" class="border p-2 rounded-full w-28" value="/images/web.jpg">
                    <input id="newServiceDesc" type="text" placeholder="Description" class="border p-2 rounded-full flex-1">
                    <button id="addServiceBtn" class="add-btn">Add</button>
                </div>
            </div>
            
            <div class="bg-[#f4e4d3] p-5 rounded-3xl border border-[#dbb48b]">
                <h3 class="text-xl font-semibold mb-3" style="color:#5f3e28"><i class="fa-solid fa-blog text-[#b86b3f] mr-2"></i>Blogs</h3>
                <div id="blogsList" class="space-y-2"></div>
                <div class="flex gap-2 mt-3 flex-wrap">
                    <input id="newBlogTitle" type="text" placeholder="Blog title" class="border p-2 rounded-full flex-1">
                    <input id="newBlogImg" type="text" placeholder="img.jpg" class="border p-2 rounded-full w-20" value="/images/blog.jpeg">
                    <input id="newBlogDesc" type="text" placeholder="Description" class="border p-2 rounded-full flex-1">
                    <button id="addBlogBtn" class="add-btn">Add</button>
                </div>
            </div>
        </div>
    </div>

    <div class="public-view" id="publicView">
        <div class="navigation flex justify-between items-center px-8 py-4 sticky top-0 z-40">
            <div class="logo"><a href="#home" class="text-[#f3c7a5] text-2xl font-bold">Omer</a></div>
            <input type="checkbox" id="menu-toggle">
            <label for="menu-toggle" class="menu-btn text-[#fae1c3]">☰</label>
            <ul class="navbarl flex list-none m-0">
                <li><a href="#home" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f] hover:text-white">Home</a></li>
                <li><a href="#about" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">About</a></li>
                <li><a href="#skill" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">Skills</a></li>
                <li><a href="#project" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">Projects</a></li>
                <li><a href="#services" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">Services</a></li>
                <li><a href="#blog" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">Blogs</a></li>
                <li><a href="#contact" class="text-[#fae1c3] no-underline px-5 py-3 block rounded transition hover:bg-[#b86b3f]">Contact</a></li>
            </ul>
        </div>

        <section id="home" class="min-h-[80vh] flex items-center justify-around gap-8 px-8 py-16 bg-gradient-to-br from-[#fef6ed] to-[#fae7d4] max-md:flex-col">
            <div class="intro-text">
                <h1 class="text-5xl md:text-6xl leading-tight mb-4" style="color:#3e2c1b">Hello <br> I'm <span style="color:#b86b3f">OMER ABDULSHAFI</span></h1>
                <div class="typed-text text-2xl md:text-3xl font-medium mb-6">Web Designer and Developer</div>
                <div class="social-icons flex gap-6">
                    <a href="https://github.com/Omerabdulshafi/" target="_blank" class="text-4xl text-[#4e3a28] inline-block transition social-hover"><i class="fa-brands fa-github"></i></a>
                    <a href="https://www.facebook.com/omerAbdulshafi" target="_blank" class="text-4xl text-[#4e3a28] inline-block transition social-hover"><i class="fa-brands fa-facebook"></i></a>
                    <a href="https://www.linkedin.com/in/omer-abdulshafi-a689672a8/" target="_blank" class="text-4xl text-[#4e3a28] inline-block transition social-hover"><i class="fa-brands fa-linkedin"></i></a>
                </div>
            </div>
            <div class="img max-md:order-first">
                <img src="/images/IMG-20250827-WA0000-removebg-preview.png" alt="Omer" class="w-[300px] h-[300px] object-cover rounded-full shadow-xl border-4 border-[#edd6bc]" onerror="this.src='https://via.placeholder.com/300x300?text=Omer'">
            </div>
        </section>

        <section id="about" class="container max-w-7xl mx-auto px-8 py-16 border-b border-[#e7cbb0] flex items-center gap-12 max-md:flex-col">
            <div class="profile"><img src="/images/CamScanner_07-28-2025_14.17-removebg-preview.png" alt="Omer" class="w-[300px] rounded-3xl shadow-md border-2 border-[#dbb48b]" onerror="this.src='https://via.placeholder.com/300x400?text=Omer'"></div>
            <div class="intro"><h1 class="text-[#b86b3f] text-4xl mb-4 font-serif">About me</h1><p class="mb-6 text-[#4a3f33]">
                Hello! I'm Omer Abdulshafi, a full stack web developer with a focus on frontend technologies. I specialize in building responsive and user-friendly web applications. Alongside my tech career, I'm a public health student passionate about health education and community health work. I blend my technical skills with health knowledge to create impactful solutions like health apps and websites.</p>
                <button class="bg-[#b86b3f] px-5 py-3 rounded-full hover:bg-[#8f4f2c]"><a href="/cv.html" class="text-white font-bold">My CV</a></button>
            </div>
        </section>

        <section id="skill" class="container max-w-7xl mx-auto px-8 py-16 border-b border-[#e7cbb0]">
            <h2 class="section-title">My <span>Skills</span></h2>
            <div id="skillsContainer" class="flex flex-wrap gap-6 justify-center"></div>
        </section>

        <section id="project" class="container max-w-7xl mx-auto px-8 py-16 border-b border-[#e7cbb0]">
            <h2 class="section-title">Recent <span>Projects</span></h2>
            <div id="projectsContainer" class="flex flex-wrap gap-6 justify-center"></div>
        </section>

        <section id="services" class="container max-w-7xl mx-auto px-8 py-16 border-b border-[#e7cbb0]">
            <h2 class="section-title">What I <span>Offer</span></h2>
            <div id="servicesContainer" class="flex flex-wrap gap-6 justify-center"></div>
        </section>

        <section id="blog" class="container max-w-7xl mx-auto px-8 py-16 border-b border-[#e7cbb0]">
            <h2 class="section-title">Latest <span>Blogs</span></h2>
            <div id="blogsContainer" class="flex flex-wrap gap-6 justify-center"></div>
        </section>

        <section id="contact" class="container max-w-7xl mx-auto px-8 py-16 bg-[#f5e1cf] text-center">
            <h2 class="section-title">Get In <span>Touch</span></h2>
            <div class="icon mb-8">
                <p class="flex flex-wrap justify-center gap-4 text-lg"><i class="fa-solid fa-location-dot text-[#b86b3f] text-2xl"></i> Mahama Refugee Camp - Rwanda</p>
                <p class="flex flex-wrap justify-center gap-4 text-lg"><i class="fa-solid fa-phone-volume text-[#b86b3f] text-2xl"></i> +250725191529</p>
                <p class="flex flex-wrap justify-center gap-4 text-lg"><i class="fa-solid fa-envelope text-[#b86b3f] text-2xl"></i> omarabdulshafa8@gmail.com</p>
            </div>
            <form id="contactForm" class="bg-white p-8 rounded-[40px] max-w-[600px] mx-auto text-left shadow-xl border border-[#edd6bc]">
                <h3 class="text-center text-[#b86b3f] text-2xl font-bold mb-6">Contact Form</h3>
                <div class="flex gap-5 mb-4 max-sm:flex-col">
                    <div class="flex-1"><label class="block mb-1 font-bold">First Name:</label><input type="text" id="firstName" class="w-full p-2 border rounded-full"></div>
                    <div class="flex-1"><label class="block mb-1 font-bold">Last Name:</label><input type="text" id="lastName" class="w-full p-2 border rounded-full"></div>
                </div>
                <label class="block mb-1 font-bold">Email:</label><input type="email" id="email" class="w-full p-2.5 mb-4 border rounded-full">
                <label class="block mb-1 font-bold">Subject:</label><input type="text" id="subject" class="w-full p-2.5 mb-4 border rounded-full">
                <label class="block mb-1 font-bold">Message:</label><textarea id="message" class="w-full p-2.5 mb-4 border rounded-3xl min-h-[100px]"></textarea>
                <button type="submit" class="block w-full p-2.5 bg-[#2c1e12] text-white rounded-full text-lg hover:bg-[#b86b3f] transition">Send Message</button>
            </form>
        </section>

        <footer class="bg-[#2c1e12] text-[#fae1c3] text-center p-4">
            <div class="social-icons flex justify-center gap-6 mb-3">
                <a href="https://github.com/Omerabdulshafi/" class="text-[#f3c7a5] text-2xl hover:text-[#ffddb0]"><i class="fa-brands fa-github"></i></a>
                <a href="https://www.facebook.com/omerAbdulshafi" class="text-[#f3c7a5] text-2xl hover:text-[#ffddb0]"><i class="fa-brands fa-facebook"></i></a>
                <a href="https://www.linkedin.com/in/omer-abdulshafi-a689672a8/" class="text-[#f3c7a5] text-2xl hover:text-[#ffddb0]"><i class="fa-brands fa-linkedin"></i></a>
            </div>
            <p>@2025 Omer Abdulshafi · Brown & Cream edition</p>
        </footer>
    </div>

    <script>
        // Load data from Python
        const skills = {skills_json};
        const projects = {projects_json};
        const services = {services_json};
        const blogs = {blogs_json};

        function renderSkills() {{
            const container = document.getElementById('skillsContainer');
            if (!container) return;
            container.innerHTML = skills.map(s => `
                <div class="uniform-card">
                    <div class="skill-icon-area">
                        <img src="${{s.img}}" alt="${{s.name}}" onerror="this.src='https://via.placeholder.com/300x180?text=${{encodeURIComponent(s.name)}}'" />
                    </div>
                    <div class="card-content">
                        <h3>${{s.name}}</h3>
                        <p>${{s.desc}}</p>
                    </div>
                </div>
            `).join('');
        }}

        function renderProjects() {{
            const container = document.getElementById('projectsContainer');
            if (!container) return;
            container.innerHTML = projects.map(p => `
                <div class="uniform-card">
                    <img src="${{p.img}}" alt="${{p.title}}" class="card-img" onerror="this.src='https://via.placeholder.com/300x180?text=Project'">
                    <div class="card-content">
                        <h3>${{p.title}}</h3>
                        <p>${{p.desc}}</p>
                    </div>
                </div>
            `).join('');
        }}

        function renderServices() {{
            const container = document.getElementById('servicesContainer');
            if (!container) return;
            container.innerHTML = services.map(s => `
                <div class="uniform-card">
                    <div class="skill-icon-area"><img src="${{s.img}}" alt="${{s.title}}" /></div>
                    <div class="card-content">
                        <h3>${{s.title}}</h3>
                        <p>${{s.desc}}</p>
                    </div>
                </div>
            `).join('');
        }}

        function renderBlogs() {{
            const container = document.getElementById('blogsContainer');
            if (!container) return;
            container.innerHTML = blogs.map(b => `
                <div class="uniform-card">
                    <img src="${{b.img}}" alt="${{b.title}}" class="card-img" onerror="this.src='https://via.placeholder.com/300x180?text=Blog'">
                    <div class="card-content">
                        <h3>${{b.title}}</h3>
                        <p>${{b.desc}}</p>
                    </div>
                </div>
            `).join('');
        }}

        function renderDashboard() {{
            const skillsList = document.getElementById('skillsList');
            skillsList.innerHTML = skills.map((s, i) => `<div class="dash-item"><span>${{s.name}}</span><div class="dash-item-actions"><button onclick="removeSkill(${{i}})"><i class="fa-solid fa-trash"></i></button></div></div>`).join('');

            const projectsList = document.getElementById('projectsList');
            projectsList.innerHTML = projects.map((p, i) => `<div class="dash-item"><span>📁 ${{p.title}}</span><div class="dash-item-actions"><button onclick="removeProject(${{i}})"><i class="fa-solid fa-trash"></i></button></div></div>`).join('');

            const servicesList = document.getElementById('servicesList');
            servicesList.innerHTML = services.map((s, i) => `<div class="dash-item"><span>${{s.title}}</span><div class="dash-item-actions"><button onclick="removeService(${{i}})"><i class="fa-solid fa-trash"></i></button></div></div>`).join('');

            const blogsList = document.getElementById('blogsList');
            blogsList.innerHTML = blogs.map((b, i) => `<div class="dash-item"><span>📰 ${{b.title}}</span><div class="dash-item-actions"><button onclick="removeBlog(${{i}})"><i class="fa-solid fa-trash"></i></button></div></div>`).join('');
        }}

        // Save functions that communicate with Python
        function saveToPython(endpoint, data) {{
            fetch('/api/' + endpoint, {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify(data)
            }}).then(response => response.json()).then(result => {{
                if (result.success) {{
                    location.reload();
                }}
            }});
        }}

        function deleteFromPython(endpoint, index) {{
            fetch(`/api/${{endpoint}}?index=${{index}}`, {{ method: 'DELETE' }})
                .then(response => response.json())
                .then(result => {{
                    if (result.success) {{
                        location.reload();
                    }}
                }});
        }}

        window.removeSkill = (i) => deleteFromPython('skills', i);
        window.removeProject = (i) => deleteFromPython('projects', i);
        window.removeService = (i) => deleteFromPython('services', i);
        window.removeBlog = (i) => deleteFromPython('blogs', i);

        document.getElementById('addSkillBtn')?.addEventListener('click', () => {{
            const name = document.getElementById('newSkillName').value.trim();
            const img = document.getElementById('newSkillImg').value.trim() || '/images/JavaScript-logo.png';
            const desc = document.getElementById('newSkillDesc').value.trim() || 'New skill via dashboard';
            if (!name) return;
            saveToPython('skills', {{ name, img, desc }});
        }});

        document.getElementById('addProjectBtn')?.addEventListener('click', () => {{
            const title = document.getElementById('newProjectName').value.trim();
            const img = document.getElementById('newProjectImg').value.trim() || '/images/project.jpg';
            const desc = document.getElementById('newProjectDesc').value.trim() || 'New project description.';
            if (!title) return;
            saveToPython('projects', {{ title, img, desc }});
        }});

        document.getElementById('addServiceBtn')?.addEventListener('click', () => {{
            const title = document.getElementById('newServiceTitle').value.trim();
            const img = document.getElementById('newServiceImg').value.trim() || '/images/web.jpg';
            const desc = document.getElementById('newServiceDesc').value.trim() || 'New service.';
            if (!title) return;
            saveToPython('services', {{ title, img, desc }});
        }});

        document.getElementById('addBlogBtn')?.addEventListener('click', () => {{
            const title = document.getElementById('newBlogTitle').value.trim();
            const img = document.getElementById('newBlogImg').value.trim() || '/images/blog.jpeg';
            const desc = document.getElementById('newBlogDesc').value.trim() || 'New blog.';
            if (!title) return;
            saveToPython('blogs', {{ title, img, desc }});
        }});

        document.getElementById('contactForm')?.addEventListener('submit', (e) => {{
            e.preventDefault();
            const formData = {{
                firstName: document.getElementById('firstName').value,
                lastName: document.getElementById('lastName').value,
                email: document.getElementById('email').value,
                subject: document.getElementById('subject').value,
                message: document.getElementById('message').value
            }};
            fetch('/api/contact', {{
                method: 'POST',
                headers: {{ 'Content-Type': 'application/json' }},
                body: JSON.stringify(formData)
            }}).then(() => {{
                alert('Message sent!');
                document.getElementById('contactForm').reset();
            }});
        }});

        const body = document.getElementById('app-body');
        document.getElementById('dashboardToggle').addEventListener('click', () => {{
            body.classList.add('dashboard-mode');
            renderDashboard();
        }});
        document.getElementById('closeDashboard').addEventListener('click', () => {{
            body.classList.remove('dashboard-mode');
        }});

        renderSkills();
        renderProjects();
        renderServices();
        renderBlogs();

        const typeEl = document.querySelector('.typed-text');
        const typeText = 'Web Designer and Developer';
        let typeIndex = 0, deleting = false;
        function typeLoop() {{
            if (!typeEl) return;
            if (!deleting) {{
                typeEl.textContent = typeText.slice(0, typeIndex + 1);
                typeIndex++;
                if (typeIndex === typeText.length) {{ deleting = true; setTimeout(typeLoop, 1500); return; }}
            }} else {{
                typeEl.textContent = typeText.slice(0, typeIndex - 1);
                typeIndex--;
                if (typeIndex === 0) deleting = false;
            }}
            setTimeout(typeLoop, deleting ? 80 : 120);
        }}
        typeLoop();
    </script>
</body>
</html>"""
    
    return html

def generate_cv_html():
    """Generate CV HTML"""
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Omer Abdulshafi - CV</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600;700&display=swap" rel="stylesheet">
</head>
<body class="bg-[#faf7f2]">
    <div class="container max-w-4xl mx-auto px-8 py-16">
        <div class="bg-white rounded-[40px] p-8 shadow-xl border border-[#edd6bc]">
            <div class="flex justify-between items-center mb-8">
                <h1 class="text-4xl font-serif text-[#b86b3f]">Omer Abdulshafi</h1>
                <a href="/" class="bg-[#2c1e12] text-white px-6 py-2 rounded-full hover:bg-[#b86b3f] transition">Back to Portfolio</a>
            </div>
            
            <div class="mb-8">
                <h2 class="text-2xl font-serif text-[#7b4f2e] mb-4">Professional Summary</h2>
                <p class="text-[#4a3f33]">Full stack web developer with a focus on frontend technologies and a passion for public health. Experienced in building responsive web applications and creating impactful health-related digital solutions.</p>
            </div>

            <div class="grid grid-cols-1 md:grid-cols-2 gap-8 mb-8">
                <div>
                    <h2 class="text-2xl font-serif text-[#7b4f2e] mb-4">Skills</h2>
                    <ul class="space-y-2">
                        <li>• HTML5, CSS3, JavaScript</li>
                        <li>• React, Node.js</li>
                        <li>• Python, MongoDB</li>
                        <li>• Git, GitHub</li>
                        <li>• Responsive Web Design</li>
                    </ul>
                </div>
                <div>
                    <h2 class="text-2xl font-serif text-[#7b4f2e] mb-4">Education</h2>
                    <ul class="space-y-2">
                        <li><strong>Public Health Student</strong> - Current</li>
                        <li><strong>Full Stack Web Development</strong> - Self-taught</li>
                    </ul>
                </div>
            </div>

            <div class="mb-8">
                <h2 class="text-2xl font-serif text-[#7b4f2e] mb-4">Contact</h2>
                <p>📍 Mahama Refugee Camp - Rwanda</p>
                <p>📞 +250725191529</p>
                <p>📧 omarabdulshafa8@gmail.com</p>
            </div>
        </div>
    </div>
</body>
</html>"""

# ==================== CUSTOM HTTP HANDLER ====================
class PortfolioHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(generate_html().encode())
        elif self.path == '/cv.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(generate_cv_html().encode())
        elif self.path.startswith('/images/'):
            # Serve images from the images directory
            try:
                with open('.' + self.path, 'rb') as f:
                    self.send_response(200)
                    self.send_header('Content-type', 'image/jpeg')
                    self.end_headers()
                    self.wfile.write(f.read())
            except:
                self.send_error(404)
        else:
            super().do_GET()
    
    def do_POST(self):
        content_length = int(self.headers['Content-Length'])
        post_data = self.rfile.read(content_length)
        data = json.loads(post_data.decode())
        
        if self.path == '/api/contact':
            print("\n=== New Contact Form Submission ===")
            print(f"Name: {data.get('firstName')} {data.get('lastName')}")
            print(f"Email: {data.get('email')}")
            print(f"Subject: {data.get('subject')}")
            print(f"Message: {data.get('message')}")
            print("===================================\n")
            
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps({'success': True}).encode())
            return
        
        # Handle CRUD operations
        current_data = load_data()
        
        if self.path == '/api/skills':
            current_data['skills'].append(data)
            save_data(current_data)
        elif self.path.startswith('/api/skills?'):
            from urllib.parse import urlparse, parse_qs
            query = parse_qs(urlparse(self.path).query)
            index = int(query.get('index', [0])[0])
            if 0 <= index < len(current_data['skills']):
                current_data['skills'].pop(index)
                save_data(current_data)
        
        elif self.path == '/api/projects':
            current_data['projects'].append(data)
            save_data(current_data)
        elif self.path.startswith('/api/projects?'):
            from urllib.parse import urlparse, parse_qs
            query = parse_qs(urlparse(self.path).query)
            index = int(query.get('index', [0])[0])
            if 0 <= index < len(current_data['projects']):
                current_data['projects'].pop(index)
                save_data(current_data)
        
        elif self.path == '/api/services':
            current_data['services'].append(data)
            save_data(current_data)
        elif self.path.startswith('/api/services?'):
            from urllib.parse import urlparse, parse_qs
            query = parse_qs(urlparse(self.path).query)
            index = int(query.get('index', [0])[0])
            if 0 <= index < len(current_data['services']):
                current_data['services'].pop(index)
                save_data(current_data)
        
        elif self.path == '/api/blogs':
            current_data['blogs'].append(data)
            save_data(current_data)
        elif self.path.startswith('/api/blogs?'):
            from urllib.parse import urlparse, parse_qs
            query = parse_qs(urlparse(self.path).query)
            index = int(query.get('index', [0])[0])
            if 0 <= index < len(current_data['blogs']):
                current_data['blogs'].pop(index)
                save_data(current_data)
        
        self.send_response(200)
        self.send_header('Content-type', 'application/json')
        self.end_headers()
        self.wfile.write(json.dumps({'success': True}).encode())

# ==================== MAIN APPLICATION ====================
def main():
    # Create images directory if it doesn't exist
    Path("images").mkdir(exist_ok=True)
    
    # Load initial data
    data = load_data()
    print("✅ Portfolio data loaded")
    
    # Start server
    PORT = 8000
    handler = PortfolioHandler

    # Allow rebinding the same port quickly (helps during development)
    socketserver.TCPServer.allow_reuse_address = True

    # Create server
    with socketserver.TCPServer(("", PORT), handler) as httpd:
        print(f"\n🚀 Portfolio server started at http://localhost:{PORT}")
        print("📁 Images directory: ./images/")
        print("💾 Data file: portfolio_data.json")
        print("\n✨ Features:")
        print("   • Click Dashboard button (bottom-right) to manage content")
        print("   • Changes are saved automatically")
        print("   • Contact form messages appear in console")
        print("\n🔍 Opening in your default browser...\n")
        
        # Open browser after a short delay
        def open_browser():
            time.sleep(1.5)
            webbrowser.open(f'http://localhost:{PORT}')
        
        threading.Thread(target=open_browser, daemon=True).start()
        
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n👋 Shutting down server...")
            httpd.shutdown()

if __name__ == "__main__":
    main()