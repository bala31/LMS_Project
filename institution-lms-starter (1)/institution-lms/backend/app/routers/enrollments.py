from datetime import datetime
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError
from ..database import get_db
from ..models.models import Enrollment, Batch, User, Course
from ..schemas import EnrollmentIn, EnrollmentStatusIn
from ..security import require_student, require_admin

router = APIRouter(prefix="/api", tags=["Enrollments"])

@router.post("/enrollments", status_code=201)
def enroll(data: EnrollmentIn, db: Session = Depends(get_db), student=Depends(require_student)):
    batch = db.get(Batch, data.batch_id)
    if not batch or not batch.is_registration_open:
        raise HTTPException(404, "Batch is unavailable for registration")
    approved_or_pending = db.query(Enrollment).filter(
        Enrollment.batch_id == batch.id,
        Enrollment.status.in_(["pending", "approved"])
    ).count()
    if approved_or_pending >= batch.capacity:
        raise HTTPException(409, "This batch has reached capacity")
    obj = Enrollment(student_id=student.id, batch_id=batch.id, status="pending")
    db.add(obj)
    try:
        db.commit()
    except IntegrityError:
        db.rollback()
        raise HTTPException(409, "You have already registered for this batch")
    return {"message": "Enrollment submitted for admin approval", "enrollment_id": obj.id}

@router.get("/enrollments/my")
def my_enrollments(db: Session = Depends(get_db), student=Depends(require_student)):
    rows = (db.query(Enrollment, Batch.batch_name, Course.name)
            .join(Batch, Enrollment.batch_id == Batch.id)
            .join(Course, Batch.course_id == Course.id)
            .filter(Enrollment.student_id == student.id).order_by(Enrollment.enrolled_at.desc()).all())
    return [{"id": e.id, "batch_id": e.batch_id, "batch_name": batch_name,
             "course_name": course_name, "status": e.status, "enrolled_at": e.enrolled_at}
            for e, batch_name, course_name in rows]

@router.get("/admin/enrollments")
def all_enrollments(db: Session = Depends(get_db), admin=Depends(require_admin)):
    rows = (db.query(Enrollment, User.full_name, User.email, Batch.batch_name, Course.name)
            .join(User, Enrollment.student_id == User.id)
            .join(Batch, Enrollment.batch_id == Batch.id)
            .join(Course, Batch.course_id == Course.id)
            .order_by(Enrollment.enrolled_at.desc()).all())
    return [{"id": e.id, "student_id": e.student_id, "student_name": name,
             "student_email": email, "batch_id": e.batch_id, "batch_name": batch,
             "course_name": course, "status": e.status, "enrolled_at": e.enrolled_at}
            for e, name, email, batch, course in rows]

@router.patch("/admin/enrollments/{enrollment_id}")
def review_enrollment(enrollment_id: int, data: EnrollmentStatusIn,
                      db: Session = Depends(get_db), admin=Depends(require_admin)):
    if data.status not in ("approved", "rejected", "cancelled"):
        raise HTTPException(400, "Status must be approved, rejected or cancelled")
    obj = db.get(Enrollment, enrollment_id)
    if not obj: raise HTTPException(404, "Enrollment not found")
    obj.status = data.status
    obj.reviewed_at = datetime.utcnow()
    db.commit()
    return {"message": "Enrollment updated", "status": obj.status}
