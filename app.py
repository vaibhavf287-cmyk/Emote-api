import requests, os, psutil, sys, jwt, pickle, json, binascii, time, urllib3, base64, datetime, re, socket, threading, ssl, pytz, aiohttp
from flask import Flask, request, jsonify
from protobuf_decoder.protobuf_decoder import Parser
from xC4 import *
from xHeaders import *
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp
from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from Pb2 import DEcwHisPErMsG_pb2, MajoRLoGinrEs_pb2, PorTs_pb2, MajoRLoGinrEq_pb2, sQ_pb2, Team_msg_pb2
from cfonts import render, say

# EMOTES BY YASH X CODEX
app = Flask(__name__)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- Global Logic ---
async def MaiiiinE(TarGeT, ToKen, timestamp, key, iv, region, UrL):
    try:
        LoGinDaTa = await GeTLoGinDaTa(ToKen, region)
        if not LoGinDaTa:
            print("ErroR - GeTinG PorTs From LoGin DaTa !")
            return None

        LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
        OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
        ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port

        # --- SAFE PORT UNPACKING (Fixed 'too many values to unpack' error) ---
        if ":" in OnLinePorTs:
            OnLineiP, OnLineporT = OnLinePorTs.split(":")
        else:
            OnLineiP = OnLinePorTs
            OnLineporT = "7006" # Default Port

        if ":" in ChaTPorTs:
            ChaTiP, ChaTporT = ChaTPorTs.split(":")
        else:
            ChaTiP = ChaTPorTs
            ChaTporT = "8006" # Default Port
            
        acc_name = LoGinDaTaUncRypTinG.AccountName
        print(f"ToKen: {ToKen}")

        equie_emote(ToKen, UrL)

        AutHToKen = await xAuThSTarTuP(int(TarGeT), ToKen, int(timestamp), key, iv)
        ready_event = asyncio.Event()

        task1 = asyncio.create_task(
            TcPChaT(ChaTiP, ChaTporT, AutHToKen, key, iv, LoGinDaTaUncRypTinG, ready_event, region)
        )

        await ready_event.wait()
        await asyncio.sleep(1)

        task2 = asyncio.create_task(
            TcPOnLine(OnLineiP, OnLineporT, key, iv, AutHToKen)
        )

        # UI Logs
        print(render('REDZED', colors=['white', 'green'], align='center'))
        print(f"\n - BoT STarTinG And OnLine on TarGet : {TarGeT} | BOT NAME : {acc_name}")
        print(" - BoT sTaTus > GooD | OnLinE ! (: ")
        
        await asyncio.gather(task1, task2)

    except Exception as e:
        print(f"Fatal ErroR in MaiiiinE: {str(e)}")
        return None

@app.route('/')
def home():
    return jsonify({
        "status": "online",
        "bot_info": "FF Emote TCP Bot Running on Render",
        "usage": "/start?uid=YOUR_UID&token=YOUR_TOKEN&region=ind"
    })

@app.route('/start', methods=['GET'])
def start_bot():
    uid = request.args.get('uid')
    token = request.args.get('token')
    region = request.args.get('region', 'ind')
    
    if not uid or not token:
        return jsonify({"error": "UID and Token are required"}), 400
    
    def run_async_loop():
        loop = asyncio.new_event_loop()
        asyncio.set_event_loop(loop)
        # Using Key, Iv imported from xC4
        try:
            loop.run_until_complete(
                MaiiiinE(uid, token, int(time.time()), Key, Iv, region, "https://client.ind.freefiremobile.com")
            )
        except Exception as e:
            print(f"Loop Error: {e}")

    # Start Bot in a background thread
    Thread(target=run_async_loop, daemon=True).start()
    
    return jsonify({
        "status": "success",
        "message": f"Bot initialization started for {uid}",
        "region": region
    })

if __name__ == '__main__':
    # Render binding logic
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
