import random

CURRENT_PROJECT = 0

def set_random_tempo(min_bpm, max_bpm):
  cursor_time = RPR_GetCursorPosition()
  _, _, _, _, tempo = RPR_TimeMap_GetTimeSigAtTime(CURRENT_PROJECT, cursor_time, 0, 0, 0)

  # Change BPM at least 10 points up or down from the current
  bpm = tempo
  while abs(tempo - bpm) < 10:
    bpm = random.randint(min_bpm, max_bpm)

  RPR_SetCurrentBPM(CURRENT_PROJECT, bpm, True)

set_random_tempo(140, 190)
