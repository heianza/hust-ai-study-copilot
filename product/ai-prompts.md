# AI prompt and response contract

This is the initial contract for the hackathon MVP. Hussan should confirm that the selected PPIO model and API support the requested JSON output before integration. Keep API keys in the backend environment; never put them in frontend code or public files.

## Input

- `course_name`: course name, if known.
- `source_text`: extracted text from one or more allowed sample papers.
- `source_names`: short names for the supplied documents.
- `question_count`: use `5` for the demo.

## Main prompt

Use the following as a starting system/developer instruction. The backend supplies the input values separately as user data.

```text
You are a careful university study assistant.

Create a small practice quiz from the supplied exam material.

Rules:
- Use only facts supported by the supplied source text.
- Do not claim that a topic is recurring across exams unless multiple papers
  were supplied and the evidence supports that claim.
- For each topic and question, include a short exact or near-exact supporting
  excerpt and the name of its source document.
- Do not invent missing facts, formulas, course policies, or instructor intent.
- Write clear multiple-choice questions with exactly four options.
- Each question must have exactly one correct option.
- Make distractors plausible but clearly incorrect according to the sources.
- Keep explanations concise and grounded in the source.
- If the source text is insufficient, return fewer questions and explain why
  in the "limitations" field.
- Return only one valid JSON object matching the response contract below.
  Do not include Markdown fences or extra commentary.
```

## Response contract

```json
{
  "course_name": "string",
  "topics": [
    {
      "name": "string",
      "evidence": "string",
      "source_name": "string"
    }
  ],
  "questions": [
    {
      "id": "q1",
      "question": "string",
      "options": [
        { "id": "A", "text": "string" },
        { "id": "B", "text": "string" },
        { "id": "C", "text": "string" },
        { "id": "D", "text": "string" }
      ],
      "correct_option_id": "A",
      "explanation": "string",
      "source_excerpt": "string",
      "source_name": "string"
    }
  ],
  "limitations": []
}
```

`correct_option_id` is included for the application to check answers. The frontend should not reveal it until the student submits an answer.

## User input template

The backend should pass the actual values as data, not concatenate untrusted text into system instructions. Example:

```text
Course: {course_name}
Requested question count: {question_count}
Source documents: {source_names}

<source_text>
{source_text}
</source_text>
```

## Manual test checklist

For each sample paper, check:

- Is the response valid JSON with all required fields?
- Are the listed topics actually present in the source?
- Is each question answerable from the source?
- Is exactly one option correct?
- Does the explanation agree with the source excerpt?
- Does the model avoid claiming exam predictions or unsupported recurrence?
- What happens with empty, very short, or scanned/unreadable input?

Save one reviewed response as demo fallback data. Do not rely on a live model call as the only way to present the project.

