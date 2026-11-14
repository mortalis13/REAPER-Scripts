# Exclusive solo next or previous track

UNSOLO_ALL_TRACKS_ACTION = 40340
NEXT_TRACK_ACTION = 40285
PREVIOUS_TRACK_ACTION = 40286
SOLO_TRACKS_ACTION = 40728

def solo_track(is_next):
  RPR_PreventUIRefresh(1)
  RPR_Main_OnCommand(UNSOLO_ALL_TRACKS_ACTION, 0)
  if is_next:
    RPR_Main_OnCommand(NEXT_TRACK_ACTION, 0)
  else:
    RPR_Main_OnCommand(PREVIOUS_TRACK_ACTION, 0)
  RPR_Main_OnCommand(SOLO_TRACKS_ACTION, 0)
  RPR_PreventUIRefresh(-1)

solo_track(is_next=True)
