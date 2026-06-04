# Autonomous Multi-Agent Research & Synthesis Engine

An advanced, stateful multi-agent system built using **LangGraph** that orchestrates an automated workflow to research, draft, and critically review technical content using real-time data.

## 🏗️ System Architecture
The workflow leverages an iterative, self-correcting graph execution pattern:
1. **Researcher Node**: Utilizes the **Tavily Search API** to gather real-time ground truth data.
2. **Writer Node**: Uses **Llama 4** via **Groq** to synthesize research into a cohesive paragraph.
3. **Critic Node**: Reviews the draft against real-time accuracy and conciseness guidelines, passing structural feedback back to the Writer for up to 3 evaluation loops.

## 🛠️ Tech Stack
- **Orchestration:** LangGraph
- **Inference Engine:** Groq Cloud (LPU Hardware)
- **Core LLM:** Meta Llama 4 Preview (`meta-llama/llama-4-scout-17b-16e-instruct`)
- **Search Tool:** LangChain Tavily Integration
- **Environment & Package Management:** `uv` (Fast Python packaging)

## 🚀 Local Setup

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Raavi-srikanth/autonomous-multi-agent-researcher.git](https://github.com/Raavi-srikanth/autonomous-multi-agent-researcher.git)
   cd autonomous-multi-agent-researcher