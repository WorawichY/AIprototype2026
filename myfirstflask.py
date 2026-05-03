from flask import Flask, flash, redirect, request, render_template, make_response, url_for
import json
import sys 
#import pandas as pd

app = Flask(__name__)

@app.route("/") 
def helloworld():
    return "Hello, World!"

@app.route("/name") 
def name():
    return "Worawich Yimsabai ID672110159"

@app.route("/showhtmlresponse") 
def showhtmlresponse():
    return """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Resume - Worawich Yimsabai</title>
    <style>
        :root {
            --primary-color: #2c3e50;
            --secondary-color: #34495e;
            --accent-color: #3498db;
            --text-color: #333;
            --bg-color: #f9f9f9;
        }
        
        body {
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            line-height: 1.6;
            color: var(--text-color);
            background-color: var(--bg-color);
            margin: 0;
            padding: 0;
        }

        .container {
            max-width: 900px;
            margin: 40px auto;
            background: #fff;
            padding: 50px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
            border-radius: 8px;
        }

        header {
            border-bottom: 2px solid var(--primary-color);
            padding-bottom: 20px;
            margin-bottom: 30px;
        }

        h1 {
            color: var(--primary-color);
            margin: 0;
            font-size: 2.5em;
        }

        .subtitle {
            color: var(--accent-color);
            font-size: 1.2em;
            font-weight: 600;
            margin-top: 5px;
        }

        h2 {
            color: var(--secondary-color);
            border-bottom: 1px solid #eee;
            padding-bottom: 5px;
            margin-top: 30px;
        }

        .section-item {
            margin-bottom: 20px;
        }

        .item-header {
            display: flex;
            justify-content: space-between;
            align-items: baseline;
            margin-bottom: 5px;
        }

        .item-title {
            font-weight: bold;
            font-size: 1.1em;
            color: var(--primary-color);
        }

        .item-date {
            color: #666;
            font-size: 0.9em;
        }

        .item-subtitle {
            font-style: italic;
            color: #555;
            margin-bottom: 10px;
        }

        ul {
            margin-top: 5px;
            padding-left: 20px;
        }

        li {
            margin-bottom: 5px;
        }

        .skills-container {
            display: flex;
            flex-wrap: wrap;
            gap: 10px;
        }

        .skill-tag {
            background: #eee;
            padding: 5px 12px;
            border-radius: 20px;
            font-size: 0.9em;
            color: var(--primary-color);
            font-weight: 500;
        }

        /* Print formatting */
        @media print {
            body { background: #fff; }
            .container { 
                box-shadow: none; 
                margin: 0; 
                padding: 20px;
                width: 100%;
            }
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header Section -->
        <header>
            <h1>Worawich Yimsabai</h1>
            <div class="subtitle">Backend Developer</div>
        </header>

        <!-- Technical Skills Section -->
        <section>
            <h2>Technical Skills</h2>
            <div class="skills-container">
                <span class="skill-tag">Kotlin</span>
                <span class="skill-tag">Java</span>
                <span class="skill-tag">Spring Boot</span>
                <span class="skill-tag">PostgreSQL</span>
                <span class="skill-tag">Redis</span>
                <span class="skill-tag">Docker</span>
                <span class="skill-tag">Nginx</span>
                <span class="skill-tag">CI/CD</span>
            </div>
        </section>

        <!-- Experience Section -->
        <section>
            <h2>Experience</h2>
            
            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Backend Developer</span>
                    <span class="item-date">April 2026 - Present</span>
                </div>
                <div class="item-subtitle">Bluebik Group</div>
                <ul>
                    <li>Transitioned from internship to full-time developer role, driving the implementation of core API services.</li>
                    <li>Developed and maintained backend architectures using Kotlin and Spring Boot.</li>
                    <li>Managed database integrations and resolved CI/CD pipeline bottlenecks to ensure smooth deployments.</li>
                </ul>
            </div>
        </section>

        <!-- Projects Section -->
        <section>
            <h2>Key Projects</h2>

            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">iCAS-CMU HUB</span>
                </div>
                <div class="item-subtitle">Student Club Management System API</div>
                <ul>
                    <li>Designed and implemented the backend architecture and database schemas for a comprehensive club management system at Chiang Mai University.</li>
                    <li>Integrated university-specific authentication (CMU OAuth) for secure user access.</li>
                </ul>
            </div>

            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Server Infrastructure Management</span>
                </div>
                <div class="item-subtitle">Independent Projects (Bangjabin & RunicRealms)</div>
                <ul>
                    <li>Deployed and managed Windows Server 2022 VMs, utilizing Docker for containerized application environments.</li>
                    <li>Configured Nginx for reverse proxying and optimal port management.</li>
                    <li>Handled complex plugin configurations, permission management, and custom resource packs for large-scale gaming servers.</li>
                </ul>
            </div>
        </section>

        <!-- Education Section -->
        <section>
            <h2>Education</h2>
            <div class="section-item">
                <div class="item-header">
                    <span class="item-title">Chiang Mai University</span>
                </div>
                <div class="item-subtitle">Undergraduate Student (ID: 672110159)</div>
            </div>
        </section>
    </div>
</body>
</html>"""

@app.route('/receive_get',methods=['GET']) 
def web_service_API_GET():

    msg = request.args.get('msg')
    name = request.args.get('name')
    
    print(f'the input message from GET is {msg} from {name}.')
    
    return f'{msg} from {name} received!'

@app.route('/request_POST',methods=['POST']) 
def web_service_API_POST():

    payload = request.data.decode("utf-8")
    inmessage = json.loads(payload) # ทำ json
    print(inmessage)
    json_data = json.dumps({'y': 'POST received!'}) # ส่งกลับไปว่าได้รับเเล้ววว
    return json_data


if __name__ == "__main__":   # run code 
    app.run(host='0.0.0.0', debug=True, port=5067) #host='0.0.0.0' = run on internet, port=5001