from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.models.financial_record import FinancialRecord
from app.schemas.record_schema import RecordCreate, RecordResponse
from app.core.dependencies import role_required
from app.models.user import UserRole
from fastapi import Query
from datetime import date, datetime
from app.schemas.record_schema import RecordType

router = APIRouter(prefix="/records", tags=["Records"])


@router.post("/", response_model=RecordResponse)
def create_record(
    record: RecordCreate,
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.admin]))
):
    new_record = FinancialRecord(
        **record.dict(),
        user_id=current_user.id,
        created_by=current_user.id,
        updated_by=current_user.id
    )

    db.add(new_record)
    db.commit()
    db.refresh(new_record)

    return new_record


@router.get("/", response_model=list[RecordResponse])
def get_records(
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.admin, UserRole.analyst])),

    include_deleted: bool = Query(False),
    # 🔍 Filters
    type: RecordType | None = Query(None),
    category: str | None = Query(None),
    start_date: date | None = Query(None),
    end_date: date | None = Query(None),

    # 📄 Pagination
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1),

    # 🔎 Search
    search: str | None = Query(None)
):
    query = db.query(FinancialRecord)

    # hide deleted unless explicitly requested
    if not include_deleted:
        query = query.filter(FinancialRecord.is_deleted == False)

    # 🔍 Apply Filters
    if type:
        query = query.filter(FinancialRecord.type == type)

    if category:
        query = query.filter(FinancialRecord.category == category)

    if start_date:
        query = query.filter(FinancialRecord.date >= start_date)

    if end_date:
        query = query.filter(FinancialRecord.date <= end_date)

    # 🔎 Search (notes or category)
    if search:
        query = query.filter(
            FinancialRecord.notes.ilike(f"%{search}%") |
            FinancialRecord.category.ilike(f"%{search}%")
        )

    # 📄 Pagination
    offset = (page - 1) * limit
    records = query.offset(offset).limit(limit).all()

    return records


@router.delete("/{record_id}")
def delete_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.admin]))
):
    record = db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()

    if not record:
        return {"error": "Record not found"}

    if record.is_deleted:
        return {"message": "Record already soft deleted"}

    record.is_deleted = True
    record.deleted_at = datetime.utcnow()
    record.deleted_by = current_user.id
    record.updated_at = datetime.utcnow()
    record.updated_by = current_user.id

    db.commit()

    return {"message": "Record soft deleted"}


@router.put("/restore/{record_id}")
def restore_record(
    record_id: int,
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.admin]))
):
    record = db.query(FinancialRecord).filter(FinancialRecord.id == record_id).first()

    if not record:
        return {"error": "Record not found"}

    record.is_deleted = False
    record.deleted_at = None
    record.deleted_by = None
    record.updated_at = datetime.utcnow()
    record.updated_by = current_user.id

    db.commit()

    return {"message": "Record restored"}