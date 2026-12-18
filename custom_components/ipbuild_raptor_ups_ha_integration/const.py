"""Costanti dell'integrazione Raptor-UPS.

I valori configurabili (nomi, versione, tempi...) stanno in project_config.py.
"""
from .project_config import (  # noqa: F401
    DEFAULT_HW_VERSION,
    DEFAULT_MANUFACTURER,
    DEFAULT_SCAN_INTERVAL,
    DEVICE_TITLE,
    DOMAIN,
    ENT_SCHEMA,
    INFO_RETRIES,
    INFO_RETRY_DELAY,
    REQUEST_TIMEOUT,
)

CONF_SERIAL = "serial"
CONF_CFG_REV = "cfg_rev"      # revisione entita' (ENT_CFG_REV del firmware)
CONF_ENT_SCHEMA = "ent_schema"
