import requests
import json
from rest_framework.response import Response
import logging
from django.conf import settings



logger = logging.getLogger(__name__)

def handle_sms_trigger(sending_to,message):
    try:
        url = "https://sozuri.net/api/v1/messaging"

        apiKey = settings.SOZURI_API_KEY
        project = settings.SOZURI_PROJECT_NAME
        from_sender = settings.SOZURI_SENDER_ID
        channel  = settings.SOZURI_CHANNEL
        message_type = settings.SOZURI_TYPE



        headers = {
            'Authorization': f'Bearer {apiKey}',
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        }

        if sending_to.startswith("0"):
            sending_to = '254' + sending_to[1:] 
        elif sending_to.startswith("+"):
            sending_to = sending_to[1:]

        payload = {
            "project": project,
            "from": from_sender,
            "to": sending_to,
            "message": message,
            "channel": channel, #defaults to sms if  not specified
            "type": message_type
        }
        # logger.info(f"request headers{headers},request payload{payload}, request_api_key{apiKey}")

        response = requests.request("POST", url, headers=headers, json=payload, timeout=30)
        response.raise_for_status()

        logger.info(response.json())

    except requests.RequestException as e:
        logger.exception("Sozuri SMS request failed: %s", e)
        raise

    except Exception as e:
        logger.error(e)
        raise

