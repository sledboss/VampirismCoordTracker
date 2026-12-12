# VampirismCoordTracker
*A Python and Selenium script for reading player coordinates from a Minecraft server's web admin console.*

## Context
Built in 2023 while I was staff on a Vampirism-themed Minecraft server. The script automated the process of pulling player coordinates from the server panel so I could hunt them down.

## What it does
- Logs into the server's web admin console in Firefox via Selenium
- Reads player coordinates from the console output
- Writes them to a timestamped log file

## Built with
Python, Selenium, geckodriver, colorama.

## Running it
1. Install Firefox and geckodriver
2. Install dependencies: `pip install selenium colorama`
3. Configure the required environment variables
4. Run the script: `python Tracker.py`

## Status
The server panel it read from is no longer mine to access; not maintained.
