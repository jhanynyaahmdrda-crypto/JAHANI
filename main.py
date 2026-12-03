import os, json, random

from kivy.app import App
from kivy.metrics import dp
from kivy.core.window import Window
from kivy.core.text import LabelBase
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.graphics import Color, RoundedRectangle

# ---------- تنظیمات ----------

Window.clearcolor = (.035, .035, .045, 1)
GOLD = (.95, .72, .25, 1)
DARK = (.07, .07, .09, 1)
WHITE = (1, 1, 1, 1)
GREEN = (.2, .75, .4, 1)
BLUE = (.15, .4, .75, 1)
ORANGE = (.95, .42, .15, 1)
PURPLE = (.45, .25, .7, 1)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

FONT = "Roboto"
FONT_CANDIDATES = [
    os.path.join(BASE_DIR, "Vazirmatn-Regular.ttf"),
    os.path.join(BASE_DIR, "fonts", "Vazirmatn-Regular.ttf"),
    "/system/fonts/NotoNaskhArabic-Regular.ttf",
    "/system/fonts/NotoSansArabic-Regular.ttf",
    "/system/fonts/DroidNaskh-Regular.ttf",
    "/system/fonts/DroidSansArabic.ttf",
]

for _path in FONT_CANDIDATES:
    if os.path.isfile(_path):
        try:
            LabelBase.register(name="Vazir", fn_regular=_path)
            FONT = "Vazir"
            break
        except Exception as e:
            print(e)

try:
    import arabic_reshaper
    from bidi.algorithm import get_display

    def fa(t):
        return get_display(arabic_reshaper.reshape(str(t)))
except Exception:
    def fa(t):
        return str(t)

# ---------- تلفظ انگلیسی ----------

tts = None
tts_ready = False
tts_listener = None

try:
    from jnius import autoclass, PythonJavaClass, java_method

    Activity = autoclass("org.kivy.android.PythonActivity")
    TTS = autoclass("android.speech.tts.TextToSpeech")
    Locale = autoclass("java.util.Locale")
    HashMap = autoclass("java.util.HashMap")

    class VoiceListener(PythonJavaClass):
        __javainterfaces__ = ["android/speech/tts/TextToSpeech$OnInitListener"]
        __javacontext__ = "app"

        @java_method("(I)V")
        def onInit(self, status):
            global tts_ready
            if status == 0:
                tts.setLanguage(Locale.US)
                tts.setSpeechRate(.85)
                tts_ready = True

    def init_voice():
        global tts, tts_listener
        tts_listener = VoiceListener()
        tts = TTS(Activity.mActivity, tts_listener)

    def speak(word):
        if tts is not None and tts_ready:
            tts.speak(str(word), TTS.QUEUE_FLUSH, HashMap())

except Exception as e:
    print("Voice error:", e)

    def init_voice():
        pass

    def speak(word):
        pass

# ---------- اطلاعات آموزشی ----------

ADULT_WORDS = [
    ("Hello", "سلام"), ("Goodbye", "خداحافظ"), ("Thank you", "متشکرم"),
    ("Please", "لطفاً"), ("Beautiful", "زیبا"), ("Friend", "دوست"),
    ("Family", "خانواده"), ("School", "مدرسه"), ("Computer", "رایانه"),
    ("Book", "کتاب"), ("Water", "آب"), ("Food", "غذا"),
    ("Happy", "خوشحال"), ("Important", "مهم"), ("Learn", "یاد گرفتن"),
    ("Work", "کار"), ("Time", "زمان"), ("Love", "عشق"),
    ("Travel", "سفر"), ("Future", "آینده")
]

GRAMMAR = [
    ("I am", "من هستم"), ("You are", "تو هستی"), ("He is", "او هست"),
    ("She is", "او هست"), ("We are", "ما هستیم"), ("They are", "آن‌ها هستند"),
    ("I have", "من دارم"), ("I like", "من دوست دارم"),
    ("I want", "من می‌خواهم"), ("I can", "من می‌توانم")
]

CONVERSATIONS = [
    ("Hello!", "سلام!"), ("How are you?", "حالت چطور است؟"),
    ("I am fine.", "من خوبم."), ("What is your name?", "اسمت چیست؟"),
    ("My name is Ahmad.", "اسم من احمد است."),
    ("Where are you from?", "اهل کجا هستی؟"),
    ("I am from Iran.", "من اهل ایران هستم."),
    ("Nice to meet you.", "از آشنایی با تو خوشحالم.")
]

