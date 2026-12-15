"""
Procurement Chatbot with API Integration - sample project.

This is a small local demo. It uses fake sample data and a mock API function.
It shows the parts of the real chatbot:
1. Pull request data from a procurement API (mocked here with a local CSV).
2. Load a knowledge base for common questions.
3. Understand a user question and return the right answer.
4. Keep the answer short and clear.

Run:  python chatbot.py
Ask in the input prompt, for example:
  show request REQ-3003
  total spend
  total savings
  how long does approval take
  who approves spend above the limit
  quit
"""

import json
import re

import pandas as pd

DATA_FILE = "sample_requests.csv"
KNOWLEDGE_BASE_FILE = "knowledge_base.json"


def fetch_requests_from_api():
    """Mock API call. In the real chatbot, this calls the procurement platform."""
    return pd.read_csv(DATA_FILE)


def load_knowledge_base():
    with open(KNOWLEDGE_BASE_FILE, "r", encoding="utf-8") as file:
        return json.load(file)["faq"]


def lookup_request(df, request_id):
    row = df[df["request_id"].str.lower() == request_id.lower()]
    if row.empty:
        return f"I could not find request {request_id}."
    row = row.iloc[0]
    return (
        f"Request {row['request_id']} ({row['category']}, {row['supplier']}): "
        f"amount ${row['amount_usd']:,}, savings ${row['savings_usd']:,}, "
        f"status {row['status']}. Time at each level: level 1 {row['time_level1_days']} days, "
        f"level 2 {row['time_level2_days']} days, XLT {row['time_xlt_days']} days."
    )


def search_faq(faqs, question):
    """Find the FAQ item with the most word overlap with the question."""
    words = set(re.findall(r"[a-z]+", question.lower()))
    stop_words = {"the", "a", "an", "is", "are", "how", "do", "i", "to", "for", "of", "in", "on", "does", "what", "who"}
    words -= stop_words

    best = None
    best_score = 0
    for item in faqs:
        item_words = set(re.findall(r"[a-z]+", item["question"].lower())) - stop_words
        score = len(words & item_words)
        if score > best_score:
            best, best_score = item, score

    return best["answer"] if best and best_score >= 2 else None


def answer_question(question, df, faqs):
    text = question.strip().lower()

    match = re.search(r"req-\d+", text)
    if match:
        return lookup_request(df, match.group(0))

    if "total spend" in text or "how much" in text and "spend" in text:
        return f"Total spend for the {len(df)} requests is ${df['amount_usd'].sum():,}."

    if "total savings" in text or ("savings" in text and "total" in text):
        return f"Total savings for the {len(df)} requests is ${df['savings_usd'].sum():,}."

    if "slowest" in text or "delay" in text or "how long" in text or "approval take" in text:
        return (
            f"Average time at each approval level: level 1 "
            f"{df['time_level1_days'].mean():.1f} days, level 2 "
            f"{df['time_level2_days'].mean():.1f} days, XLT "
            f"{df['time_xlt_days'].mean():.1f} days. XLT is the slowest step."
        )

    faq_answer = search_faq(faqs, question)
    if faq_answer:
        return faq_answer

    return "I did not understand that question. Try: show request REQ-3001, total spend, total savings, or how long does approval take."


def main():
    df = fetch_requests_from_api()
    faqs = load_knowledge_base()

    print("Procurement Chatbot (sample data). Type 'quit' to stop.")
    while True:
        question = input("\nYou: ")
        if question.strip().lower() in {"quit", "exit"}:
            break
        print(f"Bot: {answer_question(question, df, faqs)}")


if __name__ == "__main__":
    main()
