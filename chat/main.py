from datetime import datetime
from fastapi import FastAPI
from .data import read_all, write_all
from .models import Message

app = FastAPI()

@app.get("/messages")
async def get_messages():
    return read_all()

@app.post("/messages")
async def post_messages(message: Message):    
    message.when = datetime.now().isoformat()
    messages = read_all()
    messages.append(message)
    write_all(messages)
    return messages



from fastapi.staticfiles import StaticFiles
app.mount("/static", StaticFiles(directory="chat\\\\static"))