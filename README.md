# Raptor UPS Tools

Integrazione Home Assistant per il gateway **Raptor UPS Tools** (modalità nDNS / zeroconf).
Espone tutte le entità della discovery MQTT del firmware: stato UPS, tensioni, carico, carica batteria,
tempo rimanente, tempi in batteria, commutazioni, rete presente, WiFi e informazioni dell'UPS.

[![Apri Home Assistant e aggiungi il repository a HACS.](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=sviluppoEXN&repository=ipbuild-raptor-ups-ha-integration&category=integration)

## Requisiti
- Home Assistant 2025.1.0 o successivo.
- Gateway con firmware che espone `/api/entities` (ENT_CFG_REV 7 o successivo), in modalità nDNS.
- Gateway e Home Assistant sulla stessa rete locale (serve l'mDNS `_apcups._tcp`).

## Installazione
1. In HACS aggiungi questo repository come *Repository personalizzato*, categoria *Integrazione*, e installa.
2. Riavvia Home Assistant.
3. Accendi il gateway: in *Impostazioni → Dispositivi e servizi* **Raptor UPS Tools** compare da solo
   (zeroconf), senza inserire IP o hostname. Se l'IP cambia (DHCP) la voce si aggiorna da sola.

L'aggiunta manuale da *Aggiungi integrazione* non serve: mostra solo un messaggio che rimanda alla scoperta automatica.
