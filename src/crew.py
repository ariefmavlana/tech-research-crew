from crewai import Crew, Process
from src.agents import create_researcher, create_summarizer, create_insight_extractor
from src.tasks import create_research_task, create_summary_task, create_insight_task

def build_tech_research_crew(topic: str) -> Crew:
    """
    Merakit Tech Reasearch Crew Siap Pakai.
    
    Args:
        topic: topik teknologi yang ingin diriset
        
    Returns:
        Crew yang sudah dikonfigurasi dan siap dijalankan
    """
    # Instalasi Agent
    researcher = create_researcher()
    summarizer = create_summarizer()
    insight_extractor = create_insight_extractor()
    
    # Buat Task dengan urutan yang benar
    research_task = create_research_task(researcher, topic)
    summary_task = create_summary_task(summarizer, research_task)
    insight_task = create_insight_task(insight_extractor, research_task, summary_task)
    
    # Rakit menjadi crew
    crew = Crew(
        agents=[researcher, summarizer, insight_extractor],
        tasks=[research_task, summary_task, insight_task],
        process=Process.sequential,
        verbose=True
    )
    
    return crew