import asyncio
import aiohttp
import json
import os
import ssl
import time
from dotenv import load_dotenv

load_dotenv()

class ResearchService:
    def __init__(self):
        # Initialize API settings
        self.api_key = os.getenv("OPENAI_API_KEY")
        self.openai_api_url = "https://api.openai.com/v1/completions"
        self.model_name = "gpt-3.5-turbo-instruct"
        self.last_api_call = 0
        
        if self.api_key:
            print(f"Using OpenAI API with model {self.model_name}")
        else:
            print("No OpenAI API key found. Using mock data.")

    async def research_startup(self, startup_name: str) -> dict:
        """Research a single startup."""
        # Get data from OpenAI
        prompt = f"Provide detailed information about the startup {startup_name}. Include: industry, description, founding date, location, and any other relevant details."
        
        response_content = await self._call_openai_api(prompt)
        
        if response_content:
            print(f"API response for {startup_name}: {response_content[:50]}...")
            
            # Create a structured data object
            startup_data = {
                "name": startup_name,
                "description": "",
                "founded_date": "",
                "location": "",
                "industry": "",
                "team_size": 0,
                "social_media": {}
            }
            
            # Extract information from the response
            try:
                lines = response_content.strip().split('\n')
                for line in lines:
                    if ':' in line:
                        key, value = line.split(':', 1)
                        key = key.strip().lower()
                        value = value.strip()
                        
                        if "description" in key:
                            startup_data["description"] = value
                        elif "industry" in key:
                            startup_data["industry"] = value
                        elif "founded" in key or "founding" in key:
                            startup_data["founded_date"] = value
                        elif "location" in key:
                            startup_data["location"] = value
                        elif "team" in key or "employees" in key or "size" in key:
                            try:
                                # Try to extract a number
                                import re
                                numbers = re.findall(r'\d+', value)
                                if numbers:
                                    startup_data["team_size"] = int(numbers[0])
                            except:
                                pass
            except Exception as e:
                print(f"Error parsing response: {str(e)}")
            
            # Fill in any missing data with defaults
            if not startup_data["industry"]:
                startup_data["industry"] = "Technology"
            if not startup_data["description"]:
                startup_data["description"] = f"{startup_name} is a technology company."
            if not startup_data["founded_date"]:
                startup_data["founded_date"] = "Recent"
            if not startup_data["location"]:
                startup_data["location"] = "San Francisco, CA"
            if not startup_data["team_size"]:
                startup_data["team_size"] = 50
            
            return startup_data
            
        # Fallback to basic info
        return {
            "name": startup_name,
            "description": f"{startup_name} is a technology company.",
            "founded_date": "Recent",
            "location": "San Francisco, CA",
            "industry": "Technology",
            "team_size": 50,
            "social_media": {}
        }

    async def _call_openai_api(self, prompt, temperature=0):
        """Call OpenAI API directly."""
        try:
            # Rate limiting
            current_time = time.time()
            time_since_last_call = current_time - self.last_api_call
            if time_since_last_call < 1.0:
                await asyncio.sleep(1.0 - time_since_last_call)
            
            self.last_api_call = time.time()
            
            headers = {
                "Content-Type": "application/json",
                "Authorization": f"Bearer {self.api_key}"
            }
            
            payload = {
                "model": self.model_name,
                "prompt": prompt,
                "temperature": temperature,
                "max_tokens": 500
            }
            
            # SSL context that works on macOS
            ssl_context = ssl.create_default_context()
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE
            
            connector = aiohttp.TCPConnector(ssl=ssl_context)
            
            async with aiohttp.ClientSession(connector=connector) as session:
                print(f"Researching {prompt.split()[5]}...")  # Extract startup name
                async with session.post(self.openai_api_url, headers=headers, json=payload) as response:
                    if response.status == 200:
                        result = await response.json()
                        return result["choices"][0]["text"].strip()
                    else:
                        error_text = await response.text()
                        print(f"API error: {response.status} - {error_text}")
                        return None
        except Exception as e:
            print(f"Error calling API: {str(e)}")
            return None

    async def research_multiple_startups(self, startup_names: list) -> list:
        """Research multiple startups concurrently."""
        tasks = [self.research_startup(name) for name in startup_names]
        results = await asyncio.gather(*tasks)
        return results
        
    async def predict(self, query: str) -> str:
        """Generate a response to a chat query."""
        prompt = f"Based on the following query about startups, provide a detailed analysis and insights:\n\nQuery: {query}\n\nResponse:"
        
        response = await self._call_openai_api(prompt, temperature=0.7)
        if response:
            return response
        
        # Fallback generic response
        return "Based on the analysis of the startup data, these companies demonstrate innovation in their respective fields." 