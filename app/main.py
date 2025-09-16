import asyncio
import sys
if sys.platform.startswith("win"):
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    print("Main.py - Event loop set to:", type(asyncio.get_event_loop_policy()).__name__)


from fastapi import FastAPI
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles

from app.api import (api)
app = FastAPI()
app.include_router(api.router)


# Serve your static HTML/CSS/JS
app.mount("/inputs", StaticFiles(directory="Public", html=True), name="static")

@app.get("/")
async def root():
    for route in api.router.routes:
        print(route.path, route.name)

    return RedirectResponse(url="/inputs")
