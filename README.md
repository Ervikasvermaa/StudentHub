
<div align="center">

# 🎓 StudentHub

### Cloud-Based Student Management & Academic Administration System

A modern, centralized academic management platform powered by AWS Serverless Cloud Architecture.

![AWS](https://img.shields.io/badge/AWS-Cloud-FF9900?style=for-the-badge&logo=amazonwebservices)
![Python](https://img.shields.io/badge/Python-Backend-3776AB?style=for-the-badge&logo=python)
![JavaScript](https://img.shields.io/badge/JavaScript-Frontend-F7DF1E?style=for-the-badge&logo=javascript)
![DynamoDB](https://img.shields.io/badge/DynamoDB-Database-4053D6?style=for-the-badge&logo=amazondynamodb)
![Status](https://img.shields.io/badge/Status-Deployed-success?style=for-the-badge)

### 🌐 [Explore Live Website](http://studenthub-vikas-2026.s3-website.ap-south-1.amazonaws.com/)

**Designed & Developed by Vikas Verma**

</div>

---

## 📑 Table of Contents

- Project Overview
- Problem Statement
- Project Objectives
- Key Features
- Application Modules
- Technology Stack
- System Architecture
- Application Workflow
- Project Folder Structure
- Database Design
- REST API Documentation
- AWS Cloud Infrastructure
- Installation and Configuration
- Deployment Process
- Testing and Validation
- Security and Limitations
- Future Enhancements
- Developer Information

---

## 📖 1. Project Overview

StudentHub is a cloud-based student management and academic administration system developed to simplify and digitize institutional operations.

The platform provides a centralized workspace for managing student information, academic programs, attendance records, examination marks, results, institutional notices, academic calendars, analytics, and administrative reports.

StudentHub integrates a web-based frontend with a Python-powered backend using Amazon Web Services. The application follows a serverless architecture, eliminating the need to manually maintain a dedicated backend server.

The project demonstrates the practical implementation of cloud computing, REST APIs, database management, frontend development, backend development, and cloud deployment.

---

## 🎯 2. Problem Statement

Traditional academic administration often depends on manual documentation, spreadsheets, and disconnected software systems.

These approaches can introduce several challenges:

- Duplicate student records.
- Time-consuming attendance management.
- Manual examination and result calculations.
- Difficulty accessing academic information.
- Inefficient communication of institutional notices.
- Lack of centralized reporting.
- Increased administrative workload.
- Difficulty maintaining consistent records.

StudentHub addresses these challenges by integrating essential academic operations into a single cloud-based platform.

---

## 🚀 3. Project Objectives

- Develop a centralized academic management platform.
- Digitize student registration and record management.
- Simplify attendance and examination operations.
- Automate percentage calculations and result presentation.
- Provide academic analytics and downloadable reports.
- Implement RESTful API communication.
- Integrate persistent cloud database storage.
- Demonstrate AWS serverless architecture.
- Provide a publicly accessible academic demonstration.
- Reduce dependence on manual infrastructure management.

---

## ✨ 4. Key Features

| Feature | Description |
|---|---|
| Student Management | Register and manage student information |
| Student Directory | Access centralized student records |
| Academic Programs | Organize students by academic courses |
| Attendance | Record and manage attendance information |
| Examinations | Manage subjects, examinations and marks |
| Results | Calculate and display academic performance |
| Academic Calendar | Manage important academic events |
| Notices | Publish institutional announcements |
| Analytics | Visualize academic statistics |
| Reports | Generate and export academic records |
| Profile Management | Manage administrator profile preferences |
| Settings | Manage available application preferences |
| Cloud Database | Store academic information persistently |
| REST API | Connect frontend and backend services |
| Serverless Backend | Execute backend operations using AWS Lambda |

---

## 🖥️ 5. Application Modules

### 5.1 Student Registration

The registration module enables administrators to create new student records.

Student information includes:

- Roll number
- Student name
- Email address
- Course
- Branch
- Semester

Backend validation helps prevent invalid student information and duplicate roll numbers.

### 5.2 Student Directory

The student directory provides centralized access to registered student records.

Major operations include:

- View student information.
- Update existing records.
- Delete student records.
- Manage academic details.

### 5.3 Academic Programs

The academic programs module organizes students according to their registered courses and academic information.

It provides a structured representation of institutional academic programs.

### 5.4 Attendance Management

The attendance module enables administrators to maintain student attendance records.

Supported attendance statuses:

- Present
- Absent
- Late

Attendance information is associated with student roll numbers and dates.

### 5.5 Examination Management

This module enables administrators to record examination marks.

Examination records contain:

- Student roll number
- Subject
- Examination name
- Marks obtained
- Maximum marks

Backend validation ensures that obtained marks do not exceed maximum marks.

### 5.6 Results Management

The results module presents academic performance using examination records.

Percentage calculation:

Percentage = (Marks Obtained / Maximum Marks) × 100

Example:

| Subject | Obtained | Maximum | Percentage |
|---|---:|---:|---:|
| DBMS | 45 | 50 | 90% |
| Computer Networks | 42 | 50 | 84% |
| Operating Systems | 46 | 50 | 92% |

The above values are illustrative demonstration records.

### 5.7 Academic Calendar

The academic calendar module manages important institutional events.

Examples include:

- Examination schedules
- Academic activities
- Institutional events
- Important academic dates

### 5.8 Notice Management

The notice module enables administrators to publish academic announcements containing titles, messages, and dates.

### 5.9 Analytics Dashboard

The analytics module provides a visual representation of available academic information and student statistics.

It helps administrators understand institutional records through a centralized interface.

### 5.10 Reports and Export

The reports module provides academic reporting functionality and CSV export.

Exported information can be used for academic documentation and further analysis.

### 5.11 My Profile

The profile module enables administrators to manage workspace profile preferences.

Available profile information includes:

- Display name
- Email address
- Department

This is a demonstration profile module, not an authenticated user account system.

### 5.12 Settings

The settings module provides available application preferences and workspace configuration options.

---

## 🛠️ 6. Technology Stack

### Frontend Technologies

![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=flat-square&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=flat-square&logo=css3&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black)

- HTML5
- CSS3
- JavaScript
- Fetch API
- Modular frontend architecture

### Backend Technologies

![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)

- Python
- Boto3 AWS SDK
- REST API
- JSON
- Server-side input validation
- Exception handling

### Cloud Technologies

- Amazon S3
- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- AWS Identity and Access Management

### Development Tools

- Visual Studio Code
- Git
- GitHub
- AWS Management Console
- Browser Developer Tools

---

## 🏗️ 7. System Architecture

StudentHub follows a serverless cloud architecture consisting of presentation, API, application logic, and database layers.

```mermaid
flowchart TD
    U["User / Administrator"]
    B["Web Browser"]
    S["Amazon S3<br/>Static Website Hosting"]
    F["StudentHub Frontend<br/>HTML, CSS, JavaScript"]
    A["Amazon API Gateway<br/>HTTP REST API"]
    L["AWS Lambda<br/>Python Backend"]
    V["Input Validation<br/>Business Logic"]
    D1[("DynamoDB<br/>StudentHub")]
    D2[("DynamoDB<br/>StudentHubAcademic")]
    I["AWS IAM<br/>Execution Permissions"]

    U --> B
    B --> S
    S --> F
    F <-->|JSON Requests and Responses| A
    A <--> L
    L --> V
    V <--> D1
    V <--> D2
    I -.-> L
```

### Architecture Layers

| Layer | Responsibility |
|---|---|
| Presentation Layer | User interface and interaction |
| API Layer | HTTP request routing |
| Application Layer | Business logic and validation |
| Database Layer | Persistent academic data storage |
| Infrastructure Layer | AWS hosting and execution |
| Permission Layer | AWS service access permissions |

---

## 🔄 8. Application Workflow

```mermaid
sequenceDiagram
    actor User
    participant Frontend
    participant API as API Gateway
    participant Lambda as AWS Lambda
    participant DB as DynamoDB

    User->>Frontend: Enter academic information
    Frontend->>API: Send HTTP request
    API->>Lambda: Invoke backend function
    Lambda->>Lambda: Validate request
    Lambda->>DB: Read or write records
    DB-->>Lambda: Database response
    Lambda-->>API: JSON response
    API-->>Frontend: HTTP response
    Frontend-->>User: Display updated information
```

### Request Processing

1. The administrator interacts with the frontend.
2. JavaScript processes the user action.
3. The frontend sends an HTTP request to API Gateway.
4. API Gateway invokes the Lambda function.
5. Lambda validates the incoming request.
6. The backend performs the required DynamoDB operation.
7. A JSON response is returned.
8. The frontend displays the resulting information.

---

## 📂 9. Project Folder Structure

```text
StudentHub/
│
├── backend/
│   ├── lambda_function.py
│   ├── iam-policy.json
│   └── s3-policy.json
│
├── database/
│   ├── academic-schema.json
│   └── schema.json
│
├── docs/
│
├── frontend/
│   │
│   ├── src/
│   │   ├── assets/
│   │   ├── components/
│   │   ├── context/
│   │   ├── data/
│   │   ├── hooks/
│   │   ├── pages/
│   │   │
│   │   ├── services/
│   │   │   ├── academic.js
│   │   │   ├── config.js
│   │   │   └── students.js
│   │   │
│   │   ├── styles/
│   │   ├── utils/
│   │   └── main.js
│   │
│   └── index.html
│
├── .gitignore
└── README.md
```

### Directory Responsibilities

| Directory / File | Purpose |
|---|---|
| backend/ | Backend application and AWS policies |
| database/ | DynamoDB table definitions |
| docs/ | Project documentation directory |
| frontend/ | Client-side application |
| assets/ | Application visual resources |
| components/ | Reusable interface components |
| context/ | Application context organization |
| data/ | Application data resources |
| hooks/ | Shared application logic organization |
| pages/ | Application module pages |
| services/ | Backend API communication |
| styles/ | Application styling |
| utils/ | Utility functions |
| main.js | Frontend application entry point |
| index.html | Main website entry point |
| lambda_function.py | AWS Lambda backend implementation |
| config.js | API configuration |
| academic.js | Academic module API operations |
| students.js | Student management API operations |
| .gitignore | Git exclusion configuration |
| README.md | Project documentation |

---

## 🗄️ 10. Database Design

StudentHub uses Amazon DynamoDB, a managed NoSQL database service.

### Table 1: StudentHub

Partition Key: `roll`

| Attribute | Data Type | Description |
|---|---|---|
| roll | String | Unique student roll number |
| name | String | Student name |
| email | String | Student email |
| course | String | Academic course |
| branch | String | Academic branch |
| semester | Number | Current semester |

### Example Student Record

```json
{
  "roll": "DEMO001",
  "name": "Demo Student",
  "email": "student@example.com",
  "course": "B.Tech",
  "branch": "Computer Science",
  "semester": 4
}
```

### Table 2: StudentHubAcademic

Partition Key: `module`

| Attribute | Data Type | Description |
|---|---|---|
| module | String | Academic module identifier |
| rows | List | Academic module records |

Supported module identifiers:

- attendance
- exams
- calendar
- notices
- myprofile

### Example Examination Record

```json
{
  "module": "exams",
  "rows": [
    {
      "roll": "DEMO001",
      "subject": "DBMS",
      "exam": "Mid Semester",
      "marks": "45",
      "maximum": "50",
      "id": "demo-exam-001"
    }
  ]
}
```

### Database Design Benefits

- Managed NoSQL database infrastructure.
- Persistent academic records.
- Unique student identification.
- Flexible document-based data representation.
- Integration with AWS Lambda.
- Reduced database server maintenance.

---

## 🔌 11. REST API Documentation

The frontend communicates with the backend through Amazon API Gateway using HTTP requests and JSON responses.

### Student Management APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | /students | Retrieve student records |
| POST | /students | Register a new student |
| PUT | /students/{roll} | Update student information |
| DELETE | /students/{roll} | Delete a student record |

### Academic Management APIs

| Method | Endpoint | Description |
|---|---|---|
| GET | /academic/attendance | Retrieve attendance |
| PUT | /academic/attendance | Save attendance |
| GET | /academic/exams | Retrieve examinations |
| PUT | /academic/exams | Save examination records |
| GET | /academic/calendar | Retrieve calendar events |
| PUT | /academic/calendar | Save calendar events |
| GET | /academic/notices | Retrieve notices |
| PUT | /academic/notices | Save notices |
| GET | /academic/myprofile | Retrieve profile |
| PUT | /academic/myprofile | Save profile |

Academic PUT requests replace the stored record list for the selected module.

### HTTP Response Codes

| Status Code | Meaning |
|---|---|
| 200 | Successful request |
| 201 | Record created successfully |
| 400 | Invalid request or validation error |
| 404 | Record or module not found |
| 405 | Unsupported HTTP method |
| 409 | Duplicate student record |
| 500 | Backend database request failure |

### Example Success Response

```json
{
  "message": "Saved"
}
```

### Example Error Response

```json
{
  "message": "Invalid marks"
}
```

---

## ☁️ 12. AWS Cloud Infrastructure

### Amazon S3

Amazon Simple Storage Service is used to host the frontend application.

Responsibilities:

- Store HTML, CSS and JavaScript files.
- Host static website resources.
- Provide a publicly accessible demonstration URL.

### AWS Lambda

AWS Lambda executes the Python backend without requiring a dedicated application server.

Responsibilities:

- Process incoming API requests.
- Validate student and academic records.
- Execute application business logic.
- Communicate with DynamoDB.
- Generate HTTP responses.

### Amazon API Gateway

API Gateway acts as the communication layer between the frontend and backend.

Responsibilities:

- Manage HTTP API routes.
- Invoke AWS Lambda.
- Forward requests and responses.
- Support frontend API communication.

### Amazon DynamoDB

DynamoDB provides persistent NoSQL database storage.

Responsibilities:

- Store student records.
- Store academic module information.
- Retrieve and update application data.

### AWS IAM

Identity and Access Management provides permissions for AWS service operations.

The Lambda execution role requires appropriate DynamoDB permissions.

### Deployment Region

| Property | Configuration |
|---|---|
| Cloud Provider | Amazon Web Services |
| Region | Asia Pacific (Mumbai) |
| Region Code | ap-south-1 |
| Architecture | Serverless |
| Frontend Hosting | Amazon S3 |
| Backend Execution | AWS Lambda |
| API Management | Amazon API Gateway |
| Database | Amazon DynamoDB |

---

## ⚙️ 13. Installation and Configuration

### Prerequisites

- Git
- Visual Studio Code
- Python 3
- Modern web browser
- AWS account for cloud deployment
- Appropriate AWS service permissions

### Clone the Repository

Use the HTTPS clone URL available under the GitHub repository's Code button.

```bash
git clone <repository-url>
cd StudentHub
```

### Run Frontend Locally

```bash
cd frontend
python -m http.server 8000
```

Open the following address in a browser:

```text
http://localhost:8000
```

### Backend Configuration

Configure the API Gateway endpoint inside:

```text
frontend/src/services/config.js
```

Configure the Lambda environment variables:

| Variable | Default Value |
|---|---|
| TABLE_NAME | StudentHub |
| ACADEMIC_TABLE | StudentHubAcademic |

Do not include AWS access keys, secret keys, or passwords in the source code.

---

## 🚀 14. AWS Deployment Process

```mermaid
flowchart TD
    A["Prepare Project Source Code"]
    B["Create DynamoDB Tables"]
    C["Configure IAM Permissions"]
    D["Create AWS Lambda Function"]
    E["Deploy Python Backend"]
    F["Create API Gateway Routes"]
    G["Configure API Endpoint"]
    H["Create Amazon S3 Bucket"]
    I["Upload Frontend Files"]
    J["Enable Static Website Hosting"]
    K["Test Application Modules"]
    L["Live Cloud Application"]

    A --> B --> C --> D --> E --> F
    F --> G --> H --> I --> J --> K --> L
```

### Live Deployment

The StudentHub demonstration is deployed on AWS in the Mumbai region.

**Website URL:**

http://studenthub-vikas-2026.s3-website.ap-south-1.amazonaws.com/

---

## 🧪 15. Testing and Validation

The application was functionally tested after cloud deployment.

| Module | Functional Test Status |
|---|---|
| Student Registration | Passed |
| Student Directory | Passed |
| Academic Programs | Passed |
| Attendance Management | Passed |
| Examination Management | Passed |
| Results | Passed |
| Academic Calendar | Passed |
| Notices | Passed |
| Analytics | Passed |
| Reports | Passed |
| Settings | Passed |
| My Profile | Passed |
| AWS S3 Hosting | Passed |
| API Gateway Integration | Passed |
| AWS Lambda Integration | Passed |
| DynamoDB Integration | Passed |

### Backend Validation

The backend implements validation for:

- Required student information.
- Student roll number format.
- Email address format.
- Semester range.
- Duplicate roll numbers.
- Attendance status.
- Examination marks.
- Academic record structure.
- Academic record list size.

### Debugging and Troubleshooting

During deployment, an API Gateway path parameter mismatch was identified in academic module routing.

The Lambda request handler was updated to support the configured academic path parameter.

Following the correction, academic modules were retested successfully.

This testing represents manual functional verification, not automated security, performance, or production acceptance testing.

---

## 🔐 16. Security and Limitations

StudentHub is currently designed as an academic demonstration.

Implemented backend controls include:

- Server-side input validation.
- Duplicate student record prevention.
- Conditional database operations.
- Academic record structure validation.
- Request size restrictions.
- AWS service permissions.
- Backend exception handling.

### Current Limitations

- Production user authentication is not implemented.
- Role-based access control is not implemented.
- The S3 website endpoint uses HTTP.
- Academic module updates replace complete record lists.
- Concurrent academic updates require additional safeguards.
- Production security and load testing remain pending.

Only fictional demonstration records should be used in the publicly accessible application.

---

## 📈 17. Benefits of StudentHub

- Centralized academic administration.
- Reduced manual documentation.
- Simplified student record management.
- Improved access to academic information.
- Faster examination and result management.
- Convenient academic reporting.
- Managed cloud infrastructure.
- Reduced backend server maintenance.
- Modular application organization.
- Foundation for future institutional expansion.

---

## 🔮 18. Future Enhancements

### Security

- Amazon Cognito authentication.
- Role-based access control.
- Administrator, faculty and student accounts.
- HTTPS using Amazon CloudFront.
- Improved audit logging.

### Academic Features

- Student and faculty dashboards.
- Timetable management.
- Assignment management.
- Online fee management.
- Library management.
- Certificate generation.
- Student performance tracking.

### Advanced Technologies

- AI-powered academic assistance.
- Intelligent performance analytics.
- Automated notifications.
- Mobile application integration.
- Advanced reporting dashboards.

### Cloud and DevOps

- Automated CI/CD pipelines.
- Infrastructure as Code.
- Automated database backups.
- Cloud monitoring and alerting.
- Improved database scalability.
- Automated application testing.

---

## 📚 19. Learning Outcomes

The development of StudentHub demonstrates practical knowledge of:

- Full-stack web development.
- Modular frontend architecture.
- Python backend programming.
- RESTful API design.
- JSON-based communication.
- NoSQL database management.
- AWS cloud computing.
- Serverless application architecture.
- AWS IAM permissions.
- Cloud deployment and debugging.
- Git and GitHub version control.
- Software documentation.
- Application testing.

---

## 📊 20. Project Status

| Component | Status |
|---|---|
| Frontend Development | Completed |
| Backend Development | Completed |
| Database Integration | Completed |
| AWS Cloud Deployment | Completed |
| Functional Module Testing | Completed |
| Live Demonstration | Available |
| Production Authentication | Planned |
| Frontend HTTPS | Planned |
| Advanced Security Testing | Planned |

---

## 👨‍💻 21. Developer

<div align="center">

### Vikas Verma

**Designer & Developer of StudentHub**

Full-Stack Development · Cloud Computing · Software Engineering

Developed as a practical implementation of modern web technologies and AWS serverless cloud architecture.

</div>

---

## 🙏 22. Acknowledgements

- Amazon Web Services
- Python Software Foundation
- GitHub
- Visual Studio Code
- Open-source development community

---

<div align="center">

### ⭐ StudentHub

**Simplifying Academic Administration Through Cloud Technology**

[Live Website](http://studenthub-vikas-2026.s3-website.ap-south-1.amazonaws.com/)

Designed & Developed by **Vikas Verma**

</div>
