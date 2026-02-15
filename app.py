import requests, os, psutil, sys, jwt, pickle, json, binascii, time, urllib3, base64, datetime, re, socket, threading, ssl, pytz, aiohttp
from flask import Flask, request, jsonify
from protobuf_decoder.protobuf_decoder import Parser
from xC4 import * from xHeaders import *
from datetime import datetime
from google.protobuf.timestamp_pb2 import Timestamp
from concurrent.futures import ThreadPoolExecutor
from threading import Thread
from Pb2 import DEcwHisPErMsG_pb2, MajoRLoGinrEs_pb2, PorTs_pb2, MajoRLoGinrEq_pb2, sQ_pb2, Team_msg_pb2
from cfonts import render, say

app = Flask(__name__)
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# --- Global Logic ---
async def MaiiiinE(TarGeT, ToKen, timestamp, key, iv, region, UrL):
    LoGinDaTa = await GeTLoGinDaTa(ToKen, region)
    if not LoGinDaTa:
        print("ErroR - GeTinG PorTs From LoGin DaTa !")
        return None

    LoGinDaTaUncRypTinG = await DecRypTLoGinDaTa(LoGinDaTa)
    OnLinePorTs = LoGinDaTaUncRypTinG.Online_IP_Port
    ChaTPorTs = LoGinDaTaUncRypTinG.AccountIP_Port

    # --- SAFE PORT UNPACKING FIX START ---
    try:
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
    except Exception as e:
        print(f"ErroR TcP Unpacking - {str(e)} => ResTarTinG ...")
        return None
    # --- SAFE PORT UNPACKING FIX END ---

    acc_name = LoGinDaTaUncRypTinG.AccountName
    print(ToKen)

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

    os.system('clear')
    print(render('REDZED', colors=['white', 'green'], align='center'))
    print(f"\n - BoT STarTinG And OnLine on TarGet : {TarGeT} | BOT NAME : {acc_name}")
    print(" - BoT sTaTus > GooD | OnLinE ! (: ")
    
    await asyncio.gather(task1, task2)

@app.route('/')
def home():
    return jsonify({"status": "running", "message": "FF Emote API is Online"})

@app.route('/start', methods=['GET'])
def start_bot():
    uid = request.args.get('uid')
    token = request.args.get('token')
    region = request.args.get('region', 'ind')
    
    if not uid or not token:
        return jsonify({"error": "UID and Token are required"}), 400
    
    # Run Bot Logic in Background
    timestamp = int(time.time())
    # key, iv from xC4 are imported
    
    # Note: Running asyncio in Flask requires a separate thread or wrapper
    def run_async():
        asyncio.run(MaiiiinE(uid, token, timestamp, Key, Iv, region, "https://client.ind.freefiremobile.com"))
    
    Thread(target=run_async).start()
    return jsonify({"status": "success", "message": f"Bot started for UID {uid}"})

if __name__ == '__main__':
    # Render uses PORT environment variable
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
