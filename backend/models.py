from sqlalchemy import Column, Integer, Float, String, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class TaxRecord(Base):
    __tablename__ = "tax_records"

    id = Column(Integer, primary_key=True, index=True)
    total_income = Column(Float)
    total_expenses = Column(Float)
    total_tax = Column(Float)
    created_at = Column(String)

    incomes = relationship("IncomeStream", back_populates="tax_record")

class IncomeStream(Base):
    __tablename__ = "income_streams"

    id = Column(Integer, primary_key=True, index=True)
    source = Column(String)
    amount = Column(Float)
    expenses = Column(Float)

    tax_record_id = Column(Integer, ForeignKey("tax_records.id"))
    tax_record = relationship("TaxRecord", back_populates="incomes")
