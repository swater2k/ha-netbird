from __future__ import annotations

from typing import Final

DOMAIN: Final = "netbird"

CONF_TOKEN: Final = "token"
CONF_SCAN_INTERVAL: Final = "scan_interval"
CONF_AUDIT_EVENTS: Final = "audit_events"
CONF_TOKEN_WARNING_DAYS: Final = "token_warning_days"

CONF_CONTROL_POLICIES: Final = "control_policies"
CONF_CONTROL_NETWORKS: Final = "control_networks"
CONF_CONTROL_PEERS: Final = "control_peers"
CONF_CONTROL_USERS: Final = "control_users"
CONF_CONTROL_GROUPS: Final = "control_groups"
CONF_CONTROL_SETUP_KEYS: Final = "control_setup_keys"
CONF_CONTROL_DNS: Final = "control_dns"
# Diese Option steuert nichts. Sie braucht für jeden Peer eine eigene Anfrage.
CONF_ACCESSIBLE_PEERS: Final = "accessible_peers"

CONTROL_OPTIONS: Final = (
    CONF_CONTROL_POLICIES,
    CONF_CONTROL_NETWORKS,
    CONF_CONTROL_PEERS,
    CONF_CONTROL_USERS,
    CONF_CONTROL_GROUPS,
    CONF_CONTROL_SETUP_KEYS,
    CONF_CONTROL_DNS,
)

# Rechte in NetBird, die eine Steuerfunktion braucht
CONTROL_MODULES: Final[dict[str, str | tuple[str, ...]]] = {
    CONF_CONTROL_POLICIES: "policies",
    CONF_CONTROL_NETWORKS: "networks",
    CONF_CONTROL_PEERS: "peers",
    CONF_CONTROL_USERS: "users",
    CONF_CONTROL_GROUPS: "groups",
    CONF_CONTROL_SETUP_KEYS: "setup_keys",
    CONF_CONTROL_DNS: ("nameservers", "dns"),
}

DEFAULT_SCAN_INTERVAL: Final = 60
MIN_SCAN_INTERVAL: Final = 15
MAX_SCAN_INTERVAL: Final = 900
DEFAULT_TOKEN_WARNING_DAYS: Final = 14

EVENT_PEER_ADDED: Final = "netbird_peer_added"
EVENT_PEER_REMOVED: Final = "netbird_peer_removed"
EVENT_AUDIT: Final = "netbird_audit_event"

ISSUE_TOKEN_EXPIRING: Final = "token_expiring"
ISSUE_MISSING_PERMISSIONS: Final = "missing_permissions"

# Ältere Server haben diese Endpunkte nicht. Dann fehlt nur dieser Bereich.
FEATURE_VERSION: Final = "version"
FEATURE_AUDIT: Final = "audit"
FEATURE_SETUP_KEYS: Final = "setup_keys"
FEATURE_TOKENS: Final = "tokens"
FEATURE_NETWORKS: Final = "networks"
FEATURE_NAMESERVERS: Final = "nameservers"
FEATURE_ZONES: Final = "zones"
FEATURE_REVERSE_PROXY: Final = "reverse_proxy"
FEATURE_ACCESSIBLE_PEERS: Final = "accessible_peers"
