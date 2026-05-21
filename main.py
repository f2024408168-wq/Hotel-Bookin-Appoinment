from fastapi import FastAPI, Form, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
import motor.motor_asyncio

MONGO_URL = "mongodb+srv://aimenahad05_db_user:e5bgOub3VuqzGIvz@cluster0.7ssh5vk.mongodb.net/?appName=Cluster0"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)
db = client["hotel_db"]
bookings_collection = db["bookings"]

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(request, "index.html", {})


@app.post("/book", response_class=HTMLResponse)
async def book_room(
    request: Request,
    full_name: str = Form(...),
    email: str = Form(...),
    phone: str = Form(...),
    check_in: str = Form(...),
    check_out: str = Form(...),
    room_type: str = Form(...),
    guests: int = Form(...),
    special_requests: str = Form("")
):
    booking = {
        "full_name": full_name,
        "email": email,
        "phone": phone,
        "check_in": check_in,
        "check_out": check_out,
        "room_type": room_type,
        "guests": guests,
        "special_requests": special_requests
    }
    await bookings_collection.insert_one(booking)
    return templates.TemplateResponse(request, "index.html", {
        "success": True,
        "name": full_name
    })


@app.get("/bookings")
async def get_all_bookings():
    bookings = []
    async for booking in bookings_collection.find():
        booking["_id"] = str(booking["_id"])
        bookings.append(booking)
    return {"bookings": bookings}