"""
Wake Word Detection
Simple keyword-based wake word detection
"""

import speech_recognition as sr
import sys
import json


class WakeWordDetector:
    def __init__(self, wake_word="hey pritam"):
        self.wake_word = wake_word.lower()
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()

    def listen_once(self):
        """Listen for one phrase"""
        try:
            with self.microphone as source:
                # Adjust for ambient noise
                self.recognizer.adjust_for_ambient_noise(source, duration=0.5)

                # Listen
                audio = self.recognizer.listen(source, timeout=5)

                # Recognize
                text = self.recognizer.recognize_google(
                    audio,
                    language="hi-IN"  # Hindi
                )

                return {"success": True, "text": text}
        except sr.WaitTimeoutError:
            return {"success": False, "error": "Timeout"}
        except sr.UnknownValueError:
            return {"success": False, "error": "Could not understand"}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def detect_wake_word(self, text):
        """Check if wake word is in text"""
        text_lower = text.lower()

        # Check for wake word variants
        wake_words = [
            "hey pritam",
            "pritam",
            "प्रितम",
            "हे प्रितम"
        ]

        for word in wake_words:
            if word in text_lower:
                return True

        return False

    def listen_for_wake_word(self, timeout=30):
        """Listen continuously for wake word"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source)

                while True:
                    try:
                        audio = self.recognizer.listen(source, timeout=timeout)
                        text = self.recognizer.recognize_google(audio, language="hi-IN")

                        if self.detect_wake_word(text):
                            return {"success": True, "detected": True, "text": text}
                    except sr.WaitTimeoutError:
                        continue
                    except sr.UnknownValueError:
                        continue
        except Exception as e:
            return {"success": False, "error": str(e)}


if __name__ == "__main__":
    detector = WakeWordDetector()

    if len(sys.argv) > 1:
        command = sys.argv[1]

        if command == "listen":
            result = detector.listen_once()
        elif command == "detect":
            text = sys.argv[2]
            detected = detector.detect_wake_word(text)
            result = {"success": True, "detected": detected}
        elif command == "wait":
            result = detector.listen_for_wake_word()
        else:
            result = {"success": False, "error": "Unknown command"}

        print(json.dumps(result))
