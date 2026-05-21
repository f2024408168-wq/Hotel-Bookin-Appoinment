-- This project uses MongoDB.
-- This file is included for project structure completeness as required by the assignment.

-- If using PostgreSQL instead, the table would be created like this:
CREATE TABLE bookings (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(100),
    email VARCHAR(100),
    phone VARCHAR(20),
    check_in DATE,
    check_out DATE,
    room_type VARCHAR(50),
    guests INTEGER,
    special_requests TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
