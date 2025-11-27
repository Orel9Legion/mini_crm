from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from database import get_db
from schemas import ContactCreate, ContactResponse, OperatorSourceDistribution
from services.contact_service import ContactCreateService, ContactDistributionService

router = APIRouter(
    prefix="/contacts",
    tags=["Contacts"]
)

@router.post("/", response_model=ContactResponse)
async def create_contact(contact_data: ContactCreate, db: AsyncSession = Depends(get_db), service: ContactCreateService = Depends(ContactCreateService)):

    return await service.create_contact(contact_data)


@router.get("/distribution", response_model=list[OperatorSourceDistribution])
async def get_contacts_distribution(db: AsyncSession = Depends(get_db), service: ContactDistributionService = Depends(ContactDistributionService)):
    """Получить распределение контактов между операторами и источниками"""

    return await service.get_contacts_distribution()