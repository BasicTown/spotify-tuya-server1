from flask import Flask, jsonify
import spotipy
from spotipy.oauth2 import SpotifyOAuth
import requests
from colorthief import ColorThief
from io import BytesIO
import os

app = Flask(__name__)

CLIENT_ID = "784a062abd004cb5a7eb0e204163d6aa"
CLIENT_SECRET = "55cca063d015431d97b7ffee22b2e1e4"

sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
    client_id=CLIENT_ID,
    client_secret=CLIENT_SECRET,
    redirect_uri="https://spotify-tuya-server.onrender.com/callback",
    scope="user-read-playback-state"
))

@app.route("/color")
def get_color():
    current = sp.current_playback()

    if current and current['is_playing']:
        image_url = current['item']['album']['images'][0]['url']
        img = requests.get(image_url).content

        r, g, b = ColorThief(BytesIO(img)).get_color(quality=5)

        return jsonify({"r": r, "g": g, "b": b})

    return jsonify({"r": 255, "g": 255, "b": 255})

app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))