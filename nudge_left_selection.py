# Expands left bound of a selection by a small value

left_edge = -0.01  # seconds

def get_range_bounds():
  is_set = False
  is_loop = False
  allow_auto_seek = False
  _, _, start_time, end_time, _ = RPR_GetSet_LoopTimeRange(is_set, is_loop, 0, 0, allow_auto_seek)
  return start_time, end_time

def set_range(start, end):
  is_set = True
  is_loop = False
  allow_auto_seek = False
  RPR_GetSet_LoopTimeRange(is_set, is_loop, start, end, allow_auto_seek)

start, end = get_range_bounds()
set_range(start + left_edge, end)
