from sqladmin import Admin, ModelView
from models import Lead, Source, Contact, Operator, OperatorSource, OperatorContact


# Админ панели для моделей
class LeadAdmin(ModelView, model=Lead):
    column_list = [Lead.id, Lead.external_id, Lead.phone, Lead.email, Lead.created_at]
    column_searchable_list = [Lead.external_id, Lead.phone, Lead.email]
    column_sortable_list = [Lead.id, Lead.created_at]


class SourceAdmin(ModelView, model=Source):
    column_list = [Source.id, Source.name, Source.description, Source.created_at]
    column_searchable_list = [Source.name]


class ContactAdmin(ModelView, model=Contact):
    column_list = [Contact.id, Contact.lead_id, Contact.source_id, Contact.contacted_at]
    column_sortable_list = [Contact.id, Contact.contacted_at]


class OperatorAdmin(ModelView, model=Operator):
    column_list = [Operator.id, Operator.name, Operator.email, Operator.is_active, Operator.created_at]
    column_searchable_list = [Operator.name, Operator.email]
    column_sortable_list = [Operator.id, Operator.name]


class OperatorSourceAdmin(ModelView, model=OperatorSource):
    column_list = [OperatorSource.id, OperatorSource.operator_id, OperatorSource.source_id, OperatorSource.weight]
    
class OperatorContactAdmin(ModelView, model=OperatorContact):
    column_list = [OperatorContact.id, OperatorContact.operator_id, OperatorContact.contact_id, OperatorContact.assigned_at]


def setup_admin(app, engine):
    """Настройка и регистрация админ панелей"""
    admin = Admin(app, engine)
    
    admin.add_view(LeadAdmin)
    admin.add_view(SourceAdmin)
    admin.add_view(ContactAdmin)
    admin.add_view(OperatorAdmin)
    admin.add_view(OperatorSourceAdmin)
    admin.add_view(OperatorContactAdmin)
    
    return admin
