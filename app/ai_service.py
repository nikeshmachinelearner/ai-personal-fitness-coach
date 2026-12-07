import os

from dotenv import load_dotenv

from openai import OpenAI


load_dotenv()

client = OpenAI(
    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)

def build_conversation_context(
    chat_history,
) -> str:
    if not chat_history:
        return "No previous conversation."

    chronological_history = list(
        reversed(chat_history)
    )

    context_lines = []

    for item in chronological_history:
        context_lines.append(
            f"User: {item.user_message}"
        )

        context_lines.append(
            f"Coach: {item.ai_response}"
        )

    return "\n".join(context_lines)



def ask_coach(
    context,
    message,
    user_profile
):

    prompt = f"""

You are an AI Fitness Coach.

User Profile:

Name: {user_profile.get('name')}

Age: {user_profile.get('age')}

Weight: {user_profile.get('weight')}

Goal: {user_profile.get('goal')}

Previous Context:

{context}

Current Question:

{message}

Provide educational fitness guidance.

Do not provide medical diagnosis.

"""

    response = client.chat.completions.create(

        model="gpt-4o-mini",

        messages=[

            {
                "role": "system",
                "content":
                "You are a helpful fitness coach."
            },

            {
                "role": "user",
                "content": prompt
            }

        ]

    )

    return (
        response
        .choices[0]
        .message
        .content
    )



# def ask_coach(
#     context: str,
#     message: str,
#     user_profile: dict,
# ) -> str:
#     name = user_profile.get(
#         "name",
#         "User",
#     )

#     goal = user_profile.get(
#         "goal",
#         "general fitness",
#     )

#     return (
#         f"Hello {name}. Your current goal is "
#         f"{goal}. You asked: '{message}'. "
#         "Your message and recent conversation "
#         "context have been received successfully. "
#         "The real language model response will be "
#         "connected in the next AI integration module. "
#         "For now, use the BMI, calorie, nutrition, "
#         "workout, and dashboard endpoints for "
#         "deterministic recommendations. This app "
#         "provides educational guidance and does not "
#         "replace qualified medical or nutrition care."
#     )
