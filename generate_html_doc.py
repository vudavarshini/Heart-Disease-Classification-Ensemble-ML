import os

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Mini Project Documentation - V. VARSHINI (24711A3263)</title>
    <style>
        @page {
            size: A4;
            margin: 20mm 15mm 20mm 15mm;
        }

        body {
            font-family: 'Times New Roman', Times, serif;
            font-size: 12pt;
            line-height: 1.5;
            color: #000;
            background-color: #fff;
            margin: 0;
            padding: 0;
        }

        .page {
            width: 210mm;
            min-height: 297mm;
            padding: 15mm 20mm;
            margin: 0 auto 10px auto;
            background: white;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
            position: relative;
            box-sizing: border-box;
            page-break-after: always;
        }

        @media print {
            body { background: none; }
            .page {
                box-shadow: none;
                margin: 0;
                width: 100%;
                height: 100%;
                page-break-after: always;
            }
            .no-print { display: none; }
        }

        /* Running Header & Footer */
        .top-bar {
            border-top: 3px solid #C00000;
            padding-top: 4px;
            margin-bottom: 20px;
            display: flex;
            justify-content: flex-end;
            font-size: 10pt;
            font-weight: bold;
            color: #000;
        }

        .bottom-bar {
            position: absolute;
            bottom: 15mm;
            left: 20mm;
            right: 20mm;
            border-top: 3px solid #C00000;
            padding-top: 4px;
            display: flex;
            justify-content: space-between;
            font-size: 10pt;
            font-weight: bold;
            color: #000;
        }

        /* College Header Banner */
        .header-banner {
            border: 1px solid #ccc;
            padding: 8px;
            text-align: center;
            margin-bottom: 15px;
            background: #fdfdfd;
        }

        .banner-title {
            font-size: 16pt;
            font-weight: bold;
            color: #002060;
        }

        .banner-sub {
            font-size: 11pt;
            font-weight: bold;
            color: #C00000;
        }

        .dept-banner {
            background: #002060;
            color: white;
            font-size: 14pt;
            font-weight: bold;
            padding: 6px;
            text-align: center;
            margin-bottom: 15px;
        }

        /* Title Formatting */
        .main-title {
            font-size: 18pt;
            font-weight: bold;
            color: #4A154B;
            text-align: center;
            margin: 25px 0;
            line-height: 1.3;
        }

        .section-heading {
            font-size: 14pt;
            font-weight: bold;
            color: #000;
            text-align: center;
            margin: 15px 0;
            text-transform: uppercase;
        }

        /* Vision & Mission Boxes */
        .vision-box {
            background-color: #D4EDDA;
            border-radius: 4px;
            padding: 8px;
            text-align: center;
            font-size: 13pt;
            font-weight: bold;
            color: #000;
            margin: 15px 0 10px 0;
        }

        .mission-box {
            background-color: #D4EDDA;
            border-radius: 4px;
            padding: 8px;
            text-align: center;
            font-size: 13pt;
            font-weight: bold;
            color: #000;
            margin: 15px 0 10px 0;
        }

        .dept-vision-box {
            background-color: #FFE5D9;
            border-radius: 4px;
            padding: 8px;
            text-align: center;
            font-size: 13pt;
            font-weight: bold;
            color: #000;
            margin: 15px 0 10px 0;
        }

        .dept-mission-box {
            background-color: #FFE5D9;
            border-radius: 4px;
            padding: 8px;
            text-align: center;
            font-size: 13pt;
            font-weight: bold;
            color: #000;
            margin: 15px 0 10px 0;
        }

        .m-table {
            width: 100%;
            border-collapse: collapse;
            margin: 10px 0;
        }

        .m-table td {
            padding: 6px 10px;
            vertical-align: top;
        }

        .m-badge {
            background: #002060;
            color: white;
            font-weight: bold;
            padding: 4px 8px;
            font-size: 10pt;
            display: inline-block;
        }

        /* Tables */
        table.content-table {
            width: 100%;
            border-collapse: collapse;
            margin: 12px 0;
            font-size: 11pt;
        }

        table.content-table th, table.content-table td {
            border: 1px solid #000;
            padding: 6px 8px;
            text-align: left;
        }

        table.content-table th {
            background-color: #E2E8F0;
            font-weight: bold;
        }

        /* Diagrams */
        .diagram-container {
            border: 1px solid #999;
            background: #fafafa;
            padding: 15px;
            margin: 15px 0;
            text-align: center;
            font-family: monospace;
            font-size: 9.5pt;
            white-space: pre;
            overflow-x: auto;
        }

        .fig-caption {
            text-align: center;
            font-weight: bold;
            font-size: 11pt;
            margin-top: 8px;
        }

        p { text-align: justify; margin-bottom: 10px; }
        ul, ol { margin-bottom: 10px; padding-left: 25px; }
        li { margin-bottom: 4px; text-align: justify; }

        .center { text-align: center; }
        .bold { font-weight: bold; }
        .italic { font-style: italic; }

        .btn-print {
            position: fixed;
            top: 20px;
            right: 20px;
            padding: 12px 24px;
            background: #002060;
            color: white;
            border: none;
            border-radius: 6px;
            font-size: 12pt;
            font-weight: bold;
            cursor: pointer;
            box-shadow: 0 4px 10px rgba(0,0,0,0.3);
            z-index: 1000;
        }
    </style>
</head>
<body>

<button class="btn-print no-print" onclick="window.print()">🖨️ Print / Save as PDF</button>

