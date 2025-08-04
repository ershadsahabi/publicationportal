# accounts/context_processors.py

def user_role_flags(request):
    user = request.user
    return {
        'is_admin_user': getattr(user, 'role', None) == 'admin',
        'is_editor_user': getattr(user, 'role', None) == 'editor',
    }
