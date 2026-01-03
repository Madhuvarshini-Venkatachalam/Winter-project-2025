import pygame
import pygame.midi
import mido
import time

def play_midi_fallback(midi_path):
    print(f"Playing (fallback mode, no SoundFont): {midi_path}")

    # Init pygame MIDI
    pygame.midi.init()
    player = pygame.midi.Output(0)
    player.set_instrument(0)   # Acoustic Grand Piano

    # Load MIDI file
    midi = mido.MidiFile(midi_path)

    # Playback loop
    start_time = time.time()

    for msg in midi.play():  # mido handles timing
        if msg.type == "note_on":
            player.note_on(msg.note, msg.velocity)
        elif msg.type == "note_off":
            player.note_off(msg.note, msg.velocity)

    # Cleanup
    player.close()
    pygame.midi.quit()


if __name__ == "__main__":
    # Example MIDI file
    play_midi_fallback("test.mid")
