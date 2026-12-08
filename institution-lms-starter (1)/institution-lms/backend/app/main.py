from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import settings
from .database import Base, engine, SessionLocal
from .models.models import User, Domain, Course, Trainer, Batch
from .security import hash_password
from .routers import auth, catalog, enrollments, admin

def seed_data():
    db = SessionLocal()
    try:
        if not db.query(User).filter(User.email == "admin@institution.local").first():
            db.add(User(full_name="Institution Admin", email="admin@institution.local",
                        password_hash=hash_password("Admin@12345"), role="admin"))
        if db.query(Domain).count() == 0:
            items = [
                Domain(name="Python Development", description="Python, APIs and backend development"),
                Domain(name="Java Development", description="Java, Spring Boot and microservices"),
                Domain(name="Data Science", description="Python, statistics and machine learning"),
                Domain(name="AI & Machine Learning", description="ML, GenAI, LLMs and RAG"),
                Domain(name="Data Engineering", description="SQL, ETL, Spark and cloud data platforms")
            ]
            db.add_all(items); db.flush()
            courses = [
                Course(domain_id=items[0].id, name="Python + FastAPI", duration="8 weeks", description="Python fundamentals and REST APIs"),
                Course(domain_id=items[1].id, name="Java + Spring Boot", duration="12 weeks", description="Java backend development"),
                Course(domain_id=items[2].id, name="Data Science with Python", duration="12 weeks", description="Statistics, ML and projects"),
                Course(domain_id=items[3].id, name="Generative AI & RAG", duration="8 weeks", description="LLMs, embeddings and RAG"),
                Course(domain_id=items[4].id, name="Data Engineering Fundamentals", duration="10 weeks", description="SQL, ETL and PySpark")
            ]
            db.add_all(courses); db.flush()
            trainer = Trainer(full_name="Demo Trainer", email="trainer@institution.local", expertise="Python, Data")
            db.add(trainer); db.flush()
            from datetime import date
            db.add(Batch(course_id=courses[2].id, trainer_id=trainer.id,
                         batch_name="Data Science Evening Batch", start_date=date(2027, 1, 5),
                         schedule="Monday–Friday, 7:00 PM–8:00 PM", mode="online", capacity=30))
        db.commit()
    finally:
        db.close()

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    seed_data()
    yield

app = FastAPI(title="Institution LMS API", version="1.0.0", lifespan=lifespan)
app.add_middleware(CORSMiddleware, allow_origins=[settings.frontend_origin],
                   allow_credentials=True, allow_methods=["*"], allow_headers=["*"])
app.include_router(auth.router)
app.include_router(catalog.router)
app.include_router(enrollments.router)
app.include_router(admin.router)

@app.get("/")
def health():
    return {"message": "Institution LMS API is running"}
