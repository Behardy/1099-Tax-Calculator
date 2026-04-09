from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from database import SessionLocal, engine, Base
import models, schemas
from tax import calculate_from_multiple
from datetime import datetime

Base.metadata.create_all(bind=engine)

app = FastAPI()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/calculate-and-save")
def calculate_and_save(data: schemas.TaxRequest, db: Session = Depends(get_db)):
    incomes = [i.dict() for i in data.incomes]
    result = calculate_from_multiple(incomes, data.checks_per_year)

    record = models.TaxRecord(
        total_income=result["total_income"],
        total_expenses=result["total_expenses"],
        total_tax=result["total_tax"],
        created_at=str(datetime.now())
    )

    db.add(record)
    db.commit()
    db.refresh(record)

    for inc in incomes:
        db_income = models.IncomeStream(
            source=inc["source"],
            amount=inc["amount"],
            expenses=inc["expenses"],
            tax_record_id=record.id
        )
        db.add(db_income)

    db.commit()
    return result

@app.get("/history")
def get_history(db: Session = Depends(get_db)):
    return db.query(models.TaxRecord).all()