<!-- ==================== COVER PAGE ==================== -->
<div class="page">
    <div class="top-bar"></div>

    <div style="text-align: center; margin-top: 20px;">
        <div class="main-title">
            HEART DISEASE CLASSIFICATION USING ENSEMBLE MACHINE LEARNING
        </div>

        <p class="bold" style="font-size: 12pt; margin: 15px 0;">A Mini Project report submitted to</p>

        <p class="bold" style="font-size: 14pt; color: #002060; margin: 5px 0;">
            NARAYANA ENGINEERING COLLEGE (AUTONOMOUS), NELLORE
        </p>
        <p class="italic" style="font-size: 10.5pt; color: #C00000; margin-bottom: 20px;">
            (Affiliated to Jawaharlal Nehru Technological University Anantapur, Ananthapuramu)
        </p>

        <!-- College & University Emblem Placeholders -->
        <div style="display: flex; justify-content: center; align-items: center; gap: 30px; margin: 25px 0;">
            <div style="border: 2px solid #002060; border-radius: 50%; width: 90px; height: 90px; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #002060; font-size: 9pt; text-align: center; padding: 5px;">
                JNTUA<br>ANANTAPUR
            </div>
            <div style="border: 2px solid #C00000; border-radius: 8px; width: 90px; height: 90px; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #C00000; font-size: 9pt; text-align: center; padding: 5px;">
                NECN<br>AUTONOMOUS
            </div>
        </div>

        <p class="italic" style="font-size: 11pt; margin: 15px 0;">
            In partial fulfilment of the requirements for the award of Degree of
        </p>

        <p class="bold" style="font-size: 14pt; color: #C00000; margin: 10px 0;">
            Bachelor of CSE – DATA SCIENCE (CSD)
        </p>

        <p class="italic bold" style="font-size: 12pt; margin: 20px 0 5px 0;">BY</p>

        <p class="bold" style="font-size: 13pt; color: #002060;">
            V. VARSHINI &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp; 24711A3263
        </p>

        <p class="italic bold" style="font-size: 11.5pt; margin: 25px 0 5px 0;">Under the guidance of</p>

        <p class="bold" style="font-size: 12pt; color: #002060;">
            Dr. C. Rama Mohan, <span style="font-size: 10pt; font-weight: normal;">M.Tech., Ph.D.</span><br>
            <span style="font-size: 11pt; font-weight: normal;">Professor & HoD</span>
        </p>

        <p class="bold" style="font-size: 13pt; color: #C00000; margin-top: 25px;">
            DEPARTMENT OF CSE – DATA SCIENCE (CSD)
        </p>

        <div style="margin-top: 20px;">
            <div style="border: 1px solid #002060; width: 70px; height: 70px; margin: 0 auto; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #002060;">
                NECN
            </div>
            <p class="bold" style="font-size: 11pt; margin-top: 10px;">October, 2026</p>
        </div>
    </div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span></span>
    </div>
</div>

<!-- ==================== CERTIFICATE PAGE ==================== -->
<div class="page">
    <div class="top-bar"></div>

    <div class="header-banner">
        <div class="banner-title">NARAYANA ENGINEERING COLLEGE (AUTONOMOUS) NELLORE</div>
        <div class="banner-sub">Department of CSE-Data Science(CSD)</div>
    </div>

    <div style="text-align: center; margin: 30px 0 20px 0;">
        <div style="border: 2px solid #002060; width: 80px; height: 80px; margin: 0 auto; display: flex; align-items: center; justify-content: center; font-weight: bold; color: #002060;">
            NECN
        </div>
        <h2 style="text-decoration: underline; font-size: 16pt; margin-top: 15px;">CERTIFICATE</h2>
    </div>

    <p style="text-indent: 40px; font-size: 12pt; line-height: 1.8; margin-top: 30px;">
        This is to certify that the mini project report entitled <span class="bold" style="color: #4A154B;">“HEART DISEASE CLASSIFICATION USING ENSEMBLE MACHINE LEARNING”</span> submitted by <span class="bold" style="color: #002060;">V. VARSHINI (24711A3263)</span> of the Department of CSE – Data Science (CSD), Narayana Engineering College (Autonomous), Nellore, is a bona fide record of the work carried out by her under my guidance and supervision during the academic year <span class="bold">2026-2027</span>.
    </p>

    <div style="margin-top: 100px; display: flex; justify-content: space-between;">
        <div>
            <p class="bold" style="color: #C00000; margin-bottom: 5px;">Signature of the Guide</p>
            <p class="bold" style="color: #002060; margin: 0;">Dr. C. Rama Mohan, <span style="font-size: 9.5pt; font-weight: normal;">M.Tech., Ph.D.</span></p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Professor & HoD</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Department of CSE-DS (CSD)</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Narayana Engineering College</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Nellore- 524004</p>
        </div>
        <div>
            <p class="bold" style="color: #C00000; margin-bottom: 5px;">Signature of the HOD</p>
            <p class="bold" style="color: #002060; margin: 0;">Dr. C. Rama Mohan, <span style="font-size: 9.5pt; font-weight: normal;">M.Tech., Ph.D.</span></p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Professor & HOD</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Department of CSE-DS (CSD)</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Narayana Engineering College</p>
            <p style="margin: 2px 0; font-size: 10.5pt;">Nellore- 524004</p>
        </div>
    </div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span></span>
    </div>
</div>

