# Tech Research Crew 🚀

An AI-powered research assistant built with **CrewAI** and **NVIDIA NIM** that performs comprehensive technology research on any topic. The crew uses multi-agent orchestration to research, summarize, and analyze technology concepts with strategic insights.

## Features ✨

- **Multi-Agent Orchestration**: Three specialized AI agents work together seamlessly
  - **Researcher**: Digs deep into technology topics with comprehensive analysis
  - **Summarizer**: Transforms complex information into structured, easy-to-understand summaries
  - **Analyst**: Extracts practical insights and strategic recommendations
  
- **NVIDIA NIM Integration**: Uses NVIDIA's high-performance inference models (Meta Llama 3.1 8B Instruct)
- **Structured Output**: Research results are saved to markdown files with timestamps
- **Indonesian Language Support**: Full support for Indonesian language research and documentation
- **Sequential Processing**: Tasks execute in logical order with context passing between agents

## Prerequisites 📋

- **Python**: 3.12 or higher
- **UV Package Manager**: For dependency management
- **NVIDIA API Key**: Required for LLM access via NVIDIA NIM
- **Virtual Environment**: Recommended for isolation

## Installation 🔧

### 1. Clone the Repository

```bash
git clone <repository-url>
cd tech-research-crew
```

### 2. Create Virtual Environment

```bash
python3.12 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 3. Install Dependencies

```bash
uv sync
# or
uv pip install -e .
```

### 4. Install Additional Tools

```bash
uv add crewai-tools
```

## Configuration ⚙️

### Environment Variables

Create a `.env` file in the project root with your NVIDIA API key:

```env
NVIDIA_API_KEY=nvapi-your-api-key-here
```

**Get Your API Key:**
1. Visit [NVIDIA API Catalog](https://build.nvidia.com/meta/llama-3-1-8b-instruct)
2. Sign up or log in with your NVIDIA account
3. Generate or copy your API key
4. Add it to your `.env` file

### Configuration Details

The system uses the following NVIDIA NIM endpoints:
- **Base URL**: `https://integrate.api.nvidia.com/v1`
- **Model**: `meta/llama-3.1-8b-instruct`
- **Provider**: OpenAI-compatible API

All configuration is managed in `src/config.py`:

```python
from src.config import get_llm

llm = get_llm(temperature=0.3)  # Customize temperature as needed
```

## Usage 📖

### Run Interactive Mode

```bash
uv run main.py
```

The program will prompt you for a topic:
```
Masukkan topik yang ingin diriset:
> jelaskan python
```

### Run with Command-Line Argument

```bash
uv run main.py "jelaskan machine learning"
```

### Output

Results are automatically saved to the `outputs/` directory with timestamps:
```
outputs/research_jelaskan_python_20260402_143022.md
```

### Python API

Use the crew programmatically in your code:

```python
from src.crew import build_tech_research_crew

# Build the crew
crew = build_tech_research_crew("jelaskan cloud computing")

# Execute research
result = crew.kickoff()

# Access results
print(result)
```

## Project Structure 📁

```
tech-research-crew/
├── main.py                 # Entry point with interactive CLI
├── pyproject.toml          # Project metadata and dependencies
├── .env                    # API keys (create this file)
├── .env.example            # Example environment variables
├── README.md               # This file
├── outputs/                # Generated research reports (auto-created)
└── src/
    ├── __init__.py
    ├── agents.py           # Agent definitions (Researcher, Summarizer, Analyst)
    ├── config.py           # LLM configuration and NVIDIA NIM setup
    ├── crew.py             # Crew orchestration and task composition
    └── tasks.py            # Task definitions for each agent
```

## How It Works 🔄

### Agent Workflow

1. **Researcher Agent**
   - Investigates the topic deeply
   - Provides comprehensive understanding of concepts, history, and real-world applications
   - Temperature: 0.3 (focused, deterministic)

2. **Summarizer Agent**
   - Processes researcher's findings
   - Creates structured, easy-to-understand summaries
   - Removes unnecessary details while maintaining essential information
   - Temperature: 0.5 (moderate creativity)

3. **Analyst Agent**
   - Extracts strategic insights from the research
   - Identifies practical applications and alternatives
   - Provides recommendations on when and why to use the technology
   - Temperature: 0.6 (balanced approach)

### Sequential Processing

Tasks execute in sequence with context passing:
```
Research Task → Summary Task → Insight Task → Final Output
```

Each task depends on the previous one, ensuring coherent analysis.

## Dependencies 📦

Core dependencies (see `pyproject.toml`):

- **crewai**: ^1.12.2 - Multi-agent orchestration framework
- **langchain-openai**: ^1.1.12 - LangChain integration
- **python-dotenv**: ^1.1.1 - Environment variable management
- **crewai-tools**: Optional - Extended tool integrations

