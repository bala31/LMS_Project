from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..database import get_db
from ..models.models import User, Domain, Course, Batch, Enrollment
from ..security import require_admin

router = APIRouter(prefix="/api/admin", tags=["Administration"])

@router.get("/overview")
def overview(db: Session = Depends(get_db), admin=Depends(require_admin)):
    return {
        "students": db.query(User).filter(User.role == "student").count(),
        "domains": db.query(Domain).filter(Domain.is_active == True).count(),
        "courses": db.query(Course).filter(Course.is_active == True).count(),
        "batches": db.query(Batch).count(),
        "pending_enrollments": db.query(Enrollment).filter(Enrollment.status == "pending").count()
    }

@router.get("/students")
def students(db: Session = Depends(get_db), admin=Depends(require_admin)):
    rows = db.query(User).filter(User.role == "student").order_by(User.created_at.desc()).all()
    return [{"id": u.id, "full_name": u.full_name, "email": u.email,
             "phone": u.phone, "qualification": u.qualification,
             "college_name": u.college_name, "created_at": u.created_at} for u in rows]
