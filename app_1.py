import asyncio
from playwright.async_api import async_playwright

TARGET_URL = "https://kingdomhack.online/vote/2519a7f1-4fa8-4a02-88ee-938c70b8ae82"
CYCLES = 10
CONCURRENT = 3

async def run_cycle(playwright, cycle_num):
    browser = await playwright.chromium.launch(headless=False)
    context = await browser.new_context()
    page = await context.new_page()

    try:
        await page.goto(TARGET_URL, wait_until="networkidle")
        await page.wait_for_selector("span:has-text('Cast Public Vote')", timeout=10000)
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
        tasks = [run_cycle(p, i) for i in range(1, CYCLES + 1)]
        for i in range(0, len(tasks), CONCURRENT):
            batch = tasks[i:i + CONCURRENT]
            await asyncio.gather(*batch)
            print(f"Batch {i//CONCURRENT + 1} done")

asyncio.run(main())