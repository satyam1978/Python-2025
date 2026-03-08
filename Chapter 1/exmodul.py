import pyttsx3
engine = pyttsx3.init()

# In this program i use pyttsx3 module to convert text to speech. It is a text-to-speech conversion library in Python. It works offline and is compatible with both Python 2 and 3. You can install it using pip by running the command: "pip install pyttsx3". Make sure you have the latest version of pyttsx3 installed, which is 9.0.1 or higher, to ensure compatibility with your system.


engine.say("Twinkle, twinkle, little star, How I wonder what you are! Up above the world so high, Like a diamond in the sky. When the blazing sun is gone, When he nothing shines upon, Then you show your little light, Twinkle, twinkle, all the night. Then the traveler in the dark, Thanks you for your tiny spark, He could not see which way to go, If you did not twinkle so. In the dark blue sky you keep, And often through my curtains peep, For you never shut your eye, Till the sun is in the sky. 'Tis your bright and tiny spark, Lights the traveler in the dark, Though I know not what you are, Twinkle, twinkle, little star.")
engine.runAndWait()