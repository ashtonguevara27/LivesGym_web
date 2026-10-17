from functools import wraps
from urllib.parse import urljoin, urlparse
from flask import abort, request
from flask_login import current_user

def admin_required(view_func):
    @wraps(view_func)
    def wrapped(*args, **kwargs):
        if not current_user.is_authenticated or current_user.rol != 'admin':
            abort(403)
        return view_func(*args, **kwargs)
    return wrapped

def is_safe_redirect(target):
    if not target:
        return False
    reference = urlparse(request.host_url)
    destination = urlparse(urljoin(request.host_url, target))
    return destination.scheme == reference.scheme and destination.netloc == reference.netloc
