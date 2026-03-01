"""
=============================================================================
PROJECT 05: Mini Web Scraper & API Client
=============================================================================
Learn to interact with the web using Python!

This project teaches:
- HTTP requests
- JSON parsing
- Web scraping basics
- API interaction

NOTE: You need to install requests library:
    pip install requests
For web scraping:
    pip install beautifulsoup4
=============================================================================
"""


# ========================
# HTTP BASICS (without external libraries)
# ========================

import urllib.request
import urllib.parse
import json


def http_get_basic(url):
    """
    Basic HTTP GET using built-in urllib.
    
    In C, you'd use sockets and manually construct HTTP headers.
    Python's urllib handles all that for you!
    """
    try:
        with urllib.request.urlopen(url) as response:
            return response.read().decode('utf-8')
    except Exception as e:
        print(f"Error: {e}")
        return None


def http_get_json(url):
    """Get JSON data from a URL."""
    data = http_get_basic(url)
    if data:
        return json.loads(data)
    return None


# ========================
# USING REQUESTS LIBRARY
# ========================

def demo_requests():
    """
    Demonstrate the requests library - the standard for HTTP in Python.
    
    Install: pip install requests
    """
    try:
        import requests
    except ImportError:
        print("Please install requests: pip install requests")
        return
    
    print("=== REQUESTS LIBRARY DEMO ===\n")
    
    # GET request
    print("--- GET Request ---")
    response = requests.get('https://api.github.com')
    print(f"Status: {response.status_code}")
    print(f"Headers: {dict(list(response.headers.items())[:3])}...")
    print(f"JSON: {list(response.json().keys())[:5]}...")
    
    # GET with parameters
    print("\n--- GET with Parameters ---")
    params = {'q': 'python', 'sort': 'stars'}
    response = requests.get('https://api.github.com/search/repositories', params=params)
    print(f"URL: {response.url}")
    print(f"Found {response.json().get('total_count', 0)} repositories")
    
    # POST request
    print("\n--- POST Request ---")
    # Using httpbin.org for testing
    data = {'name': 'Python', 'type': 'awesome'}
    response = requests.post('https://httpbin.org/post', json=data)
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json().get('json', {})}")
    
    # Headers
    print("\n--- Custom Headers ---")
    headers = {'User-Agent': 'MyPythonApp/1.0'}
    response = requests.get('https://httpbin.org/headers', headers=headers)
    print(f"Sent headers: {response.json()['headers'].get('User-Agent')}")


# ========================
# API CLIENT CLASS
# ========================

class APIClient:
    """
    Reusable API client class.
    
    Good pattern for interacting with REST APIs.
    """
    
    def __init__(self, base_url, api_key=None):
        """Initialize with base URL and optional API key."""
        try:
            import requests
            self.requests = requests
        except ImportError:
            raise ImportError("Please install requests: pip install requests")
        
        self.base_url = base_url.rstrip('/')
        self.api_key = api_key
        self.session = requests.Session()
        
        # Set default headers
        self.session.headers.update({
            'User-Agent': 'PythonAPIClient/1.0',
            'Accept': 'application/json',
        })
        
        if api_key:
            self.session.headers['Authorization'] = f'Bearer {api_key}'
    
    def _url(self, endpoint):
        """Build full URL from endpoint."""
        return f"{self.base_url}/{endpoint.lstrip('/')}"
    
    def get(self, endpoint, params=None):
        """GET request."""
        response = self.session.get(self._url(endpoint), params=params)
        response.raise_for_status()
        return response.json()
    
    def post(self, endpoint, data=None):
        """POST request."""
        response = self.session.post(self._url(endpoint), json=data)
        response.raise_for_status()
        return response.json()
    
    def put(self, endpoint, data=None):
        """PUT request."""
        response = self.session.put(self._url(endpoint), json=data)
        response.raise_for_status()
        return response.json()
    
    def delete(self, endpoint):
        """DELETE request."""
        response = self.session.delete(self._url(endpoint))
        response.raise_for_status()
        return response.status_code == 204


# ========================
# GITHUB API CLIENT EXAMPLE
# ========================

class GitHubClient(APIClient):
    """GitHub API client - practical example."""
    
    def __init__(self, token=None):
        super().__init__('https://api.github.com', token)
    
    def get_user(self, username):
        """Get user profile."""
        return self.get(f'/users/{username}')
    
    def get_repos(self, username):
        """Get user's public repositories."""
        return self.get(f'/users/{username}/repos')
    
    def search_repos(self, query, language=None, sort='stars'):
        """Search repositories."""
        q = query
        if language:
            q += f' language:{language}'
        return self.get('/search/repositories', {'q': q, 'sort': sort})


# ========================
# WEB SCRAPING
# ========================

def demo_web_scraping():
    """
    Basic web scraping with BeautifulSoup.
    
    Install: pip install beautifulsoup4
    
    IMPORTANT: Always check robots.txt and terms of service
    before scraping any website!
    """
    try:
        import requests
        from bs4 import BeautifulSoup
    except ImportError:
        print("Please install: pip install requests beautifulsoup4")
        return
    
    print("=== WEB SCRAPING DEMO ===\n")
    
    # Fetch a page
    url = 'https://news.ycombinator.com'  # Hacker News (allows scraping)
    response = requests.get(url)
    
    # Parse HTML
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find elements
    print(f"Page title: {soup.title.string}\n")
    
    # Extract story titles
    print("Top stories:")
    stories = soup.select('.titleline > a')
    for i, story in enumerate(stories[:10], 1):
        print(f"  {i}. {story.text}")


