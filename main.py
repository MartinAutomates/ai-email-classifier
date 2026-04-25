from groq import Groq
import json

# ── CONFIGURATION ──────────────────────────────────────────────────
GROQ_API_KEY = "paste_your_groq_api_key_here"

client = Groq(api_key=GROQ_API_KEY)

# ── SAMPLE EMAILS TO CLASSIFY ──────────────────────────────────────
SAMPLE_EMAILS = [
    {
        "id": 1,
        "from": "john.smith@techcorp.com",
        "subject": "Interested in your automation services",
        "body": "Hi, I run a small e-commerce store and I'm interested in automating my inventory reports. Can we discuss pricing?"
    },
    {
        "id": 2,
        "from": "angry.customer@gmail.com",
        "subject": "My order is broken!!!",
        "body": "I received my order yesterday and it was completely damaged. I want a refund immediately. This is unacceptable!"
    },
    {
        "id": 3,
        "from": "newsletter@randomsite.com",
        "subject": "50% off sale this weekend only!",
        "body": "Don't miss our biggest sale of the year. Click here to shop now and save 50% on all items."
    },
    {
        "id": 4,
        "from": "partner@agency.com",
        "subject": "Partnership opportunity",
        "body": "Hello, we are a digital marketing agency looking for automation partners. We have 50+ clients who could benefit from your services."
    },
    {
        "id": 5,
        "from": "support@client.com",
        "subject": "Quick question about the script",
        "body": "Hi Martin, the script you delivered last week is working great! I just have one small question about how to change the output folder."
    },
]

# ── CLASSIFY EMAIL WITH AI ─────────────────────────────────────────
def classify_email(email: dict) -> dict:
    prompt = f"""You are an email classifier for a freelance automation business.

Classify this email into ONE of these categories:
- SALES_LEAD: Someone interested in buying services
- SUPPORT: Existing client needing help
- COMPLAINT: Angry or unhappy customer
- SPAM: Unwanted marketing or spam
- PARTNERSHIP: Business collaboration opportunity

Also provide:
- priority: HIGH, MEDIUM, or LOW
- suggested_action: What should be done with this email (1 sentence)
- sentiment: POSITIVE, NEUTRAL, or NEGATIVE

Email details:
From: {email['from']}
Subject: {email['subject']}
Body: {email['body']}

Respond ONLY with valid JSON in this exact format:
{{
  "category": "CATEGORY_HERE",
  "priority": "PRIORITY_HERE",
  "sentiment": "SENTIMENT_HERE",
  "suggested_action": "Action here"
}}"""

    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.1,
        )
        text = response.choices[0].message.content.strip()
        text = text.replace("```json", "").replace("```", "").strip()
        result = json.loads(text)
        return result
    except Exception as e:
        return {
            "category": "UNKNOWN",
            "priority": "LOW",
            "sentiment": "NEUTRAL",
            "suggested_action": f"Manual review needed. Error: {str(e)}"
        }

# ── MAIN ───────────────────────────────────────────────────────────
def main():
    print("\n🤖 AI Email Classifier Starting...")
    print(f"   Processing {len(SAMPLE_EMAILS)} emails\n")
    print("=" * 70)

    results = []

    for email in SAMPLE_EMAILS:
        print(f"\n📧 Email #{email['id']}")
        print(f"   From:    {email['from']}")
        print(f"   Subject: {email['subject']}")

        classification = classify_email(email)

        print(f"   Category:  {classification.get('category')}")
        print(f"   Priority:  {classification.get('priority')}")
        print(f"   Sentiment: {classification.get('sentiment')}")
        print(f"   Action:    {classification.get('suggested_action')}")

        results.append({**email, **classification})

    print("\n" + "=" * 70)
    print("\n📊 SUMMARY")
    print(f"   Total emails processed: {len(results)}")

    categories = {}
    for r in results:
        cat = r.get('category', 'UNKNOWN')
        categories[cat] = categories.get(cat, 0) + 1

    for cat, count in categories.items():
        print(f"   {cat}: {count}")

    with open("email_classifications.json", "w") as f:
        json.dump(results, f, indent=2)

    print("\n✅ Results saved to email_classifications.json")
    print("🎉 Done!\n")

if __name__ == "__main__":
    main()