## Examples 💡

### Research about Python

```bash
uv run main.py "jelaskan python"
```

Expected output includes:
- Comprehensive explanation of Python
- Historical context and evolution
- Real-world applications
- When to use Python vs alternatives
- Learning recommendations

### Research about AI/ML

```bash
uv run main.py "jelaskan machine learning"
```

### Research about Cloud Computing

```bash
uv run main.py "jelaskan cloud computing"
```

## Troubleshooting 🔍

### API Key Error

**Error**: `NVIDIA_API_KEY tidak ditemukan`

**Solution**: 
1. Ensure `.env` file exists in the project root
2. Verify the API key format: `nvapi-...`
3. Check that the file is not in `.gitignore`

### Connection Error

**Error**: `Failed to connect to OpenAI API`

**Solution**:
1. Verify internet connection
2. Check that `https://integrate.api.nvidia.com/v1` is accessible
3. Validate API key has not expired
4. Check NVIDIA API status page

### Memory/Timeout Issues

**Error**: Research takes too long or crashes

**Solutions**:
- Simplify the research topic
- Increase timeout in `main.py`
- Check system resources (RAM, CPU)
- Consider breaking into smaller sub-topics

### Import Errors

**Error**: `ModuleNotFoundError: No module named 'crewai'`

**Solution**:
```bash
uv sync
# or
source .venv/bin/activate
pip install -r requirements.txt
```

## Development 🛠️

### Adding New Agents

Edit `src/agents.py` and add a new agent function:

```python
def create_new_agent() -> Agent:
    return Agent(
        role="Your Agent Role",
        goal="Clear goal for the agent",
        backstory="Deep backstory...",
        llm=get_llm(temperature=0.5),
        verbose=True,
        allow_delegation=False,
    )
```

### Adding New Tasks

Edit `src/tasks.py` and define a task:

```python
def create_new_task(agent: Agent, topic: str) -> Task:
    return Task(
        description=f"Your task description about {topic}",
        expected_output="Expected format of output",
        agent=agent,
        async_execution=False,
    )
```

### Modifying Crew Composition

Edit `src/crew.py` to add agents and tasks to the crew:

```python
from src.agents import create_new_agent
from src.tasks import create_new_task

# In build_tech_research_crew():
new_agent = create_new_agent()
new_task = create_new_task(new_agent, topic)

crew = Crew(
    agents=[..., new_agent],
    tasks=[..., new_task],
    process=Process.sequential,
)
```

## Configuration Options ⚙️

### LLM Temperature Settings

Adjust temperature in `src/agents.py` for different behavior:

- **0.1 - 0.3**: Focused, deterministic responses (ideal for research)
- **0.4 - 0.6**: Balanced creativity and accuracy (ideal for summarization)
- **0.7 - 1.0**: Creative, varied responses (ideal for brainstorming)

### Model Selection

Change the LLM model in `src/config.py`:

```python
def get_llm(model: str = "meta/llama-3.1-8b-instruct", temperature: float = 0.7):
    # Supported NVIDIA NIM models:
    # - meta/llama-3.1-8b-instruct
    # - meta/llama-3.1-70b-instruct
    # - other OpenAI-compatible models via base_url
```

## Performance Notes 📊

- **Average research time**: 1-3 minutes per topic
- **Token usage**: Varies by topic complexity (typically 2,000-5,000 tokens)
- **Network dependency**: Requires stable internet connection
- **Local processing**: All processing happens via API (no local computation)

## Security 🔐

- **API Key Management**: Never commit `.env` files to version control
- **Environment Variables**: Always use `.env` for sensitive data
- **HTTPS**: All communication with NVIDIA NIM uses HTTPS
- **Rate Limiting**: Be aware of API rate limits for your NVIDIA account

## License 📄

This project is open source. See `LICENSE` file for details.

## Contributing 🤝

Contributions are welcome! Please:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/your-feature`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature/your-feature`
5. Create a Pull Request

## Support 💬

For issues or questions:

1. Check the [Troubleshooting](#troubleshooting-) section
2. Review NVIDIA documentation: https://build.nvidia.com
3. Check CrewAI documentation: https://docs.crewai.com
4. Open an issue on the repository

## Acknowledgments 🙏

Built with:
- [CrewAI](https://crewai.com) - Multi-agent orchestration
- [NVIDIA NIM](https://build.nvidia.com) - High-performance inference
- [LangChain](https://python.langchain.com) - LLM integrations

## Changelog 📝

### Version 0.1.0 (2026-04-02)
- Initial release
- Three-agent research workflow (Researcher, Summarizer, Analyst)
- NVIDIA NIM integration
- Indonesian language support
- File-based output system

---

**Happy researching!** 🎓✨

For the latest updates, visit the repository homepage.
