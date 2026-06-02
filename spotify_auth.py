import os
import spotipy
from spotipy.oauth2 import SpotifyOAuth

print("Starting authentication...")

# Spotify API Authentication

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(
       
# This safely pulls the keys out of VS Code's background memory
        client_id = os.getenv("SPOTIFY_CLIENT_ID"),
        client_secret = os.getenv("SPOTIFY_CLIENT_SECRET"),
        redirect_uri="http://127.0.0.1:8888/callback",
        scope="user-read-recently-played",
        open_browser=True
    )
)

