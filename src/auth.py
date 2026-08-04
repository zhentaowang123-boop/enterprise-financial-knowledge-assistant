ROLE_PERMISSIONS = {
    "Administrator": {
        "can_upload_documents": True,
        "can_ask_questions": True,
        "can_view_audit_dashboard": True,
        "can_view_governance_info": True,
        "can_view_admin_dashboard": True,
        "description": "Full system access, including upload, audit logs, governance data, and dashboards."
    },
    "Compliance Officer": {
        "can_upload_documents": False,
        "can_ask_questions": True,
        "can_view_audit_dashboard": True,
        "can_view_governance_info": True,
        "can_view_admin_dashboard": True,
        "description": "Can review system activity, governance metadata, audit logs, and compliance information."
    },
    "Financial Advisor": {
        "can_upload_documents": True,
        "can_ask_questions": True,
        "can_view_audit_dashboard": False,
        "can_view_governance_info": True,
        "can_view_admin_dashboard": False,
        "description": "Can upload financial documents and ask client-related financial questions."
    },
    "Read-only User": {
        "can_upload_documents": False,
        "can_ask_questions": True,
        "can_view_audit_dashboard": False,
        "can_view_governance_info": False,
        "can_view_admin_dashboard": False,
        "description": "Can ask questions but cannot upload documents or view governance and audit features."
    },
}


def get_roles():
    return list(ROLE_PERMISSIONS.keys())


def get_permissions(role):
    return ROLE_PERMISSIONS.get(role, ROLE_PERMISSIONS["Read-only User"])


def has_permission(role, permission_name):
    permissions = get_permissions(role)
    return permissions.get(permission_name, False)


def get_role_description(role):
    permissions = get_permissions(role)
    return permissions.get("description", "")