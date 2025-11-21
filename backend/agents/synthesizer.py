from backend.utils import call_llm


def synthesizer_agent(creative, analyst, retrieval):
    prompt = f"""
    Combine this:
    Creative: {creative}
    Analyst: {analyst}
    Retrieval: {retrieval}

    Give a final summarized answer.
    """
    return call_llm(prompt)
