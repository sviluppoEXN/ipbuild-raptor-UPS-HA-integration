# ipbuild-raptor-UPS-HA-integration

Integrazione Home Assistant per il gateway **Raptor-UPS** (modalità nDNS / zeroconf).
Espone tutte le entità della discovery MQTT del firmware: stato UPS, tensioni, carico, carica batteria,
tempo rimanente, tempi in batteria, commutazioni, rete presente, WiFi e informazioni dell'UPS.

[![Apri Home Assistant e aggiungi il repository al Marketplace.](https://my.home-assistant.io/badges/marketplace_repository.svg)](https://my.home-assistant.io/redirect/marketplace_repository/?owner=sviluppoEXN&repository=ipbuild-raptor-UPS-HA-integration&category=integration)

## Requisiti
- Gateway con firmware che espone `/api/info`, `/api/status` e `/api/entities`, in modalità nDNS
  (annuncio mDNS `_apcups._tcp`).
- Home Assistant 2024.4 o successivo, nella stessa rete del gateway.

## Installazione
1. In HACS: ⋮ → *Repository personalizzati*, incolla
   `https://github.com/sviluppoEXN/ipbuild-raptor-UPS-HA-integration`, categoria *Integrazione*, poi *Scarica*.
2. Riavvia Home Assistant.
3. Accendi il gateway: viene aggiunto **da solo**, senza chiedere IP né conferma.
   Se cambia indirizzo (DHCP) l'IP si aggiorna automaticamente.
