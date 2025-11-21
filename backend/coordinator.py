from backend.agents.creative import creative_agent
from backend.agents.analyst import analyst_agent
from backend.agents.retrieval import retrieval_agent
from backend.agents.synthesizer import synthesizer_agent

def run_pipeline(prompt):
    creative = creative_agent(prompt)
    retrieval = retrieval_agent(prompt)
    analyst = analyst_agent(creative)
    final = synthesizer_agent(creative, analyst, retrieval)

    return {
        "creative": creative,
        "analyst": analyst,
        "retrieval": retrieval,
        "final_answer": final
    }
