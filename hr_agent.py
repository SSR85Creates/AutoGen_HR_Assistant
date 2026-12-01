
import asyncio
import os

from dotenv import load_dotenv
from autogen_agentchat.agents import AssistantAgent
from autogen_agentchat.ui import Console
from autogen_ext.models.openai import OpenAIChatCompletionClient


# 1. Load environment variables from .env
load_dotenv()

# 2. Read OpenAI API key
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OPENAI_API_KEY not found in .env file")


# 3. Main asynchronous function
async def main():

    # Configure OpenAI model client
    model_client = OpenAIChatCompletionClient(
        model="gpt-4o-mini",
        api_key=api_key
    )

    try:
        # 4. Create AutoGen AssistantAgent
        agent = AssistantAgent(
            name="hr_assistant",
            model_client=model_client,
            system_message="You are an HR assistant."
        )

        # 5. Assign task and display response
        await Console(
            agent.run_stream(
                task=(
                    "Write a job description for a Junior Python Developer "
                    "in exactly five bullet points. "
                    "Do not include a heading. "
                    "Each bullet point must be one line."
                )
            )
        )

    finally:
        # 6. Close model client
        await model_client.close()


# 7. Execute using asyncio
if __name__ == "__main__":
    asyncio.run(main())
