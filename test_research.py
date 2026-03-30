import asyncio
import aiohttp
import json
import os
import sys
import time

def print_colored(text, color):
    """Print colored text to the console."""
    colors = {
        "blue": "\033[94m",
        "green": "\033[92m",
        "yellow": "\033[93m",
        "red": "\033[91m",
        "end": "\033[0m"
    }
    print(f"{colors.get(color, '')}{text}{colors['end']}")

def check_api_running():
    """Check if the API is running."""
    import socket
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    try:
        s.connect(('localhost', 8000))
        s.close()
        return True
    except socket.error:
        s.close()
        return False

async def test_research():
    """Test the startup research and chat API."""
    if not check_api_running():
        print_colored("\n⚠️  The API server is not running. Please start it first:", "yellow")
        print_colored("    uvicorn app.main:app --reload", "blue")
        return

    print_colored("\n🔍 Starting Startup Intelligence Research Assistant test...", "green")
    
    startups_to_research = [
        "Anthropic",
        "Replit",
        "Vercel",
        "Retool",
        "Midjourney"
    ]
    print_colored(f"\n📊 Researching startups: {', '.join(startups_to_research)}", "blue")
    
    async with aiohttp.ClientSession() as session:
        # Test the research endpoint
        startup_list = {
            "names": startups_to_research
        }
        
        try:
            # Show a loading message
            print_colored("\n⏳ Researching startups concurrently (this may take a moment)...", "yellow")
            
            async with session.post(
                "http://localhost:8000/api/research",
                json=startup_list
            ) as response:
                if response.status == 200:
                    result = await response.json()
                    print_colored("\n✅ Research completed successfully!", "green")
                    
                    # Display key information for each startup
                    for startup in result.get("results", []):
                        print_colored(f"\n📈 {startup.get('name', 'Unknown')}:", "blue")
                        print(f"   Industry: {startup.get('industry', 'Unknown')}")
                        print(f"   Founded: {startup.get('founded_date', 'Unknown')}")
                        print(f"   Location: {startup.get('location', 'Unknown')}")
                        print(f"   Team Size: {startup.get('team_size', 'Unknown')}")
                        
                        if funding := startup.get('funding_rounds', []):
                            print(f"   Latest Funding: {funding[-1].get('series', '')} - {funding[-1].get('amount', '')}")
                else:
                    print_colored(f"\n❌ Error: {response.status}", "red")
                    error_text = await response.text()
                    
                    # Try to parse and format the error JSON for better readability
                    try:
                        error_json = json.loads(error_text)
                        if "detail" in error_json:
                            print_colored("Error details:", "red")
                            print(f"   {error_json['detail']}")
                        else:
                            print(json.dumps(error_json, indent=2))
                    except json.JSONDecodeError:
                        print(error_text)
                        
                    print_colored("\n⚠️  There was an error storing the research data.", "yellow")
                    print_colored("   You can still try the chat interface to see if it works with mock data.", "yellow")
            
            # Test the chat endpoint with different queries
            queries = [
                "What are the main industries of the researched startups?",
                "How does the funding compare across these startups?",
                "What are the innovative technologies or products these startups are developing?",
                "Which of these startups has the most potential for rapid growth and why?"
            ]
            
            print_colored("\n💬 Testing chat query functionality:", "blue")
            for query_text in queries:
                chat_query = {
                    "query": query_text
                }
                
                print_colored(f"\n❓ Query: {query_text}", "yellow")
                async with session.post(
                    "http://localhost:8000/api/chat",
                    json=chat_query
                ) as response:
                    if response.status == 200:
                        chat_result = await response.json()
                        print_colored(f"🤖 Response:", "green")
                        print(f"   {chat_result.get('response', 'No response')}")
                    else:
                        print_colored(f"❌ Error: {response.status}", "red")
                        print(await response.text())
                
                # Small delay between queries
                await asyncio.sleep(1.0)
                
        except aiohttp.ClientError as e:
            print_colored(f"\n❌ Connection error: {str(e)}", "red")
            print_colored("   Make sure the API server is running with: uvicorn app.main:app --reload", "yellow")
        except Exception as e:
            print_colored(f"\n❌ Unexpected error: {str(e)}", "red")
            import traceback
            traceback.print_exc()
    
    print_colored("\n🎉 Test completed! You can now explore the API further:", "green")
    print_colored("   - API Documentation: http://localhost:8000/docs", "blue")
    print_colored("   - Available Endpoints:", "blue")
    print_colored("     • POST /api/research - Research startups", "blue")
    print_colored("     • GET /api/startups - List all researched startups", "blue")
    print_colored("     • GET /api/startups/{id} - Get details for a specific startup", "blue")
    print_colored("     • POST /api/chat - Query the data using natural language", "blue")

if __name__ == "__main__":
    try:
        asyncio.run(test_research())
    except KeyboardInterrupt:
        print_colored("\n\n🛑 Test interrupted by user", "yellow")
        sys.exit(0) 