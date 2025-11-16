### Installation

Install the required dependency via:
``` bash
pip install -r requirements.txt
```
Usage
Run the watcher script:
```bash
python main.py
```

When started, the script will:<br/>
-Perform an initial scan of the RSS feed and skip reporting existing entries<br/>
-Poll for new updates every 60 seconds (configurable)<br/>

Print all new status updates to the console, including:<br/>
-Affected product/services<br/>
-Summary or status text<br/>
-Timestamp of publication<br/>
-Direct link to the status page entry<br/>

Stop at any time by pressing Ctrl + C.
<br/>
How It Works<br/>
-Uses RSS polling (no authentication or API key required)<br/>
-Maintains a set of processed entry IDs to detect new incidents<br/>
-Polls the feed at a fixed interval (default: 60 seconds)<br/>

Parses the update content to identify which OpenAI services the incident affects
Outputs clean, formatted console logs for each new event
