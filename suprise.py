
"""
A Little Lavender Birthday Surprise
-----------------------------------
Install:
    pip install pillow pygame python-vlc

Folder arrangement:
    PICTURE OF US/
        Suprise.py
        photos/
            photos/
                1.jpg
                2.jpg
                ...
        videos/
            our_video.mp4
        music/
            song.mp3
            happy_birthday.mp3

Run:
    python Suprise.py
"""

import tkinter as tk
from tkinter import messagebox
from pathlib import Path
import math

import vlc

try:
    from PIL import Image, ImageTk
except ImportError:
    Image = ImageTk = None

try:
    import pygame
except ImportError:
    pygame = None


# --------------------------- SETTINGS ---------------------------------

GIRLFRIEND_NAME = "My Babiiii"
YOUR_NAME = "Your Love"

BASE_DIR = Path(__file__).resolve().parent

PHOTO_DIR = BASE_DIR / "photos" / "photos"

MUSIC_DIR = BASE_DIR / "music"
SONG_FILE = MUSIC_DIR / "song.mp3"
HAPPY_BIRTHDAY_FILE = MUSIC_DIR / "happy_birthday.mp3"

VIDEO_DIR = BASE_DIR / "videos"
VIDEO_FILE = VIDEO_DIR / "our_video.mp4"