ALPHABET = [
    ("A", "اِی", "Apple"), ("B", "بی", "Ball"), ("C", "سی", "Cat"),
    ("D", "دی", "Dog"), ("E", "ای", "Egg"), ("F", "اِف", "Fish"),
    ("G", "جی", "Girl"), ("H", "اِیچ", "House"), ("I", "آی", "Ice"),
    ("J", "جِی", "Juice"), ("K", "کِی", "King"), ("L", "اِل", "Lion"),
    ("M", "اِم", "Moon"), ("N", "اِن", "Nose"), ("O", "اُو", "Orange"),
    ("P", "پی", "Pen"), ("Q", "کیو", "Queen"), ("R", "آر", "Red"),
    ("S", "اِس", "Sun"), ("T", "تی", "Tree"), ("U", "یو", "Umbrella"),
    ("V", "وی", "Van"), ("W", "دابلیو", "Water"), ("X", "اِکس", "X-ray"),
    ("Y", "وای", "Yellow"), ("Z", "زِد", "Zoo")
]

COLORS = [
    ("Red", "قرمز"), ("Blue", "آبی"), ("Green", "سبز"),
    ("Yellow", "زرد"), ("Black", "مشکی"), ("White", "سفید"),
    ("Orange", "نارنجی"), ("Pink", "صورتی"), ("Purple", "بنفش"),
    ("Brown", "قهوه‌ای")
]

NUMBERS = [
    ("One", "یک"), ("Two", "دو"), ("Three", "سه"), ("Four", "چهار"),
    ("Five", "پنج"), ("Six", "شش"), ("Seven", "هفت"),
    ("Eight", "هشت"), ("Nine", "نه"), ("Ten", "ده")
]

ANIMALS = [
    ("Cat", "گربه"), ("Dog", "سگ"), ("Lion", "شیر"), ("Tiger", "ببر"),
    ("Elephant", "فیل"), ("Bird", "پرنده"), ("Fish", "ماهی"),
    ("Horse", "اسب"), ("Rabbit", "خرگوش"), ("Monkey", "میمون")
]

ADULT_QUIZ = [
    ("معنی Hello چیست؟", ["سلام", "خداحافظ", "ممنون"], 0),
    ("معنی Book چیست؟", ["مدرسه", "کتاب", "خانه"], 1),
    ("معنی Water چیست؟", ["آب", "غذا", "زمان"], 0),
    ("معنی Beautiful چیست؟", ["بزرگ", "زیبا", "کوچک"], 1),
    ("معنی Friend چیست؟", ["دوست", "دشمن", "معلم"], 0),
    ("کدام گزینه یعنی من هستم؟", ["You are", "I am", "He is"], 1),
    ("معنی Computer چیست؟", ["تلفن", "رایانه", "تلویزیون"], 1),
    ("معنی Happy چیست؟", ["ناراحت", "خسته", "خوشحال"], 2),
    ("کدام گزینه یعنی متشکرم؟", ["Thank you", "Goodbye", "Please"], 0),
    ("معنی Future چیست؟", ["گذشته", "آینده", "امروز"], 1)
]

KIDS_QUIZ = [
    ("معنی Cat چیست؟", ["گربه", "سگ", "شیر"], 0),
    ("معنی Red چیست؟", ["آبی", "قرمز", "سبز"], 1),
    ("عدد One یعنی چند؟", ["دو", "سه", "یک"], 2),
    ("معنی Dog چیست؟", ["سگ", "ماهی", "اسب"], 0),
    ("حرف اول Apple چیست؟", ["B", "A", "C"], 1),
    ("معنی Blue چیست؟", ["زرد", "سبز", "آبی"], 2),
    ("معنی Fish چیست؟", ["پرنده", "ماهی", "گربه"], 1),
    ("عدد Five یعنی چند؟", ["پنج", "چهار", "شش"], 0),
    ("معنی Lion چیست؟", ["شیر", "ببر", "فیل"], 0),
    ("حرف آخر Zoo چیست؟", ["A", "Z", "O"], 2)
]

# ---------- سطح‌ها و مدال‌ها ----------

LEVELS = [(0, "مبتدی"), (50, "تازه‌کار"), (120, "زبان‌آموز"),
          (220, "پیشرفته"), (350, "حرفه‌ای")]

