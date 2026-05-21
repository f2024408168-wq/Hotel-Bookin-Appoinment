import motor.motor_asyncio

MONGO_URL = "mongodb+srv://aimenahad05_db_user:e5bgOub3VuqzGIvz@cluster0.7ssh5vk.mongodb.net/?appName=Cluster0"

client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)
db = client["hotel_db"]
bookings_collection = db["bookings"]