LETTER = f"""My babiiii,

babiiii kooo, first of all, sorry poo kung ngayon lang po ako nakapag-reply sa ginawa mo. I know na pinag-effortan mo talaga yun and it probably took you a lot of time para matapos lahat. Hindi naman po sa hindi ko siya na-appreciate, gusto ko lang din po talaga na basahin nang maayos lahat and isipin kung ano po yung magandang I reply ko sa'yo. Ayoko rin naman na basta ko lang replyan yung ginawa mo po sakin eh. I wanted you to know na nabasa ko lahat and I really appreciate every single part of it. And of course may ginagawa po akong surprise blehhh.
Honestly, hindi ko po alam kung saan ako magsisimula kasi ang dami kong gustong sabihin. Sobrang na appreciate ko po lahat ng yun at hindi ko din po sya ni expect talaga. habang binabasa ko po lahat, naiyak talaga ako:( especially knowing na pinag effortan mo talaga sya at grabe yung time na binuhos mo para lang po magawa yun. Like as in babii hindi ko po inexpect na gagawan mo ako ng ganun:( thankyouuuuusooomuchhhhh babyyy koooo and seeing our memories written in every chapter made me realize kung gaano na talaga kalayo yung narating natin. Parang kailan lang nung nagsimula us mag-usap, tapos ngayon grabe dami na nating memories na pwede balikan. Thank you so much, My love. I hope you know na super special nya sa’kin kase first time ko po maka receive ng ganito and I promise na I'll keep this forever.
Dun sa first parts, naalala ko tuloy kung paano tayo nagsimula🙈 like imagine super random nang pagkakilala natin na hindi natin ni expect na magiging ganito tayo sa Isa't isa. Ang kyutt lang natin Lalo na yung mga random na kwentuhan natin, kulitan, calls, and all those little things na naging part na ng everyday life natin. Hindi ko rin naman ni expect na yung nakilala ko lang sa online ay magiging girlfriend ko pala hehehe🙈 Ang funny lang isipin na dati mag kalaro lang tayo, tapos ngayon ughhh ughhhh na charrrr BWHHAHAAHHAHAHAHAHAHAHAHAHAHAHAHAHSHSHAHAHAHAHAHAHAHAHAHAHA.
Katulad nga po ng sinabi mo nung October 2025, kung kailan nagsimula ang lahat. Then November 3, nung nagsimula akong manligaw sayo. Parang dati lang sobrang kinakabahan ako na umamin sayo and now walang hiya na HAHAHAHAHAHAHAHHAHAHAHAHAHAHAHAHAHAH. Thank you for giving me a chance babiii para iparamdam ko sayo yung love ko and pakita yung effort na kaya kong ibigay, maybe it's not perfect and maraming flaws but still thankyouuuuu for that babyyy. And of course, January 17, 2026. Our first meeting babyy and the day na naging tayo hehehe🙈 Hinding hindi ko makakalimutan yung araw nayan hehehe. Kase nmn diba Imagine, after all those conversations and video calls, finally nakita na natin yung isa't isa in person hehehehe and ur so kyuttt talagaa ba soo soo soo sooo prettyyyy ng baby ko🙈🙈🙈 like Iba talaga yung feeling na kasama kita sa personal kesa sa screen lang kita nakikita. I'm reallyyyy reallyyyy happyyyy na nangyari 'yon and I'm happy na ikaw yung kasama ko sa first experience ko dun heheheh.
And about nmn po nung December 6, Your always welcome my loveee. It's your special day and deserve mo po na maranasan yun you don't need to thank me for that babyy kase you deserve that hmm? actually kulang pa nga po yan eh, malayo ako and yun lang kaya kong gawin I'm sorryyyy, my lovee. Pag nandito kana I'll double the effort babyyy hehehehe. I promise na I will make your birthday feel a little special hehe.
Dun nmn po sa part about LDR yeahh super hirap nga po ng situation natin sometimes. Well kasee hindi naman po talaga madali na malayo tayo sa Isa't Isa. There are times na gusto din po kitang makita or mayakap:( pero yung nga po wala tayong magawa:( kase we're so far:( kaya let's wait nlng po hanggang magkita tayo hehe. Malapit na babyyy hehe makakapag kwentuhan na tayo nang magkasama hehe, makakapag kulitan at…. HAHAHAHAHAHAHAHAHAHAHAHAHAHAHAHHAHAAHHAHA kaya let's wait nlng po muna babyy ko hmm? mwuahhhhh
And I won't lie din baby, may times din po na napapagod din po ako. Katulad po nung sayo pag may misunderstandings tayo or kapag hindi natin agad maintindihan yung isa't isa o minsan nmn po kahit simpleng bagay lang pero lumalaki nga po dahil hindi natin napagu-usapan nang ayos. May times din nga po na nag sasabay mood swings natin at pareho tayong emotional, kaya ang ending mas lalong lumalala and sometimes, pride gets in the way din talaga kaya nahihirapan po tayo and lalo na Ikaw kaya I'm really sorry po babyyy ko:(
And opoo, babii koo. I'm sorry po if may times na parang nakakalimutan ko na partner kita:( I really didn't mean it babyy koo. I know po na hindi tayo mag kalaban sa problem na nararanasan natin na dapat po ay pareho natin syang ayusin na mag kasama:( pero yun nga po hindi ko po napipigilan minsan kaya I'm really sorryy babyy ko:( I'm doing it nmn po pero Minsan po ay yun nga po nakakalimutan ko po at nauuna na yung reaction ko:( I'll try harder po na intindihin ka baby. Para po hindi na us mag ka misunderstanding at hindi po tayo mahirapan pareho. I will understand you more babyy and I want to be the best partner po for you babyy. And wag Ikaw nag alala babyy hmm? hindi po tayo dadating sa point na mas pipiliin natin yung problema kesa satin hmm? siguro may part lang po na po mahihirapan po ako o Ikaw pero we well still choose each other hmm? kase I'll do that babyy lagi po kitang pipiliin hmm? Iloveeeyouuuuuuuuusooooomuchhhhhhh poooo babyyyyyy kooo.
I'm sorryyy rin po sa mga times na hindi po ako nagiging okay na girlfriend sa'yo:( I'm sorryyy po kase may mga pagkakataong hindi po kita naiintindihan agad:( na mas na uuna yung pagiging emotional ko:( at kung minsan po ay may mga nasasabi ako at nagagawa na nakakasakit sa'yo:( I know po na may mga bagay din akong kailangan baguhin sa sarili ko. Hindi po ako mangangako na magiging perfect ako after this, pero I really want to improve, babyy. Gusto kon pong mas matuto kung paano Ikaw intindihin, paano mas makinig sa'yo, and paano iparamdam sa'yo na importante din yung feelings mo po. Ayoko na pong ikaw lang yung laging nag-aadjust or nag-e-effort para maging okay tayo. I want you to feel na may girlfriend ka din po na willing gawin yung mga bagay na ginagawa mo para sa akin. I will double the effort babyy hmm?
And babyy Ikaw din po hmm? I hope you know po na pwede po ikaw na mag sabi sakin hmm? sabihin mo lang po sakin kung may bagay pa po Ikaw na hindi nagugustuhan sakin or may bagay na nasasaktan ka hmm? wag mo pong sarilihin lahat hmm? I want to know ur side din hmm? kahit minsan po ay mahirap sabihin but still try it hmm?. Mas okay po na pag-usapan natin kaysa hinahayaan lang natin na ganun ganun lang yung prob hmm? We both have things to learn, and I hope we don't get tired of learning them together.
Thankyouuuu rin po kasi kahit hindi ako madaling intindihin minsan, r still here and you still trying to understand me. Thankyouuuu for ur patience, sa reassurance, sa efforts, and sa lahat ng little things na ginagawa mo po sakin. Baka hindi ko po nasasabi, pero I see everything hmm? And I reallyyy reallyyy appreciate you more than you think babyyy. And I hope na nararamdaman mo po na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal na mahal poooo kita babiii kooo.
About naman sa po sa pag punta mo dito sa december, I really hope na matuloy po yung plano natin butt I guess tuloy na tuloy na tuloy na sya babyyyy heheheheh. Super excitedddd na po akong makita ikaww and makasama ikaw ulit hehehehe. Gustong gusto ko na po ulit na mayakap Ikaw yung matagal nmn this time hehe. Tas I want na mag picture ulit tayo nang marami na marami na marami hehehehehe habang nag kukulitan o nag kwkwnetuhan hehehe, and just enjoy each other's company🙈🙈🙈 Kahit wala tayong masyadong gawin, okay lang sa akin hehehe. Basta Ikaw po kasama ko, I'm happy na. Hindi naman po important na bongga yung dates natin or gumastos tayo nang malaki. Gusto ko lang po ay magkaroon tayo ng time na magkasama na hehehe.
And if ever man na hindi matuloy, pepe feel ko tuloy na yan sya HAHHAHAHAHAHAHAA. Pero I hope na magkaroon pa po tayo ng maraming chances na magkita pa heheheh. Yung part na hindi na natin need magbilang ng days or maghintay nang matagal para lang mayakap ang isa't isa hehehhe.
I also want you to know na gustong gustonggg gustooo ko na Ikaw yung makasama ko sa future🙈🙈🙈 Gusto kong makita kang maabot yung mga pangarap mo and be there para suportahan Ikaw hehehe. Gusto kong maging proud sa'yo sa lahat ng achievements mo, kahit yung mga simpleng bagay na para sa'yo maliit lang pero alam kong pinag-effortan mo po. Kapag nahihirapan ka naman, gusto kong ako yung taong pwede mong Sandakan at tawagin hehehe. I want to see you grow and become the person you want to be. And habang ginagawa mo 'yon, sana pareho rin tayong naggo-grow and natututo kung paano maging better para sa sarili natin and for each other.
Hindi ko alam kung ano mangyayari sa future natin, and I know na marami pa potayong pagdadaanan katulad ng sinabi mo. Hindi din po naman na sa lahat ng araw magiging masaya and hindi rin naman mawawala lahat ng problems natin just because mahal natin ang isa't isa. Pero gusto kong malaman mo po na seryoso ako sa atin. Hindi kita tinitingnan as someone na makakasama ko lang for a short time. like legit babyyy I want you until the end babyy gusto ko Ikaw lang hanggang dulo babyy ayaw kona po sa iba. Gusto ko pang mas makilala ka nang mas mabuti, malaman yung mga bagay na hindi ko pa alam tungkol sa'yo, like yung pag nakasama na kita sa personal hehe and of to experience more things with you. Gusto kong malaman at makita lahat ng versions mo, yung hindi mo pinipigilan sarili mo na ipakita yun kase ur comfy na ilbas yun. I just want you forever babyyy.
I want us to experience more birthdays, more monthsaries, more anniversaries, and more simple days together babyy. Gusto ko yung kahit ordinary day lang, may memories pa rin tayong nabubuo hehhe. Gusto kong dumating yung time na hindi na natin kailangang magpaalam after a few hours of being together. Yung pwede na tayong magkita without worrying too much about the distance. I know hindi pa natin alam kung kailan mangyayari 'yon, pero sana dumating din tayo sa point na 'yon hehehehe.
And babiii koo, thankyouuuuuu for making me feel loved. Thankyouuuuuu for being part of my life and for giving me memories na hinding hindi ko makakalimutan. Thankyouuuuuu for staying, for trying, and for choosing me kahit may times na hindi madali. I hope you also know na I'm so happyyy na nakilala kita at Ikaw yung girlfriend ko ngayon. I'm sooo soooo grateful babyyyy. I'm thankful din na I got to experience this kind of love with you. Maybe hindi Ikaw yung first ko, but babyy I promise na you will be my last and I really want to take care of what we have.
Happy 10th monthsary, my babiiii kooo! Sorryyyy po ulit dahil na late sya hehe. Naisip ko po kase na since late na sya and may balak din nmn po akong gawin sayo so isabay ko nlng din po sya para at least may effort din po yung pag reply ko sa ginawa mo hehe. Ten months na tayo, and mag e-eleven na hehe I'm really really happy na umabot tayo ng ganito katagal. Ang dami na nating pinagdaanan in just ten months, and I know marami pa tayong mae-experience together. I'm proud of us kasi kahit may times na hindi tayo okay, nandito pa rin tayo and we're still trying. Sana marami pa po tayong monthsaries and anniversaries na ice-celebrate hehehehe. I hope na balang araw, mababalikan natin lahat ng 'to and matatawa na lang tayo sa mga times na sobrang miss na miss natin ang isa't isa at calls lang muna ang way para magkita us.
If I could go back din to the day we first met, I would still want to meet you too, babyyy. I would still want to get to know you, spend time with you, and court you again. Hindi ko man alam kung ano pa yung mga mangyayari sa atin, pero I hope po na sa mga susunod na chapters ng buhay natin, kasama pa rin natin ang isa't isa at hindi mag bago kung anong meron satin ngayon.
I don't need us to have a perfect relationship, my lovee. Gusto ko lang yung pareho tayong masaya, comfortable, and safe with each other. Yung kaya nating sabihin kung ano man yung nararamdaman natin without being afraid na hindi tayo maiintindihan. I know I failed you many times sa ganun and I'm still trying to fix it pero I want us na pumunta na sagnun part kase hindi ko din po kaya na nakikita Ikaw na ganun:( I'm sorryyyyy babyyy kooo. Yung kahit may problems po tayo, hindi natin nakakalimutang mahal natin ang isa't isa. I want us to keep choosing each other, not just when things are easy, but also when things get difficult.
Thankyouuuuuu ulit sa ginawa mo, babiii. Hindi ko man kayang pantayan yung haba ng ginawa mo, and maybe the effort din and thankyouuuuuuuu sooooooomuchhhhh babyy kooo. I hope na kahit through this message, maiparamdam ko kung gaano ko siya na-appreciate and kung gaano kita kamahal. You made me feel special through those twelve pages, and I hope I made you feel special through this message too. kahit late kona po na replyan heheh sorryyyyy babyyyy.
Ten months down, and marami pa sana tayong months and years na pagsasamahan. More memories, more pictures, more dates, more hugs, more kisses, more kwentuhan, and more chances to be with each other. Sana hindi tayo magsawang piliin ang isa't isa.
Iloveeeeeeeyouuuuuuusooooomuchhhhhhh, my babiiii. I'm reallyyyy happyyyy na ikaw yung minamahal ko, ikaw yung kasama ko ngayon. Here's to more chapters of us. Happyyyyy 10th monthsary ulit, my loveee! I'm sorryyyyy po ulit kase na late po reply ko babyyyyy hehehehhe iloveeeeeeeeeeyouuuuuuuuuusoooooooomuchhhhhhh pooooo 😚 😚 😚 😚 😚 😚 😚 😚

Always yours,
{"babyyy koo"}
"""


