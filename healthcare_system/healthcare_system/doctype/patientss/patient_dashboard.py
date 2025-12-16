from frappe import _

def get_data():
    return {
        'fieldname': 'patientss',
        'transactions': [
            {
                'label': _('appointments'),
                'items': ['appointments']
            },
            {
                'label': _('Medical Records'),
                'items': ['Medical Record']
            }
        ]
    }
