""" Design a sequential playback queue simulator for Vibralchemy. 
Implement native `.append()`, `.pop()`, and `.insert(0, track)` methods 
to dynamically manipulate the track list in real time, 
printing the memory state to the console.
"""
# List of tracks
playlist = ['528 Miracle Tone', '432 Pure Harmony', '396 Dissolve Fears', '417 Cellular Renewal', '741 Intuitive Awakening']
print(playlist)

def add_track_to_end(playlist, track):
    """ Add a new track to the end of the queue.
    
    Args:
        playlist (list): The list to append the track to.
        track (str): The track to add to the end of the playlist.
    
    Returns:
        list[str]: The playlist with the track added to the end.
    """
    playlist.append(track)
    return playlist
# print(playlist)

def insert_priority_track(playlist, track):
    """ Insert a priority track directly at the beginning (index 0), shifting all the others to the right on 
    the Heap.
    
    Args:
        playlist (list): The list to insert the track to.
        track (str): The track to insert at the beggining of the playlist.
    
    Returns:
        list[str]: The playlist with the track inserted at the beggining. 
    """ 
    playlist.insert(0, track)
    return playlist
# print(playlist)

def remove_last_track(playlist):
    """ Simulate that the player finished playing a track and removes it from the queue.
    
    Args:
        playlist (list): The list to remove the track to.
        track (str): The track to remove at the end of the playlist.
    
    Returns:
        list[str]: The playlist with the track removed at the end.
    """
    playlist.pop()
    return playlist
# print(playlist)

def log_memory_state(playlist, action_label):
    """ Prints the memory state to the console.
    Args:
        playlist (list): The list of tracks to audit.
        action_label (str): Action tag indicating the operation executed on the list.
    Returns:
        None: An int representing the unique identification number in memory of the list.

    """
    if action_label == 'initial_state' or action_label == 'after_append_track_end' or action_label == 'after_priority_insert' or action_label == 'after_pop_track':
        print(f'Playlist id: {id(playlist)}')
# print(playlist)

def run_playback_simulation():
    """ Before starting to mutate the queue, and after running each method (.append, .insert, pop), 
    print both the updated contents of the list and its id(), verify that the elements inside the list change,
    grow, and shrink, while the id() number stays identical from start to finish. That physically proves that 
    Python mutates the slots in-place on the Heap without creating a new list each time. 
    
    Returns:
        None: Prints the original list and its Id in memory and then, the list updated and Id at each step 
        of the playback queue.
    """
    log_memory_state(playlist, 'initial_state')
    add_track_to_end(playlist, '480 Cognitive Clarity')
    print(f'Playlist after add track to end. {playlist}')
    log_memory_state(playlist, 'after_append_track_end')
    insert_priority_track(playlist, '444 Master Key Realignment')
    print(f'Playlist after insert track to start. {playlist}')
    log_memory_state(playlist, 'after_priority_insert')
    remove_last_track(playlist)
    print(f'Playlist after remove track to end. {playlist}')
    log_memory_state(playlist, 'after_pop_track')

run_playback_simulation()

""" Output:
['528 Miracle Tone', '432 Pure Harmony', '396 Dissolve Fears', '417 Cellular Renewal', '741 Intuitive Awakening']
Playlist id: 140362995279168
Playlist after add track to end. ['528 Miracle Tone', '432 Pure Harmony', '396 Dissolve Fears', '417 Cellular Renewal', '741 Intuitive Awakening', '480 Cognitive Clarity']
Playlist id: 140362995279168
Playlist after insert track to start. ['444 Master Key Realignment', '528 Miracle Tone', '432 Pure Harmony', '396 Dissolve Fears', '417 Cellular Renewal', '741 Intuitive Awakening', '480 Cognitive Clarity']
Playlist id: 140362995279168
Playlist after remove track to end. ['444 Master Key Realignment', '528 Miracle Tone', '432 Pure Harmony', '396 Dissolve Fears', '417 Cellular Renewal', '741 Intuitive Awakening']
Playlist id: 140362995279168
"""
