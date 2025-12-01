import requests
import re

# --- Configuration ---
URL_TO_SCRAPE = "https://www.example.com" # <-- CHANGE THIS URL
OUTPUT_FILE = "webpage_title.txt"

def scrape_title_and_save(url, output_filename):
    """
    Fetches a webpage, extracts its title, and saves it to a file.
    """
    print(f"Attempting to scrape title from: {url}")
    
    try:
        # 1. Fetch the webpage content
        response = requests.get(url)
        # Raise an exception for bad status codes (4xx or 5xx)
        response.raise_for_status() 
        html_content = response.text

        # 2. Use Regex to find the content of the <title> tag
        # The pattern is non-greedy match (.*?) between <title> and </title>
        match = re.search(r"<title>(.*?)</title>", html_content, re.IGNORECASE)

        if match:
            # The title is in the first capturing group (index 1)
            page_title = match.group(1).strip()
            print(f"Extracted Title: {page_title}")
            
            # 3. Save the extracted title to a file
            with open(output_filename, 'w', encoding='utf-8') as f:
                f.write(page_title)
            
            print(f"Title successfully saved to {output_filename}")
        else:
            print("Could not find a <title> tag on the page.")

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL {url}: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

# Run the function
# scrape_title_and_save(URL_TO_SCRAPE, OUTPUT_FILE)