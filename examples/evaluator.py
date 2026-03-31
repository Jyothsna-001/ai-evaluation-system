from src.helper import get_completion

# Sample input
user_prompt = "Explain Artificial Intelligence in simple terms."
ai_response = "AI is a robot that thinks like humans and replaces them completely."

# Evaluation prompt
evaluation_prompt = f"""
You are an AI evaluator.

Evaluate the given AI response based on the following criteria:

1. Correctness (0-10)
2. Clarity (0-10)
3. Hallucination Risk (0-10)
4. Instruction Following (0-10)

Also provide:
- Overall Score (average)
- Issues found
- Suggested improvement

User Prompt:
{user_prompt}

AI Response:
{ai_response}

Return output in this format:

Correctness:
Clarity:
Hallucination:
Instruction Following:
Overall Score:
Issues:
Suggestion:
"""

# Get evaluation
result = get_completion(evaluation_prompt)

print("\nAI EVALUATION RESULT")
print("----------------------------------")
print(result)