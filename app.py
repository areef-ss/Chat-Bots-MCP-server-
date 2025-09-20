import asyncio
from dotenv import load_dotenv
from langchain_groq import ChatGroq

from mcp_use import MCPAgent,MCPClient
import os

async def run_mcp_agent():
    load_dotenv()
    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")
    config_file="browser_mcp.json"
    client=MCPClient.from_config_file(config_file)
    print("Initilaizing ChatGroq")
    llm=ChatGroq(model="openai/gpt-oss-120b")
    agent=MCPAgent(
        client=client,
        llm=llm,
        max_steps=10,
        memory_enabled=True,
    )
    print("Starting MCP Agent")
    print("to exit, press Ctrl+C to stop")
    print("Tyep clear to clear conversation history")

    try:
        while True:
            
            try:
                user_input=input("You: ")
            except EOFError:
                user_input="quit"
            except (KeyboardInterrupt, asyncio.CancelledError):
                user_input="quit"
            if user_input.lower()in["clear","quit","exit" "^c"]:
                # //agent.clear_memory()
                print("Ending MCP Agent")
                break
            if user_input.lower()=="clear":
                agent.clear_conversation_history()
                print("Conversation history cleared")
                continue
            print("\nAssistant: ",end="",flush=True)

            try:
                response=await agent.run(user_input)
                print(response)
            except Exception as e:
                print(f"Error: {e}")
                continue
    except KeyboardInterrupt:
        print("\nKeyboard interrupt detected. Ending MCP Agent")
    finally:
        if client and client.sessions:
            await client.close_all_sessions()

if __name__ == "__main__":
    try:
        asyncio.run(run_mcp_agent())
    except (KeyboardInterrupt, asyncio.CancelledError):
        print("\n👋 MCP Agent stopped by user")




