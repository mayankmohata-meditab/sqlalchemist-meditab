from fastapi import FastAPI,Depends,Query
from routers import get_db_api,json_api,post_db_api,put_db_api


app=FastAPI()

app.include_router(get_db_api.router)
app.include_router(json_api.json_router_)
app.include_router(post_db_api.router_put_db)
app.include_router(put_db_api.put_router)


