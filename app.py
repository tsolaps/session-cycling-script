import asyncio
import random
from playwright.async_api import async_playwright

TARGET_URL = "https://kingdomhack.online/vote/7HMX9"
CYCLES = 600
MIN_DELAY = 1
MAX_DELAY = 1.5

async def run_cycle(playwright, cycle_num):
    browser = await playwright.chromium.launch(headless=True)
    context = await browser.new_context()
    page = await context.new_page()

    try:
        await page.goto(TARGET_URL, wait_until="networkidle")
        await page.get_by_text("Cast Public Vote", exact=True).click()
        print(f"[Cycle {cycle_num}] Clicked")
        await asyncio.sleep(0.5)
    except Exception as e:
        print(f"[Cycle {cycle_num}] Error: {e}")
    finally:
        await context.close()
        await browser.close()

async def main():
    async with async_playwright() as p:
        for i in range(1, CYCLES + 1):
            await run_cycle(p, i)
            delay = random.uniform(MIN_DELAY, MAX_DELAY)
            print(f"[Cycle {i}] Waiting {delay:.2f}s...")
            await asyncio.sleep(delay)

asyncio.run(main())