# HUST AI Study Copilot — Product Requirements

## Product

HUST AI Study Copilot helps university students review course materials and practice for exams. The hackathon MVP turns supplied exam text into a short, source-grounded quiz.

## Target user

A university student preparing for an upcoming course exam who has past papers or study materials but needs help turning them into focused practice.

## Problem

Study materials and past papers can be difficult to search and organize. Students may also spend time reviewing topics without knowing whether they understand the material.

## MVP goal

Given the text of one or more past papers, generate:

1. A list of topics found in the supplied material, with supporting excerpts.
2. Five multiple-choice practice questions based only on that material.
3. The correct option, an explanation, and a source excerpt for each question.

When only one paper is supplied, describe topics as “found in this paper”; do not claim they are recurring across exams.

## Main user flow

1. The student selects a course and supplies exam text or a supported PDF.
2. The application extracts the text and sends it to the backend.
3. The backend requests structured output from the PPIO-hosted Claude model.
4. The application displays the topics and practice questions.
5. The student answers the questions and sees the result and explanations.

## In scope

- One course and a small set of supplied sample papers.
- Topic extraction with evidence from the source.
- Five multiple-choice questions per generation.
- Answer checking and explanations.
- A clearly labelled sample/demo dataset as a fallback.

## Out of scope for the hackathon MVP

- Automatic student timetable or campus-account synchronization.
- Automatic retrieval from 1037.wiki.
- Notifications, interactive concept maps, and generated videos.
- Claims that the generated questions predict an actual exam.

## AI requirements

- Use only the supplied source text for factual claims and answers.
- Return data matching the agreed JSON contract in `ai-prompts.md`.
- Include a short supporting excerpt for each topic and question.
- If the text does not support a reliable question, do not invent one; return fewer questions and explain the limitation.
- Treat AI output as study assistance, not as an authoritative answer key.

## Success criteria

- The sample flow completes from source text to quiz.
- The backend can parse the model response as JSON.
- Every generated answer has a supporting source excerpt.
- The team manually reviews the demo questions for clarity and correctness.
- A demo still works if the API is unavailable, using saved sample output.

## Risks and assumptions

- PDF text extraction may fail on scanned or image-only documents.
- Model output may be incorrect or malformed; the backend should validate it.
- PPIO API access, model availability, and token limits must be confirmed by the team.
- Only use materials the team is allowed to use. Do not send personal or sensitive data.