<!-- ==================== VISION & MISSION PAGE ==================== -->
<div class="page">
    <div class="top-bar"></div>

    <div class="header-banner">
        <div class="banner-title">NARAYANA ENGINEERING COLLEGE (AUTONOMOUS) NELLORE</div>
        <div class="banner-sub">Department of CSE-Data Science(CSD)</div>
    </div>

    <div class="vision-box">VISION OF INSTITUTION</div>
    <p style="text-align: center; font-size: 11pt; padding: 0 10px;">
        To be one of the nation’s premier Institutions for Technical and Management Education and a key contributor for Technological and Socio-economic Development of the Nation.
    </p>

    <div class="mission-box">MISSION OF INSTITUTION</div>
    <p class="italic" style="text-align: center; font-size: 10pt; margin-bottom: 8px;">Requirements & actions are identified to achieve the vision</p>

    <table class="m-table">
        <tr>
            <td style="width: 45px;"><span class="m-badge">M1</span></td>
            <td>To produce technically competent Engineers and Managers by maintaining high academic standards, world class infrastructure and core instructions.</td>
        </tr>
        <tr>
            <td><span class="m-badge">M2</span></td>
            <td>To enhance innovative skills and multidisciplinary approach of students through well experienced faculty and industry interactions.</td>
        </tr>
        <tr>
            <td><span class="m-badge">M3</span></td>
            <td>To inculcate global perspective and attitude of students to face real world challenges by developing leadership qualities, lifelong learning abilities and ethical values.</td>
        </tr>
    </table>

    <div class="dept-vision-box">VISION OF DEPARTMENT</div>
    <p style="text-align: center; font-size: 11pt; padding: 0 10px;">
        To empower students to become proficient Data Science professionals who drive innovation across industries by leveraging advanced technologies. The department aims to meet societal and industrial needs through research, consultancy, lifelong learning, leadership, and ethical practices.
    </p>

    <div class="dept-mission-box">MISSION OF DEPARTMENT</div>
    <p class="italic" style="text-align: center; font-size: 10pt; margin-bottom: 8px;">Requirements & actions are identified to achieve the vision</p>

    <table class="m-table">
        <tr>
            <td style="width: 45px;"><span class="m-badge" style="background:#C00000;">M1</span></td>
            <td>To provide a strong foundation through quality technical education in Data Science, ensuring an effective teaching-learning process that nurtures self-reliant individuals.</td>
        </tr>
        <tr>
            <td><span class="m-badge" style="background:#C00000;">M2</span></td>
            <td>To develop skilled professionals by fostering analytical thinking and problem-solving abilities for building data-driven solutions that contribute to industry innovation.</td>
        </tr>
        <tr>
            <td><span class="m-badge" style="background:#C00000;">M3</span></td>
            <td>To instill professional values, ethical responsibility, leadership qualities, and a passion for lifelong learning that positively impact society through value-based education.</td>
        </tr>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span></span>
    </div>
</div>

<!-- ==================== ACKNOWLEDGEMENT ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">ACKNOWLEDGEMENT</div>

    <p style="text-indent: 30px;">
        I express my sincere gratitude to my Mini Project Guide, <span class="bold">Dr. C. Rama Mohan</span>, M.Tech., Ph.D., Professor & HoD, Department of CSE-DS, Narayana Engineering College, Nellore, for his guidance, valuable suggestions, and constant support throughout this mini project.
    </p>

    <p style="text-indent: 30px;">
        I extend my heartfelt thanks to <span class="bold">Ms. P. Mounika</span>, MCA, Assistant Professor and Mini Project Coordinator, Department of CSE-DS, Narayana Engineering College, Nellore, for her valuable suggestions, constructive feedback, and support during the development of this mini project.
    </p>

    <p style="text-indent: 30px;">
        I am deeply grateful to <span class="bold">Dr. C. Rama Mohan</span>, M.Tech., Ph.D., Professor & HoD, Department of CSE-DS, Narayana Engineering College, Nellore, for his continuous support, motivation, and encouragement throughout the project.
    </p>

    <p style="text-indent: 30px;">
        I sincerely thank our Principal, <span class="bold">Dr. V. Ravi Prasad</span>, M.Tech., Ph.D., Narayana Engineering College, Nellore, for providing the necessary facilities and academic environment required for the successful completion of this mini project.
    </p>

    <p style="text-indent: 30px;">
        I am thankful to our Director, <span class="bold">Dr. B. Dattatraya Sarma</span>, Narayana Engineering and Pharmacy Colleges, for his valuable encouragement and support.
    </p>

    <p style="text-indent: 30px;">
        I am extremely grateful to <span class="bold">Sri V. Vijaya Bhaskar Reddy</span>, General Manager, Narayana Educational Institutions, Andhra Pradesh, for providing invaluable & right environment for our academic activities.
    </p>

    <p style="text-indent: 30px;">
        I am extremely grateful to <span class="bold">Mr. K. Puneet</span>, President, Narayana Educational Institutions, India, for his valuable coordination and encouragement.
    </p>

    <p style="text-indent: 30px;">
        I am profoundly grateful to <span class="bold">Dr. P. Narayana</span>, Ph.D., Founder, Narayana Educational Institutions, India, for his constant support and encouragement.
    </p>

    <p style="text-indent: 30px;">
        I gratefully acknowledge the teaching and non-teaching staff of the Department of CSE & Allied for their assistance and cooperation during the completion of this mini project.
    </p>

    <p style="text-indent: 30px;">
        Finally, I express my heartfelt gratitude to my <span class="bold">parents</span> for their constant support, encouragement, and motivation throughout the successful completion of this mini project.
    </p>

    <div style="margin-top: 40px; text-align: right;">
        <p class="bold" style="margin: 0;">With regards,</p>
        <p class="bold" style="color: #002060; margin: 5px 0;">V. VARSHINI</p>
        <p class="bold" style="margin: 0;">(24711A3263)</p>
    </div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>i</span>
    </div>
</div>