BIRTHDAY_MESSAGE = """
happy 18th birthdayyyy, babiiii!! finally, 18 ka naaa! yieeeee legal age na sya another year added to your life and another chapter to look forward to. i hope you enjoy your special day and make the most out of it because you genuinely deserve all the happiness and good things life has to offer. i hope today makes you feel extra special and reminds you how much you are loved and appreciated by the people around you.

honestly, wala na rin po ako masyadong masabi pa since halos lahat naman ng gusto kong sabihin sa'yo ay nasabi ko na sa unang message ko, but i still want to greet you properly and remind you of a few things. i'm really wishing you nothing but the best in life. sana mas marami pang blessings, opportunities, achievements, and beautiful experiences ang dumating sa'yo. i hope you get to experience the things you've always wanted, achieve the goals you've been working hard for, and reach the dreams you've been quietly praying for.

as you enter this new chapter of your life, i hope you continue to grow and become the person you aspire to be. i know that life won't always be easy, and there will be times when things don't go according to your plans, but i hope you never lose the courage to keep trying. always remember na hindi mo kailangang madaliin ang lahat. take your time, enjoy the process, learn from your experiences, and don't be too hard on yourself whenever things get difficult. you're allowed to make mistakes, learn, and start again. what matters is that you keep moving forward at your own pace.

i also hope that you never forget to take care of yourself. don't forget to give yourself enough time to rest, appreciate your little achievements, and celebrate even the smallest progress that you make. sana palagi mong piliin ang sarili mo whenever you need to, and never settle for less than what you deserve. i hope you'll always be surrounded by genuine people who will support you, understand you, appreciate you, and celebrate your wins just as much as you do.

thank you for being you, and i hope you know how special you are in your own ways. i may have already said a lot of things in my first message, but that doesn't mean i have nothing more to wish for you. i still have so many good things i want life to give you, and i genuinely hope that one day, you'll look back at this chapter of your life and feel proud of everything you've overcome and accomplished.

once again, happyyy hapyyyyy 18th birthday, babiiii kooo!! welcome to another chapter of your life! i hope this year treats you kindly and gives you countless reasons to smile. enjoy your day, make wonderful memories, and celebrate yourself because today is all about you. wishing you more birthdays to celebrate, more dreams to achieve, and more beautiful moments to experience. always remember that you deserve all the good things coming your way. have the happiest 18th birthday!!
"""


