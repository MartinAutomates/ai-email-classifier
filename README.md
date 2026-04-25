# AI Email Classifier 🤖📧

A Python tool that automatically classifies incoming emails by category and urgency using AI (Groq LLM API).

## Features
- Classifies emails into: Sales Lead, Support, Complaint, Spam, Partnership
- Assigns priority level: High, Medium, Low
- Detects sentiment: Positive, Neutral, Negative
- Suggests action for each email
- Saves results to JSON file

## Tech Stack
Python, Groq API, LLaMA 3.3 70B, JSON

## How to Run
1. Install dependencies: `pip install groq`
2. Add your Groq API key in the configuration section
3. Run: `python main.py`
4. Check `email_classifications.json` for results

## Example Output
Each email is classified with:
- Category (SALES_LEAD, SUPPORT, COMPLAINT, SPAM, PARTNERSHIP)
- Priority (HIGH, MEDIUM, LOW)
- Sentiment (POSITIVE, NEUTRAL, NEGATIVE)
- Suggested action