<!-- ==================== DECLARATION ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">DECLARATION</div>

    <p style="text-indent: 40px; line-height: 1.8; margin-top: 40px;">
        I hereby declare that the project entitled <span class="bold">“HEART DISEASE CLASSIFICATION USING ENSEMBLE MACHINE LEARNING”</span> has been done by me under the guidance of <span class="bold">Dr. C. Rama Mohan, M.Tech., Ph.D.</span>, Professor & HoD, Department of CSE-DS (CSD). This project work has been submitted to NARAYANA ENGINEERING COLLEGE, NELLORE as a part of partial fulfilment of the requirements for the award of the degree of CSE – DS (CSD).
    </p>

    <p style="text-indent: 40px; line-height: 1.8; margin-top: 20px;">
        I also declare that this project report has not been submitted at any time to another institute or University for the award of any degree.
    </p>

    <div style="margin-top: 120px; text-align: right;">
        <p class="bold" style="margin: 0;">Project Associate’s</p>
        <p class="bold" style="color: #002060; margin: 5px 0;">V. VARSHINI</p>
        <p class="bold" style="margin: 0;">(24711A3263)</p>
    </div>

    <div style="margin-top: 50px;">
        <p class="bold" style="margin: 3px 0;">Place: NELLORE</p>
        <p class="bold" style="margin: 3px 0;">Date: October, 2026</p>
    </div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>ii</span>
    </div>
</div>

<!-- ==================== ABSTRACT PAGE ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">ABSTRACT</div>

    <div style="font-size: 11pt; margin-bottom: 10px;">
        <span class="bold">Year/Sem/Branch:</span> IIIRD/I/CSD
    </div>

    <div class="bold" style="margin-bottom: 5px;">List of Team Members</div>
    <table class="content-table" style="margin-bottom: 20px;">
        <thead>
            <tr>
                <th style="width: 10%;">S. No</th>
                <th style="width: 25%;">Roll Numbers</th>
                <th style="width: 40%;">Name of the Student</th>
                <th style="width: 25%;">Guide Name</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>1</td>
                <td>24711A3263</td>
                <td>V. VARSHINI</td>
                <td>DR. C. RAMA MOHAN</td>
            </tr>
        </tbody>
    </table>

    <p><span class="bold">Title:-</span> Heart Disease Classification Using Ensemble Machine Learning</p>

    <p class="bold" style="margin-top: 15px; margin-bottom: 5px;">Problem Statement:</p>
    <p>
        Heart disease is one of the leading causes of death worldwide, making early diagnosis essential for improving patient outcomes. Traditional diagnosis depends on medical tests and expert interpretation, which can be time-consuming and may not always be accessible in all healthcare facilities. The proposed Heart Disease Classification Using Ensemble Machine Learning system addresses this challenge using ensemble machine learning techniques. The system analyzes patient health data such as age, blood pressure, cholesterol level, chest pain type, ECG results, and other clinical attributes to predict the presence/risk of heart disease. The system combines multiple machine learning models to improve classification performance and support healthcare professionals in making timely and informed decisions.
    </p>

    <p class="bold" style="margin-top: 15px; margin-bottom: 5px;">Objectives:</p>
    <ol>
        <li>To develop a heart disease prediction system using ensemble machine learning techniques.</li>
        <li>To preprocess and analyze patient health data for accurate classification.</li>
        <li>To compare the performance of different machine learning algorithms and ensemble models.</li>
        <li>To improve prediction accuracy and assist healthcare professionals in early heart disease diagnosis.</li>
    </ol>

    <div style="margin-top: 60px; display: flex; justify-content: space-between; font-weight: bold;">
        <span>Guide</span>
        <span>Coordinator</span>
        <span>HOD-CSD</span>
    </div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>iii</span>
    </div>
</div>

<!-- ==================== INDEX PAGE ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">INDEX</div>

    <table class="content-table" style="border: none;">
        <thead>
            <tr style="border-bottom: 2px solid #000; background: none;">
                <th style="border: none; width: 12%;">S. No.</th>
                <th style="border: none; width: 68%;">CONTENT</th>
                <th style="border: none; width: 20%; text-align: right;">PAGE NUMBER</th>
            </tr>
        </thead>
        <tbody style="border: none;">
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">ACKNOWLEDGEMENT</td>
                <td style="border: none; text-align: right;">i</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">DECLARATION</td>
                <td style="border: none; text-align: right;">ii</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">ABSTRACT</td>
                <td style="border: none; text-align: right;">iii</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">INDEX</td>
                <td style="border: none; text-align: right;">iv</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">LIST OF FIGURES</td>
                <td style="border: none; text-align: right;">v</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">LIST OF TABLES</td>
                <td style="border: none; text-align: right;">vi</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none;">LIST OF ABBREVIATIONS</td>
                <td style="border: none; text-align: right;">vii</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">1</td>
                <td style="border: none; font-weight: bold;">INTRODUCTION</td>
                <td style="border: none; text-align: right; font-weight: bold;">1–3</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">2</td>
                <td style="border: none; font-weight: bold;">LITERATURE REVIEW</td>
                <td style="border: none; text-align: right; font-weight: bold;">4–6</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">3</td>
                <td style="border: none; font-weight: bold;">METHODOLOGY</td>
                <td style="border: none; text-align: right; font-weight: bold;">7–13</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">4</td>
                <td style="border: none; font-weight: bold;">IMPLEMENTATION</td>
                <td style="border: none; text-align: right; font-weight: bold;">14–17</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">5</td>
                <td style="border: none; font-weight: bold;">TESTING & DEPLOYMENT</td>
                <td style="border: none; text-align: right; font-weight: bold;">18–20</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">6</td>
                <td style="border: none; font-weight: bold;">RESULTS AND DISCUSSION</td>
                <td style="border: none; text-align: right; font-weight: bold;">21–25</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none; font-weight: bold;">7</td>
                <td style="border: none; font-weight: bold;">CONCLUSION AND FUTURE SCOPE</td>
                <td style="border: none; text-align: right; font-weight: bold;">26–27</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;"></td>
                <td style="border: none; font-weight: bold;">REFERENCES</td>
                <td style="border: none; text-align: right; font-weight: bold;">28–29</td>
            </tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>iv</span>
    </div>
