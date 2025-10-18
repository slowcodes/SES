import uvicorn
from fastapi import FastAPI

import redis
from fastapi.middleware.cors import CORSMiddleware

from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import ORJSONResponse

from bootstrap.db_data_init import load_pg_data
from models import *
from db import Base, engine

app = FastAPI(default_response_class=ORJSONResponse)
app.add_middleware(GZipMiddleware, minimum_size=1000)

app = FastAPI(
    title="SES API",
    description="This API and it's accompanying documentation is developed and maintained by CV Integrated IT Solutions. Its provides details on how to access the identity and and biometric enrollment services provided by the DataTruck Platform.",
    version="0.0.1",
    terms_of_service="https://cvit.com.ng/terms/",
    contact={
        "name": "CV Integrated IT Solutions",
        "url": "https://cvit.com.ng/contact/",
        "email": "dp@cvit.com.ng",
    },
    license_info={
        "name": "Apache 2.0",
        "url": "https://www.apache.org/licenses/LICENSE-2.0.html",
    },
)

r = redis.Redis(host="localhost", port=6379, db=0)

origins = [
    "http://webapp",  # Use the container name instead of localhost
    "http://webapp:80",  # Angular runs on port 80 inside its container
    "http://localhost",  # If deployed
    "http://127.0.0.1",
]
origins = ['*']
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/hello/{name}")
async def say_hello(name: str):
    return {"message": f"Hello {name}"}


def create_table():
    Base.metadata.create_all(bind=engine)


if __name__ == '__main__':
    # Set up logging
    create_table()
    load_pg_data()
    print('Tables created successfully.')
    # SQLModel.metadata.create_all(engine)
    uvicorn.run('main:app', host="0.0.0.0", port=8000, reload=True, workers=5)
