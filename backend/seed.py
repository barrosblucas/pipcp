import asyncio
from app.db.mongodb import init_db
from app.models.user import User, UserRole
from app.core.security import get_password_hash

async def seed():
    print("Initializing database...")
    await init_db()
    
    print("Deleting existing users...")
    await User.delete_all()
    
    users_to_create = [
        {
            "email": "admin@sipcp.gov.br",
            "password": "admin",
            "full_name": "Administrador",
            "role": UserRole.ADMIN
        },
        {
            "email": "admin@bandeirantes.ms.gov.br",
            "password": "lb107400",
            "full_name": "Admin Bandeirantes",
            "role": UserRole.ADMIN
        }
    ]
    
    print(f"Creating {len(users_to_create)} users...")
    for user_data in users_to_create:
        user = User(
            email=user_data["email"],
            hashed_password=get_password_hash(user_data["password"]),
            full_name=user_data["full_name"],
            role=user_data["role"],
            is_active=True
        )
        await user.insert()
        print(f"✓ User {user_data['email']} created successfully.")
    
    print("\nVerifying users in database...")
    all_users = await User.find_all().to_list()
    print(f"Total users in database: {len(all_users)}")
    for u in all_users:
        print(f"  - {u.email} ({u.role})")

if __name__ == "__main__":
    asyncio.run(seed())
