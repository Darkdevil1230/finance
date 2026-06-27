from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.db.database import get_db
from app.models.financial_record import FinancialRecord
from app.core.dependencies import role_required
from app.models.user import UserRole

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/overview")
def role_based_dashboard(
    db: Session = Depends(get_db),
    current_user = Depends(role_required([UserRole.admin, UserRole.analyst, UserRole.viewer]))
):
    base_query = db.query(FinancialRecord).filter(FinancialRecord.is_deleted == False)

    income = base_query.filter(FinancialRecord.type == "income")\
        .with_entities(func.coalesce(func.sum(FinancialRecord.amount), 0)).scalar() or 0
    expense = base_query.filter(FinancialRecord.type == "expense")\
        .with_entities(func.coalesce(func.sum(FinancialRecord.amount), 0)).scalar() or 0

    response = {
        "summary": {
            "total_income": income,
            "total_expense": expense,
            "net_balance": income - expense
        }
    }

    if current_user.role == UserRole.viewer:
        return response

    # analyst and admin share these sections
    categories = db.query(
        FinancialRecord.category,
        func.coalesce(func.sum(FinancialRecord.amount), 0)
    ).filter(FinancialRecord.is_deleted == False)\
     .group_by(FinancialRecord.category).all()

    trends = db.query(
        func.strftime("%Y-%m", FinancialRecord.date),
        func.coalesce(func.sum(FinancialRecord.amount), 0)
    ).filter(FinancialRecord.is_deleted == False)\
     .group_by(func.strftime("%Y-%m", FinancialRecord.date)).all()

    response["categories"] = [
        {"category": c[0], "total": c[1]} for c in categories
    ]
    response["trends"] = [
        {"month": t[0], "total": t[1]} for t in trends
    ]

    if current_user.role == UserRole.admin:
        recent = base_query.order_by(FinancialRecord.date.desc()).limit(5).all()
        response["recent_records"] = [
            {
                "id": r.id,
                "amount": r.amount,
                "category": r.category,
                "date": r.date
            }
            for r in recent
        ]

    return response
