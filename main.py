import os
import time
from typing import TypedDict
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langgraph.graph import StateGraph, END
from langchain_tavily import TavilySearch


load_dotenv()

llm = ChatGroq(
    model="meta-llama/llama-4-scout-17b-16e-instruct",
    temperature=0.7
)
search_tool = TavilySearch(max_results=2)

class State(TypedDict):
    target_topic: str
    research: str
    draft: str
    critique: str
    revision_cnt : int

def research_node(state: State):
    prompt = f"Latest developments and definition of {state['target_topic']}"
    res = search_tool.invoke({"query": prompt})

    research_context = "\n".join([r['content'] for r in res['results']])
    return {"research": research_context}

    

# 2. Define Nodes using the Native Client
def writer_node(state: State):
    prompt = (
        f"Topic: {state['target_topic']}\n"
        f"Research: {state['research']}\n"
        f"Previous Critique: {state['critique']}\n"
        "CRITICAL INSRUCTION: Write a summary based on the research provided in one paragraph(4-6 sentences)." 
        "Summarizing the topic using the research context. Incorporate the critique's feedback "
        "if present."
    )

    res = llm.invoke(prompt)
    return {"draft": res.text, "revision_cnt": state.get('revision_cnt', 0) + 1}

def critic_node(state: State):
    prompt = f"Critique this summary and suggest improvements : {state['draft']}\n\n"
    "CRITICAL INSRUCTION: Review the paragraph above. Provide your feedback in exactly 2-3 bullet points maximum."
    "Focus only on flow, factual accuracy based on latest trends, "
    "and conciseness.Do not generate revised examples or long essays"

    res = llm.invoke(prompt)
    return {"critique": res.text}

def final_output_node(state: State):
    print(state["draft"])
    return {}

# Building the graph
workflow = StateGraph(State)
workflow.add_node("researcher", research_node)
workflow.add_node("writer", writer_node)
workflow.add_node("critic", critic_node)
workflow.add_node("final_output", final_output_node)


workflow.set_entry_point("researcher")
workflow.add_edge("researcher", "writer")
workflow.add_edge("writer", "critic")

workflow.add_conditional_edges(
    "critic",
    lambda x: "writer" if x["revision_cnt"] < 3 else "final_output"

)

workflow.add_edge("final_output", END)

app = workflow.compile()

if __name__ == "__main__":
    user_input = input("Enter a topic to summarize: ")

    inputs = {
        "target_topic": user_input,
        "revision_cnt": 0,
        "critique": "None",
        "research": ""

    }
    for _ in app.stream(inputs):
        pass



