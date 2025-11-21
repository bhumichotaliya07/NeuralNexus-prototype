from backend.utils import call_llm


def analyst_agent(creative_output):
    full_prompt = f"""
    You are Analyst Agent.
    Analyse these ideas:
    {creative_output}
    Give feasibility ratings.
    """
    return call_llm(full_prompt)
