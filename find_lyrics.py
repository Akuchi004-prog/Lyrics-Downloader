import lyricsgenius as lg

# File for writing the lyrics
filename = "Lyrics.txt"
file = open(filename, "w+")

# Acquire access token to connect to genius api
genius = lg.Genius(
    'w6rXmBusbrR7__PCbHdqf7gdQbP8KRja8hqxOMBv0GUPSI-0ON5OBjXZXB8u-pU2',
    skip_non_songs=True,
    excluded_terms=["(Remix)", "(Live)"],
    remove_section_headers=False,
    timeout=15
)

# User input
artist_name = input("Enter name of Artist: ")
song_title = input("Enter song title: ")

# Search for the song
song = genius.search_song(song_title, artist_name)

if song:
    file.write(song.lyrics)
    file.close()
    print(f"Lyrics for '{song_title}' by {artist_name} saved to {filename}")
else:
    print(f"Could not find lyrics for '{song_title}' by {artist_name}")