# HUST AI Study Copilot

> From Coursework to Exam Success

![Status](https://img.shields.io/badge/Status-In%20Development-orange)
![Domain](https://img.shields.io/badge/Domain-Mathematics-blue)
![University](https://img.shields.io/badge/University-HUST-red)

## 1. Project Overview

HUST AI Study Copilot is an AI-powered educational platform designed to help students at Huazhong University of Science and Technology (HUST) study mathematics and prepare for university examinations.

The platform transforms course materials, textbooks, lecture notes, exercises, and previous examinations into an intelligent and personalized learning environment.

By combining artificial intelligence, academic knowledge retrieval, mathematical computation, and examination analysis, the platform aims to provide structured, reliable, and course-specific academic support.

Rather than simply generating answers, HUST AI Study Copilot helps students understand mathematical concepts, identify knowledge gaps, practice relevant exercises, and prepare effectively for examinations.

## 2. Problem Statement

University students frequently encounter challenges when studying mathematics:

- Difficulty understanding complex mathematical concepts.
- Language barriers when studying mathematics in Chinese.
- Academic resources distributed across multiple platforms.
- Difficulty identifying important examination topics.
- Limited access to personalized academic assistance.
- Difficulty understanding mathematical proofs and calculations.
- Inaccurate or unsupported answers from general-purpose AI tools.
- Lack of structured examination preparation resources.

HUST AI Study Copilot aims to address these challenges through a centralized, course-specific, AI-powered study platform.

## 3. Project Objectives

- Centralize mathematical learning resources.
- Provide course-specific AI assistance.
- Improve understanding of mathematical concepts.
- Generate clear, step-by-step mathematical explanations.
- Analyze previous examinations and identify recurring topics.
- Generate relevant practice exercises and mock examinations.
- Support personalized examination preparation.
- Reduce mathematical errors through computational verification.
- Provide references to relevant academic materials.
- Reduce language-related learning barriers.

## 4. Target Users

- HUST undergraduate students.
- International students studying at HUST.
- Students studying mathematics in Chinese.
- Students preparing for university mathematics examinations.
- Students requiring additional mathematical learning support.

## 5. Academic Scope

The initial version focuses exclusively on university-level mathematics.

### Supported Subjects

- Calculus (高等数学)
- Linear Algebra (线性代数)
- Discrete Mathematics (离散数学)
- Probability Theory (概率论)
- Mathematical Statistics (数理统计)

Additional mathematical subjects may be introduced according to student needs and the availability of authorized academic resources.

Physics, programming, chemistry, and other engineering subjects are outside the current project scope.

## 6. Core Features

### 6.1 AI Mathematics Assistant

A course-specific AI assistant designed to help students understand mathematics.

Planned capabilities:

- Answer mathematical questions.
- Explain mathematical concepts.
- Provide step-by-step solutions.
- Explain formulas, theorems, and proofs.
- Generate mathematical examples.
- Support follow-up questions.
- Adapt explanations to the student's knowledge level.
- Consult available academic resources.
- Provide source references when available.

### 6.2 Intelligent Mathematical Problem Solver

A mathematical problem-solving system capable of analyzing exercises and generating structured explanations.

The system aims to provide:

- Problem interpretation.
- Identification of relevant mathematical concepts.
- Relevant formulas and theorems.
- Step-by-step calculations.
- Final answers.
- Alternative solution methods.
- Computational verification where applicable.

SymPy and other appropriate mathematical tools may be used to verify supported calculations.

### 6.3 Digital Learning Lab

A centralized digital learning environment containing authorized mathematical textbooks and course materials.

Students will be able to:

- Browse available mathematical textbooks.
- Access course-specific learning materials.
- Upload their own academic documents.
- Organize resources by subject and chapter.
- Search mathematical content.
- Ask questions about uploaded materials.
- Generate summaries and revision notes.
- Retrieve relevant formulas and definitions.

Supported file formats may include:

- PDF
- TXT
- DOCX
- Markdown
- Images containing mathematical content

The AI assistant will be able to consult authorized resources in the Digital Learning Lab to generate academically grounded responses.

User-uploaded resources should remain private unless sharing is explicitly authorized.

### 6.4 Past Examination Analysis

The platform aims to analyze available and authorized previous mathematics examinations.

Planned capabilities:

- Classify examination questions by subject.
- Identify recurring mathematical topics.
- Identify common question types.
- Analyze topic frequency.
- Estimate question difficulty.
- Identify important formulas and concepts.
- Generate structured revision recommendations.

Historical examination patterns are intended to support preparation and do not guarantee future examination content.

### 6.5 AI Mock Examination Generator

Students will be able to generate practice examinations based on available course materials and previous examination patterns.

Planned configuration options:

- Mathematical subject.
- Selected chapters.
- Difficulty level.
- Number of questions.
- Question types.
- Examination duration.

Generated examinations may include:

- Mathematical exercises.
- Step-by-step solutions.
- Answer explanations.
- Suggested scoring criteria.
- Computationally verified answers where applicable.

### 6.6 Personalized Study Support

The platform aims to provide personalized learning recommendations based on student interactions and performance.

Planned capabilities:

- Identify weak mathematical topics.
- Recommend relevant learning materials.
- Recommend targeted practice exercises.
- Generate personalized revision plans.
- Track learning progress.
- Review incorrect answers.

### 6.7 Multilingual Mathematics Support

The initial target languages are:

- Simplified Chinese
- English

The platform aims to help international students understand Chinese mathematical terminology while receiving explanations in their preferred supported language.

### 6.8 Academic Knowledge Retrieval

Retrieval-Augmented Generation (RAG) will be evaluated as a method for connecting AI-generated responses with relevant academic resources.

The proposed retrieval process includes:

1. Document upload.
2. Text extraction.
3. Document preprocessing.
4. Content chunking.
5. Embedding generation.
6. Vector storage.
7. Relevant content retrieval.
8. Context-aware response generation.
9. Source attribution.

### 6.9 Mathematical Answer Verification

The platform aims to improve answer reliability through:

- Academic source retrieval.
- Symbolic computation.
- Numerical verification.
- Formula validation.
- Structured response validation.
- Mathematical consistency checks.
- Source attribution.
- Uncertainty communication.

The system should distinguish between computationally verified results and answers that could not be independently verified.

## 7. System Architecture

The proposed system consists of the following components:

- Frontend Application
- Backend API
- AI Orchestration System
- Large Language Model
- Digital Learning Lab
- Document Processing Pipeline
- Academic Retrieval System
- Vector Database
- Mathematical Verification System
- Application Database
- Examination Analysis System

```mermaid
flowchart TD
    U[Student] --> F[Frontend]
    F --> B[Backend API]

    B --> A[AI Orchestrator]
    B --> DB[(Application Database)]
    B --> L[Digital Learning Lab]

    L --> P[Document Processing]
    P --> E[Embeddings]
    E --> V[(Vector Database)]

    A --> R[Academic Retrieval]
    R --> V
    R --> A

    A --> M[Large Language Model]
    M --> A

    A --> X[Examination Analysis]
    X --> A

    A --> C[Mathematical Verification]
    C --> S[SymPy and Validation Tools]
    S --> C

    C --> O[Final Response and Sources]
    O --> B
    B --> F
```

Detailed technical implementation documentation will be maintained in [src/README.md](src/README.md).

## 8. AI Processing Workflow

The proposed AI workflow consists of:

1. Receive the student's question.
2. Identify the mathematical subject.
3. Identify the question type.
4. Retrieve relevant academic materials when required.
5. Construct the AI prompt.
6. Generate an initial response.
7. Apply mathematical verification tools where applicable.
8. Validate the response structure.
9. Attach available academic references.
10. Communicate uncertainty when verification is unavailable.
11. Return the final response.

## 9. Proposed Technology Stack

### Frontend

- React or Next.js
- TypeScript
- Tailwind CSS
- Responsive web design
- Mathematical formula rendering

### Backend

- Python
- FastAPI
- REST APIs
- Authentication and authorization
- Database management
- Document upload services

### Artificial Intelligence

- Large Language Models (LLMs)
- PPIO or compatible AI providers
- Prompt engineering
- Retrieval-Augmented Generation (RAG)
- Embedding models
- Structured JSON responses
- SymPy
- AI evaluation tools

### Academic Knowledge Base

- Document parsing
- Text extraction
- Optical Character Recognition (OCR)
- Vector database
- Semantic search
- Academic metadata management

### Development Tools

- Git
- GitHub
- Visual Studio Code
- OpenCode
- API testing tools
- Automated testing tools

The final technology stack will be confirmed following technical research and evaluation.

## 10. Repository Structure

The repository follows the project submission structure provided by the course instructor.

```text

project/
│
├── README.md
├── LICENSE
├── .gitignore
├── .env.example
│
├── src/
│   ├── README.md
│   │
│   ├── frontend/
│   │   ├── pages/
│   │   ├── components/
│   │   ├── services/
│   │   ├── styles/
│   │   └── assets/
│   │
│   ├── backend/
│   │   ├── api/
│   │   ├── routes/
│   │   ├── database/
│   │   ├── models/
│   │   ├── services/
│   │   └── auth/
│   │
│   └── ai/
│       ├── ingestion/
│       ├── extraction/
│       ├── rag/
│       ├── retrieval/
│       ├── prompts/
│       ├── math_solver/
│       ├── verification/
│       ├── exam_generator/
│       ├── knowledge_lab/
│       ├── evaluation/
│       └── tests/
│
├── product/
│   ├── README.md
│   ├── user-flow/
│   ├── prototypes/
│   └── ui-design/
│
├── tests/
│   ├── integration/
│   └── end-to-end/
│
└── docs/
    ├── architecture.md
    ├── api.md
    └── security.md
```

### Required Documentation

| File | Purpose |
|---|---|
| README.md | Project overview, installation and deployment instructions |
| src/README.md | Technical implementation documentation |
| product/README.md | Product Requirements Document (PRD) |

### Additional Documentation

- System architecture.
- API documentation.
- AI pipeline documentation.
- Research documentation.
- Evaluation reports.
- User flow diagrams.
- UI prototypes.

## 11. Development Team

| Member | Area of Contribution |
|---|---|
| Heianza | Artificial Intelligence |
| Hussein | Backend Development |
| Jeren | Frontend Development |
| 高嘉恒 | Research & Collaborative Development |

### Heianza — Artificial Intelligence

- AI architecture.
- AI model research and integration.
- Prompt engineering.
- AI orchestration.
- Retrieval-Augmented Generation.
- Academic knowledge retrieval.
- Mathematical verification.
- Examination analysis.
- Mock examination generation.
- AI evaluation and optimization.
- Integration with frontend and backend components.

### Hussein — Backend Development

- Backend architecture.
- API development.
- Database management.
- Authentication and authorization.
- Document upload services.
- Backend security.
- AI service integration.
- System deployment.
- Integration and maintenance of the main branch.

### Jeren — Frontend Development

- User interface and user experience.
- Frontend architecture.
- AI assistant interface.
- Mathematical formula rendering.
- Digital Learning Lab interface.
- Examination preparation interface.
- Mock examination interface.
- Responsive design.
- Frontend and backend integration.

### 高嘉恒 — Research & Collaborative Development

- Academic and technical research.
- Research on mathematical learning resources.
- Investigation of existing educational AI solutions.
- Technology evaluation.
- Collaborative support across frontend, backend, and AI development.
- Testing and debugging.
- Preparation of evaluation datasets.
- Project documentation.
- Product research and evaluation.

### Team Collaboration

All members contribute to project planning, technical discussions, problem-solving, testing, documentation, and continuous improvement.

## 12. GitHub Development Workflow

### Branch Structure

| Branch | Purpose |
|---|---|
| main | Stable and approved project version |
| develop | Integration and testing |
| feature/frontend | Frontend development |
| feature/backend | Backend development |
| feature/ai | Artificial intelligence development |
| feature/research | Research and collaborative development |

Additional feature branches may be created when required.

### Main Branch Policy

The main branch is reserved for stable, reviewed, and tested project versions.

- Only Hussein is authorized to modify or merge changes into the main branch.
- Other team members must work on dedicated feature branches.
- Direct commits to main by other team members are prohibited.
- Changes must be reviewed and tested before integration.
- Pull requests must be used for collaborative integration.
- Force pushes to main are prohibited.
- The main branch must not contain experimental or untested code.

### Development Process

1. Create or select a GitHub Issue.
2. Create a feature branch from develop.
3. Implement the assigned functionality.
4. Test the implementation locally.
5. Commit changes using descriptive messages.
6. Push the feature branch to GitHub.
7. Open a Pull Request targeting develop.
8. Review and test the changes.
9. Resolve identified issues.
10. Integrate approved changes into develop.
11. Hussein reviews and integrates stable changes into main.

### Commit Convention

```text
feat: add new functionality
fix: resolve a bug
docs: update documentation
style: improve interface or formatting
refactor: improve existing code
test: add or update tests
chore: update project configuration
```

## 13. Installation

### Clone the Repository

```bash
git clone https://github.com/heianza/hust-ai-study-copilot.git
cd hust-ai-study-copilot
```

### Prerequisites

The required runtime versions and dependencies will be documented once the technology stack is finalized.

### Environment Configuration

An example environment configuration file will be provided:

```text
.env.example
```

Developers must create their own local environment configuration.

API keys, passwords, access tokens, and private credentials must never be committed to GitHub.

### Running the Application

Frontend, backend, AI service, and database setup instructions will be added once the corresponding components are implemented.

## 14. Deployment

Deployment documentation will include:

- System requirements.
- Environment configuration.
- Dependency installation.
- Database initialization.
- AI provider configuration.
- Backend deployment.
- Frontend deployment.
- Security configuration.
- Application verification.

Deployment instructions will be completed and tested before the final project submission.

The application is not yet deployed.

## 15. Security and Privacy

The project aims to implement:

- Secure API key management.
- Server-side AI provider integration.
- Environment variable protection.
- Authentication and authorization.
- Input validation.
- File upload validation.
- Rate limiting.
- Secure database access.
- Dependency security checks.
- Prompt injection mitigation.
- Protection of user-uploaded documents.
- Prevention of unauthorized access.

The public repository must not contain:

- API keys.
- Passwords.
- Private credentials.
- Personal student information.
- Unauthorized textbooks.
- Confidential examination materials.
- Private user-uploaded documents.

## 16. Responsible AI and Academic Integrity

HUST AI Study Copilot is designed to support academic learning and examination preparation.

The platform promotes:

- Independent learning.
- Mathematical understanding.
- Academic integrity.
- Responsible AI usage.
- Transparent source attribution.
- Communication of uncertainty.
- Respect for copyright.
- Protection of personal information.

AI-generated answers may contain inaccuracies and should not be treated as automatically correct.

The platform is intended for legitimate study and revision, not unauthorized assistance during examinations.

## 17. Testing and Evaluation

### Functional Testing

- Frontend functionality.
- Backend API functionality.
- Authentication.
- Document uploads.
- Academic resource retrieval.
- AI response generation.
- Examination analysis.
- Mock examination generation.

### Mathematical Evaluation

- Final answer correctness.
- Step-by-step solution accuracy.
- Formula correctness.
- Mathematical reasoning.
- Symbolic verification.
- Numerical verification.
- Proof explanation quality.

### AI Evaluation

- Answer relevance.
- Source accuracy.
- Citation accuracy.
- Hallucination rate.
- Retrieval quality.
- Response consistency.
- Multilingual performance.
- Response latency.
- Token consumption.

### Security Testing

- Invalid input handling.
- Unauthorized access prevention.
- API key exposure prevention.
- Malicious file upload prevention.
- Prompt injection resistance.
- Dependency vulnerability checks.

### Student Evaluation

The team plans to evaluate the platform with students through:

- Mathematical problem-solving tasks.
- Examination preparation exercises.
- Usability testing.
- Student feedback.
- Comparison with general-purpose AI assistants.
- Evaluation of mathematical understanding.

Evaluation results will be documented to identify limitations and improvement opportunities.

## 18. Development Roadmap

### Phase 1 — Planning and Research

- [ ] Define product requirements.
- [ ] Prepare the PRD.
- [ ] Research existing solutions.
- [ ] Finalize system architecture.
- [ ] Confirm technology stack.
- [ ] Configure repository structure.
- [ ] Configure development branches.

### Phase 2 — Core Infrastructure

- [ ] Initialize frontend.
- [ ] Initialize backend.
- [ ] Configure database.
- [ ] Configure AI provider.
- [ ] Establish API communication.
- [ ] Implement basic mathematical AI assistant.

### Phase 3 — AI Development

- [ ] Implement AI orchestration.
- [ ] Develop mathematical prompts.
- [ ] Implement structured AI responses.
- [ ] Integrate SymPy.
- [ ] Implement answer verification.
- [ ] Prepare AI evaluation datasets.
- [ ] Evaluate mathematical accuracy.

### Phase 4 — Digital Learning Lab

- [ ] Implement document upload.
- [ ] Implement document processing.
- [ ] Implement text extraction.
- [ ] Configure embedding generation.
- [ ] Configure vector storage.
- [ ] Implement academic retrieval.
- [ ] Connect academic resources to the AI assistant.
- [ ] Implement source citations.

### Phase 5 — Examination Preparation

- [ ] Collect authorized previous examinations.
- [ ] Classify mathematical questions.
- [ ] Analyze recurring examination topics.
- [ ] Implement mock examination generation.
- [ ] Implement personalized revision recommendations.
- [ ] Implement learning progress tracking.

### Phase 6 — Integration and Evaluation

- [ ] Integrate frontend and backend.
- [ ] Integrate AI services.
- [ ] Integrate Digital Learning Lab.
- [ ] Conduct functional testing.
- [ ] Conduct mathematical accuracy testing.
- [ ] Conduct security testing.
- [ ] Collect student feedback.
- [ ] Resolve identified issues.

### Phase 7 — Deployment and Submission

- [ ] Deploy the application.
- [ ] Complete deployment instructions.
- [ ] Complete technical implementation documentation.
- [ ] Complete the PRD.
- [ ] Prepare user flow diagrams.
- [ ] Prepare UI prototypes.
- [ ] Prepare project demonstration.
- [ ] Verify instructor submission requirements.

## 19. Expected Impact

HUST AI Study Copilot aims to:

- Improve access to mathematical learning resources.
- Reduce language-related academic barriers.
- Improve mathematical understanding.
- Support structured examination preparation.
- Encourage independent learning.
- Improve the reliability of AI-assisted mathematics.
- Help students identify and address mathematical knowledge gaps.

## 20. License

The project license will be confirmed by the development team.

Third-party software, textbooks, and academic resources remain subject to their respective licenses and copyright restrictions.

## 21. Project Status

Current status: Under Development.

The features, architecture, and technologies described in this repository represent the planned development scope.

Implementation progress will be documented throughout the development process.

## 22. Disclaimer

HUST AI Study Copilot is an independent student-developed academic project.

It is not an official HUST service unless formally authorized by the university.

---

**HUST AI Study Copilot**

From Coursework to Exam Success
