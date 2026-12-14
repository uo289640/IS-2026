# coding: utf-8
import getpass
import logging
import os
import ssl
from slixmpp import ClientXMPP


class MiBot(ClientXMPP):
    def __init__(self, jid, clave):
        super().__init__(jid, clave)

        self.add_event_handler("session_start", self.callback_para_session_start)
        self.add_event_handler("message", self.callback_para_message)

        self.add_event_handler("chatstate_active", self.on_chatstate_active)
        self.add_event_handler("chatstate_composing", self.on_chatstate_composing)
        self.add_event_handler("chatstate_paused", self.on_chatstate_paused)
        self.add_event_handler("chatstate_inactive", self.on_chatstate_inactive)

    async def callback_para_session_start(self, evento):
        self.send_presence()
        await self.get_roster()
        logging.info("Bot conectado y presencia enviada.")

    async def on_chatstate_active(self, evento):
        print(f"{evento['from'].bare} está activo")

    async def on_chatstate_composing(self, evento):
        print(f"{evento['from'].bare} está escribiendo...")

    async def on_chatstate_paused(self, evento):
        print(f"{evento['from'].bare} ha parado de escribir")

    async def on_chatstate_inactive(self, evento):
        print(f"{evento['from'].bare} está inactivo")

    async def callback_para_message(self, evento):
        print(f"Recibido un mensaje de tipo {evento['type']} desde {evento['from']}")
        print(f"Que dice: {evento['body']}")

        if evento["type"] == "chat":
            cuerpo = evento["body"].strip()
            if cuerpo.startswith("="):
                expresion = cuerpo[1:].strip()
                try:
                    respuesta = str(eval(expresion))
                except Exception as e:
                    respuesta = f"Error: {e}"
            else:
                respuesta = f"¿{cuerpo}?"

            msg = self.Message()
            msg["to"] = evento["from"]
            msg["type"] = "chat"
            msg["body"] = respuesta
            msg["chat_state"] = "active"
            msg.send()


if __name__ == "__main__":
    logging.basicConfig(
        level=logging.INFO,
        format="%(levelname)-8s %(message)s",
    )

    interactivo = os.isatty(0)

    jid = (
        os.environ.get("BOT_JID")
        or (input("JID del bot (ej. bot@ingserv00): ").strip() if interactivo else "")
        or "bot@ingserv00"
    )
    clave = (
        os.environ.get("BOT_PASSWORD")
        or (getpass.getpass("Contraseña del bot: ") if interactivo else "")
    )
    host = (
        os.environ.get("XMPP_HOST")
        or (input("IP o host del servidor (ej. localhost): ").strip() if interactivo else "")
        or "localhost"
    )
    puerto = int(os.environ.get("XMPP_PORT") or "5222")

    if not clave:
        raise RuntimeError("Falta la contraseña del bot (define BOT_PASSWORD o úsalo en terminal interactiva).")

    cliente = MiBot(jid, clave)
    cliente.register_plugin("xep_0085")

    ssl_context = ssl.create_default_context()
    ssl_context.check_hostname = False
    ssl_context.verify_mode = ssl.CERT_NONE
    cliente.ssl_context = ssl_context

    cliente.connect((host, puerto))
    cliente.process(forever=True)
