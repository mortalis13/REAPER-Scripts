# Exports predefined regions on a range of tracks
# The export area is defined by a starting beat, length in seconds and track

class Sample():
  def __init__(self, beat, name, length=1.0):
    self.beat = beat
    self.name = name
    self.length = length


CURRENT_PROJECT = 0
RENDER_ACTION = 41824

# Track number -> list of samples (bar number, export name, optional length in seconds)
EXPORT_MAP = {
  1: [Sample(3, 'a1')],
  2: [Sample(4, 'b1')],
  3: [
    Sample(5, 'c1'),
    Sample(6, 'c2'),
  ]
}


def count_markers():
  result, _, _, _ = RPR_CountProjectMarkers(CURRENT_PROJECT, 0, 0)
  return result

def delete_marker(marker_id):
  is_region = True
  RPR_DeleteProjectMarker(CURRENT_PROJECT, marker_id, is_region)

def beats_to_time(beat):
  result_time, _, _, _ = RPR_TimeMap2_beatsToTime(CURRENT_PROJECT, 0, beat - 1)
  return result_time

def add_marker(start_time, end_time, name):
  # Add selection and marked region
  is_set_action = True
  is_loop = False
  allow_auto_seek = False
  RPR_GetSet_LoopTimeRange(is_set_action, is_loop, start_time, end_time, allow_auto_seek)
  
  is_region = True
  want_index = -1
  RPR_AddProjectMarker(CURRENT_PROJECT, is_region, start_time, end_time, name, want_index)

def set_render_region(track, region_id):
  flag = 1
  RPR_SetRegionRenderMatrix(CURRENT_PROJECT, region_id, track, flag)

def render_regions():
  # Render by regions with region names as output files
  config_render_matrix = 8
  is_set_action = True
  
  RPR_GetSetProjectInfo(CURRENT_PROJECT, 'RENDER_SETTINGS', config_render_matrix, is_set_action)
  RPR_GetSetProjectInfo_String(CURRENT_PROJECT, 'RENDER_PATTERN', '$region', is_set_action)
  
  RPR_Main_OnCommand(RENDER_ACTION, 0)


def run():
  # Correction
  left_edge = -0.003
  
  # Remove all marked regions
  for i in range(count_markers()):
    delete_marker(i + 1)

  region_id = 0
  
  for track_number in EXPORT_MAP:
    RPR_SoloAllTracks(0)
    
    track = RPR_GetTrack(CURRENT_PROJECT, track_number - 1)
    solo_in_place = 2
    RPR_SetMediaTrackInfo_Value(track, "I_SOLO", solo_in_place)
    
    samples = EXPORT_MAP[track_number]
    for sample in samples:
      start_time = beats_to_time(sample.beat)
      start_time += left_edge
      end_time = start_time + sample.length
      
      add_marker(start_time, end_time, sample.name)
      
      region_id += 1
      set_render_region(track, region_id)
    
  RPR_SoloAllTracks(0)
  render_regions()


run()
