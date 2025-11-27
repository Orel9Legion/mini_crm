from datetime import datetime
from typing import Optional
from sqlalchemy import ForeignKey, String, Text, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from database import Base


class Lead(Base):
    """Лид - один конечный клиент"""
    __tablename__ = "leads"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    external_id: Mapped[str] = mapped_column(String, unique=True, index=True)
    phone: Mapped[Optional[str]] = mapped_column(String, unique=True, index=True, default=None)
    email: Mapped[Optional[str]] = mapped_column(String, unique=True, index=True, default=None)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    contacts: Mapped[list["Contact"]] = relationship(back_populates="lead")
    
    
class Source(Base):
    """Источник / бот"""
    __tablename__ = "sources"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, unique=True)
    description: Mapped[Optional[str]] = mapped_column(Text, default=None)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    contacts: Mapped[list["Contact"]] = relationship(back_populates="source")
    operator_sources: Mapped[list["OperatorSource"]] = relationship(back_populates="source")
    
    
class Contact(Base):
    """Контакт - взаимодействие лида с источником"""
    __tablename__ = "contacts"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    lead_id: Mapped[int] = mapped_column(ForeignKey("leads.id", ondelete="CASCADE"))
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id", ondelete="CASCADE"))
    message: Mapped[Optional[str]] = mapped_column(Text, default=None)
    contacted_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    lead: Mapped["Lead"] = relationship(back_populates="contacts")
    source: Mapped["Source"] = relationship(back_populates="contacts")
    operator_contacts: Mapped[list["OperatorContact"]] = relationship(back_populates="contact")
    

class Operator(Base):
    """Оператор - сотрудник, обрабатывающий лидов"""
    __tablename__ = "operators"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String)
    email: Mapped[str] = mapped_column(String, unique=True, index=True)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())
    is_active: Mapped[bool] = mapped_column(default=True)
    contact_limit: Mapped[int] = mapped_column(default=10)
    
    operator_sources: Mapped[list["OperatorSource"]] = relationship(back_populates="operator")
    operator_contacts: Mapped[list["OperatorContact"]] = relationship(back_populates="operator")
    
    
class OperatorSource(Base):
    """Вес оператора для конкретного источника"""
    __tablename__ = "operator_sources"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    operator_id: Mapped[int] = mapped_column(ForeignKey("operators.id", ondelete="CASCADE"))
    source_id: Mapped[int] = mapped_column(ForeignKey("sources.id", ondelete="CASCADE"))
    weight: Mapped[int] = mapped_column()
    
    operator: Mapped["Operator"] = relationship(back_populates="operator_sources")
    source: Mapped["Source"] = relationship(back_populates="operator_sources")
    
class OperatorContact(Base):
    """Связь оператора с контактом"""
    __tablename__ = "operator_contacts"
    
    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    operator_id: Mapped[int] = mapped_column(ForeignKey("operators.id", ondelete="CASCADE"))
    contact_id: Mapped[int] = mapped_column(ForeignKey("contacts.id", ondelete="CASCADE"))
    assigned_at: Mapped[datetime] = mapped_column(server_default=func.now())
    
    operator: Mapped["Operator"] = relationship(back_populates="operator_contacts")
    contact: Mapped["Contact"] = relationship(back_populates="operator_contacts")