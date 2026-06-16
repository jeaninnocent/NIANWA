"""
WebSocket Consumer NianwaSafe.

Flux de données :
  ESP32  ──ws──►  CapteurConsumer.receive()
                        │
                  channel_layer.group_send("capteurs_group", ...)
                        │
                  CapteurConsumer.broadcast_data()  ──ws──►  Dashboard / Moniteurs (browsers)

Deux types de messages reçus de l'ESP32 :
  {"type": "ecg",    "value": 2048}
  {"type": "vitals", "bpm": 72, "spo2": 98, "temp": 36.8, "hum": 45.0}
"""

import json
import logging
from channels.generic.websocket import AsyncWebsocketConsumer

logger = logging.getLogger(__name__)

# Nom du groupe de diffusion (dashboard + moniteurs browsers)
CAPTEURS_GROUP = "capteurs_group"

# Identifiant de l'ESP32 : les clients dont l'IP n'est pas 127.0.0.1
# envoient des données → on les considère comme capteurs.
# Les browsers s'abonnent mais n'envoient rien (ou type "status").


class CapteurConsumer(AsyncWebsocketConsumer):

    # ── Connexion ────────────────────────────────────────────────────────────
    async def connect(self):
        await self.channel_layer.group_add(CAPTEURS_GROUP, self.channel_name)
        await self.accept()

        client = self.scope.get("client", ("inconnu", 0))
        ip     = client[0] if isinstance(client, (list, tuple)) else "inconnu"
        logger.info("[NianwaSafe] ✅ WS connecté   ip=%-16s  channel=%s", ip, self.channel_name)

        # Confirmer la connexion au client
        await self.send(text_data=json.dumps({
            "type": "status",
            "message": "Connecté au serveur NianwaSafe",
        }))

    # ── Déconnexion ──────────────────────────────────────────────────────────
    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(CAPTEURS_GROUP, self.channel_name)
        client = self.scope.get("client", ("inconnu", 0))
        ip     = client[0] if isinstance(client, (list, tuple)) else "inconnu"
        logger.info("[NianwaSafe] ❌ WS déconnecté ip=%-16s  code=%s", ip, close_code)

    # ── Réception des données ESP32 ──────────────────────────────────────────
    async def receive(self, text_data):
        try:
            data = json.loads(text_data)
        except json.JSONDecodeError:
            logger.warning("[NianwaSafe] ⚠️  JSON invalide reçu : %s", text_data[:200])
            return

        msg_type = data.get("type", "inconnu")

        # Log visible dans le terminal selon le type
        if msg_type == "vitals":
            logger.info(
                "[NianwaSafe] 💓 VITALS reçus  BPM=%-4s  SpO2=%-4s  Temp=%-5s  Hum=%s",
                data.get("bpm", "?"),
                data.get("spo2", "?"),
                data.get("temp", "?"),
                data.get("hum", "?"),
            )
        elif msg_type == "ecg":
            logger.debug("[NianwaSafe] 📈 ECG  value=%s", data.get("value", "?"))
        else:
            logger.info("[NianwaSafe] 📨 Message reçu  type=%s  data=%s", msg_type, data)

        # Diffuser aux browsers (dashboard + page capteurs)
        # On exclut l'expéditeur (l'ESP32 n'a pas besoin de ses propres données)
        await self.channel_layer.group_send(
            CAPTEURS_GROUP,
            {
                "type":    "broadcast_data",
                "payload": data,
                "sender":  self.channel_name,   # pour filtrage côté broadcast
            }
        )

    # ── Diffusion vers les browsers ──────────────────────────────────────────
    async def broadcast_data(self, event):
        """
        Appelé par channel_layer.group_send() avec type='broadcast_data'.
        N'envoie PAS la donnée à l'expéditeur (l'ESP32) pour éviter la boucle.
        """
        if event.get("sender") == self.channel_name:
            return  # ← l'ESP32 ne reçoit pas ses propres données

        await self.send(text_data=json.dumps(event["payload"]))