MEDALS = {
    "first": ("اولین آزمون", "اولین آزمون را تمام کردی"),
    "five": ("پنج پاسخ درست", "در یک آزمون ۵ پاسخ درست دادی"),
    "perfect": ("قهرمان آزمون", "همه سؤال‌ها را درست جواب دادی"),
    "points": ("صد امتیازی", "۱۰۰ امتیاز کسب کردی"),
    "adult": ("استاد بزرگسالان", "آزمون بزرگسالان را کامل زدی"),
    "kids": ("قهرمان کودکان", "آزمون کودکان را کامل زدی")
}

# ---------- برنامه اصلی ----------


class JahaniApp(App):

    def build(self):
        self.title = "JAHANI"
        self.page = BoxLayout(orientation="vertical")
        self.progress = self.load_progress()
        init_voice()
        self.show_home()
        return self.page

    def progress_file(self):
        return os.path.join(self.user_data_dir, "jahani_progress.json")

    def load_progress(self):
        data = {"adult": 0, "kids": 0, "points": 0, "medals": [], "quizzes": 0}
        try:
            path = self.progress_file()
            if os.path.exists(path):
                with open(path, "r") as f:
                    old = json.load(f)
                for k in data:
                    if k in old:
                        data[k] = old[k]
        except Exception as e:
            print(e)
        return data

    def save_progress(self):
        try:
            with open(self.progress_file(), "w") as f:
                json.dump(self.progress, f)
        except Exception as e:
            print(e)

    def award(self, key):
        if key not in self.progress["medals"]:
            self.progress["medals"].append(key)
            return True
        return False

    def add_points(self, amount):
        self.progress["points"] += amount
        self.save_progress()

    def get_level(self):
        level = LEVELS[0][1]
        next_level = None
        for i, (points, name) in enumerate(LEVELS):
            if self.progress["points"] >= points:
                level = name
                if i + 1 < len(LEVELS):
                    next_level = LEVELS[i + 1][0]
                else:
                    next_level = None
        return level, next_level

    # ---------- ابزارهای صفحه ----------

    def clear(self):
        self.page.clear_widgets()

    def label(self, text, size=18, color=WHITE, height=48):
        lbl = Label(text=fa(text), font_name=FONT, font_size=dp(size),
                    color=color, size_hint_y=None, height=dp(height),
                    halign="center", valign="middle")
        lbl.bind(width=lambda o, w: setattr(o, "text_size", (w, None)))
        return lbl

    def button(self, text, callback, color=GOLD, height=52, text_color=DARK):
        b = Button(text=fa(text), font_name=FONT, font_size=dp(16),
                   color=text_color, background_normal="",
                   background_down="", background_color=(0, 0, 0, 0),
                   size_hint_y=None, height=dp(height))
        with b.canvas.before:
            Color(*color)
            b.bg = RoundedRectangle(pos=b.pos, size=b.size, radius=[dp(14)])
        b.bind(pos=lambda o, v: setattr(o.bg, "pos", v))
        b.bind(size=lambda o, v: setattr(o.bg, "size", v))
        b.bind(on_release=lambda o: callback())
        return b

    def make_page(self, title, back=True):
        self.clear()
        header = BoxLayout(size_hint_y=None, height=dp(58),
                           padding=dp(8), spacing=dp(8))
        if back:
            header.add_widget(self.button("بازگشت", self.show_home, GOLD, 44))
        header.add_widget(self.label(title, 21, GOLD, 44))
        self.page.add_widget(header)
        scroll = ScrollView()
        self.body = BoxLayout(orientation="vertical", size_hint_y=None,
                              padding=[dp(14), dp(8)], spacing=dp(10))
        self.body.bind(minimum_height=self.body.setter("height"))
        scroll.add_widget(self.body)
        self.page.add_widget(scroll)

    def add_text(self, text, size=18, color=WHITE, height=55):
        self.body.add_widget(self.label(text, size, color, height))

    def add_button(self, text, callback, color=GOLD, text_color=DARK):
        self.body.add_widget(self.button(text, callback, color, 54, text_color))

    def add_card(self, title, description, color=GOLD):
        self.add_text(title, 20, color, 45)
        self.add_text(description, 15, WHITE, 45)
        self.add_button("شنیدن تلفظ", lambda w=title: speak(w), BLUE, WHITE)

    # ---------- صفحه اصلی ----------

    def show_home(self):
        self.make_page("JAHANI", False)
        self.add_text("J A H A N I", 30, GOLD, 75)
        self.add_text("یادگیری زبان انگلیسی از صفر", 18, WHITE)
        self.add_text("به دنیای یادگیری خوش آمدید", 15, GOLD)
        self.add_button("آموزش بزرگسالان", lambda: self.show_menu("adult"), BLUE, WHITE)
        self.add_button("آموزش کودکان", lambda: self.show_menu("kids"), ORANGE, WHITE)
        self.add_button("پروفایل و مدال‌ها", self.show_profile, PURPLE, WHITE)
        self.add_button("پشتیبانی", self.show_support, GOLD)

    # ---------- پروفایل ----------

    def show_profile(self):
        self.make_page("پروفایل من")
        points = self.progress["points"]
        level, next_level = self.get_level()
        self.add_text("امتیاز کل", 20, GOLD)
        self.add_text(str(points), 32, GREEN, 65)
        self.add_text("سطح فعلی: " + level, 22, GOLD)
        if next_level is not None:
            self.add_text("تا سطح بعدی " + str(next_level - points) + " امتیاز مانده", 16)
        else:
            self.add_text("به بالاترین سطح رسیدی!", 18, GREEN)
        self.add_text("آزمون‌های انجام‌شده: " + str(self.progress["quizzes"]), 16)
        self.add_text("مدال‌های من", 23, GOLD, 60)
        medals = self.progress["medals"]
        if not medals:
            self.add_text("هنوز مدالی نگرفته‌ای!", 17, ORANGE)
        for key in medals:
            if key in MEDALS:
                name, desc = MEDALS[key]
                self.add_text(name, 19, GOLD)
                self.add_text(desc, 14, WHITE)
        self.add_text("مدال‌های قفل‌شده", 20, GOLD)
        for key, item in MEDALS.items():
            if key not in medals:
                self.add_text("قفل: " + item[0], 15, WHITE)

    # ---------- پشتیبانی ----------

    def show_support(self):
        box = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(12))
        box.add_widget(self.label("ارتباط با پشتیبانی", 20, GOLD, 50))
        box.add_widget(self.label("09367727397", 20, WHITE, 50))
        close = Button(text=fa("بستن"), font_name=FONT,
                       size_hint_y=None, height=dp(45))
        box.add_widget(close)
        popup = Popup(title="JAHANI", content=box, size_hint=(.85, .35))
        close.bind(on_release=popup.dismiss)
        popup.open()

    # ---------- منوها ----------

    def show_menu(self, kind):
        self.kind = kind
        self.make_page("آموزش بزرگسالان" if kind == "adult" else "آموزش کودکان")
        if kind == "adult":
            self.add_text("یادگیری زبان انگلیسی", 21, GOLD)
            self.add_button("لغات انگلیسی", self.show_words, BLUE, WHITE)
            self.add_button("گرامر ساده", self.show_grammar, PURPLE, WHITE)
            self.add_button("مکالمه روزمره", self.show_conversations, GREEN, DARK)
            self.add_button("آزمون بزرگسالان", lambda: self.start_quiz("adult"), ORANGE, WHITE)
        else:
            self.add_text("بازی و یادگیری انگلیسی", 21, GOLD)
            self.add_button("حروف انگلیسی", lambda: self.show_kids_list("alphabet"), BLUE, WHITE)
            self.add_button("رنگ‌ها", lambda: self.show_kids_list("colors"), ORANGE, WHITE)
            self.add_button("اعداد", lambda: self.show_kids_list("numbers"), GREEN, DARK)
            self.add_button("حیوانات", lambda: self.show_kids_list("animals"), PURPLE, WHITE)
            self.add_button("آزمون کودکان", lambda: self.start_quiz("kids"), GOLD, DARK)
        self.add_text("بهترین امتیاز: " + str(self.progress[kind]), 16, GOLD)

    # ---------- آموزش بزرگسالان ----------

    def show_words(self):
        self.make_page("لغات انگلیسی")
        for en, fa_text in ADULT_WORDS:
            self.add_card(en, fa_text)

    def show_grammar(self):
        self.make_page("گرامر انگلیسی")
        for en, fa_text in GRAMMAR:
            self.add_card(en, fa_text, BLUE)
        self.add_text("مثال:", 20, GOLD)
        self.add_text("I am a student.", 19)
        self.add_text("من یک دانش‌آموز هستم.", 17, GREEN)

    def show_conversations(self):
        self.make_page("مکالمه روزمره")
        for en, fa_text in CONVERSATIONS:
            self.add_card(en, fa_text, GREEN)

    # ---------- آموزش کودکان ----------

    def show_kids_list(self, kind):
        self.make_page("آموزش کودکان")
        if kind == "alphabet":
            for letter, pronunciation, example in ALPHABET:
                self.add_card(letter, "تلفظ: " + pronunciation + " | مثال: " + example)
        else:
            data = {"colors": COLORS, "numbers": NUMBERS, "animals": ANIMALS}
            color = {"colors": ORANGE, "numbers": GREEN, "animals": PURPLE}[kind]
            for en, fa_text in data[kind]:
                self.add_card(en, fa_text, color)

    # ---------- آزمون ----------

    def start_quiz(self, kind):
        self.quiz_kind = kind
        bank = ADULT_QUIZ if kind == "adult" else KIDS_QUIZ
        self.questions = random.sample(bank, len(bank))
        self.question_index = 0
        self.score = 0
        self.show_question()

    def show_question(self):
        if self.question_index >= len(self.questions):
            self.finish_quiz()
            return
        self.make_page("آزمون انگلیسی")
        question, options, correct = self.questions[self.question_index]
        self.add_text(f"سؤال {self.question_index + 1} از {len(self.questions)}", 15, GOLD)
        self.add_text(question, 20, WHITE, 75)
        self.add_text("امتیاز این آزمون: " + str(self.score * 10), 15, GREEN)
        color = BLUE if self.quiz_kind == "adult" else ORANGE
        for i, option in enumerate(options):
            self.add_button(option, lambda n=i: self.answer_question(n), color, WHITE)

    def answer_question(self, selected):
        question, options, correct = self.questions[self.question_index]
        self.make_page("نتیجه پاسخ")
        if selected == correct:
            self.score += 1
            self.add_points(10)
            self.add_text("آفرین! پاسخ درست بود.", 20, GREEN)
            self.add_text("+۱۰ امتیاز گرفتی!", 19, GOLD)
        else:
            self.add_text("پاسخ درست نبود.", 20, ORANGE)
            self.add_text("پاسخ صحیح: " + options[correct], 18, GOLD)
        self.add_text("پاسخ‌های درست: " + str(self.score), 17, GOLD)
        self.add_text("امتیاز کل: " + str(self.progress["points"]), 17, GREEN)
        self.question_index += 1
        self.add_button("سؤال بعدی", self.show_question, GOLD)

    def finish_quiz(self):
        self.make_page("پایان آزمون")
        total = len(self.questions)
        self.progress["quizzes"] += 1
        new = []

        if self.progress["quizzes"] == 1 and self.award("first"):
            new.append("first")
        if self.score >= 5 and self.award("five"):
            new.append("five")
        if self.score == total:
            self.add_points(20)
            for key in ["perfect", self.quiz_kind]:
                if self.award(key):
                    new.append(key)

        if self.progress["points"] >= 100 and self.award("points"):
            new.append("points")

        self.progress[self.quiz_kind] = max(
            self.progress[self.quiz_kind], self.score
        )
        self.save_progress()

        self.add_text("آزمون به پایان رسید!", 23, GOLD, 65)
        self.add_text(f"امتیاز شما: {self.score} از {total}", 21, GREEN, 60)

        if self.score == total:
            self.add_text("عالی بود! همه پاسخ‌ها درست بود.", 17, GREEN)
            self.add_text("۲۰ امتیاز جایزه گرفتی!", 18, GOLD)
        elif self.score >= total // 2:
            self.add_text("خوب بود! به تمرین ادامه بده.", 17, GOLD)
        else:
            self.add_text("نیاز به تمرین بیشتری داری.", 17, ORANGE)

        if new:
            self.add_text("مدال جدید گرفتی!", 22, GOLD)
            for key in new:
                self.add_text(MEDALS[key][0], 18, GREEN)

        level, next_level = self.get_level()
        self.add_text("سطح فعلی: " + level, 19, GOLD)
        self.add_text("مجموع امتیاز: " + str(self.progress["points"]), 18, GREEN)
        self.add_button("مشاهده پروفایل و مدال‌ها", self.show_profile, PURPLE, WHITE)
        self.add_button("تکرار آزمون", lambda: self.start_quiz(self.quiz_kind), BLUE, WHITE)
        self.add_button("بازگشت به منو", lambda: self.show_menu(self.quiz_kind), GOLD)

    def on_stop(self):
        try:
            if tts is not None:
                tts.stop()
                tts.shutdown()
        except Exception:
            pass


if __name__ == "__main__":
    JahaniApp().run()
      
