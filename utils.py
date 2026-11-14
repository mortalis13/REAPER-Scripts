RPR_ShowMessageBox(msg, title, 0)

RPR_ClearConsole()
RPR_ShowConsoleMsg(msg)

move_to_next_measure_action_id = 41040
RPR_Main_OnCommand(move_to_next_measure_action_id, 0)

proj = 0
RPR_CountTracks(proj)
