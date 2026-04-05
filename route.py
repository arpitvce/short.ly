from fastapi import FastAPI
from pydantic import BaseModel
from encoder import encode,decode
from pymongo import MongoClient
from fastapi.responses import RedirectResponse
from httpx import AsyncClient
from dotenv import load_dotenv
import os
import re

load_dotenv()
mongo_uri=os.getenv("MONGO_URI")
#DataBase Connection
try:
    client=MongoClient(mongo_uri)
    db_urls=client["url_shortener"]
    collection_urls=db_urls["list"]
    db_missing=client["missing"]
    collection_missing=db_missing["list"]
    db_emails=client["email"]
    collection_email=db_emails["list"]
except:
    print("Mongo DB Connection Failed!")

app=FastAPI()

class URLResponse(BaseModel):
    url:str
class Email(BaseModel):
    email:str

def sendmail():
    pass

count=0
@app.post("/email")
async def email_check(email:Email)->dict:
    e=email.email
    p=r"[\w\.-]+@[\w\.-]"
    if re.match(p,e):
        collection_email.insert_one({"User_email":email})
        return {"Status":f"{email} Email added sucessfully"}
    else:
        return {"Status":"Email Incorrect"}

@app.post("/shorten")
async def short(url:URLResponse):
    global count
    count+=1
    short_code=encode(count)
    collection.insert_one( {"count":short_code,"URL":url.url} 
    return {"url:":f"http:/127.0.0.1:8000/original/{short_code}"}

@app.get("/original/{codeurl}")
async def original(codeurl:str):
    finder=collection.find_one({"count":codeurl})
    if finder:
                return RedirectResponse(finder["URL"])
    collection_missing.insert-one({"missing_link":codeurl})

    return {"missing_url":"Mail_disptched"}


@app.get("/analytics/missingurls")
asyn def analysis():
    pass
