import os
import requests
from dotenv import load_dotenv
import google.generativeai as genai
from rich.console import Console
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
from rich.table import Table

load_dotenv()
genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")

console = Console()

class WebResearchAgent:
    def __init__(self, topic: str):
        self.topic = topic
        self.questions = []
        self.research_data = {}
        self.model = genai.GenerativeModel("gemini-2.5-flash-lite")

    def generate_questions(self):
        """Generate 5–6 research questions using Gemini."""
        prompt = f"""
        Generate 5-6 insightful research questions about the topic: '{self.topic}'.
        Cover different aspects like causes, effects, policies, and trends.
        Return only a numbered list of questions.
        """
        response = self.model.generate_content(prompt)
        self.questions = [q.strip(" -") for q in response.text.split("\n") if q.strip()]
        console.rule("[bold cyan]Generated Research Questions")
        table = Table(show_header=True, header_style="bold magenta")
        table.add_column("No.", justify="center", width=6)
        table.add_column("Question", justify="left")
        for i, q in enumerate(self.questions, 1):
            table.add_row(str(i), q)
        console.print(table)
        return self.questions

    def search_web(self, query):
        """Use Tavily API to search the web."""
        url = "https://api.tavily.com/search"
        headers = {"Content-Type": "application/json"}
        payload = {"api_key": TAVILY_API_KEY, "query": query, "num_results": 5}
        response = requests.post(url, json=payload, headers=headers)
        if response.status_code != 200:
            console.print(f"[red]Error: Tavily API request failed ({response.status_code})[/red]")
            return []
        data = response.json()
        results = []
        for item in data.get("results", []):
            results.append({
                "title": item.get("title", "No Title"),
                "content": item.get("content", "No Content")
            })
        return results

    def gather_information(self):
        """Perform search and summarization for each question."""
        with Progress(
            SpinnerColumn(),
            TextColumn("[bold blue]{task.description}"),
            BarColumn(),
            TimeElapsedColumn(),
            console=console
        ) as progress:
            task = progress.add_task("Gathering information...", total=len(self.questions))

            for question in self.questions:
                progress.update(task, description=f"[cyan]Searching for:[/] {question}")
                search_results = self.search_web(question)
                combined_text = "\n".join([res["content"] for res in search_results])

                summary_prompt = f"""
                Summarize the following information into a concise and factual paragraph
                answering the question: "{question}".
                Information:
                {combined_text}
                """
                summary = self.model.generate_content(summary_prompt).text
                self.research_data[question] = summary
                progress.advance(task)


    def generate_report(self):
        """Compile findings into a Markdown report."""
        report_sections = [f"# Research Report on {self.topic}\n"]
        report_sections.append(f"## Introduction\nThis report explores key questions about **{self.topic}**, combining AI reasoning and web research.\n")

        for i, (question, answer) in enumerate(self.research_data.items(), 1):
            report_sections.append(f"## {i}. {question}\n{answer}\n")

        report_sections.append("## Conclusion\nThe findings summarize the most relevant web insights synthesized by Gemini.\n")
        final_report = "\n".join(report_sections)

        output_path = f"research_report_{self.topic.replace(' ', '_')}.md"
        with open(output_path, "w", encoding="utf-8") as f:
            f.write(final_report)

        console.rule("[bold green]Report Generated Successfully")
        console.print(f"📄 Saved as: [bold yellow]{output_path}[/bold yellow]")
        return final_report



if __name__ == "__main__":
    console.rule("[bold green]Web Research Agent (ReAct Pattern)")
    topic = console.input("[bold cyan]Enter a research topic:[/bold cyan] ").strip()

    agent = WebResearchAgent(topic)
    agent.generate_questions()
    agent.gather_information()
    agent.generate_report()
