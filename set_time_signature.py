# Sets time signature for 1 measure and restores the current signature in the next measure

CURRENT_PROJECT = 0
MOVE_TO_NEXT_MEASURE_ACTION = 41040

def run():
  # Enter signature for 1 measure ('34' for '3/4')
  retval, _, _, _, result_csv, _ = RPR_GetUserInputs('Time Signature', 1, 'XY for X/Y', '44', 3)
  if not retval:
    return
  
  new_sig_num = result_csv[0]
  new_sig_den = result_csv[1]
  
  cursor_time = RPR_GetCursorPosition()
  _, _, timesig_num, timesig_den, _ = RPR_TimeMap_GetTimeSigAtTime(0, cursor_time, 0, 0, 0)
  
  linear_tempo = False
  
  RPR_SetTempoTimeSigMarker(CURRENT_PROJECT, -1, cursor_time, -1, -1, -1, new_sig_num, new_sig_den, linear_tempo)
  
  RPR_Main_OnCommand(MOVE_TO_NEXT_MEASURE_ACTION, 0)

  cursor_time = RPR_GetCursorPosition()
  RPR_SetTempoTimeSigMarker(CURRENT_PROJECT, -1, cursor_time, -1, -1, -1, timesig_num, timesig_den, linear_tempo)
  
  RPR_UpdateTimeline()


run()