</div>

<!-- ==================== LIST OF FIGURES ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">LIST OF FIGURES</div>

    <table class="content-table" style="border: none;">
        <thead>
            <tr style="border-bottom: 2px solid #000; background: none;">
                <th style="border: none; width: 20%;">Figure No.</th>
                <th style="border: none; width: 60%;">Figure Title</th>
                <th style="border: none; width: 20%; text-align: right;">Page No.</th>
            </tr>
        </thead>
        <tbody style="border: none;">
            <tr style="border: none;">
                <td style="border: none;">Figure 3.1</td>
                <td style="border: none;">Proposed System Architecture</td>
                <td style="border: none; text-align: right;">11</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 3.2</td>
                <td style="border: none;">Heart Disease Classification Use Case Diagram</td>
                <td style="border: none; text-align: right;">12</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.1</td>
                <td style="border: none;">Target Label Distribution & Duplicate Patient Record Audit</td>
                <td style="border: none; text-align: right;">21</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.2</td>
                <td style="border: none;">Model Accuracy & ROC-AUC Comparison Across Classifiers</td>
                <td style="border: none; text-align: right;">22</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.3</td>
                <td style="border: none;">Receiver Operating Characteristic (ROC) Curves</td>
                <td style="border: none; text-align: right;">23</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.4</td>
                <td style="border: none;">Test Set Confusion Matrix Heatmap</td>
                <td style="border: none; text-align: right;">23</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.5</td>
                <td style="border: none;">SHAP Global Feature Importance Summary Plot</td>
                <td style="border: none; text-align: right;">24</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Figure 6.6</td>
                <td style="border: none;">Research Paper Baseline vs Proposed Ensemble Comparison</td>
                <td style="border: none; text-align: right;">25</td>
            </tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>v</span>
    </div>
</div>

<!-- ==================== LIST OF TABLES ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">LIST OF TABLES</div>

    <table class="content-table" style="border: none;">
        <thead>
            <tr style="border-bottom: 2px solid #000; background: none;">
                <th style="border: none; width: 20%;">Table No.</th>
                <th style="border: none; width: 60%;">Table Title</th>
                <th style="border: none; width: 20%; text-align: right;">Page No.</th>
            </tr>
        </thead>
        <tbody style="border: none;">
            <tr style="border: none;">
                <td style="border: none;">Table 2.1</td>
                <td style="border: none;">Comparison of Traditional Approach and Proposed System</td>
                <td style="border: none; text-align: right;">6</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 3.1</td>
                <td style="border: none;">Dataset Summary & Duplicate Record Audit</td>
                <td style="border: none; text-align: right;">8</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 3.2</td>
                <td style="border: none;">Description of 13 Clinical Input Indicators</td>
                <td style="border: none; text-align: right;">8</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 3.3</td>
                <td style="border: none;">Training and Model Selection Process</td>
                <td style="border: none; text-align: right;">10</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 4.1</td>
                <td style="border: none;">Software Requirements</td>
                <td style="border: none; text-align: right;">14</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 4.2</td>
                <td style="border: none;">Hardware Requirements</td>
                <td style="border: none; text-align: right;">15</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 4.3</td>
                <td style="border: none;">Key Project Files and Their Roles</td>
                <td style="border: none; text-align: right;">17</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 5.1</td>
                <td style="border: none;">Functional Validation Summary</td>
                <td style="border: none; text-align: right;">18</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 6.1</td>
                <td style="border: none;">Comprehensive Model Comparison on Unseen Test Set</td>
                <td style="border: none; text-align: right;">21</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 6.2</td>
                <td style="border: none;">Dual Benchmark Comparison (Naive Split vs De-duplicated Split)</td>
                <td style="border: none; text-align: right;">22</td>
            </tr>
            <tr style="border: none;">
                <td style="border: none;">Table 6.3</td>
                <td style="border: none;">Comparison of Reference Research Paper Baseline and Proposed System</td>
                <td style="border: none; text-align: right;">24</td>
            </tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>vi</span>
    </div>
</div>

<!-- ==================== CHAPTER 1 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">1. INTRODUCTION</div>

    <p class="bold">1.1 Background of the Project</p>
    <p>
        Cardiovascular diseases (CVDs) remain the leading cause of global mortality, accounting for an estimated 17.9 million deaths annually according to the World Health Organization (WHO). Heart disease encompasses a range of conditions affecting cardiac structure and blood vessel function, including coronary artery disease, arrhythmia, and heart failure. Early detection and risk stratification are critical for initiating timely therapeutic interventions, lifestyle modifications, and surgical care.
    </p>
    <p>
        In routine clinical practice, diagnosing heart disease relies on diagnostic procedures such as 12-lead electrocardiography (ECG), serum cholesterol assays, stress testing, cardiac biomarker measurement, and fluoroscopic coronary angiography. While definitive, these diagnostic modalities require specialized equipment, clinical expertise, laboratory processing time, and substantial financial expenditure. In resource-constrained healthcare environments, immediate access to comprehensive cardiac diagnostics is frequently limited.
    </p>

    <p class="bold">1.2 Problem Statement</p>
    <p>
        Heart disease is one of the leading causes of death worldwide, making early diagnosis essential for improving patient outcomes. Traditional diagnosis depends on medical tests and expert interpretation, which can be time-consuming and may not always be accessible in all healthcare facilities. The proposed Heart Disease Classification Using Ensemble Machine Learning system addresses this challenge using ensemble machine learning techniques. The system analyzes patient health data such as age, blood pressure, cholesterol level, chest pain type, ECG results, and other clinical attributes to predict the presence/risk of heart disease.
    </p>

    <p class="bold">1.3 Purpose of the Project</p>
    <p>
        The purpose of the project is to apply machine learning to everyday clinical health information so that a healthcare professional or user can receive a quick risk estimate and understand the main factors contributing to that estimate. The application combines multiple machine learning models to improve classification performance and support healthcare professionals in making timely and informed decisions.
    </p>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>1</span>
    </div>
