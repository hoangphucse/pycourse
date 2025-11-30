from app.db.session import engine, Base
import app.db.models.user


Base.metadata.create_all(bind=engine)

print("✅ Tables created successfully")
