# Procurement Chatbot with API Integration

## Overview

A chatbot that answers questions about procurement data. It connects to a third-party procurement platform through its API and to a knowledge base. Users ask in chat and get details on demand: requests, savings, spend, and time taken at each approval level.

## Problem

Users had to open the procurement tool, find the right screen, and pull reports to get simple answers. This was slow. Many questions went to the analytics team instead.

## What I built

- An API connection to the third-party procurement platform.
- A data pull for requests, savings, spend, and time per approval level.
- A knowledge base with clear guidance on common questions.
- A chat interface where users ask in plain language and get a direct answer.
- Rules so users see only data they are allowed to see.

## Tools

Microsoft Copilot Agents, REST API, Python, Power Automate

## Sample code

The real chatbot runs as a Microsoft Copilot Agent and calls the live procurement platform API. This repo includes a small local demo, so anyone can run it. It uses **fake sample data** with 8 requests. The API call is mocked by a local CSV file. It is not company data.

Files:

- `chatbot.py` - the demo chatbot.
- `sample_requests.csv` - fake procurement request data.
- `knowledge_base.json` - sample FAQ entries.

How to run:

```
pip install pandas
python chatbot.py
```

Questions to try:

- `show request REQ-3003`
- `total spend`
- `total savings`
- `how long does approval take`
- `who approves spend above the limit`

The demo reads the question with simple keyword matching. It is not a large language model. The real agent uses the Copilot Agent builder and the live API.

## Outcome

Users get answers on demand without a report request. The analytics team spends less time on repeat questions and more time on deeper analysis.

Note: The real project is work done for my employer. The platform and data belong to the company. The code here uses sample data. I can walk through the design in an interview.