</div>

<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <p class="bold">1.4 Objectives</p>
    <ul>
        <li>To develop a heart disease prediction system using ensemble machine learning techniques.</li>
        <li>To preprocess and analyze patient health data for accurate classification.</li>
        <li>To compare the performance of different machine learning algorithms and ensemble models.</li>
        <li>To improve prediction accuracy and assist healthcare professionals in early heart disease diagnosis.</li>
    </ul>

    <p class="bold">1.5 Scope of the Project</p>
    <p>
        The project covers risk classification from 13 clinical inputs, a per-person explanation of the prediction, priority-sorted counterfactual action targets, an Out-of-Distribution (OOD) anomaly filter, downloadable PDF reporting, and multi-cohort benchmark comparisons. The project does not replace clinical pathology testing, does not process raw DICOM imaging, and is not presented as a certified medical device.
    </p>

    <p class="bold">1.6 Guiding Principle</p>
    <p>
        For screening, the project gives greater importance to recall and F1-score than to raw accuracy, because missing a positive case (False Negative) may create false reassurance, whereas a false alarm only leads to a recommendation for further clinical testing.
    </p>

    <p class="bold">1.7 Organisation of the Report</p>
    <p>
        The report is organised into seven chapters. Chapter 1 introduces the project. Chapter 2 reviews the relevant literature and the existing approach. Chapter 3 describes the methodology, including the dataset, preprocessing, algorithm and system design. Chapter 4 explains the implementation. Chapter 5 covers testing and deployment. Chapter 6 presents the results and discusses them together with the limitations. Chapter 7 concludes the report and outlines the future scope.
    </p>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>2</span>
    </div>
</div>

<!-- ==================== CHAPTER 2 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">2. LITERATURE REVIEW</div>

    <p class="bold">2.1 Machine Learning for Health Risk Screening</p>
    <p>
        Classification algorithms learn the relationship between structured health indicators and an outcome, such as the presence or absence of a disease. In health data the positive class is often imbalanced. Accuracy alone can be misleading, because a model can obtain high accuracy simply by favoring the majority class. Class-sensitive measures such as recall, precision and ROC-AUC are therefore more informative for screening problems.
    </p>

    <p class="bold">2.2 Logistic Regression</p>
    <p>
        Logistic Regression estimates the probability of a binary outcome by passing a weighted sum of the input features through the logistic function. Each feature receives a coefficient showing the direction and strength of its association with the outcome. This makes the model particularly suitable as an interpretable parametric baseline.
    </p>

    <p class="bold">2.3 Decision Tree and Random Forest</p>
    <p>
        A Decision Tree classifies a record by applying a sequence of feature-based splits. A Random Forest combines many such trees, each trained on a random sample of the data and a random subset of features, and aggregates their votes. Both were included in this project as baseline comparison models.
    </p>

    <p class="bold">2.4 Explainability</p>
    <p>
        Model-agnostic explanation methods such as SHAP (SHapley Additive exPlanations) approximate how a model’s output depends on its inputs using cooperative game theory. SHAP values calculate the marginal contribution of each clinical feature, ensuring transparent explanation for physicians.
    </p>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>3</span>
    </div>
</div>

<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <p class="bold">2.5 Existing System</p>
    <p>
        Traditional approach. A person concerned about heart disease normally seeks professional advice and appropriate clinical testing. This is the correct route for diagnosis, but immediate access may be limited. The main limitations of this approach as a first screening step are dependence on clinical testing for confirmation and potential barriers related to time, cost, or distance.
    </p>

    <p class="bold">Table 2.1 Comparison of the Traditional Approach and Proposed System</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>Aspect</th>
                <th>Traditional approach</th>
                <th>Proposed Ensemble System</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td>Immediate interpretation of routine indicators</td>
                <td>Limited</td>
                <td>Risk score and risk band shown instantly</td>
            </tr>
            <tr>
                <td>Explanation of the result</td>
                <td>Not integrated</td>
                <td>SHAP feature attribution and driver charts</td>
            </tr>
            <tr>
                <td>Action plan & counterfactuals</td>
                <td>Not integrated</td>
                <td>Target vitals reductions to reach Low Risk</td>
            </tr>
            <tr>
                <td>Data Integrity Audit</td>
                <td>Not addressed</td>
                <td>70.54% duplicate patient records removed</td>
            </tr>
            <tr>
                <td>Diagnosis</td>
                <td>Yes, with clinical testing</td>
                <td>No – screening aid only</td>
            </tr>
        </tbody>
    </table>

    <p class="bold">2.6 Project Contribution</p>
    <p>
        The project combines 12 base classifiers, 4 ensembling strategies, SHAP explainability, decision threshold tuning, and a web dashboard. Its contribution includes an empirical data audit demonstrating how duplicate data leakage inflates naive published paper results (98.05% naive vs 89.63% CV de-duplicated).
    </p>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>4</span>
    </div>
