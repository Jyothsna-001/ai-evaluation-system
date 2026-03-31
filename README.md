AI Evaluation System

Overview

This project demonstrates a structured AI evaluation system built using Python and the Gemini API.
It evaluates AI-generated responses based on multiple quality metrics such as correctness, clarity, hallucination risk, and instruction adherence.

The goal of this project is to simulate how AI outputs can be analyzed and improved using structured prompting techniques.

---

Objective

* Build a system that evaluates AI responses
* Apply prompt engineering for structured evaluation
* Understand response quality metrics
* Generate actionable feedback for improvement

---

Project Structure

ai-evaluation-system/

src/
helper.py

examples/
evaluator.py

screenshots/

.env
.env.example
.gitignore
requirements.txt
README.md

---

Technologies Used

* Python
* Gemini API (google-genai)
* python-dotenv

---

How It Works

1. A user prompt and AI-generated response are defined
2. A structured evaluation prompt is created
3. The system sends this prompt to the Gemini model
4. The AI evaluates the response based on defined criteria
5. A structured evaluation result is returned

---

Evaluation Criteria

* Correctness (0–10)
* Clarity (0–10)
* Hallucination Risk (0–10)
* Instruction Following (0–10)

Additional outputs:

* Overall Score
* Issues identified
* Suggested improvements

---

Key Concepts Used

* Prompt Engineering
* Role-based prompting (AI as evaluator)
* Structured output formatting
* Dynamic prompt generation using f-strings
* AI response evaluation logic

---

Code Explanation

helper.py

This file connects the project to the Gemini API.
It loads the API key from the environment file and defines a reusable function to send prompts and receive responses.

Key function:

get_completion(prompt)

* Sends prompt to Gemini model
* Returns generated response text

---

evaluator.py

This is the main file where evaluation logic is implemented.

Steps:

* Define user prompt
* Define AI response
* Create structured evaluation prompt
* Send prompt to Gemini
* Print evaluation results

---

Example Input

User Prompt:
Explain Artificial Intelligence in simple terms.

AI Response:
AI is a robot that thinks like humans and replaces them completely.

---

Example Output

Correctness: 4/10
Clarity: 6/10
Hallucination: High
Instruction Following: 5/10
Overall Score: 5/10

Issues:

* Misleading definition
* Overgeneralization

Suggestion:
Provide a more accurate and balanced explanation of AI.

---

How to Run

1. Create virtual environment
   python -m venv venv

2. Activate environment
   venv\Scripts\activate

3. Install dependencies
   pip install -r requirements.txt

4. Add API key in .env
   GEMINI_API_KEY=your_api_key_here

5. Run the project
   python -m examples.evaluator

---

Testing the System

You can modify the following variables in evaluator.py:

* user_prompt
* ai_response

Run the program again to evaluate different responses.

---

Errors Faced and Fixes

1. ModuleNotFoundError: dotenv
   Fix: pip install python-dotenv

2. No API key provided
   Fix: Add GEMINI_API_KEY in .env

3. Import errors
   Fix: Ensure correct folder structure and file names

---

Key Learnings

* How to structure prompts for evaluation
* How to control AI output format
* Importance of response quality metrics
* How to integrate APIs into Python projects
* Difference between generating vs evaluating AI responses

---

Future Improvements

* Accept dynamic user input instead of fixed input
* Add scoring visualization
* Build a simple UI (Streamlit)
* Store evaluation history

---

Important Note

Do not upload your .env file or API keys to GitHub.
Only include .env.example to show required variables.

---

Author

Jyothsna
