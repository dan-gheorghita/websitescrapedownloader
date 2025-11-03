# WebsiteScrapeDownloader.py

**Link Verification Code Analysis**

This Python script is designed to verify links on a given website and download the corresponding web pages. Here's a breakdown of the code:

**Importing Libraries**

The script starts by importing necessary libraries:

* `os` for file system operations
* `re` for regular expressions
* `bs4` (BeautifulSoup) for HTML parsing
* `requests` for making HTTP requests
* `pyinputplus` for user input validation

**Function: `regex_apply`**

This function applies a regular expression pattern to a given string value. It returns the matched string if found, or `None` otherwise.

**User Input**

The script prompts the user to enter a website URL using `pyinputplus`. The input is stored in the `website` variable.

**Web Page Retrieval**

The script sends an HTTP GET request to the user-provided website using `requests`. It sets a custom `User-agent` header to identify the script. If