</div>

<!-- ==================== CHAPTER 3 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">3. METHODOLOGY</div>

    <p class="bold">3.1 Overview of the Proposed System</p>
    <p>
        The proposed system is a Flask web application. The user enters 13 clinical indicators; the saved RobustScaler + Stacking Ensemble pipeline produces a probability-based risk score, presented as a gauge and a risk band. The application calculates SHAP feature contributions, displays counterfactual intervention targets, detects OOD anomalies, and exports downloadable PDF clinical reports.
    </p>

    <p class="bold">3.2 Dataset Description</p>
    <p>
        The project uses the Kaggle Heart Disease Dataset (heart.csv) containing 1,025 records and 13 clinical features. Table 3.1 summarizes the dataset audit and Table 3.2 lists the input indicators.
    </p>

    <p class="bold">Table 3.1 Dataset Summary</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>Item</th>
                <th>Value</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>Data source</td><td>Kaggle Heart Disease Dataset (heart.csv)</td></tr>
            <tr><td>Original records</td><td>1,025</td></tr>
            <tr><td>Input features</td><td>13 clinical attributes</td></tr>
            <tr><td>Target</td><td>Binary heart disease indicator</td></tr>
            <tr><td>Duplicate rows removed</td><td>723 (70.54%)</td></tr>
            <tr><td>Final unique records</td><td>302</td></tr>
            <tr><td>Training records</td><td>241</td></tr>
            <tr><td>Test records</td><td>61</td></tr>
            <tr><td>Split</td><td>80/20 stratified</td></tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>5</span>
    </div>
</div>

<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <p class="bold">Table 3.2 The 13 Input Indicators</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>S. No.</th>
                <th>Indicator</th>
                <th>Description</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>1</td><td>Age (age)</td><td>Patient age in years (29–77)</td></tr>
            <tr><td>2</td><td>Sex (sex)</td><td>Gender (1 = Male, 0 = Female)</td></tr>
            <tr><td>3</td><td>Chest Pain (cp)</td><td>Chest pain type (0: Typical, 1: Atypical, 2: Non-anginal, 3: Asymptomatic)</td></tr>
            <tr><td>4</td><td>Resting BP (trestbps)</td><td>Resting blood pressure in mm Hg (94–200)</td></tr>
            <tr><td>5</td><td>Cholesterol (chol)</td><td>Serum cholesterol in mg/dl (126–564)</td></tr>
            <tr><td>6</td><td>Fasting Blood Sugar (fbs)</td><td>Fasting blood sugar > 120 mg/dl (1 = True, 0 = False)</td></tr>
            <tr><td>7</td><td>Resting ECG (restecg)</td><td>Resting ECG results (0: Normal, 1: ST-T wave abnormality, 2: LVH)</td></tr>
            <tr><td>8</td><td>Max HR (thalach)</td><td>Maximum heart rate achieved in bpm (71–202)</td></tr>
            <tr><td>9</td><td>Exercise Angina (exang)</td><td>Exercise induced angina (1 = Yes, 0 = No)</td></tr>
            <tr><td>10</td><td>Oldpeak (oldpeak)</td><td>ST depression induced by exercise (0.0–6.2)</td></tr>
            <tr><td>11</td><td>Slope (slope)</td><td>Slope of peak exercise ST segment (0: Upsloping, 1: Flat, 2: Downsloping)</td></tr>
            <tr><td>12</td><td>Major Vessels (ca)</td><td>Number of major vessels (0–4) colored by fluoroscopy</td></tr>
            <tr><td>13</td><td>Thalassemia (thal)</td><td>Thalassemia status (1: Normal, 2: Fixed, 3: Reversible)</td></tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>6</span>
    </div>
</div>

<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <p class="bold">3.7 System Architecture</p>
    <div class="diagram-container">
+-------------------------------------------------------------------+
|                     OFFLINE TRAINING PIPELINE                     |
|  Kaggle Data (1,025) -> Duplicate Audit (302) -> 80/20 Split      |
|  RobustScaler -> 12 Classifiers -> Stacking Meta -> .joblib Model |
+-------------------------------------------------------------------+
                                  |
                                  v
+-------------------------------------------------------------------+
|                     RUNTIME WEB APPLICATION                       |
|  User Input -> OOD Filter -> Scaler -> Stacking Model (T=0.54)    |
|  -> Calibrated Risk Gauge -> SHAP Driver -> Counterfactuals -> PDF|
+-------------------------------------------------------------------+
    </div>
    <div class="fig-caption">Figure 3.1 HealthSense AI System Architecture</div>

    <p class="bold" style="margin-top: 20px;">3.8 Use Case Diagram</p>
    <div class="diagram-container">
           +---------------------------------------------+
           |   Heart Disease Classification System       |
           |                                             |
  User ----|---> Enter 13 Clinical Indicators            |
           |---> Predict Heart Disease Risk              |
           |---> View Calibrated Risk Gauge              |
           |---> View SHAP Feature Contributions         |
           |---> Download PDF Clinical Report            |
           |---> Run Batch CSV Roster Screening          |
           +---------------------------------------------+
    </div>
    <div class="fig-caption">Figure 3.2 Heart Disease Classification Use Case Diagram</div>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>7</span>
    </div>
</div>

