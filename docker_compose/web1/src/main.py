# -*- coding:utf-8 -*-

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.middleware.gzip import GZipMiddleware
import uvicorn

import logging
import asyncio

import config


app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)  # отключение документаций
app.add_middleware(GZipMiddleware, minimum_size=1000, compresslevel=8)
templates = Jinja2Templates(directory="web")  # подключение html страниц


@app.get("/", response_class=HTMLResponse)  # рендер страницы
async def render_index(request: Request):
    return templates.TemplateResponse(name='index.html', context={'request': request}, request=request)



async def main():
    logging.info('server run host={} port={} workers={} reload={}'.format(config.uvicorn_host, config.uvicorn_port,
                                                                          config.uvicorn_workers,
                                                                          config.uvicorn_reload))
    uvicorn.run(app='main:app', host=config.uvicorn_host, port=config.uvicorn_port, reload=config.uvicorn_reload,
                workers=config.uvicorn_workers)


if __name__ == "__main__":
    asyncio.run(main())
