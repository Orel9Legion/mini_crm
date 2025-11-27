from fastapi import Depends, HTTPException
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from models import Contact, Lead, Operator, OperatorContact, OperatorSource
from schemas.contact import ContactCreate, ContactDistributionItem, OperatorSourceDistribution


class ContactDistributionService:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def get_contacts_distribution(self) -> list[OperatorSourceDistribution]:
        result = await self.db.execute(
            select(
                Operator.id.label("operator_id"),
                Operator.name.label("operator_name"),
                OperatorSource.source_id.label("source_id"),
                Contact.id.label("contact_id"),
                Contact.lead_id.label("lead_id"),
                Contact.contacted_at.label("contacted_at")
            )
            .select_from(OperatorSource)
            .join(Operator, OperatorSource.operator_id == Operator.id)
            .outerjoin(OperatorContact, OperatorSource.operator_id == OperatorContact.operator_id)
            .outerjoin(Contact, 
                       (OperatorContact.contact_id == Contact.id) & 
                       (Contact.source_id == OperatorSource.source_id))
            .order_by(Operator.name, OperatorSource.source_id, Contact.contacted_at.desc())
        )

        distribution = {}
        for row in result.all():
            key = (row.operator_id, row.source_id)
            if key not in distribution:
                distribution[key] = OperatorSourceDistribution(
                    operator_id=row.operator_id,
                    operator_name=row.operator_name,
                    source_id=row.source_id,
                    contacts=[]
                )

            if row.contact_id is not None:
                distribution[key].contacts.append(
                    ContactDistributionItem(
                        contact_id=row.contact_id,
                        lead_id=row.lead_id,
                        contacted_at=row.contacted_at
                    )
                )

        return list(distribution.values())
    
    
class ContactCreateService:
    def __init__(self, db: AsyncSession = Depends(get_db)):
        self.db = db

    async def create_contact(self, contact_data: ContactCreate) -> Contact:
        lead = await self.get_lead_or_create(contact_data)
                
        operator_id = await self.choose_operator_or_503(contact_data)
        
        contact = await self.build_contact(lead, contact_data, operator_id)
        
        return contact
    
    async def get_lead_or_create(self, contact_data: ContactCreate) -> Lead:
        lead = await self.db.execute(select(Lead).where(Lead.external_id == contact_data.lead_external_id))
        lead = lead.scalar_one_or_none()
        if not lead:
            lead = Lead(external_id=contact_data.lead_external_id)
            self.db.add(lead)
            await self.db.commit()
            await self.db.refresh(lead)
            
        return lead
    
    async def choose_operator_or_503(self, contact_data: ContactCreate) -> int:
        leads_count_subq = (
            select(
                OperatorContact.operator_id,
                func.count(OperatorContact.id).label('contacts_count')
            )
            .group_by(OperatorContact.operator_id)
            .subquery()
        )
            
        result = await self.db.execute(
            select(Operator.id)
            .join(OperatorSource, Operator.id == OperatorSource.operator_id)
            .outerjoin(leads_count_subq, Operator.id == leads_count_subq.c.operator_id)
            .where(
                OperatorSource.source_id == contact_data.source_id,
                Operator.is_active,
                func.coalesce(leads_count_subq.c.contacts_count, 0) < Operator.contact_limit
            )
            .order_by(OperatorSource.weight.desc())
            .limit(1)
        )
        operator_id = result.scalar_one_or_none()
        
        if not operator_id:
            raise HTTPException(status_code=503, detail="No available operator for this source")
        
        return operator_id
    
    async def build_contact(self, lead: Lead, contact_data: ContactCreate, operator_id: int) -> Contact:
        contact = Contact(
            lead_id=lead.id,
            source_id=contact_data.source_id,
            message=contact_data.message
        )
        self.db.add(contact)
        await self.db.commit()
        await self.db.refresh(contact)
        
        operator_contact = OperatorContact(
            operator_id=operator_id,
            contact_id=contact.id
        )
        self.db.add(operator_contact)
        await self.db.commit()
        
        return contact
        
    