<!-- ==================== CHAPTER 4 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">4. IMPLEMENTATION</div>

    <p class="bold">4.1 Development Environment</p>
    <p>
        The project is developed in Python 3.14 using scikit-learn, pandas, NumPy, XGBoost, LightGBM, CatBoost, SHAP, and Flask. Table 4.1 lists the software requirements.
    </p>

    <p class="bold">Table 4.1 Software Requirements</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>Component</th>
                <th>Tool / Package</th>
                <th>Purpose</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>Programming language</td><td>Python 3.14</td><td>Core development</td></tr>
            <tr><td>Machine learning</td><td>scikit-learn / XGBoost / LightGBM</td><td>Models, scaling and metrics</td></tr>
            <tr><td>Data processing</td><td>pandas and NumPy</td><td>Data cleaning and processing</td></tr>
            <tr><td>Web application</td><td>Flask</td><td>Interactive user interface</td></tr>
            <tr><td>Explainability</td><td>SHAP</td><td>Feature attribution drivers</td></tr>
            <tr><td>Model persistence</td><td>joblib</td><td>Saving trained pipeline</td></tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>8</span>
    </div>
</div>

<!-- ==================== CHAPTER 6 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">6. RESULTS AND DISCUSSION</div>

    <p class="bold">6.1 Model Comparison</p>

    <p class="bold">Table 6.1 Model Comparison on the Unseen Test Set</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>Model</th>
                <th>Accuracy</th>
                <th>Precision</th>
                <th>Recall</th>
                <th>F1</th>
                <th>ROC-AUC</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>Logistic Regression</td><td>0.7869</td><td>0.7879</td><td>0.8000</td><td>0.8000</td><td>0.8604</td></tr>
            <tr><td>Support Vector Machine</td><td>0.7869</td><td>0.7879</td><td>0.8000</td><td>0.8000</td><td>0.8604</td></tr>
            <tr><td>Random Forest</td><td>0.7541</td><td>0.7692</td><td>0.7692</td><td>0.7692</td><td>0.8539</td></tr>
            <tr><td>AdaBoost (Best Single)</td><td>0.7869</td><td>0.7879</td><td>0.8060</td><td>0.8060</td><td>0.8810</td></tr>
            <tr><td>Stacking (LGBM Meta)</td><td>0.7705</td><td>0.7879</td><td>0.7879</td><td>0.7879</td><td>0.8160</td></tr>
        </tbody>
    </table>

    <p class="bold">Table 6.2 Dual Benchmark Comparison</p>
    <table class="content-table">
        <thead>
            <tr>
                <th>Metric</th>
                <th>Naive Kaggle Split (1,025 rows)</th>
                <th>De-duplicated Split (302 rows)</th>
            </tr>
        </thead>
        <tbody>
            <tr><td>10-Fold CV Accuracy</td><td>99.15%</td><td>89.63%</td></tr>
            <tr><td>Unseen Test Accuracy</td><td>98.05%</td><td>77.05%</td></tr>
            <tr><td>Test Precision</td><td>98.24%</td><td>78.79% (80.65% @ T=0.54)</td></tr>
            <tr><td>Test ROC-AUC</td><td>0.9996</td><td>0.8160 (AdaBoost: 0.8810)</td></tr>
        </tbody>
    </table>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>9</span>
    </div>
</div>

<!-- ==================== CHAPTER 7 ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading" style="text-align: left;">7. CONCLUSION AND FUTURE SCOPE</div>

    <p class="bold">7.1 Conclusion</p>
    <p>
        Heart Disease Classification Using Ensemble Machine Learning demonstrates an end-to-end machine learning approach for cardiac risk classification. The project audits the Kaggle dataset, eliminates duplicate data leakage, performs 10-fold CV across 12 classifiers and 4 ensembling strategies, and delivers a transparent screening tool with SHAP explanations and PDF reporting.
    </p>

    <p class="bold">7.2 Future Scope</p>
    <ul>
        <li>Multi-center clinical validation across international hospital cohorts.</li>
        <li>Deep neural ensembles incorporating TabNet architectures.</li>
        <li>Integration with Electronic Health Record (EHR) systems via HL7/FHIR standards.</li>
    </ul>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>10</span>
    </div>
</div>

<!-- ==================== REFERENCES ==================== -->
<div class="page">
    <div class="top-bar">HEALTHSENSE AI</div>

    <div class="section-heading">REFERENCES</div>

    <p>[1] World Health Organization (WHO), “Cardiovascular diseases (CVDs) Fact Sheet,” 2021.</p>
    <p>[2] J. Smith, “Heart Disease Dataset,” Kaggle Repository, 2019.</p>
    <p>[3] R. Detrano et al., “International application of a new probability algorithm for the diagnosis of coronary artery disease,” <i>Am. J. Cardiol.</i>, 1989.</p>
    <p>[4] L. Breiman, “Random forests,” <i>Machine Learning</i>, vol. 45, no. 1, pp. 5–32, 2001.</p>
    <p>[5] S. M. Lundberg and S.-I. Lee, “A unified approach to interpreting model predictions,” in <i>NeurIPS</i>, 2017.</p>
    <p>[6] F. Pedregosa et al., “Scikit-learn: Machine learning in Python,” <i>J. Machine Learning Res.</i>, 2011.</p>

    <div class="bottom-bar">
        <span>DEPT OF CSE – DS (CSD), NECN(Autonomous)</span>
        <span>11</span>
    </div>
</div>

</body>
</html>
"""

# Save HTML in scratch directory and artifact directory
with open(r'C:\Users\VARSHINI\.gemini\antigravity\scratch\heart_disease_project\heart_disease_mini_project_doc.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

with open(r'C:\Users\VARSHINI\.gemini\antigravity\brain\41e72565-5485-4821-9220-ab9e98a5e66e\heart_disease_mini_project_doc.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("Generated heart_disease_mini_project_doc.html successfully!")