# --------------------------- COLORS -----------------------------------

BG = "#F7F0FF"
LAVENDER = "#DCC6F5"
DEEP = "#7952A3"
DARK = "#4C3565"
PINK = "#F4DDF1"
WHITE = "#FFFCFF"
MUTED = "#8C78A2"


class BirthdayApp:

    def __init__(self, root):
        self.root = root
        self.root.title("A Little Surprise For you Babyyy 💜")
        self.root.geometry("980x700")
        self.root.minsize(780, 600)
        self.root.configure(bg=BG)

        self.current_frame = None
        self.photo_files = []
        self.photo_index = 0
        self.current_photo = None
        self.drag_x = None
        self.audio_ready = False
        self.video_after_id = None

        if pygame:
            try:
                pygame.mixer.init()
                self.audio_ready = True
            except Exception:
                self.audio_ready = False

        self.root.protocol("WM_DELETE_WINDOW", self.close_app)
        self.show_home()

    # --------------------------- GENERAL --------------------------------

    def close_app(self):
        self.stop_audio()
        self.root.destroy()

    def clear(self):
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg=BG)
        self.current_frame.pack(fill="both", expand=True)

    def heading(self, parent, title, subtitle=""):
        tk.Label(
            parent,
            text=title,
            bg=BG,
            fg=DARK,
            font=("Georgia", 27, "bold")
        ).pack(pady=(22, 5))

        if subtitle:
            tk.Label(
                parent,
                text=subtitle,
                bg=BG,
                fg=MUTED,
                font=("Segoe UI", 11)
            ).pack(pady=(0, 14))

    def button(self, parent, text, command, width=28):
        return tk.Button(
            parent,
            text=text,
            command=command,
            width=width,
            bg=DEEP,
            fg="white",
            activebackground="#68418F",
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 11, "bold"),
            padx=14,
            pady=11
        )

    def back_button(self, parent):
        tk.Button(
            parent,
            text="← Back to Main Menu",
            command=self.back_to_home,
            bg=BG,
            fg=DEEP,
            activebackground=LAVENDER,
            relief="flat",
            bd=0,
            cursor="hand2",
            font=("Segoe UI", 10, "bold"),
            padx=12,
            pady=7
        ).place(x=18, y=12)

    def back_to_home(self):
        self.stop_audio()
        self.show_home()

    # --------------------------- AUDIO / VIDEO STOP ---------------------

    def stop_audio(self):
        if self.audio_ready:
            try:
                pygame.mixer.music.stop()
                pygame.mixer.stop()
            except Exception:
                pass

        self.stop_video()

    def stop_video(self):
        # Cancel the scheduled video start if the user leaves the page
        # before the video has started.
        if self.video_after_id is not None:
            try:
                self.root.after_cancel(self.video_after_id)
            except Exception:
                pass

            self.video_after_id = None

        if hasattr(self, "video_player"):
            try:
                self.video_player.stop()
                self.video_player.release()
            except Exception:
                pass

            del self.video_player

        if hasattr(self, "vlc_instance"):
            try:
                self.vlc_instance.release()
            except Exception:
                pass

            del self.vlc_instance

    # --------------------------- HOME ----------------------------------

    def show_home(self):
        self.stop_audio()
        self.clear()

        tk.Label(
            self.current_frame,
            text="✿  ♡  ✿",
            bg=BG,
            fg="#B18AD5",
            font=("Georgia", 25)
        ).pack(pady=(38, 8))

        tk.Label(
            self.current_frame,
            text="A Little Surprise For you Babyyy 💜",
            bg=BG,
            fg=DARK,
            font=("Georgia", 30, "bold")
        ).pack()

        tk.Label(
            self.current_frame,
            text=f"For {GIRLFRIEND_NAME}",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 12)
        ).pack(pady=(8, 20))

        card = tk.Frame(
            self.current_frame,
            bg=WHITE,
            padx=42,
            pady=30,
            highlightbackground=LAVENDER,
            highlightthickness=2
        )
        card.pack(pady=8)

        self.button(
            card, "💌  1. Letter", self.show_letter, 32
        ).pack(pady=8)

        self.button(
            card, "🎞️  2. Our Photo Memories", self.show_slideshow, 32
        ).pack(pady=8)

        self.button(
            card, "🎂  3. Your 18th Birthday Message", self.show_birthday, 32
        ).pack(pady=8)

        self.button(
            card, "💐  4. A Bouquet for You", self.show_bouquet, 32
        ).pack(pady=8)

        self.button(
            card, "🕯️  5. Make a Birthday Wish", self.show_cake, 32
        ).pack(pady=8)

        self.button(
            card, "🎬  6. Special Video", self.show_video, 32
        ).pack(pady=8)

        tk.Label(
            self.current_frame,
            text="made with lots of love ♡",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10, "italic")
        ).pack(pady=18)

    # --------------------------- LETTER --------------------------------

    def show_letter(self):
        self.clear()

        self.heading(
            self.current_frame,
            "A Letter For You ♡"
        )

        outer = tk.Frame(
            self.current_frame,
            bg=WHITE,
            padx=22,
            pady=18,
            highlightbackground=LAVENDER,
            highlightthickness=1
        )
        outer.pack(
            fill="both",
            expand=True,
            padx=45,
            pady=8
        )

        text = tk.Text(
            outer,
            wrap="word",
            bg=WHITE,
            fg=DARK,
            font=("Segoe UI", 11),
            relief="flat",
            padx=12,
            pady=8,
            spacing1=3,
            spacing3=7
        )

        scroll = tk.Scrollbar(
            outer,
            command=text.yview
        )

        text.configure(yscrollcommand=scroll.set)

        scroll.pack(side="right", fill="y")
        text.pack(side="left", fill="both", expand=True)

        text.insert("1.0", LETTER)
        text.configure(state="disabled")

        self.back_button(self.current_frame)

    # --------------------------- SLIDESHOW -----------------------------

    def show_slideshow(self):
        self.clear()

        self.heading(
            self.current_frame,
            "Our Little Memories 🎞️",
            "Use the arrows, or drag the photo left and right to change pictures."
        )

        if PHOTO_DIR.exists():
            self.photo_files = sorted(
                [
                    p for p in PHOTO_DIR.iterdir()
                    if p.is_file()
                    and p.name.lower() in (
                        "1.jpg", "2.jpg", "3.jpg", "4.jpg",
                        "5.jpg", "6.jpg", "7.jpg", "8.jpg",
                        "9.gif", "10.jpg", "11.jpg", "12.jpg",
                        "13.jpg", "14.jpg", "15.jpg", "16.jpg",
                        "17.jpg", "18.jpg", "19.jpg", "20.jpg",
                        "21.jpg", "22.jpg", "23.jpg", "24.jpg",
                        "25.jpg", "26.jpg", "27.jpg", "28.jpg",
                        "29.jpg", "30.jpg", "31.jpg", "32.jpg",
                        "33.jpg"
                    )
                ],
                key=lambda p: int(p.stem)
            )
        else:
            self.photo_files = []

        self.photo_index = 0
        self.current_photo = None

        self.photo_area = tk.Frame(
            self.current_frame,
            bg=WHITE,
            highlightbackground=LAVENDER,
            highlightthickness=2
        )
        self.photo_area.pack(
            fill="both",
            expand=True,
            padx=90,
            pady=8
        )

        self.photo_label = tk.Label(
            self.photo_area,
            bg=WHITE,
            fg=MUTED,
            font=("Segoe UI", 12)
        )
        self.photo_label.pack(
            fill="both",
            expand=True,
            padx=12,
            pady=12
        )

        self.photo_label.bind(
            "<ButtonPress-1>",
            self.drag_start
        )
        self.photo_label.bind(
            "<ButtonRelease-1>",
            self.drag_end
        )

        controls = tk.Frame(
            self.current_frame,
            bg=BG
        )
        controls.pack(pady=8)

        self.button(
            controls,
            "❮ Previous",
            self.previous_photo,
            13
        ).pack(side="left", padx=6)

        self.button(
            controls,
            "Next ❯",
            self.next_photo,
            13
        ).pack(side="left", padx=6)

        audio_controls = tk.Frame(
            self.current_frame,
            bg=BG
        )
        audio_controls.pack()

        self.button(
            audio_controls,
            "♫ Play / Pause Song",
            self.toggle_song,
            22
        ).pack(side="left", padx=6)

        self.button(
            audio_controls,
            "■ Stop Song",
            self.stop_audio,
            13
        ).pack(side="left", padx=6)

        self.photo_counter = tk.Label(
            self.current_frame,
            text="",
            bg=BG,
            fg=MUTED,
            font=("Segoe UI", 10)
        )
        self.photo_counter.pack(pady=4)
        
        if self.audio_ready and SONG_FILE.exists():
            try:
                pygame.mixer.music.load(str(SONG_FILE))
                pygame.mixer.music.play(-1)
            except Exception as exc:
                messagebox.showerror("Audio Error", str(exc))

        if Image is None:
            self.photo_label.config(
                text="Pillow is not installed.\nOpen Terminal and run: pip install pillow"
            )
            self.photo_counter.config(
                text="Photo viewer unavailable"
            )

        elif not self.photo_files:
            self.photo_label.config(
                text=(
                    "No photos found yet 💜\n\n"
                    f"Please add your pictures to:\n{PHOTO_DIR}\n\n"
                    "Supported files: .jpg, .jpeg, .png, .gif, .webp"
                )
            )
            self.photo_counter.config(
                text="0 photos"
            )

        else:
            self.load_photo()

        self.back_button(self.current_frame)

    def drag_start(self, event):
        self.drag_x = event.x

    def drag_end(self, event):
        if self.drag_x is None:
            return

        delta = event.x - self.drag_x
        self.drag_x = None

        if delta < -35:
            self.next_photo()

        elif delta > 35:
            self.previous_photo()

    def load_photo(self):
        if not self.photo_files or Image is None:
            return

        path = self.photo_files[self.photo_index]

        try:
            with Image.open(path) as source:
                img = source.copy()
                img.thumbnail(
                    (650, 390),
                    Image.Resampling.LANCZOS
                )

            self.current_photo = ImageTk.PhotoImage(img)

            self.photo_label.config(
                image=self.current_photo,
                text=""
            )

            self.photo_counter.config(
                text=f"♡  {self.photo_index + 1} / {len(self.photo_files)}  ♡"
            )

        except Exception as exc:
            self.photo_label.config(
                image="",
                text=f"Couldn't open {path.name}\n{exc}"
            )
            self.current_photo = None

    def next_photo(self):
        if self.photo_files:
            self.photo_index = (
                self.photo_index + 1
            ) % len(self.photo_files)

            self.load_photo()

    def previous_photo(self):
        if self.photo_files:
            self.photo_index = (
                self.photo_index - 1
            ) % len(self.photo_files)

            self.load_photo()

    # --------------------------- AUDIO ---------------------------------

    def toggle_song(self):
        if not self.audio_ready:
            messagebox.showwarning(
                "Audio setup",
                "Pygame is not ready. Install it using:\npip install pygame"
            )
            return

        if not SONG_FILE.exists():
            messagebox.showinfo(
                "Add your song",
                f"Put your song here:\n{SONG_FILE}"
            )
            return

        try:
            if pygame.mixer.music.get_busy():
                pygame.mixer.music.pause()

            else:
                if pygame.mixer.music.get_pos() >= 0:
                    pygame.mixer.music.unpause()

                else:
                    pygame.mixer.music.load(str(SONG_FILE))
                    pygame.mixer.music.play(-1)

        except Exception as exc:
            messagebox.showerror(
                "Audio error",
                str(exc)
            )

    # --------------------------- BIRTHDAY ------------------------------

    def show_birthday(self):
        self.clear()

        self.heading(
            self.current_frame,
            "Happy 18th Birthday! 🎂",
            "A message just for you, my love."
        )

        card = tk.Frame(
            self.current_frame,
            bg=WHITE,
            padx=22,
            pady=18,
            highlightbackground=LAVENDER,
            highlightthickness=1
        )
        card.pack(
            fill="both",
            expand=True,
            padx=55,
            pady=8
        )

        msg = tk.Text(
            card,
            wrap="word",
            bg=WHITE,
            fg=DARK,
            font=("Segoe UI", 11),
            relief="flat",
            padx=12,
            pady=8,
            spacing1=3,
            spacing3=7
        )

        scroll = tk.Scrollbar(
            card,
            command=msg.yview
        )

        msg.configure(yscrollcommand=scroll.set)

        scroll.pack(side="right", fill="y")
        msg.pack(side="left", fill="both", expand=True)

        msg.insert("1.0", BIRTHDAY_MESSAGE)
        msg.configure(state="disabled")

        self.back_button(self.current_frame)

    # --------------------------- BOUQUET -------------------------------

    def show_bouquet(self):
        self.clear()

        self.heading(
            self.current_frame,
            "A Bouquet For You 💜",
            "A little something to brighten your day and remind you how much I love you."
        )

        canvas = tk.Canvas(
            self.current_frame,
            bg=BG,
            highlightthickness=0
        )
        canvas.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=5
        )

        self.draw_bouquet(canvas)

        self.back_button(self.current_frame)

    def draw_bouquet(self, canvas):
        canvas.delete("all")
        canvas.update_idletasks()

        w = max(canvas.winfo_width(), 700)
        h = max(canvas.winfo_height(), 440)

        cx = w // 2
        base_y = int(h * 0.70)

        canvas.create_polygon(
            cx-115, base_y-65,
            cx+115, base_y-65,
            cx+65, base_y+100,
            cx-65, base_y+100,
            fill="#D9BDEB",
            outline="#A47AC5",
            width=3
        )

        canvas.create_polygon(
            cx-115, base_y-65,
            cx, base_y-15,
            cx+115, base_y-65,
            fill="#EAD9F7",
            outline="#A47AC5",
            width=2
        )

        canvas.create_text(
            cx,
            base_y+40,
            text="for you ♡",
            fill=DEEP,
            font=("Georgia", 16, "italic")
        )

        flower_centers = [
            (cx-135, base_y-205),
            (cx-70, base_y-255),
            (cx, base_y-285),
            (cx+75, base_y-250),
            (cx+140, base_y-200),
            (cx-45, base_y-170),
            (cx+55, base_y-175)
        ]

        for fx, fy in flower_centers:
            canvas.create_line(
                fx,
                fy+20,
                cx,
                base_y-40,
                fill="#6F9B75",
                width=5
            )

            canvas.create_oval(
                (fx+cx)//2-24,
                (fy+base_y)//2-45,
                (fx+cx)//2+12,
                (fy+base_y)//2-20,
                fill="#91B58F",
                outline=""
            )

        petal_colors = [
            "#B58AD8",
            "#C9A6E8",
            "#9C72C5",
            "#D5B8ED"
        ]

        for i, (fx, fy) in enumerate(flower_centers):
            color = petal_colors[i % len(petal_colors)]

            for angle in range(0, 360, 60):
                rad = math.radians(angle)

                px = fx + math.cos(rad) * 25
                py = fy + math.sin(rad) * 25

                canvas.create_oval(
                    px-19,
                    py-19,
                    px+19,
                    py+19,
                    fill=color,
                    outline="#9168B5",
                    width=1
                )

            canvas.create_oval(
                fx-13,
                fy-13,
                fx+13,
                fy+13,
                fill="#F7D98A",
                outline="#D6B35C"
            )

        hearts = [
            (cx-220, base_y-210),
            (cx+220, base_y-260),
            (cx-190, base_y-55),
            (cx+190, base_y-85)
        ]

        for hx, hy in hearts:
            canvas.create_text(
                hx,
                hy,
                text="♥",
                fill="#D98ABF",
                font=("Segoe UI", 36, "bold")
            )

            canvas.create_text(
                hx,
                hy+1,
                text="iloveyou",
                fill="white",
                font=("Segoe UI", 7, "bold")
            )

        canvas.create_text(
            cx,
            35,
            text="I picked these flowers just for you",
            fill=DARK,
            font=("Georgia", 17, "italic")
        )

        canvas.create_text(
            cx,
            h-18,
            text="♡  forever your biggest fan  ♡",
            fill=MUTED,
            font=("Segoe UI", 10, "italic")
        )

    # --------------------------- BIRTHDAY CAKE --------------------------

    def show_cake(self):
        self.clear()

        self.heading(
            self.current_frame,
            "A Cake Just For You! 🎂",
            "Close your eyes, make a wish, and tap the button when you're ready."
        )

        canvas = tk.Canvas(
            self.current_frame,
            bg=BG,
            highlightthickness=0,
            height=390
        )
        canvas.pack(
            fill="both",
            expand=True,
            padx=25,
            pady=5
        )

        self.cake_canvas = canvas
        self.candle_lit = True

        self.draw_cake()
        self.play_happy_birthday()

        self.wish_label = tk.Label(
            self.current_frame,
            text="Make a wish, my love! ♡",
            bg=BG,
            fg=DEEP,
            font=("Georgia", 15, "italic")
        )
        self.wish_label.pack(pady=(0, 8))

        self.button(
            self.current_frame,
            "✨ I made a wish! Blow the candle ✨",
            self.blow_candle,
            34
        ).pack(pady=5)

        self.back_button(self.current_frame)

    def play_happy_birthday(self):
        if not self.audio_ready:
            messagebox.showwarning(
                "Audio Setup",
                "Pygame is not ready. Install it using:\npip install pygame"
            )
            return

        if not HAPPY_BIRTHDAY_FILE.exists():
            messagebox.showinfo(
                "Happy Birthday Song Not Found",
                f"Please put your Happy Birthday song here:\n\n{HAPPY_BIRTHDAY_FILE}"
            )
            return

        try:
            pygame.mixer.music.stop()
            pygame.mixer.music.load(str(HAPPY_BIRTHDAY_FILE))
            pygame.mixer.music.play()

        except Exception as exc:
            messagebox.showerror(
                "Audio Error",
                str(exc)
            )

    def draw_cake(self):
        canvas = self.cake_canvas
        canvas.delete("all")
        canvas.update_idletasks()

        w = max(canvas.winfo_width(), 700)
        cx = w // 2

        canvas.create_oval(
            cx-205, 325,
            cx+205, 365,
            fill="#E8DDF0",
            outline=""
        )

        canvas.create_oval(
            cx-190, 300,
            cx+190, 345,
            fill="#D7B9EA",
            outline="#A47AC5",
            width=2
        )

        canvas.create_rectangle(
            cx-165, 185,
            cx+165, 310,
            fill="#EBC9DC",
            outline="#B985AE",
            width=3
        )

        canvas.create_rectangle(
            cx-165, 245,
            cx+165, 310,
            fill="#D9B4E8",
            outline=""
        )

        canvas.create_oval(
            cx-165, 155,
            cx+165, 220,
            fill="#FFF4FC",
            outline="#C99FCB",
            width=3
        )

        for dx, drop in [
            (-125, 34),
            (-65, 48),
            (0, 30),
            (70, 45),
            (130, 28)
        ]:
            canvas.create_oval(
                cx+dx-15,
                185,
                cx+dx+15,
                185+drop,
                fill="#FFF4FC",
                outline="#C99FCB",
                width=1
            )

        for dx, dy in [
            (-110, 265),
            (-45, 285),
            (35, 260),
            (105, 285)
        ]:
            canvas.create_text(
                cx+dx,
                dy,
                text="♥",
                fill="#A66BC2",
                font=("Segoe UI", 22, "bold")
            )

        canvas.create_text(
            cx,
            225,
            text="18",
            fill="#7952A3",
            font=("Georgia", 28, "bold")
        )

        canvas.create_rectangle(
            cx-12, 85,
            cx+12, 165,
            fill="#B99AE0",
            outline="#8057A7",
            width=2
        )

        for y in range(92, 160, 18):
            canvas.create_line(
                cx-10,
                y,
                cx+10,
                y+8,
                fill="#F9E8FF",
                width=3
            )

        canvas.create_line(
            cx,
            85,
            cx,
            72,
            fill="#55405F",
            width=3
        )

        if self.candle_lit:
            canvas.create_oval(
                cx-13, 42,
                cx+13, 75,
                fill="#FFC85C",
                outline="#E9A63C",
                width=2
            )

            canvas.create_oval(
                cx-6, 51,
                cx+6, 70,
                fill="#FFF3B0",
                outline=""
            )

        else:
            canvas.create_oval(
                cx-4, 68,
                cx+4, 76,
                fill="#A9A0AC",
                outline=""
            )

            canvas.create_text(
                cx+42,
                55,
                text="puff!",
                fill=MUTED,
                font=("Georgia", 13, "italic")
            )

        canvas.create_text(
            cx,
            25,
            text="Happy 18th Birthday, my babiiii!",
            fill=DARK,
            font=("Georgia", 18, "bold")
        )

        canvas.create_text(
            cx,
            380,
            text="♡ made with love, just for you ♡",
            fill=MUTED,
            font=("Segoe UI", 11, "italic")
        )

    def blow_candle(self):
        if self.candle_lit:
            self.candle_lit = False
            self.draw_cake()

            self.wish_label.config(
                text="I hope all your wishes come true. I love you! 💜"
            )

        else:
            self.wish_label.config(
                text="Your wish is already sent to the universe! ✨"
            )

    # --------------------------- VIDEO ---------------------------------

    def show_video(self):
        self.stop_audio()
        self.clear()

        self.heading(
            self.current_frame,
            "Our Special Video 🎬",
            "A little collection of memories just for you."
        )

        video_box = tk.Frame(
            self.current_frame,
            bg="black",
            width=760,
            height=430
        )
        video_box.pack(
            padx=30,
            pady=15
        )
        video_box.pack_propagate(False)

        self.video_label = tk.Label(
            video_box,
            text="",
            bg="black"
        )
        self.video_label.pack(
            expand=True,
            fill="both"
        )

        self.button(
            self.current_frame,
            "⏹ Stop Video",
            self.stop_video,
            25
        ).pack(pady=8)

        self.back_button(self.current_frame)

        self.video_after_id = self.root.after(
            500,
            self.play_video
        )

    def play_video(self):
        self.video_after_id = None

        if not VIDEO_FILE.exists():
            messagebox.showerror(
                "Video Not Found",
                f"Please place your video here:\n{VIDEO_FILE}"
            )
            return

        if not hasattr(self, "video_label"):
            return

        try:
            if not hasattr(self, "vlc_instance"):
                self.vlc_instance = vlc.Instance()

                if self.vlc_instance is None:
                    raise RuntimeError(
                        "VLC could not start. Please check your VLC installation."
                    )

                self.video_player = self.vlc_instance.media_player_new()

            media = self.vlc_instance.media_new(
                str(VIDEO_FILE)
            )

            self.video_player.set_media(media)

            self.video_label.update_idletasks()

            self.video_player.set_hwnd(
                self.video_label.winfo_id()
            )

            self.video_player.play()

        except Exception as exc:
            messagebox.showerror(
                "Video Error",
                str(exc)
            )


# --------------------------- RUN APP ----------------------------------

if __name__ == "__main__":
    root = tk.Tk()
    app = BirthdayApp(root)
    root.mainloop()
