import os
import sys

# Configuration
SUBMISSION_FILE = "report.txt"
REQUIRED_KEYWORDS = ["architecture", "latency", "scalability", "cache", "throughput"]
MIN_WORD_COUNT = 150

def evaluate_document():
    score = 0
    feedback = []

    # Check 1: File Existence (20 Points)
    if not os.path.exists(SUBMISSION_FILE):
        print(f"❌ ERROR: File '{SUBMISSION_FILE}' was not found in the repository root.")
        print("Final Score: 0/100")
        sys.exit(1)  # Non-zero exit code fails the test run

    score += 20
    feedback.append("✔ File submission detected (+20 pts)")

    # Read content
    with open(SUBMISSION_FILE, "r", encoding="utf-8") as file:
        content = file.read()

    # Check 2: Word Count (30 Points)
    words = content.split()
    word_count = len(words)
    
    if word_count >= MIN_WORD_COUNT:
        score += 30
        feedback.append(f"✔ Word count met: {word_count}/{MIN_WORD_COUNT} words (+30 pts)")
    elif word_count >= (MIN_WORD_COUNT // 2):
        score += 15
        feedback.append(f"⚠️ Partial word count: {word_count}/{MIN_WORD_COUNT} words (+15 pts)")
    else:
        feedback.append(f"❌ Word count too low: {word_count}/{MIN_WORD_COUNT} words (+0 pts)")

    # Check 3: Key Term Coverage (50 Points total, 10 pts per term)
    content_lower = content.lower()
    found_keywords = [kw for kw in REQUIRED_KEYWORDS if kw in content_lower]
    keyword_score = len(found_keywords) * 10
    score += keyword_score

    feedback.append(
        f"✔ Key terms found ({len(found_keywords)}/{len(REQUIRED_KEYWORDS)}): "
        f"{', '.join(found_keywords) if found_keywords else 'None'} (+{keyword_score} pts)"
    )

    # Output Results
    print("=== AUTOGRADER RESULTS ===")
    for log in feedback:
        print(log)
    print(f"\nFinal Calculated Score: {score}/100")

    # Fail the GitHub Action step if score falls below minimum threshold (e.g., 50%)
    if score < 50:
        sys.exit(1)
    
    sys.exit(0)

if __name__ == "__main__":
    evaluate_document()