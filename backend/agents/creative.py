from backend.utils import call_llm

def creative_agent(user_prompt):
    prompt = f"""
    ROLE: Creative Agent
    TASK: Generate 3 creative ideas for this:
    "{user_prompt}"

    FORMAT:
    - Idea 1:
    - Idea 2:
    - Idea 3:
    """
    return call_llm(prompt)
