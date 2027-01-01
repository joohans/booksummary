import sys;sys.path.insert(0,'scripts')
from shift_schedule import *
V=sys.argv[1];PL='PLrZ4eky3zPhJkKccHEIMN2bQPNPzFPzxT'
yt=build("youtube","v3",credentials=Credentials.from_authorized_user_file("secrets/credentials.json"))
if not yt.playlistItems().list(part="id",playlistId=PL,videoId=V).execute()["items"]:
    yt.playlistItems().insert(part="snippet",body={"snippet":{"playlistId":PL,"resourceId":{"kind":"youtube#video","videoId":V}}}).execute()
print('playlist',len(yt.playlistItems().list(part="id",playlistId=PL,videoId=V).execute()["items"]))
v=yt.videos().list(part="snippet,status,contentDetails,processingDetails",id=V).execute()["items"][0]
print(v["snippet"]["title"],len(v["snippet"].get("tags",[])),v["status"],v["contentDetails"]["duration"],v["processingDetails"]["processingStatus"],v["snippet"]["thumbnails"].keys())
