import feedparser
import time
from datetime import datetime
from typing import Set


class RSSStatusWatcher:
    def __init__(self, feed_url: str, interval_seconds: int = 60):
        self.feed_url = feed_url
        self.interval_seconds = interval_seconds
        self.processed_ids: Set[str] = set()

    def fetch_updates(self):
        """Fetch new items from the RSS feed."""
        try:
            parsed_feed = feedparser.parse(self.feed_url)
            fresh_items = []

            for item in parsed_feed.entries:
                unique_id = item.get("id") or item.get("link", "")
                
                if unique_id and unique_id not in self.processed_ids:
                    self.processed_ids.add(unique_id)
                    
                    fresh_items.append({
                        "heading": item.get("title", ""),
                        "details": item.get("summary", ""),
                        "url": item.get("link", ""),
                        "time": item.get("published", "")
                    })

            return fresh_items

        except Exception as err:
            print(f"Error while reading feed: {err}")
            return []

    def show_item(self, item):
        """Display a feed update."""
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"\n[{now}] UPDATE DETECTED")
        print("-" * 60)
        print(f"Title: {item['heading']}")
        print(f"Summary: {item['details'][:300]}")
        if item["url"]:
            print(f"More Info: {item['url']}")
        print("-" * 60)

    def start(self):
        """Begin monitoring loop."""
        print("Starting watcher...")
        self.fetch_updates()  # Skip all old items
        print(f"Watching feed: {self.feed_url}")
        print(f"Interval: {self.interval_seconds} seconds\n")

        try:
            while True:
                updates = self.fetch_updates()
                for update in updates:
                    self.show_item(update)
                
                time.sleep(self.interval_seconds)

        except KeyboardInterrupt:
            print("\nWatcher stopped.")


if __name__ == "__main__":
    watcher = RSSStatusWatcher(
        "https://status.openai.com/history.rss",
        interval_seconds=60
    )
    watcher.start()
