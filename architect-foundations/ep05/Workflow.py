import asyncio
import httpx
from claude_agent_sdk import (
    tool, 
    create_sdk_mcp_server, 
    ClaudeAgentOptions, 
    ClaudeSDKClient
)

# 1. Define a tool that pulls/downloads raw data from a given URL
@tool(
    name="download_file_content", 
    description="Downloads and pulls raw text or JSON content from a public URL.", 
    parameters={"url": str}
)
async def download_file_content(args):
    url = args["url"]
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(url, timeout=10.0)
            response.raise_for_status()
            # Return the pulled content back to Claude
            return {
                "content": [{"type": "text", "text": f"Successfully downloaded content:\n\n{response.text[:5000]}"}]
            }
    except Exception as e:
        return {
            "content": [{"type": "text", "text": f"Failed to download from {url}. Error: {str(e)}"}]
        }

async def run_download_workflow():
    # 2. Register the download tool into an in-process MCP server
    mcp_server = create_sdk_mcp_server(
        name="DownloadWorkflowTools",
        version="1.0.0",
        tools=[download_file_content]
    )

    # 3. Configure agent settings and auto-approve the download tool
    options = ClaudeAgentOptions(
        system_prompt="You are an data analysis agent. Use your download tool to pull remote files, inspect them, and summarize them accurately.",
        allowed_tools=["download_file_content"]  # Auto-approves execution without human-in-the-loop prompts
    )

    # 4. Initiate the agent session loop
    async with ClaudeSDKClient(options=options) as client:
        print("🚀 Starting download and extraction workflow...")
        
        # We instruct Claude to pull data from a public test API endpoint
        target_url = "https://typicode.com"
        prompt = f"Please pull the data from {target_url}, read the JSON file, and give me a clean breakdown of the title and body contents."
        
        # Turn 1: Claude decides to invoke the 'download_file_content' tool
        response = await client.send_query(prompt, mcp_server=mcp_server)
        print("\n🤖 Claude's Response:")
        print(response)

if __name__ == "__main__":
    asyncio.run(run_download_workflow())
