from langchain_tavily import TavilySearch

from app.config import TAVILY_API_KEY


def search_web(query: str) -> list:
    # Initialize Tavily search with the API key
    search_tool = TavilySearch(
        max_results=5,
        tavily_api_key=TAVILY_API_KEY
    )

    # Search the web using the user's question
    response = search_tool.invoke({"query": query})

    # Extract the search results
    results = response.get("results", [])

    # Keep only the useful information
    formatted_results = []

    for result in results:
        formatted_results.append({
            "title": result.get("title", ""),
            "url": result.get("url", ""),
            "content": result.get("content", "")
        })

    return formatted_results