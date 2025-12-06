import speech_recognition as sr
import time
import clicking_setup

r = sr.Recognizer()

WAKE_WORD = "charlie"


typing_mode = False
typing_buffer = []     # stores typed chunks



def listen():
    with sr.Microphone() as source:
        print("Listening...")
        audio = r.listen(source)
    try:
        text = r.recognize_google(audio).lower()
        print("You said:", text)
        return text
    except:
        print("Sorry i couldn't understand you. Can you say that again Please?")
        return ""


# --- COMMAND HANDLER ---
def handle_command(cmd):

    global typing_mode, typing_buffer

    if "oblong" in cmd:
        typing_mode = False
        print("Typing mode OFF.")
        return

    if typing_mode:
        if "delete" in cmd:
            if typing_buffer:
                chunk = typing_buffer.pop()  # remove last chunk
                clicking_setup.delete(chunk)
                print("Deleted:", chunk)
            else:
                print("Nothing to delete.")
        else:
            # treat whole command as a typing chunk
            typing_buffer.append(cmd)
            clicking_setup.typer(cmd)
            print("Typed:", cmd)
        return


    if "start typing" in cmd or "begin typing" in cmd or "enter typing mode" in cmd:
        typing_mode = True
        typing_buffer = []
        print("Typing mode ON.")
        return



    if "open" in cmd and "app" in cmd:
        # e.g. "open app chrome"
        parts = cmd.split("app")
        if len(parts) > 1:
            app_name = parts[1].strip()
            clicking_setup.app_opener(app_name)
            print("Opening app:", app_name)
            return

    if cmd.startswith("open ") and "app" not in cmd and "browser" not in cmd:
        app_name = cmd.replace("open", "").strip()
        clicking_setup.app_opener(app_name)
        print("Opening app:", app_name)
        return

    if "bravo" in cmd:
        clicking_setup.easter_egg()
        return



    if "search for" in cmd:
        term = cmd.split("search for",1)[1].strip()
        clicking_setup.browse_search(term)
        print("Searching:", term)
        return

    if "search" in cmd:
        term = cmd.split("search",1)[1].strip()
        clicking_setup.browse_search(term)
        print("Searching:", term)
        return

    if "enter" in cmd:
        clicking_setup.enter()
        print("Entering")
        return

    if "save" in cmd:
        clicking_setup.save()
        print("Saved")
        return

    if "scroll down" in cmd or "scroll lower" in cmd:
        clicking_setup.scroll_down()
        return

    if "scroll up" in cmd or "scroll higher" in cmd:
        clicking_setup.scroll_up()
        return


    if "close the window" in cmd or "close window" in cmd or "close this" in cmd:
        clicking_setup.close_window()
        return



    if "tab" in cmd and "back" not in cmd and "reverse " not in cmd:
        # find number
        words = cmd.split()
        for w in words:
            if w.isdigit():#need to test if the speech recognition uses the numbers as number or words
                clicking_setup.tab(int(w))
                print("Tabbing", w, "times")
                return

        clicking_setup.tab(1)
        print("Tabbing once")
        return



    if ("back tab" in cmd) or ("reverse tab" in cmd):
        words = cmd.split()
        for w in words:
            if w.isdigit():
                clicking_setup.back_tab(int(w))
                print("Back tab", w, "times")
                return

        clicking_setup.back_tab(1)
        print("Back tab once")
        return




print("Say 'charlie' to activate.")

while True:
    heard = listen()

    if WAKE_WORD in heard:
        print("Wake word detected. Awaiting command...")
        cmd = listen()
        handle_command(cmd)
