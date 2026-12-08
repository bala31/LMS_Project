from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import Domain, Course, Batch
from ..schemas import DomainIn, DomainOut, CourseIn, CourseOut, BatchOut
from ..security import get_current_user, require_admin

router = APIRouter(prefix="/api", tags=["Catalog"])

@router.get("/domains", response_model=list[DomainOut])
def domains(db: Session = Depends(get_db), user=Depends(get_current_user)):
    return db.query(Domain).filter(Domain.is_active == True).order_by(Domain.name).all()

@router.post("/admin/domains", response_model=DomainOut, status_code=201)
def create_domain(data: DomainIn, db: Session = Depends(get_db), admin=Depends(require_admin)):
    if db.query(Domain).filter(Domain.name == data.name).first():
        raise HTTPException(409, "Domain already exists")
    obj = Domain(name=data.name, description=data.description)
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.put("/admin/domains/{domain_id}", response_model=DomainOut)
def update_domain(domain_id: int, data: DomainIn, db: Session = Depends(get_db), admin=Depends(require_admin)):
    obj = db.get(Domain, domain_id)
    if not obj: raise HTTPException(404, "Domain not found")
    obj.name, obj.description = data.name, data.description
    db.commit(); db.refresh(obj)
    return obj

@router.delete("/admin/domains/{domain_id}")
def deactivate_domain(domain_id: int, db: Session = Depends(get_db), admin=Depends(require_admin)):
    obj = db.get(Domain, domain_id)
    if not obj: raise HTTPException(404, "Domain not found")
    obj.is_active = False
    db.commit()
    return {"message": "Domain deactivated"}

@router.get("/courses", response_model=list[CourseOut])
def courses(domain_id: int | None = None, db: Session = Depends(get_db), user=Depends(get_current_user)):
    q = db.query(Course).filter(Course.is_active == True)
    if domain_id: q = q.filter(Course.domain_id == domain_id)
    return q.order_by(Course.name).all()

@router.post("/admin/courses", response_model=CourseOut, status_code=201)
def create_course(data: CourseIn, db: Session = Depends(get_db), admin=Depends(require_admin)):
    if not db.get(Domain, data.domain_id): raise HTTPException(404, "Domain not found")
    obj = Course(**data.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj

@router.get("/batches", response_model=list[BatchOut])
def batches(db: Session = Depends(get_db), user=Depends(get_current_user)):
    rows = db.query(Batch, Course.name).join(Course).filter(Batch.is_registration_open == True).all()
    return [
        {
            "id": b.id,
            "course_id": b.course_id,
            "trainer_id": b.trainer_id,
            "batch_name": b.batch_name,
            "start_date": b.start_date,
            "schedule": b.schedule,
            "mode": b.mode,
            "capacity": b.capacity,
            "is_registration_open": b.is_registration_open,
            "course_name": course_name,
        }
        for b, course_name in rows
    ]

@router.post("/admin/batches", status_code=201)
def create_batch(data: dict, db: Session = Depends(get_db), admin=Depends(require_admin)):
    from ..models.models import Trainer
    from ..schemas import BatchIn
    payload = BatchIn.model_validate(data)
    if not db.get(Course, payload.course_id): raise HTTPException(404, "Course not found")
    if payload.trainer_id and not db.get(Trainer, payload.trainer_id): raise HTTPException(404, "Trainer not found")
    obj = Batch(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return {"message": "Batch created", "id": obj.id}
