"""
Browser Automation Module
Uses Playwright for browser control
"""

from playwright.sync_api import sync_playwright
import sys
import json


class BrowserController:
    def __init__(self):
        self.playwright = None
        self.browser = None
        self.page = None

    def start_browser(self, headless=False):
        """Start browser instance"""
        try:
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=headless)
            self.page = self.browser.new_page()
            return {"success": True, "message": "Browser started"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def navigate(self, url):
        """Navigate to URL"""
        try:
            if not self.page:
                self.start_browser()

            if not url.startswith('http'):
                url = 'https://' + url

            self.page.goto(url, wait_until='domcontentloaded')
            return {"success": True, "url": url}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def search_google(self, query):
        """Search on Google"""
        try:
            if not self.page:
                self.start_browser()

            self.page.goto('https://www.google.com')
            self.page.fill('textarea[name="q"]', query)
            self.page.press('textarea[name="q"]', 'Enter')
            self.page.wait_for_load_state('networkidle')

            return {"success": True, "query": query}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def search_youtube(self, query):
        """Search on YouTube"""
        try:
            if not self.page:
                self.start_browser()

            self.page.goto('https://www.youtube.com')
            self.page.fill('input#search', query)
            self.page.click('button#search-icon-legacy')
            self.page.wait_for_load_state('networkidle')

            return {"success": True, "query": query}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def click_element(self, selector):
        """Click an element"""
        try:
            if not self.page:
                return {"success": False, "error": "Browser not started"}

            self.page.click(selector)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def fill_form(self, selector, value):
        """Fill a form field"""
        try:
            if not self.page:
                return {"success": False, "error": "Browser not started"}

            self.page.fill(selector, value)
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def get_text(self, selector):
        """Get text from element"""
        try:
            if not self.page:
                return {"success": False, "error": "Browser not started"}

            text = self.page.text_content(selector)
            return {"success": True, "text": text}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def screenshot(self, filepath):
        """Take screenshot of page"""
        try:
            if not self.page:
                return {"success": False, "error": "Browser not started"}

            self.page.screenshot(path=filepath)
            return {"success": True, "filepath": filepath}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def close(self):
        """Close browser"""
        try:
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
            return {"success": True}
        except Exception as e:
            return {"success": False, "error": str(e)}


if __name__ == "__main__":
    controller = BrowserController()

    if len(sys.argv) > 1:
        command = sys.argv[1]

        try:
            if command == "start":
                result = controller.start_browser()
            elif command == "navigate":
                result = controller.navigate(sys.argv[2])
            elif command == "search_google":
                result = controller.search_google(sys.argv[2])
            elif command == "search_youtube":
                result = controller.search_youtube(sys.argv[2])
            elif command == "click":
                result = controller.click_element(sys.argv[2])
            elif command == "fill":
                result = controller.fill_form(sys.argv[2], sys.argv[3])
            elif command == "screenshot":
                result = controller.screenshot(sys.argv[2])
            elif command == "close":
                result = controller.close()
            else:
                result = {"success": False, "error": "Unknown command"}

            print(json.dumps(result))
        except Exception as e:
            print(json.dumps({"success": False, "error": str(e)}))
