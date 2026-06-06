import models
from database import engine

print("Delete old...")
models.Base.metadata.drop_all(bind=engine)

print("Create new...")
models.Base.metadata.create_all(bind=engine)

print("Done! Обновлена")