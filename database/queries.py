from database.db import connect

#USER
async def get_services():

    conn = await connect()

    rows = await conn.fetch("SELECT * FROM services")

    await conn.close()

    return rows
async def create_booking(user_id, service_id, date, time):
    conn = await connect()

    rows = await conn.fetch("INSERT INTO booking"
                            "VALUES (user_id, service_id, date, time)",)
    return rows
async def create_user(messenger_id, phone, first_name, last_name, car_brand,car_model, car_plate):

    conn = await connect()

    await conn.execute(
        """
        INSERT INTO users
        (messenger_id, phone, first_name, last_name, car_brand, car_model,car_plate)
        VALUES ($1,$2,$3,$4,$5,$6,$7)
        """,
        messenger_id, phone, first_name, last_name, car_brand,car_model, car_plate
    )

    await conn.close()
async def get_user_by_messenger_id(messenger_id):

    conn = await connect()

    user = await conn.fetchrow(
        "SELECT * FROM users WHERE messenger_id = $1",
        messenger_id
    )

    await conn.close()

    return user
async def update_user_name(messenger_id, first_name, last_name):
    conn = await connect()

    await conn.execute("""
    UPDATE users
    SET first_name = $1, last_name = $2
    WHERE messenger_id = $3
    """,
    first_name, last_name, messenger_id
    )

    await conn.close()
async def update_user_phone(messenger_id, phone):
    conn = await connect()
    await conn.execute("""
    UPDATE users
    SET phone = $1
    WHERE messenger_id = $2
    """,
    phone, messenger_id)

    await conn.close()
async def update_user_car(messenger_id, car_brand, car_model):
    conn = await connect()

    await conn.execute("""
    UPDATE users
    SET car_brand = $1, car_model = $2
    WHERE messenger_id = $3
    """,
    car_brand, car_model, messenger_id
    )

    await conn.close()
async def update_user_car_plate(messenger_id, car_plate):
    conn = await connect()

    await conn.execute("""
    UPDATE users
    SET car_plate = $1
    WHERE messenger_id = $2
    """,car_plate, messenger_id
    )
#ADMIN
async def add_service(name,description, price, duration):

    conn = await connect()

    await conn.execute(
        """
        INSERT INTO services (name, description, price, duration)
        VALUES ($1, $2, $3, $4)
        """,
        name,
        description,
        price,
        duration
    )

    await conn.close()
async def delete_service(service_id):

    conn = await connect()

    await conn.execute(
        "DELETE FROM services WHERE id=$1",
        service_id
    )

    await conn.close()
async def update_service_name(service_id, name):

    conn = await connect()

    await conn.execute(
        """
        UPDATE services
        SET name = $1
        WHERE service_id = $2
        """,
        name, service_id
    )

    await conn.close()
async def update_service_description(service_id, description):

    conn = await connect()

    await conn.execute(
        """
        UPDATE services
        SET description = $1
        WHERE service_id = $2
        """,
        description, service_id
    )

    await conn.close()
async def update_service_price(service_id, price):

    conn = await connect()

    await conn.execute(
        """
        UPDATE services
        SET price = $1
        WHERE service_id = $2
        """,
        price, service_id
    )

    await conn.close()
async def update_service_duration(service_id, duration):
    conn = await connect()

    await conn.execute(
        """
        UPDATE services
        SET duration = $1
        WHERE service_id = $2
        """,
        duration, service_id
    )

    await conn.close()
async def delete_service_db(service_id):
    conn = await connect()

    await conn.execute(
        """
        DELETE FROM services 
        WHERE service_id = $1
        """,
        service_id
    )
    await  conn.close()