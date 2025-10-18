from .okta_disable import run as okta_disable
from .slack_notify import run as slack_notify
from .edr_isolate import run as edr_isolate
from .ticket_create import run as ticket_create
from .email_notify import run as email_notify

REGISTRY = {
    "okta.disable_user": okta_disable,
    "slack.notify": slack_notify,
    "edr.isolate_host": edr_isolate,
    "ticket.create": ticket_create,
    "email.notify": email_notify,
}
