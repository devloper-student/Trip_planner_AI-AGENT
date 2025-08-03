from crewai.tools import BaseTool
import os
import json
import requests


class SearchTool(BaseTool):
    name: str = "search_internet"
    description: str = "Search the internet about a given topic and return relevant results."

    def _run(self, query: str) -> str:
        url = "https://google.serper.dev/search"
        payload = json.dumps({"q": query})
        headers = {
            'X-API-KEY': os.environ.get('SERPER_API_KEY', ''),
            'Content-Type': 'application/json'
        }
        response = requests.post(url, headers=headers, data=payload)
        resp_json = response.json()
        if 'organic' not in resp_json:
            return "Sorry, I couldn't find anything about that. There could be an error with your Serper API key."
        results = resp_json['organic'][:4]
        output = []
        for r in results:
            try:
                output.append(
                    "\n".join([
                        f"Title: {r['title']}",
                        f"Link: {r['link']}",
                        f"Snippet: {r['snippet']}",
                        "----------------------"
                    ])
                )
            except KeyError:
                continue
        return "\n".join(output)

    async def _arun(self, query: str) -> str:
        raise NotImplementedError("Async search not implemented")
