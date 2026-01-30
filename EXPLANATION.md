Web Reasearch Agent

i. How the Smart Agent Thinks (LLM Reasoning)

What is ReAct?
ReAct means the agent does two things:
- Think  - The AI brain thinks of questions and reads stuff
- Do  - The agent searches the internet and makes reports

Step 1: Agent Makes Questions

The Gemini AI is like a smart helper that thinks of good questions!

Step 2: Agent Reads and Tells You

The AI reads lots of stuff and tells you the important parts!


ii. How the Program Works

Simple Flow
```
1. You type a topic → "Space"
2. Agent thinks of questions → "What are stars?" "What is a black hole?"
3. For each question:
   - Agent searches Google (using Tavily)
   - Agent reads 5 websites
   - Agent writes a short answer
4. Agent makes a pretty report with all answers
5. Saves it as a file!
```

The 3 Main Parts

Part 1: Make Questions
(generate_questions)
- You give a topic
- Gemini AI thinks of 5-6 questions
- Shows them in a nice table

Part 2: Find Answers
(gather_information)
- Takes each question
- Searches internet with Tavily
- Gets 5 results
- Gemini reads them and writes answer
- Saves the answer

Part 3: Make Report 
(generate_report)
- Takes all questions and answers
- Puts them in a markdown file
- Adds title and conclusion
- Saves as `research_report_[topic].md`

---

What the Code Does

The Agent Class
```python
class WebResearchAgent:
    - topic: What you want to learn about
    - questions: List of questions
    - research_data: Answers to questions
    - model: The Gemini AI brain
```

Summary

Think → Search → Think → Write → Done!

1. AI thinks of questions
2. Search the web
3. AI reads and summarizes
4. Make a report
5. Save the file
