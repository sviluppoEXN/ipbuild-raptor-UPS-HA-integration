"""CONFIGURAZIONE CENTRALE dell'integrazione: nomi, versione, testi, tempi.

E' l'UNICO file da modificare per cambiare titoli, versione e messaggi.
Non importare nulla da Home Assistant qui dentro: lo legge anche lo script
tools/sync_config.py (fuori da HA) per rigenerare i file JSON.

Dopo aver cambiato qualcosa che finisce nei JSON (versione, nome, testi, repository...):

    python tools/sync_config.py

riscrive manifest.json, hacs.json, strings.json e translations/*.json.
Il codice Python invece legge questo file direttamente, senza passaggi.
"""

# ----------------------------------------------------------------------------
# IDENTITA'
# ----------------------------------------------------------------------------
# DOMAIN deve coincidere con il nome della cartella custom_components/<DOMAIN>.
# Non cambiarlo se non rinomini anche la cartella (e le entita' gia' create si perderebbero).
DOMAIN = "ipbuild_raptor_ups_ha_integration"

VERSION = "1.0.8"                       # versione che vede HACS / Home Assistant
NAME = "Raptor UPS Tools"                     # nome dell'integrazione (manifest, hacs.json, titoli)
DEVICE_TITLE = "ipbuild\u00ae Raptor UPS"   # titolo della voce e del dispositivo in HA

# ----------------------------------------------------------------------------
# VALORI DI DEFAULT DEL DISPOSITIVO (usati se l'UPS non li fornisce)
# ----------------------------------------------------------------------------
DEFAULT_MANUFACTURER = "ipbuild"
DEFAULT_HW_VERSION = "v001"

# ----------------------------------------------------------------------------
# REPOSITORY / AUTORE
# ----------------------------------------------------------------------------
GITHUB_OWNER = "sviluppoEXN"
GITHUB_REPO = "ipbuild-raptor-ups-ha-integration"
CODEOWNERS = ["@sviluppoEXN"]

# ----------------------------------------------------------------------------
# HOME ASSISTANT / RETE
# ----------------------------------------------------------------------------
HA_MIN_VERSION = "2025.1.0"
IOT_CLASS = "local_polling"
INTEGRATION_TYPE = "device"
ZEROCONF_TYPES = ["_apcups._tcp.local."]

# ----------------------------------------------------------------------------
# TEMPI (secondi)
# ----------------------------------------------------------------------------
DEFAULT_SCAN_INTERVAL = 10      # ogni quanto si legge lo stato dal gateway
REQUEST_TIMEOUT = 5             # timeout di ogni richiesta HTTP
INFO_RETRIES = 6                # tentativi su /api/info alla scoperta (mDNS prima del server HTTP)
INFO_RETRY_DELAY = 3            # attesa tra un tentativo e l'altro

# Versione dello schema delle entita' create dall'integrazione: se cambia, le vecchie
# entita' vengono rimosse dal registro e ricreate.
ENT_SCHEMA = 2

# ----------------------------------------------------------------------------
# TESTI mostrati in Home Assistant (finiscono in strings.json e translations/<lingua>.json)
# La lingua "en" e' anche quella di strings.json. Per aggiungere una lingua copia un blocco.
# ----------------------------------------------------------------------------
TRANSLATIONS = {
    "en": {
        "flow_title": "{name}",
        "user_title": NAME,
        "user_description": "The gateway is discovered automatically on the network, nothing to enter.",
        "abort_already_configured": "Device already configured (address updated)",
        "abort_cannot_connect": "Gateway found but it does not respond",
        "abort_auto_discovery": (
            f"No need to add it manually: power on the gateway and {NAME} is added automatically."
        ),
    },
    "it": {
        "flow_title": "{name}",
        "user_title": NAME,
        "user_description": "Il gateway viene rilevato automaticamente in rete, non serve inserire nulla.",
        "abort_already_configured": "Dispositivo gi\u00e0 configurato (indirizzo aggiornato)",
        "abort_cannot_connect": "Gateway trovato ma non risponde",
        "abort_auto_discovery": (
            f"Non serve aggiungerlo a mano: accendi il gateway e {NAME} viene aggiunto da solo."
        ),
    },
}