class WebScraper:
    """
    Reusable web scraper class.
    """
    
    def __init__(self, base_url):
        try:
            import requests
            from bs4 import BeautifulSoup
            self.requests = requests
            self.BeautifulSoup = BeautifulSoup
        except ImportError:
            raise ImportError("pip install requests beautifulsoup4")
        
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers['User-Agent'] = 'Mozilla/5.0 (compatible; PythonBot/1.0)'
    
    def fetch(self, path=''):
        """Fetch and parse a page."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.get(url)
        response.raise_for_status()
        return self.BeautifulSoup(response.text, 'html.parser')
    
    def find_all(self, soup, selector):
        """Find all elements matching CSS selector."""
        return soup.select(selector)
    
    def find_one(self, soup, selector):
        """Find first element matching CSS selector."""
        return soup.select_one(selector)
    
    def extract_text(self, element):
        """Extract text from element."""
        return element.get_text(strip=True) if element else None
    
    def extract_link(self, element):
        """Extract href from element."""
        return element.get('href') if element else None


# ========================
# ASYNC HTTP (Modern Python)
# ========================

async def demo_async_requests():
    """
    Async HTTP requests for concurrent operations.
    
    Useful when making many requests at once.
    Install: pip install aiohttp
    """
    try:
        import aiohttp
        import asyncio
    except ImportError:
        print("Please install: pip install aiohttp")
        return
    
    print("=== ASYNC HTTP DEMO ===\n")
    
    urls = [
        'https://api.github.com',
        'https://httpbin.org/get',
        'https://api.github.com/zen',
    ]
    
    async with aiohttp.ClientSession() as session:
        tasks = []
        for url in urls:
            tasks.append(fetch_async(session, url))
        
        results = await asyncio.gather(*tasks)
        
        for url, result in zip(urls, results):
            print(f"{url}: {len(result)} bytes")


async def fetch_async(session, url):
    """Fetch a single URL asynchronously."""
    async with session.get(url) as response:
        return await response.text()


# ========================
# RATE LIMITING
# ========================

import time
from functools import wraps


def rate_limit(max_calls, period):
    """
    Decorator to rate limit function calls.
    
    Prevents hitting API rate limits.
    """
    calls = []
    
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            now = time.time()
            
            # Remove old calls outside the period
            while calls and calls[0] < now - period:
                calls.pop(0)
            
            # Check if we've exceeded the limit
            if len(calls) >= max_calls:
                sleep_time = period - (now - calls[0])
                if sleep_time > 0:
                    print(f"Rate limit hit, sleeping {sleep_time:.1f}s")
                    time.sleep(sleep_time)
            
            calls.append(time.time())
            return func(*args, **kwargs)
        
        return wrapper
    return decorator


# Example usage:
# @rate_limit(max_calls=10, period=60)  # 10 calls per minute
# def api_call():
#     ...


# ========================
# DEMONSTRATION
# ========================

if __name__ == "__main__":
    print("=" * 60)
    print("WEB SCRAPER & API CLIENT DEMO")
    print("=" * 60)
    
    # Basic HTTP (no external libraries needed)
    print("\n--- Built-in urllib ---")
    print("Fetching GitHub API...")
    data = http_get_json('https://api.github.com')
    if data:
        print(f"GitHub API has {len(data)} endpoints")
    
    # GitHub client example
    print("\n--- GitHub Client ---")
    try:
        gh = GitHubClient()
        user = gh.get_user('torvalds')
        print(f"User: {user['name']}")
        print(f"Public repos: {user['public_repos']}")
        print(f"Followers: {user['followers']}")
    except Exception as e:
        print(f"GitHub API error: {e}")
    
    # Requests library demo
    print("\n")
    try:
        demo_requests()
    except Exception as e:
        print(f"Requests demo error: {e}")
    
    # Web scraping demo
    print("\n")
    try:
        demo_web_scraping()
    except Exception as e:
        print(f"Scraping demo error: {e}")
    
    print("\n" + "=" * 60)
    print("NOTES:")
    print("=" * 60)
    print("""
1. Always check robots.txt before scraping
2. Respect rate limits
3. Use appropriate User-Agent
4. Handle errors gracefully
5. Cache responses when possible
6. Be a good internet citizen!

Install dependencies:
    pip install requests beautifulsoup4 aiohttp
""")


# ========================
# EXERCISES
# ========================

"""
EXERCISES:

1. Build a Weather API client:
   - Use OpenWeatherMap API (free tier)
   - Get current weather for a city
   - Display temperature, humidity, description

2. Create a Reddit scraper:
   - Fetch top posts from a subreddit
   - Extract title, score, URL
   - Handle pagination

3. Build a news aggregator:
   - Scrape headlines from multiple sources
   - Filter by keywords
   - Save to JSON file

4. Create a download manager:
   - Download files with progress bar
   - Support resumable downloads
   - Handle multiple concurrent downloads

5. Build a simple web crawler:
   - Start from a URL
   - Find all links
   - Follow links recursively (with depth limit)
   - Track visited URLs

6. Implement caching:
   - Cache HTTP responses
   - Expire after configurable time
   - Store on disk for persistence

Try implementing these below!
"""

# Your code here:
