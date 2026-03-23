from gtts import gTTS
from pygame import mixer


def main():
    tts = gTTS('Aman is a cool monkey')
    tts.save('output.mp3')
    mixer.init()
    mixer.music.load('output.mp3')
    mixer.music.play()

if __name__ == "__main__":
    main()
