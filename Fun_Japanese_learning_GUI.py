from pathlib import Path
import sys
from PIL import Image
import builtins

_original_open = builtins.open

def get_asset_path(filename: str) -> str:
    path = Path(filename)
    if path.is_absolute():
        return str(path)
    if hasattr(sys, "_MEIPASS"):
        return str(Path(sys._MEIPASS) / path)
    return str(Path(__file__).resolve().parent / path)

_original_image_open = Image.open

def _patched_image_open(fp, *args, **kwargs):
    if isinstance(fp, (str, Path)):
        fp = get_asset_path(str(fp))
    return _original_image_open(fp, *args, **kwargs)

Image.open = _patched_image_open

def _patched_open(file, mode="r", *args, **kwargs):
    if isinstance(file, (str, Path)) and "r" in mode and "w" not in mode and "a" not in mode and "+" not in mode:
        resolved = get_asset_path(str(file))
        if Path(resolved).exists():
            file = resolved
    return _original_open(file, mode, *args, **kwargs)

builtins.open = _patched_open

import Nihongo_Charater_Practice as ncp
import Kanji_Practice as kp
import Katakana_Practice as kap
import customtkinter as ctk
import Extra as ext

import Kanji as k
import json
import jaconv
import datetime as dt
import Character_Dictionary as CD


hiragana = Image.open("hiragana.png")
hiragana_d = Image.open("hiragana_d.png")
hiragana_image = ctk.CTkImage(size = (500,698), light_image=hiragana, dark_image=hiragana_d)

katakana = Image.open("katakana.png")
katakana_d = Image.open("katakana_d.png")
katakana_image = ctk.CTkImage(size = (500,698), light_image=katakana, dark_image=katakana_d)


with open("kradfile-3.6.2.json", "r", encoding="utf-8") as f:
    data = json.load(f)

RADICAL_DB = data["kanji"]

sample = RADICAL_DB.get("語")

letter_list = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 
            'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']



window = ctk.CTk()
window.title("Japanese Character Learning")
window.geometry("810x600")
ctk.set_appearance_mode("Light")

def switchk():
    if ext.mode == "D":
        ctk.set_appearance_mode("Dark")
        ext.mode = "D"
    else:
        ctk.set_appearance_mode("Light")
        ext.mode = "L"

switchk()



cream = ("#F6FFFA","#DFDFDF")
dcream = ("#C2C4C3","#C8CCCA")
linen = ("#E6E6DB","#313144")
dlinen = ("#CECEBB","#1F1F2C")
ddlinen = ("#838372","#15151E")
grey = ("#A0BBB2","#748376")
pink = ("#DA7D91","#C1529A")
brown = ("#8b4c41", "#241d2b")
dgrey = ("#507065","#506953")
dbrown = ("#69362d","#151019")
dpink = ("#D05A73","#8C3664")
bpink = ("#EFAAB9","#B7659D")
ddpink = ("#A14055","#712946")
special__circumstance =( "#DA7D91","#B7659D")

hira_l = None
kana_l = None
kanji_l = None
start_l = None
target_l = None
one = None
two = None
three =  None
four = None
k_target_l = None
k_one = None
k_two = None
k_three = None
k_four = None
target_lt =None
feedback_t = None
feedback_label_t = None
romaji = None
entry_key = None
feedback_label = None
feedback = None
chest_pic = None
ghost_pic = None
k_target_lt = None
k_romaji = None
k_entry_key = None
k_feedback_t = None
k_feedback_label_t = None
k_feedback_label = None
k_feedback = None
k_feedback_f = None
text_just = None
mr_one= None
mr_two= None
mr_three= None
mr_four= None
mr_feedback_label= None
mr_feedback= None
text_just_t = None
mr_romaji = None
mr_entry_key = None
mr_feedback_t = None
mr_feedback_label_t = None
cstreak = None
kanji_nr_l = None
chest_text = None
ghost_text = None
kai_text = None
kai_pic = None
m_target_l = None
m_one= None
m_two= None
m_three= None
m_four= None
m_feedback_label= None
m_feedback= None
m_target_lt= None
m_romaji= None
m_entry_key= None
m_feedback_t= None
m_feedback_label_t= None
kai_picr = None
n_5_info = None 
n_4_info = None
n_3_info = None
n_2_info = None
n_1_info = None
ext_1_info = None
ext_2_info = None
ext_3_info = None
ext_1_go = None
ext_2_go = None
ext_3_go = None
character = None
info = None
radic = None
radica = None
mnemonic = None
c1 = None
c2 = None
c3 = None
c4 = None
c5 = None
target = None
assemble = None
choices = None
b1 = None
b2 = None
b3 = None
b4 = None
b5 = None
b6 = None
b7 = None
b8 = None
view_frame = None
cover_ = None
serial = 1
amount = 0
chosen_decks = ""
loading = False
title = None
deck = None
character_entry = None
meaning_entry = None
meaning2_entry = None
romaji_entry = None
mne_read_entry = None
mne_mean_entry = None
ext_1_view = None
ext_2_view = None
ext_3_view = None
n_5_go = None
n_4_go = None
n_3_go = None
n_2_go = None
n_1_go = None
fake_sn = 0
index = None
del_button_1 = None
del_button_2 = None
del_button_3 = None
start = None
count_down = None
count_downa = None
kanji_label = None
nine_grid = None
one_button = None
two_button = None
three_button = None
five_button = None
four_button = None
six_button = None
seven_button = None
eight_button = None
nine_button = None
loaded = None
options = None
done1 = None
undo = None
check = None
about_l = None
user_s_l = None
learning_l = None
theme = None
finished_pic = None
learn_kai = None
kai_back = None
kai_talk = None
pic_kai = None
actual = None
intro_label = None
checker = None
chest_text_text = None
ghost_text_text = None
kai_text_text = None
kai_textr = None
pic_label = None
pic = None
pic_add = None
cover_time = None
kai_picture = None
deckc = None
cover = None


def check():
    global checker
    ext.today = dt.date.today().day
    if ext.last_today != ext.today:
        ext.last_today = ext.today
        k.today = 0
    checker = window.after(60000,check)   

check()     

button_list = [one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button]

coolfont = "Matcha Mint"

main_frame = ctk.CTkFrame(window,fg_color=linen, border_color=brown, border_width=15)
main_frame.place(relx = 0.5, rely =0.5, relwidth =1.005, relheight = 1.005, anchor = ctk.CENTER)






def start_up():
    global intro_label

    intro_label = ctk.CTkLabel(main_frame, fg_color = linen, text="", corner_radius=5,image = ext.intro_image)
    intro_label.place(relx = 0.5, rely = 0.30, relwidth =0.90, relheight = .45, anchor=ctk.CENTER)

    hira_button = ctk.CTkButton(main_frame,fg_color=grey, text= "Hiragana", text_color= cream, font = (coolfont, 43), hover_color=dgrey, command = lambda: (indicator(page=hira_mid),side_label(page = hira_mid)))
    hira_button.place(relx = .27, rely=.65, relwidth = .45, relheight = .15, anchor = ctk.CENTER)
   
    kata_button = ctk.CTkButton(main_frame,fg_color=grey, text= "Katakana", text_color= cream, font = (coolfont, 43), hover_color=dgrey, command = lambda: (indicator(page=kana_mid),side_label(page = kana_mid)))
    kata_button.place(relx = .735, rely=.65, relwidth = .45, relheight = .15, anchor = ctk.CENTER)
  

    kanji_button = ctk.CTkButton(main_frame,fg_color=grey, text= "Kanji", text_color= cream, font = (coolfont, 43), hover_color=dgrey, command = lambda: (indicator(page=kanji_mid_r),side_label(page = kanji_mr)))
    kanji_button.place(relx = .27, rely=.83, relwidth = .45, relheight = .15, anchor = ctk.CENTER)
  

    info_button = ctk.CTkButton(main_frame,fg_color=grey, text= "Information", text_color= cream, font = (coolfont, 42), hover_color=dgrey, command = lambda: (indicator(page=about),side_label(page = about)))
    info_button.place(relx = .735, rely=.83, relwidth = .45, relheight = .15, anchor = ctk.CENTER)
    


def side_bar():
    global hira_l, kana_l, kanji_l, start_l, kanji_nr_l
    side  = ctk.CTkFrame(main_frame, fg_color=brown, border_width=0, corner_radius=0, bg_color="transparent")
    side.place(relx=0,rely=0.5,relwidth=.15,relheight = 1.05, anchor = "w")


    hira_go = ctk.CTkButton(side, fg_color=brown, text = "Hiragana", font = (coolfont, 17), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = hira_mid), side_label(page = hira_mid)) )
    hira_go.place(relx = .13, rely = .23,relwidth = .85, relheight = .075)
  

    hira_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
    hira_l.place(relx = .07 , rely = 0.23 , relwidth = .05, relheight = .075)

    kana_go = ctk.CTkButton(side, fg_color=brown, text = "Katakana", font = (coolfont, 17), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = kana_mid), side_label(page=kana_mid)))
    kana_go.place(relx = .13, rely = .33,relwidth = .85, relheight = .075)
   

    kana_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
    kana_l.place(relx = .07 , rely = 0.33 , relwidth = .05, relheight = .075)

    kanji_go = ctk.CTkButton(side, fg_color=brown, text = "Kanji \nRadicals", font = (coolfont, 17,), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = kanji_mid_r), side_label(page=kanji_mr)))
    kanji_go.place(relx = .13, rely = .43,relwidth = .85, relheight = .075)
   

    kanji_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
    kanji_l.place(relx = .07 , rely = 0.43 , relwidth = .05, relheight = .075)

    start_go = ctk.CTkButton(side, fg_color=brown, text = "Start Page", font = (coolfont, 15), hover_color=dbrown, text_color=cream, command = lambda: indicator(page=start_up))
    start_go.place(relx = .13, rely = .13,relwidth = .85, relheight = .075)
   

    start_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
    start_l.place(relx = .07 , rely = 0.13 , relwidth = .05, relheight = .075)

    kanji_nr_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
    kanji_nr_l.place(relx = .07 , rely = 0.53 , relwidth = .05, relheight = .075)
    
    kanji_nr_go = ctk.CTkButton(side, fg_color=brown, text = "Kanji", font = (coolfont, 20,), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = kanji_mid), side_label(page=kanji_mid)))
    kanji_nr_go.place(relx = .13, rely = .53,relwidth = .85, relheight = .075)

    menu = ctk.CTkLabel(side, fg_color = pink, text = "Menu:", font = (coolfont,25), corner_radius=5, text_color = cream)
    menu.place(relx = .5 , rely = 0.075 , relwidth = .88, relheight = .08, anchor = ctk.CENTER)

    if ext.page == 1 or ext.page == 2 or ext.page == 3 or ext.page == 4 or ext.page == 7 or ext.page == 8 or ext.page == 10 or ext.page == 11:
        invert = ctk.CTkButton(side, fg_color=pink, border_color=brown,corner_radius=5, font=(coolfont,15), text="Invert", bg_color="transparent", hover_color=dpink,
                            command=lambda:( ncp.invert_hira(target_l=target_l,one=one,two=two,three=three,four=four,invert=invert), 
                                kap.invert_kana(k_target_l=k_target_l,k_one=k_one,k_two=k_two,k_three=k_three,k_four=k_four, invert=invert),
                                kp.invert_mr(text_just=text_just,mr_one=mr_one,mr_two=mr_two,mr_three=mr_three,mr_four=mr_four,invert=invert, m_target_l=m_target_l,m_one=m_one,m_two=m_two,m_three=m_three,m_four=m_four)))
        invert.place(relx= 0.5, rely=.91, relwidth = .8, relheight= .07,anchor = ctk.CENTER )

def side_bar_info():
        global about_l,user_s_l,learning_l, start_l
        side  = ctk.CTkFrame(main_frame, fg_color=brown, border_width=0, corner_radius=0, bg_color="transparent")
        side.place(relx=0,rely=0.5,relwidth=.2,relheight = 1.05, anchor = "w")
    
    
        about_go = ctk.CTkButton(side, fg_color=brown, text = "About", font = (coolfont, 17), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = about), side_label(page = about)) )
        about_go.place(relx = .13, rely = .23,relwidth = .85, relheight = .075)
      
    
        about_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
        about_l.place(relx = .07 , rely = 0.23 , relwidth = .05, relheight = .075)
    
        user_s_go = ctk.CTkButton(side, fg_color=brown, text = "User Stats", font = (coolfont, 17), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = user_s), side_label(page=user_s)))
        user_s_go.place(relx = .13, rely = .33,relwidth = .85, relheight = .075)
       
    
        user_s_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
        user_s_l.place(relx = .07 , rely = 0.33 , relwidth = .05, relheight = .075)
    
        learning_go = ctk.CTkButton(side, fg_color=brown, text = "Learning\nPrefrences", font = (coolfont, 17,), hover_color=dbrown, text_color=cream, command = lambda: (indicator(page = prefrences), side_label(page=prefrences)))
        learning_go.place(relx = .13, rely = .43,relwidth = .85, relheight = .075)
       
    
        learning_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
        learning_l.place(relx = .07 , rely = 0.43 , relwidth = .05, relheight = .075)
    
        start_go = ctk.CTkButton(side, fg_color=brown, text = "Start Page", font = (coolfont, 15), hover_color=dbrown, text_color=cream, command = lambda: indicator(page=start_up))
        start_go.place(relx = .13, rely = .13,relwidth = .85, relheight = .075)
       
    
        start_l = ctk.CTkLabel(side, fg_color = pink, text = "", corner_radius=2)
        start_l.place(relx = .07 , rely = 0.13 , relwidth = .05, relheight = .075)
    
    
        menu = ctk.CTkLabel(side, fg_color = pink, text = "Menu:", font = (coolfont,25), corner_radius=5, text_color=cream)
        menu.place(relx = .5 , rely = 0.075 , relwidth = .88, relheight = .08, anchor = ctk.CENTER)



def about():
    global cover
    side_bar_info()

    about_scroll = ctk.CTkScrollableFrame(main_frame,fg_color = linen,scrollbar_button_hover_color=dlinen)
    about_scroll.place(relx = .59,rely = .55,relwidth = .75, relheight = .8 , anchor = ctk.CENTER)

    window.update()

    about_title = ctk.CTkLabel(main_frame, fg_color = pink, text_color=cream,text = "About", justify = "center", font = (coolfont, 30),corner_radius=10)
    about_title.place(relx = .59, rely = .1, relwidth = .75, relheight = .1, anchor = ctk.CENTER )

    window.update()

    about = ctk.CTkFrame(about_scroll, fg_color = linen,border_color=dpink, border_width=0 )
    about.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    aboutt = ctk.CTkLabel(about,wraplength = 585,text_color=pink, fg_color = linen,text = "This app is designed to help you master hiragana, katakana and kanji through interactive practice. The personal helpers will guide you through the app and provide hints and helpful mnemonics when neccesary! Utilization of this app on a daily basis will help you read Japanese like a PRO!", font = (coolfont,25))
    aboutt.pack(pady = 10)

    window.update()

    divida = ctk.CTkLabel(about_scroll, fg_color = linen, text = "")
    divida.pack( fill = "x", ipady = 1)

    window.update()

    whatisjlpt = ctk.CTkLabel(about_scroll,wraplength = 585,text_color=ddpink, fg_color = linen,text = "What is JLPT?", font = (coolfont,30),corner_radius=10)
    whatisjlpt.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    jlpt = ctk.CTkFrame(about_scroll, fg_color = linen)
    jlpt.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    jlptt = ctk.CTkLabel(jlpt,wraplength = 585,text_color=pink, fg_color = linen,text = "The Japanese Language Proficiency Test (JLPT) is divided into five levels—ranging from N5 (beginner) to N1 (advanced)—to help learners systematically measure their progress. Starting at N5, you focus on foundational Japanese, mastering basic grammar, everyday expressions, and around 100 essential Kanji. As you move up through N4 and N3, you build confidence with intermediate grammar, everyday conversations, and expanded vocabulary. Finally, N2 and N1 cover advanced reading, complex media, and fluent comprehension needed for professional and academic settings.(Go to the kanji data page and you'll see decks named after the JLPT levels!)", font = (coolfont,25))
    jlptt.pack(pady = 10)

    window.update()

    divida = ctk.CTkLabel(about_scroll, fg_color = linen, text = "")
    divida.pack( fill = "x", ipady = 1)

    window.update()

    hira = ctk.CTkFrame(about_scroll, fg_color = linen)
    hira.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    datasheet = ctk.CTkLabel(hira,wraplength = 585,text_color=ddpink, fg_color = linen,text = "Hiragana guide", font = (coolfont, 30))
    datasheet.pack(pady = 10)

    window.update()
    
    hiraa = ctk.CTkLabel(hira,wraplength = 585,text_color=pink, fg_color = linen,image = hiragana_image, text = "")
    hiraa.pack(pady = 10, fill = "x")

    window.update()

    hiraaa = ctk.CTkLabel(hira,wraplength = 585,text_color=pink, fg_color = linen,text = "Hiragana, the foundational Japanese writing system used for native words, grammar particles, and verb endings. This essential phonetic alphabet features core character columns ranging from simple vowel sounds like あ (a) to consonant blends like ま (ma) and ら (ra). To expand your expressive range, Hiragana also incorporates dakuten (voicing marks like ゛ that turn k sounds into g or s into z) and handakuten (semi-voicing circles like ゜ that turn h sounds into p), alongside small combination characters for glides. Mastering these building blocks is your first major step toward reading and writing fluently in Japanese!", font = (coolfont, 20))
    hiraaa.pack(pady = 10)

    window.update()
    
    divida = ctk.CTkLabel(about_scroll, fg_color = linen, text = "")
    divida.pack( fill = "x", ipady = 1)

    window.update()

    kana = ctk.CTkFrame(about_scroll, fg_color = linen)
    kana.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    datasheet = ctk.CTkLabel(kana,wraplength = 585,text_color=ddpink, fg_color = linen,text = "Katakana guide", font = (coolfont, 30))
    datasheet.pack(pady = 10)

    window.update()

    kanaa = ctk.CTkLabel(kana,wraplength = 585,text_color=pink, fg_color = linen,image = katakana_image, text = "")
    kanaa.pack(pady = 10, fill = "x")

    window.update()

    kanaaa = ctk.CTkLabel(kana,wraplength = 585,text_color=pink, fg_color = linen,text = "Katakana, the dynamic script used primarily for foreign loanwords, technical terms, scientific names, and emphasis in modern Japanese! Just like Hiragana, Katakana represents every basic phonetic sound—from simple vowels like ア (a) to consonant rows like カ (ka), サ (sa), and タ (ta). It uses angular, sharp strokes and follows the exact same pronunciation rules as Hiragana, including dakuten (voicing marks like ゛ that transform ka into ga or sa into za) and handakuten (p-dots like ゜ that turn ha into pa). Learning Katakana opens up your ability to read borrowed English words, menus, signage, and brand names across Japan!", font = (coolfont, 20))
    kanaaa.pack(pady = 10)

    window.update()

    divida = ctk.CTkLabel(about_scroll, fg_color = linen, text = "")
    divida.pack( fill = "x", ipady = 1)

    window.update()
        
    kanji = ctk.CTkFrame(about_scroll, fg_color = linen)
    kanji.pack(padx = 5, pady = 5, fill = "x", ipady = 5)

    window.update()

    datasheet = ctk.CTkLabel(kanji,wraplength = 585,text_color=ddpink, fg_color = linen,text = "Kanji guide", font = (coolfont, 30))
    datasheet.pack(pady = 10)

    window.update()

    kanaaa = ctk.CTkLabel(kanji,wraplength = 585,text_color=pink, fg_color = linen,text = "Welcome to Kanji, the visually rich logographic characters adapted from Chinese that form the backbone of the Japanese writing system! Unlike Hiragana and Katakana, which represent individual phonetic sounds, each Kanji character carries its own unique meaning, concept, and multiple readings—typically divided into *Onyomi* (Chinese-derived readings) and *Kunyomi* (native Japanese readings). Combined with Kana to indicate grammatical inflections and structure, Kanji allows you to quickly recognize words at a glance, expand your vocabulary rapidly, and unlock a deeper understanding of written Japanese across signs, books, and everyday life!", font = (coolfont, 20))
    kanaaa.pack(pady = 10)

    window.update()


    credits = ctk.CTkFrame(about_scroll, fg_color = linen)
    credits.pack(padx = 5, pady = 5, fill = "x", ipady = 20)

    window.update()

    creadit = ctk.CTkLabel(credits,wraplength = 585,text_color=dpink, fg_color = linen,font = (coolfont,15), text = "Created with passion by ugo_ez. \nBuilt using Python, CustomTkinter, and a lot of suga suga suga to help make mastering Japanese fun and accessible.")
    creadit.pack(pady = 10, fill = "x")

    window.update()
    cover.configure(image=None, text="")
    cover.active_pil_image = None
    cover.update_idletasks()

def user_s():
    side_bar_info()

    about_scroll = ctk.CTkScrollableFrame(main_frame,fg_color = linen,scrollbar_button_hover_color=dlinen)
    about_scroll.place(relx = .59,rely = .55,relwidth = .75, relheight = .8 , anchor = ctk.CENTER)

    about_title = ctk.CTkLabel(main_frame, fg_color = cream, text_color=brown,text = "User Stats", justify = "center", font = (coolfont, 30),corner_radius=10, border_color=brown,border_width=2)
    about_title.place(relx = .59, rely = .1, relwidth = .75, relheight = .08, anchor = ctk.CENTER )

    highest = ctk.CTkFrame(about_scroll, fg_color = cream, border_color=brown,border_width=3)
    highest.pack(padx = 5, pady = 5, fill = "x",ipady = 0 )

    highest_s = ctk.CTkLabel(highest,wraplength = 585,text_color=dgrey, fg_color = cream,text = "Wow you're highest streak is " + str(ext.h_streak) + "! Goodjob!", font = (coolfont,25))
    highest_s.pack(pady = 10)

    total_l = ctk.CTkFrame(about_scroll, fg_color = cream, border_color=dgrey,border_width=3)
    total_l.pack(padx = 5, pady = 5, fill = "x",ipady = 0 )

    highest_l = ctk.CTkLabel(total_l,wraplength = 585,text_color=brown, fg_color = cream,text = "Look at this youve already learnt " + str(ext.total_l) + " kanji's!", font = (coolfont,25))
    highest_l.pack(pady = 10)

def prefrences():
    global theme
    side_bar_info()

    about_scroll = ctk.CTkScrollableFrame(main_frame,fg_color = linen,scrollbar_button_hover_color=dlinen)
    about_scroll.place(relx = .59,rely = .55,relwidth = .75, relheight = .8 , anchor = ctk.CENTER)

    about_title = ctk.CTkLabel(main_frame, fg_color = brown, text_color=cream,text = "Prefrences", justify = "center", font = (coolfont, 30),corner_radius=10, border_color=cream,border_width=2)
    about_title.place(relx = .59, rely = .1, relwidth = .75, relheight = .08, anchor = ctk.CENTER )

    limit = ctk.CTkFrame(about_scroll, fg_color = linen)
    limit.pack(padx = 5, pady = 5, fill = "x",ipady = 0 )

    explain = ctk.CTkLabel(limit, fg_color=brown, font= (coolfont,15), text = "You current daily limit is " + str(k.limit) + ". Feel free to change it!", corner_radius = 5, border_color=dbrown, border_width=2, text_color= cream)
    explain.pack(pady = 1, ipadx = 5,ipady = 5, fill = "x")

    limit_e = ctk.CTkEntry(limit, fg_color=brown, font= (coolfont,15), border_color=brown, text_color=cream,border_width=2, placeholder_text="Please type in a numeric value then save it!", placeholder_text_color=dbrown)
    limit_e.pack(padx =5,pady = 10,side = "left", ipadx = 200,ipady = 20, fill = "x", expand = True)

    limit_b = ctk.CTkButton(limit, fg_color=brown, hover_color=dbrown,text = "Save new\ndaily limit", font= (coolfont,15), command=lambda: change_limit())
    limit_b.pack(pady = 10,side = "right", ipadx = 10, ipady = 17, fill = "x", expand = True)

    def change_limit():
        n_limit = limit_e.get()
        if n_limit == "":
            limit_e.delete(0, "end")
            limit_e.configure(placeholder_text = "You have to put in a value first!", placeholder_text_color = ext.dwrong)
            return
        if not n_limit.isdigit():
            limit_e.delete(0, "end")
            limit_e.configure(placeholder_text = "You have to put in a numeric value", placeholder_text_color = ext.dwrong)
            return

        k.limit = int(n_limit)
        limit_e.delete(0, "end")
        limit_e.configure(placeholder_text = "Yay! Your new limit has been saved!", placeholder_text_color = dbrown)
        explain.configure(text = "You current daily limit is " + str(k.limit) + ". Feel free to change it!")

    theme_frame = ctk.CTkFrame(about_scroll, fg_color = brown)
    theme_frame.pack(padx = 5, pady = 15, fill = "x",ipady = 0 )

    theme_t = ctk.CTkLabel(theme_frame, fg_color=brown, font= (coolfont,30), text = "App Theme", corner_radius = 5, text_color= cream)
    theme_t.pack(pady = 1, ipadx = 5,ipady = 5)

    theme = ctk.CTkSwitch(theme_frame, text="Dark/Light Mode",command = lambda: switch())
    theme.pack(padx = 5, pady = 5,ipady = 5)

def hira_mid():  
   global target_l,one,two,three,four, chest_pic, chest_text,chest_text_text
   ext.page = 67
   side_bar()



  

   chest_pic = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.chest_mid_image, text = "")
   chest_pic.place(relx = 0.295, rely = .5,relwidth = 0.25, relheight = 0.9, anchor= ctk.CENTER)

   chest_text = ctk.CTkLabel(main_frame, fg_color="transparent", image=ext.chest_text_image, text="")
   chest_text.place(relx = .67, rely = .255 , anchor = ctk.CENTER)

   frame = ctk.CTkFrame(chest_text, fg_color=brown)
   frame.place(relx = .55, rely = .5 , relwidth = .81, relheight = .88, anchor = ctk.CENTER)

   chest_text_text = ctk.CTkLabel(frame, fg_color=brown,text_color=cream, wraplength = 600, font = (coolfont,17), text = "Hi, I'm ちぇすなっと (Chestnut), your Hiragana guide! Choose between multiple choice (great for beginners!) or text input. As you progress, you'll unlock Dakuten and Handakuten practice—check the Info page anytime for details. Ready? Let's start learning!")
   chest_text_text.place(relx = .485, rely = .5 , relwidth = 1.1, relheight = 1.1, anchor = ctk.CENTER)


   hira_mcq = ctk.CTkButton(main_frame, fg_color=brown, border_color=dbrown, border_width=5, corner_radius=10, 
                            text="Multiple\n Choice", text_color=cream, hover_color=dbrown, font=(coolfont, 30), command=lambda: (indicator(page = hira_m), ncp.load_new_deck(target_l,one,two,three,four, target_lt=target_lt, romaji=romaji, indicator=indicator, finished=finished), side_label(page=hira_m)))
   hira_mcq.place(relx = 0.58, rely = .6, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
   hira_mcq_label = ctk.CTkLabel(main_frame,fg_color=linen, text= "Easier,\n reccomended \nfor begginers", text_color=dgrey, font=(coolfont,18, "italic"))
   hira_mcq_label.place(relx = 0.76, rely = .52, relwidth = .22, relheight = .17)

   hira_text = ctk.CTkButton(main_frame, fg_color=brown, border_color=dbrown, border_width=5, corner_radius=10, 
                               text="Text\n Answers", text_color=cream, hover_color=dbrown, font=(coolfont, 30), command=lambda: (indicator(page=hira_t), ncp.load_new_deck(target_l=target_l, one=one, two=two, three=three, four=four, target_lt=target_lt, romaji = romaji, indicator=indicator, finished=finished), side_label(page=hira_t)))
   hira_text.place(relx = 0.58, rely = .84, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
   hira_text_label = ctk.CTkLabel(main_frame,fg_color=linen, text= "Harder,\n requires \nsome \nmastery", text_color=dgrey, font=(coolfont,18, "italic"))
   hira_text_label.place(relx = 0.76, rely = .75, relwidth = .22, relheight = .17)

def kana_mid(): 
    global ghost_pic, ghost_text,ghost_text_text
    ext.page =67
    side_bar()
    ghost_pic = ctk.CTkLabel(main_frame, fg_color=linen, text="", image=ext.ghost_mid_image)
    ghost_pic.place(relx = 0.295, rely = .5, anchor= ctk.CENTER)

    ghost_text = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.ghost_text_image)
    ghost_text.place(relx = .67, rely = .255 , anchor = ctk.CENTER)

    frame = ctk.CTkFrame(ghost_text, fg_color=cream)
    frame.place(relx = .55, rely = .5 , relwidth = .8, relheight = .87, anchor = ctk.CENTER)
    
    ghost_text_text = ctk.CTkLabel(frame, fg_color=cream,text_color=brown, wraplength = 600, font = (coolfont,17), text = "Yo, you can call me ゴースト (Ghost) and as you can tell i'll be helping you master katakana. Multiple choice is easier while text answer is harder. Do what you will with that information (for more information go the information page). Lets hurry up and get started!")
    ghost_text_text.place(relx = .485, rely = .5 , relwidth = 1.1, relheight = 1.1, anchor = ctk.CENTER)

    kana_mcq = ctk.CTkButton(main_frame, fg_color=cream, border_color=brown, border_width=5, corner_radius=10, 
                            text="Multiple\n Choice", text_color=dgrey, hover_color=dcream, font=(coolfont, 30), command=lambda: (indicator(page = kana_m), kap.load_new_deck(k_target_l=k_target_l,k_one=k_one,k_two=k_two,k_three=k_three,k_four=k_four, k_target_lt=k_target_lt, k_romaji=k_romaji, indicator=indicator, finished=finished), side_label(page=kana_m)))
    kana_mcq.place(relx = 0.58, rely = .6, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
    kana_mcq_label = ctk.CTkLabel(main_frame,fg_color=linen, text= "Easier. So I\nreccomend for \nbegginers", text_color=dgrey, font=(coolfont,17, "italic"))
    kana_mcq_label.place(relx = 0.76, rely = .52, relwidth = .2, relheight = .17)
    
    kana_text = ctk.CTkButton(main_frame, fg_color=cream, border_color=dgrey, border_width=5, corner_radius=10, 
                                   text="Text\n Answers", text_color=brown, hover_color=dcream, font=(coolfont, 30), command = lambda: (indicator(page = kana_t), kap.load_new_deck(k_target_l=k_target_l,k_one=k_one,k_two=k_two,k_three=k_three,k_four=k_four, k_target_lt=k_target_lt, k_romaji=k_romaji, indicator=indicator, finished=finished),side_label(page=kana_t)))
    kana_text.place(relx = 0.58, rely = .84, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
    kana_text_label = ctk.CTkLabel(main_frame,fg_color=linen, text= "Harder.\n So requires \nsome \nmastery", text_color=dgrey, font=(coolfont,18, "italic"))
    kana_text_label.place(relx = 0.76, rely = .75, relwidth = .22, relheight = .17)

def kanji_mid_r():
    global kai_picr, kai_textr
    ext.page = 67
    side_bar()
    kai_picr = ctk.CTkLabel(main_frame, fg_color=linen, image  = ext.kai_mid_rimage, text = "")
    kai_picr.place(relx = 0.305, rely = .7,relwidth = 0.25, relheight = 0.5, anchor= ctk.CENTER)
    kai_textr = ctk.CTkLabel(main_frame, fg_color=pink, border_color=cream,text_color = cream, border_width=5,font = (coolfont, 15), text = "Hey! I'm chibi Kaiju. You're probably wondering what kanji radicals are—they're the building blocks of Kanji! Before learning kanji, I recommend getting a good grasp of these, as they'll make learning Kanji much easier. Here's an example: here is the radical for tree (木)... it looks like an actual tree, right? Now here's the kanji for forest (森)... it's a bunch of tree radicals! Amazing, right?! Let's get started on this part of our journey together!")
    kai_textr.place(relx = .57, rely = .255 , relwidth = .78, relheight = .4, anchor = ctk.CENTER)

    kanji_mcqr = ctk.CTkButton(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=10, 
                                text="Multiple\n Choice", text_color=cream, hover_color=dpink, font=(coolfont, 30), command= lambda: (indicator(kanji_mr),kp.load_new_deck(text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=mr_romaji, indicator=indicator, finished=finished), side_label(page=kanji_mr)))
    kanji_mcqr.place(relx = 0.6, rely = .6, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
    kanji_mcq_label = ctk.CTkLabel(main_frame,fg_color=linen, text= "Super easy!\nreccomend for \nbegginers!", text_color=dpink, font=(coolfont,17, "italic"))
    kanji_mcq_label.place(relx = 0.765, rely = .52, relwidth = .2, relheight = .17)
        
    kanji_textr = ctk.CTkButton(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=10, 
                                       text="Text\n Answers", text_color=cream, hover_color=dpink, font=(coolfont, 30), command= lambda: (indicator(kanji_mrt), kp.load_new_deck(text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=mr_romaji, indicator=indicator, finished=finished),side_label(page = kanji_mr)))
    kanji_textr.place(relx = 0.6, rely = .84, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
    kanji_text_labelr = ctk.CTkLabel(main_frame,fg_color=linen, text= "Little hard!\n So it requires \nsome \nmastery", text_color=dpink, font=(coolfont,18, "italic"))
    kanji_text_labelr.place(relx = 0.76, rely = .75, relwidth = .22, relheight = .17)


def kanji_mid():
    global kai_pic, kai_text,options, loaded,kai_text_text
    ext.page = 67
    side_bar()
    kai_pic = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.kai_mid_image, text = "")
    kai_pic.place(relx = 0.295, rely = .45,relwidth = 0.25, relheight = 0.8, anchor= ctk.CENTER)
    kai_text = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.kai_text_image, text="", font=(coolfont, 30))
    kai_text.place(relx = .695, rely = .255, anchor = ctk.CENTER)

    frame = ctk.CTkFrame(kai_text, fg_color=pink)
    frame.place(relx = .55, rely = .5 , relwidth = .8, relheight = .87, anchor = ctk.CENTER)
        
    kai_text_text = ctk.CTkLabel(frame, fg_color=special__circumstance,text_color=cream, wraplength = 600, font = (coolfont,17), text = "Hi there! Names 怪獣 (Kaiju) and we're gonna be learning kanji together!! To learn new kanji or edit/view decks press that edit data button im standing on! To review previosly learnt kanji choose your deck then press the multiple choice or text answer button! Im so excited to embark on this journey with you, c'mon lets get goin!")
    kai_text_text.place(relx = .485, rely = .5 , relwidth = 1.1, relheight = 1.1, anchor = ctk.CENTER)

    def add_values():
        global loaded,options
        loaded = []
        now = dt.datetime.now()

        deck_list = [(CD.Extra_1, ext.title1),
                     (CD.Extra_2, ext.title2),
                     (CD.Extra_3, ext.title3),
                     (CD.Kanji_n5,"N_5 Deck"),
                     (CD.Kanji_n4,"N_4 Deck"),
                     (CD.Kanji_n3,"N_3 Deck"),
                     (CD.Kanji_n2,"N_2 Deck"),
                     (CD.Kanji_n1,"N_1 Deck")]

        count = 0

        for deck,title in deck_list:
            counttt = 0 
            for card in deck:
                
                if card["due_time_reading"] != None and card["due_time_reading"] <= now :
                        counttt += 1
                        print(card.get("due_time_reading"), card.get("due_time_meaning"), "now:", now, counttt)
                if card["due_time_meaning"] != None and card["due_time_meaning"] <= now :
                        counttt += 1
                        print(card.get("due_time_reading"), card.get("due_time_meaning"), "now:", now, counttt)
            if counttt != 0:
                loaded.append(title + " (" + str(counttt) + ")")    
        if len(loaded) == 0:
            loaded.append("Nothing to review!!")
        

        options.configure(values = loaded)

   

    
    kanji_mcq = ctk.CTkButton(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=10, 
                                    text="Multiple\n Choice", text_color=cream, hover_color=dpink, font=(coolfont, 30), command= lambda: (add_deck_rev(),side_label(page = kanji_m)))
    kanji_mcq.place(relx = 0.8, rely = .6, relwidth = .3, relheight = .2, anchor = ctk.CENTER )

    options = ctk.CTkOptionMenu(main_frame,fg_color=pink,button_color=pink, values = ["None"], font = (coolfont, 15), button_hover_color=dpink, dropdown_fg_color=dpink,dropdown_hover_color=ddpink,dropdown_text_color=cream, anchor = "center",dropdown_font=(coolfont,13),)
    options.place(relx = .52, rely = .54,relwidth = .2,relheight = .06, anchor = ctk.CENTER)
    add_values()
            
    kanji_text = ctk.CTkButton(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=10, 
                                           text="Text\n Answers", text_color=cream, hover_color=dpink, font=(coolfont, 30), command= lambda: (add_deck_revt(),side_label(page = kanji_m)))
    kanji_text.place(relx = 0.8, rely = .84, relwidth = .3, relheight = .2, anchor = ctk.CENTER )
    
    kanji_edit = ctk.CTkButton(main_frame, fg_color=pink, border_color=cream, text="Edit data", font = (coolfont, 15), hover_color=dpink,
                                   text_color=cream, corner_radius=5, border_width=5, command= lambda: indicator(page = edit))
    kanji_edit.place(relx=0.29, rely=.9, relwidth = .2, relheight = .1, anchor = ctk.CENTER)

def hira_m():
    global target_l,one,two,three,four, feedback_label,feedback, cstreak
    ext.page = 1
    side_bar()

    
    
    feedback = ctk.CTkLabel(main_frame, fg_color=brown, image=ext.chest_begin_image, text="")
    feedback.place(relx = 0.57, rely = 0.23, anchor = ctk.CENTER)
    if ext.mode == "D":
        feedback.active_pil_image = ext.chest_begin_image._dark_image
    else: 
        feedback.active_pil_image = ext.chest_begin_image._light_image

    feedback_f = ctk.CTkFrame(feedback, fg_color=brown,corner_radius=0, bg_color="transparent" )
    feedback_f.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)

    feedback_label = ctk.CTkLabel(feedback_f, fg_color=brown,corner_radius=0, bg_color="transparent", justify = "center", text = "Press the option that you believe to be correct to get started.", wraplength=300,font=(coolfont,19),text_color=cream )
    feedback_label.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    

    target_l = ctk.CTkLabel(main_frame, fg_color=brown, border_color=dbrown, border_width=5, corner_radius=5, font=(coolfont,55, "bold"), text_color=cream)
    target_l.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER )

    one = ctk.CTkButton(main_frame, fg_color=brown, corner_radius=5, border_color=dbrown, font=(coolfont,40, "bold"), border_width=5, hover_color=dbrown, command=lambda: ncp.check_answer(button = one, target_l=target_l, one=one, two=two, three=three, four=four, target_lt=target_lt, romaji=romaji, feedback_label=feedback_label,feedback=feedback, feedback_t=feedback_t, feedback_label_t=feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    one.place(relx = 0.37, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    two = ctk.CTkButton(main_frame, fg_color=brown, corner_radius=5, border_color=dbrown, font=(coolfont,40, "bold"), border_width=5, hover_color=dbrown, command=lambda: ncp.check_answer(button = two, target_l=target_l, one=one, two=two, three=three, four=four, target_lt=target_lt, romaji=romaji, feedback_label=feedback_label,feedback=feedback, feedback_t=feedback_t, feedback_label_t=feedback_label_t,resize=resize,indicator=indicator, finished=finished, cstreak=cstreak))
    two.place(relx = 0.77, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    three = ctk.CTkButton(main_frame, fg_color=brown, corner_radius=5, border_color=dbrown, font=(coolfont,40, "bold"), border_width=5, hover_color=dbrown, command=lambda: ncp.check_answer(button = three, target_l=target_l, one=one, two=two, three=three, four=four, target_lt=target_lt, romaji=romaji, feedback_label=feedback_label,feedback=feedback, feedback_t=feedback_t, feedback_label_t=feedback_label_t,resize=resize,indicator=indicator, finished=finished, cstreak=cstreak))
    three.place(relx = 0.37, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    four = ctk.CTkButton(main_frame, fg_color=brown, corner_radius=5, border_color=dbrown, font=(coolfont,40, "bold"), border_width=5, hover_color=dbrown, command=lambda: ncp.check_answer(button = four, target_l=target_l, one=one, two=two, three=three, four=four, target_lt=target_lt, romaji=romaji, feedback_label=feedback_label,feedback=feedback, feedback_t=feedback_t, feedback_label_t=feedback_label_t,resize=resize, indicator=indicator, finished=finished,cstreak=cstreak))
    four.place(relx = 0.77, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=brown)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)

    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=brown, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=dbrown, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kanji_mr():
    global text_just,mr_one,mr_two,mr_three,mr_four, mr_feedback_label,mr_feedback
    ext.page = 7
    side_bar()

    
    
    mr_feedback = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.chest_begin_image, text="")
    mr_feedback.place(relx = 0.57, rely = 0.23, anchor = ctk.CENTER)
    if ext.mode == "D":
        mr_feedback.active_pil_image = ext.kai_begin_rimage._dark_image
    else:
        mr_feedback.active_pil_image = ext.kai_begin_rimage._light_image

    mr_feedback_f = ctk.CTkFrame(mr_feedback, fg_color=special__circumstance,corner_radius=0, bg_color="transparent")
    mr_feedback_f.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)

    mr_feedback_label = ctk.CTkLabel(mr_feedback_f, fg_color=special__circumstance,corner_radius=0,text_color = cream , bg_color="transparent", justify = "center", text = "Come on! COME ON! Let's get goinnn! Press a button!", wraplength=300,font=(coolfont,19) )
    mr_feedback_label.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    

    mr_target_l = ctk.CTkLabel(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=5, font=(coolfont,55, "bold"),text_color=cream)
    mr_target_l.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER )

    text_just = ctk.CTkLabel(mr_target_l, fg_color = pink, font=(coolfont,55, "bold"),text_color=cream)
    text_just.place(relx=.39,rely=.5,relwidth=.7,relheight=.9, anchor = ctk.CENTER)

    mr_one = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,40, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer(button = mr_one, text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=romaji, mr_feedback_label=mr_feedback_label,mr_feedback=mr_feedback, mr_feedback_t=feedback_t, mr_feedback_label_t=mr_feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    mr_one.place(relx = 0.37, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    mr_two = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,40, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer(button = mr_two, text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=romaji, mr_feedback_label=mr_feedback_label,mr_feedback=mr_feedback, mr_feedback_t=feedback_t, mr_feedback_label_t=mr_feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    mr_two.place(relx = 0.77, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    mr_three = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,40, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer(button = mr_three, text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=romaji, mr_feedback_label=mr_feedback_label,mr_feedback=mr_feedback, mr_feedback_t=feedback_t, mr_feedback_label_t=mr_feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    mr_three.place(relx = 0.37, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    mr_four = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,40, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer(button = mr_four,text_just=text_just, mr_one=mr_one, mr_two=mr_two, mr_three=mr_three, mr_four=mr_four, text_just_t=text_just_t, mr_romaji=romaji, mr_feedback_label=mr_feedback_label,mr_feedback=mr_feedback, mr_feedback_t=feedback_t, mr_feedback_label_t=mr_feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    mr_four.place(relx = 0.77, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=pink)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
    
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=pink, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=cream, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kanji_m():
    
    global m_target_l,m_one,m_two,m_three,m_four, m_feedback_label,m_feedback
    ext.page = 10
    side_bar()

    ext.rn = "kai"
    
    m_feedback = ctk.CTkLabel(main_frame, fg_color=linen, image=ext.kai_begin_image, text="")
    m_feedback.place(relx = 0.57, rely = 0.23, anchor = ctk.CENTER)
    if ext.mode == "D":
            m_feedback.active_pil_image = ext.kai_begin_image._dark_image
    else:
            m_feedback.active_pil_image = ext.kai_begin_image._light_image

    m_feedback_f = ctk.CTkFrame(m_feedback, fg_color=special__circumstance,corner_radius=0, bg_color="transparent" )
    m_feedback_f.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)

    m_feedback_label = ctk.CTkLabel(m_feedback_f, fg_color=special__circumstance,corner_radius=0, bg_color="transparent",text_color=cream, justify = "center", text = "Press the option that you believe to be correct to get started.", wraplength=300,font=(coolfont,19) )
    m_feedback_label.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    

    m_target_l = ctk.CTkLabel(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=5, font=(coolfont,55, "bold"),text_color=cream)
    m_target_l.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER )


    m_one = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,30, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer_0(m_one, m_target_l, m_one, m_two, m_three, m_four, m_target_lt, m_romaji, m_feedback_label,m_feedback, m_feedback_t, m_feedback_label_t,resize, indicator, finished, cstreak))
    m_one.place(relx = 0.37, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    m_two = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,30, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer_0(m_two, m_target_l, m_one, m_two, m_three, m_four, m_target_lt, m_romaji, m_feedback_label,m_feedback, m_feedback_t, m_feedback_label_t,resize, indicator, finished, cstreak))
    m_two.place(relx = 0.77, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    m_three = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,30, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer_0(m_three, m_target_l, m_one, m_two, m_three, m_four, m_target_lt, m_romaji, m_feedback_label,m_feedback, m_feedback_t, m_feedback_label_t,resize, indicator, finished, cstreak))
    m_three.place(relx = 0.37, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    m_four = ctk.CTkButton(main_frame, fg_color=pink, corner_radius=5, border_color=cream, font=(coolfont,30, "bold"), border_width=5, hover_color=dpink, command=lambda: kp.check_answer_0(m_four, m_target_l, m_one, m_two, m_three, m_four, m_target_lt, m_romaji, m_feedback_label,m_feedback, m_feedback_t, m_feedback_label_t,resize, indicator, finished, cstreak))
    m_four.place(relx = 0.77, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=pink)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
    
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=pink, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=cream, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kana_m():
    global k_target_l,k_one,k_two,k_three,k_four, k_feedback_label,k_feedback, k_feedback_f

    ext.page = 3
    side_bar()
    
    k_feedback = ctk.CTkLabel(main_frame, fg_color=grey, image=ext.ghost_begin_image, text = "")
    k_feedback.place(relx = 0.57, rely = 0.24, anchor = ctk.CENTER)
    if ext.mode == "D":
            k_feedback.active_pil_image = ext.ghost_begin_image._dark_image
    else: 
            k_feedback.active_pil_image = ext.ghost_begin_image._light_image

    k_feedback_f = ctk.CTkFrame(k_feedback, fg_color="white",corner_radius=0, bg_color="transparent" )
    k_feedback_f.place(relx=.693, rely=.45, relwidth=.5, relheight=.65, anchor = ctk.CENTER)
    
    k_feedback_label = ctk.CTkLabel(k_feedback_f, fg_color="white",corner_radius=0, bg_color="transparent", justify = "center", text = "Just press something.. I don't really care.", wraplength=300,font=(coolfont,23), text_color=dgrey)
    k_feedback_label.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    

    k_target_l = ctk.CTkLabel(main_frame, fg_color=cream, border_color=dgrey, border_width=5, corner_radius=5, font=(coolfont,55, "bold"), text_color=brown)
    k_target_l.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER )

    k_one = ctk.CTkButton(main_frame, fg_color=cream, corner_radius=5, border_color=brown,text_color=dgrey, font=(coolfont,40, "bold"), border_width=5, hover_color=dcream, command=lambda: kap.check_answer(button = k_one, k_target_l=k_target_l, k_one=k_one, k_two=k_two, k_three=k_three, k_four=k_four,k_target_lt=k_target_lt, k_romaji=k_romaji, k_feedback_label=k_feedback_label,k_feedback=k_feedback,k_feedback_t=k_feedback_t,k_feedback_label_t=k_feedback_label_t, resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    k_one.place(relx = 0.37, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    k_two = ctk.CTkButton(main_frame, fg_color=cream, corner_radius=5, border_color=brown,text_color=dgrey, font=(coolfont,40, "bold"), border_width=5, hover_color=dcream, command=lambda: kap.check_answer(button = k_two, k_target_l=k_target_l, k_one=k_one, k_two=k_two, k_three=k_three, k_four=k_four,k_target_lt=k_target_lt, k_romaji=k_romaji, k_feedback_label=k_feedback_label,k_feedback=k_feedback,k_feedback_t=k_feedback_t,k_feedback_label_t=k_feedback_label_t, resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    k_two.place(relx = 0.77, rely = .7, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    k_three = ctk.CTkButton(main_frame, fg_color=cream, corner_radius=5, border_color=brown,text_color=dgrey, font=(coolfont,40, "bold"), border_width=5, hover_color=dcream, command=lambda: kap.check_answer(button = k_three, k_target_l=k_target_l, k_one=k_one, k_two=k_two, k_three=k_three, k_four=k_four,k_target_lt=k_target_lt, k_romaji=k_romaji, k_feedback_label=k_feedback_label,k_feedback=k_feedback,k_feedback_t=k_feedback_t,k_feedback_label_t=k_feedback_label_t, resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    k_three.place(relx = 0.37, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)
    k_four = ctk.CTkButton(main_frame, fg_color=cream, corner_radius=5, border_color=brown,text_color=dgrey, font=(coolfont,40, "bold"), border_width=5, hover_color=dcream, command=lambda: kap.check_answer(button = k_four, k_target_l=k_target_l, k_one=k_one, k_two=k_two, k_three=k_three, k_four=k_four,k_target_lt=k_target_lt, k_romaji=k_romaji, k_feedback_label=k_feedback_label,k_feedback=k_feedback,k_feedback_t=k_feedback_t,k_feedback_label_t=k_feedback_label_t, resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    k_four.place(relx = 0.77, rely = .88, relwidth = .37, relheight = 0.17, anchor = ctk.CENTER)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=cream)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
    
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=cream, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=brown, wraplength=300, corner_radius=10, border_color=dgrey, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)


def hira_t():
    global target_lt, romaji, entry_key, feedback_t, feedback_label_t, cstreak
    ext.page = 5
    side_bar()
    
    feedback_t = ctk.CTkLabel(main_frame, fg_color=linen, image =ext.chest_begin_image, text="")
    feedback_t.place(relx = 0.57, rely = 0.23,anchor = ctk.CENTER)
    if ext.mode == "D":
            feedback_t.active_pil_image = ext.chest_begin_image._dark_image
    else: 
            feedback_t.active_pil_image = ext.chest_begin_image._light_image

    feedback_ft = ctk.CTkFrame(feedback_t, fg_color=brown,corner_radius=0, bg_color="transparent" )
    feedback_ft.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)
    
    feedback_label_t = ctk.CTkLabel(feedback_ft, fg_color=brown,corner_radius=0, bg_color="transparent", justify = "center", text = "Once you've input your answer just press the enter key to submit.", wraplength=330,font=(coolfont,18),text_color=cream )
    feedback_label_t.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    
    target_lt = ctk.CTkLabel(main_frame, fg_color=brown, border_color=dbrown, border_width=5, corner_radius=5, font=(coolfont,55, "bold"), text_color=cream)
    target_lt.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER) 

    romaji = ctk.CTkEntry(main_frame, fg_color=brown, font=(coolfont, 40), placeholder_text="", justify = "center", border_width=5, border_color=dbrown,text_color=cream)      
    romaji.place(relx= 0.57, rely = .77, relwidth = .5, relheight = .2, anchor = ctk.CENTER)  

    entry_key = ctk.CTkButton(main_frame, fg_color="transparent", hover= None)  
    romaji.bind("<Return>", lambda _event: ncp.check_answer(target_l=target_l,one=one,two=two,three=three,four=four,button=entry_key, target_lt=target_lt, romaji=romaji, feedback_label=feedback_label,feedback=feedback, feedback_t=feedback_t, feedback_label_t=feedback_label_t,resize=resize,indicator=indicator, finished=finished, cstreak=cstreak))
    entry_key.place(relx=0, rely=0,relwidth=.001, relheight = .0001) 

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=brown)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
    
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=brown, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=dbrown, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kana_t():
    global k_target_lt, k_romaji, k_entry_key, k_feedback_t, k_feedback_label_t
    ext.page = 6
    side_bar()
    
    
    k_feedback_t = ctk.CTkLabel(main_frame, fg_color=linen, image =ext.ghost_begin_image, text = "")
    k_feedback_t.place(relx = 0.57, rely = 0.24,anchor = ctk.CENTER)
    if ext.mode == "D":
            k_feedback_t.active_pil_image = ext.ghost_begin_image._dark_image
    else: 
            k_feedback_t.active_pil_image = ext.ghost_begin_image._light_image

    k_feedback_ft = ctk.CTkFrame(k_feedback_t, fg_color="white",corner_radius=0, bg_color="transparent" )
    k_feedback_ft.place(relx=.693, rely=.45, relwidth=.5, relheight=.65, anchor = ctk.CENTER)
    
    k_feedback_label_t = ctk.CTkLabel(k_feedback_ft, fg_color="white",corner_radius=0, bg_color="transparent", justify = "center", text = "Sigh, to submit your answer press the enter key.", wraplength=300,font=(coolfont,18), text_color=dgrey)
    k_feedback_label_t.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    
    k_target_lt = ctk.CTkLabel(main_frame, fg_color=cream, border_color=dgrey, border_width=5, corner_radius=5, font=(coolfont,55, "bold"),text_color=dbrown)
    k_target_lt.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER) 

    k_romaji = ctk.CTkEntry(main_frame, fg_color=cream, font=(coolfont, 40), placeholder_text="", justify = "center", border_width=5, border_color= dbrown , text_color=dgrey)      
    k_romaji.place(relx= 0.57, rely = .77, relwidth = .5, relheight = .2, anchor = ctk.CENTER)  

    k_entry_key = ctk.CTkButton(main_frame, fg_color="transparent", hover= None)  
    k_romaji.bind("<Return>", lambda _event: kap.check_answer(button = k_four, k_target_l=k_target_l, k_one=k_one, k_two=k_two, k_three=k_three, k_four=k_four,k_target_lt=k_target_lt, k_romaji=k_romaji, k_feedback_label=k_feedback_label,k_feedback=k_feedback,k_feedback_t=k_feedback_t,k_feedback_label_t=k_feedback_label_t, resize=resize,indicator=indicator, finished=finished, cstreak=cstreak))
    k_entry_key.place(relx=0, rely=0,relwidth=.001, relheight = .0001) 

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=cream)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
        
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=cream, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=brown, wraplength=300, corner_radius=10, border_color=dgrey, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kanji_mrt():
    global text_just_t, mr_romaji, mr_entry_key, mr_feedback_t, mr_feedback_label_t
    ext.page = 9
    side_bar()
    
    mr_feedback_t = ctk.CTkLabel(main_frame, fg_color=linen, image =ext.chest_begin_image, text="")
    mr_feedback_t.place(relx = 0.57, rely = 0.23,anchor = ctk.CENTER)
    if ext.mode == "D":
        mr_feedback_t.active_pil_image = ext.kai_begin_rimage._dark_image
    else:
        mr_feedback_t.active_pil_image = ext.kai_begin_rimage._light_image

    mr_feedback_ft = ctk.CTkFrame(mr_feedback_t, fg_color=special__circumstance,corner_radius=0, bg_color="transparent")
    mr_feedback_ft.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)
    
    mr_feedback_label_t = ctk.CTkLabel(mr_feedback_ft, fg_color=special__circumstance, text_color = cream ,corner_radius=0, bg_color="transparent", justify = "center", text = "Come on! COME ON! Let's get goinnn! Press a button!", wraplength=330,font=(coolfont,18) )
    mr_feedback_label_t.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    
    mr_target_lt = ctk.CTkLabel(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=5, font=(coolfont,55, "bold"),text_color=cream)
    mr_target_lt.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER) 

    text_just_t = ctk.CTkLabel(mr_target_lt, fg_color = pink, font=(coolfont,55, "bold"), text_color = cream)
    text_just_t.place(relx=.39,rely=.5,relwidth=.7,relheight=.9, anchor = ctk.CENTER)

    mr_romaji = ctk.CTkEntry(main_frame, fg_color=brown, font=(coolfont, 40), placeholder_text="", justify = "center", border_width=5, border_color=cream,text_color=cream)      
    mr_romaji.place(relx= 0.57, rely = .77, relwidth = .5, relheight = .2, anchor = ctk.CENTER)  

    mr_entry_key = ctk.CTkButton(main_frame, fg_color="transparent", hover= None)  
    mr_romaji.bind("<Return>", lambda _event: kp.check_answer(text_just=text_just,mr_one=mr_one,mr_two=mr_two,mr_three=mr_three,mr_four=mr_four,button=mr_entry_key, text_just_t=text_just_t, mr_romaji=mr_romaji, mr_feedback_label=mr_feedback_label,mr_feedback=mr_feedback, mr_feedback_t=mr_feedback_t, mr_feedback_label_t=mr_feedback_label_t,resize=resize, indicator=indicator, finished=finished, cstreak=cstreak))
    mr_entry_key.place(relx=0, rely=0,relwidth=.001, relheight = .0001)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=pink)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
        
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=pink, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=cream, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)

def kanji_mt():

    global m_target_lt, m_romaji, m_entry_key, m_feedback_t, m_feedback_label_t
    ext.page = 12
    side_bar()

    ext.rn = "kai"
    
    m_feedback_t = ctk.CTkLabel(main_frame, fg_color=linen, image =ext.kai_begin_image, text="")
    m_feedback_t.place(relx = 0.57, rely = 0.23,anchor = ctk.CENTER)
    if ext.mode == "D":
        m_feedback_t.active_pil_image = ext.kai_begin_image._dark_image
    else:
        m_feedback_t.active_pil_image = ext.kai_begin_image._light_image

    m_feedback_ft = ctk.CTkFrame(m_feedback_t, fg_color=special__circumstance,corner_radius=0, bg_color="transparent" )
    m_feedback_ft.place(relx=.695, rely=.45, relwidth=.44, relheight=.53, anchor = ctk.CENTER)
    
    m_feedback_label_t = ctk.CTkLabel(m_feedback_ft, fg_color=special__circumstance,corner_radius=0,text_color=cream, bg_color="transparent", justify = "center", text = "Once you've input your answer just press the enter key to submit.", wraplength=330,font=(coolfont,18) )
    m_feedback_label_t.place(relx=.5, rely=.5, relwidth=1, relheight=1, anchor = ctk.CENTER)
    
    m_target_lt = ctk.CTkLabel(main_frame, fg_color=pink, border_color=cream, border_width=5, corner_radius=5, font=(coolfont,55, "bold"),text_color = cream)
    m_target_lt.place(relx= 0.57, rely= 0.5, relwidth = 0.8, relheight = 0.2, anchor = ctk.CENTER) 

    m_romaji = ctk.CTkEntry(main_frame, fg_color=brown, font=(coolfont, 40), placeholder_text="", justify = "center", border_width=5, border_color=cream,text_color = cream)      
    m_romaji.place(relx= 0.57, rely = .77, relwidth = .5, relheight = .2, anchor = ctk.CENTER)  

    m_entry_key = ctk.CTkButton(main_frame, fg_color="transparent", hover= None)  
    m_romaji.bind("<Return>", lambda _event: kp.check_answer_0(m_target_lt,m_one,m_two,m_three,m_four,m_entry_key,m_target_lt, m_romaji, m_feedback_label,m_feedback, m_feedback_t,m_feedback_label_t,resize, indicator, finished, cstreak))
    m_entry_key.place(relx=0, rely=0,relwidth=.001, relheight = .0001)

    cstreak_frame = ctk.CTkFrame(main_frame, fg_color=pink)
    cstreak_frame.place(relx= 0.86, rely=.45, relwidth = 0.2, relheight = .07, anchor = ctk.CENTER)
        
    cstreak = ctk.CTkLabel(cstreak_frame, fg_color=pink, font=(coolfont,12,"italic"), anchor="center", text="Current streak: 0 \nHighest streak: 0 ", text_color=cream, wraplength=300, corner_radius=10, border_color=cream, border_width=3)
    cstreak.place(relx= .5, rely=.5, relwidth = 1, relheight = 1, anchor = ctk.CENTER)


def finished():
    global finished_pic
    ext.page = 67
    side_bar()

    if ext.rn == "":
        finished_pic =  ctk.CTkLabel(main_frame, fg_color = linen, image = ext.no_more_image, text = "")
        finished_pic.place(rely=0.5, relx=0.565,relwidth = 0.8, relheight= 0.85, anchor = ctk.CENTER)
        if ext.mode == "D":
                    finished_pic.active_pil_image = ext.no_more_image._dark_image
        else:
                    finished_pic.active_pil_image = ext.no_more_image._light_image

        finished_button = ctk.CTkButton(main_frame,fg_color = linen, border_color=dlinen, border_width=3,hover_color=dlinen, text = "Edit Page",text_color=ddlinen, font=(coolfont,30), command = lambda: indicator(edit))
        finished_button.place(relx = .35,rely = .82,relwidth = .3, relheight = .2, anchor = ctk.CENTER)
        
        setting_button = ctk.CTkButton(main_frame,fg_color = linen, border_color=dlinen, border_width=3,hover_color=dlinen, text = "Delete Deck",text_color=ddlinen, font=(coolfont,30), command = lambda: indicator(delete_deck))
        setting_button.place(relx = .35,rely = .6,relwidth = .3, relheight = .2, anchor = ctk.CENTER)


    if ext.rn == "kai":
        finished_pic =  ctk.CTkLabel(main_frame, fg_color = linen, image = ext.kai_finished_image, text = "")
        finished_pic.place(rely=0.5, relx=0.565,relwidth = 0.8, relheight= 0.85, anchor = ctk.CENTER)
        ext.rn = ""
        if ext.mode == "D":
            finished_pic.active_pil_image = ext.kai_finished_image._dark_image
        else:
            finished_pic.active_pil_image = ext.kai_finished_image._light_image



    if ext.rn == "edit":
        finished_pic =  ctk.CTkLabel(main_frame, fg_color = linen, image = ext.limit_image, text = "")
        finished_pic.place(rely=0.5, relx=0.565,relwidth = 0.8, relheight= 0.85, anchor = ctk.CENTER)
        ext.rn = ""
        if ext.mode == "D":
            finished_pic.active_pil_image = ext.limit_image._dark_image
        else:
            finished_pic.active_pil_image = ext.limit_image._light_image

        finished_button = ctk.CTkButton(main_frame,fg_color = linen, border_color=dlinen, border_width=3,hover_color=dlinen, text = "Edit Page",text_color=ddlinen, font=(coolfont,30), command = lambda: indicator(edit))
        finished_button.place(relx = .35,rely = .82,relwidth = .3, relheight = .2, anchor = ctk.CENTER)

        setting_button = ctk.CTkButton(main_frame,fg_color = linen, border_color=dlinen, border_width=3,hover_color=dlinen, text = "Settings",text_color=ddlinen, font=(coolfont,30), command = lambda: indicator(prefrences))
        setting_button.place(relx = .35,rely = .6,relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    
def edit():
    global n_5_info, n_4_info, n_3_info, n_2_info, n_1_info, ext_1_info, ext_2_info,ext_3_info, ext_1_go, ext_2_go,ext_3_go,ext_1_view,ext_2_view,ext_3_view,title,finished_pic,pic_kai,actual
    side_bar()

    ext.rn = "edit"

    pic_kai = ctk.CTkLabel(main_frame, fg_color=linen,image = ext.edit_image,text = "")
    pic_kai.place(relx = .565, rely =.22,anchor = ctk.CENTER)
    if ext.mode == "D":
        pic_kai.active_pil_image = ext.meaning_wrong_image._dark_image
    else:
        pic_kai.active_pil_image = ext.meaning_wrong_image._light_image

    pic_kai_l = ctk.CTkFrame(pic_kai, fg_color=pink)
    pic_kai_l.place(relx = .335, rely = .4 , relwidth = .45,relheight = .58, anchor= ctk.CENTER)

    actual = ctk.CTkLabel(pic_kai_l,fg_color=special__circumstance, text="Welcome to the edit data page. If you want to learn some new kanji just press the title of your chosen deck", font = (coolfont,20),wraplength=300,text_color=cream)
    actual.place(relx = 0.5,rely=.5,relwidth = 1.1 , relheight = 1.1, anchor = ctk.CENTER)
        

    test = ctk.CTkScrollableFrame(main_frame,fg_color=bpink,border_color=pink, border_width=2,scrollbar_button_color=pink, scrollbar_button_hover_color=dpink)
    test.place(relx = .565, rely= .69, relwidth = .81, relheight = .55, anchor = ctk.CENTER)

    N_45 = ctk.CTkFrame(test, fg_color = pink, border_color=dpink, border_width=2)
    N_45.pack(padx = 40, pady = 10, fill = "x")

    n_5 = ctk.CTkFrame(N_45, fg_color=bpink, border_color=dpink, border_width=2)
    n_5.place(relx=.25,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    n_5_go = ctk.CTkButton(n_5, fg_color=pink, font=(coolfont,18), text = "Default N5 Deck", hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("n_5", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    n_5_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    n_5_info = ctk.CTkLabel(n_5, fg_color = cream, font=(coolfont,18), text_color=dpink, corner_radius=5,border_width=2,border_color=pink)
    n_5_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    n_5_view = ctk.CTkButton(n_5, fg_color=dpink, font=(coolfont,15), text="View Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("n_5")))
    n_5_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(N_45,fg_color=dpink, text="")
    divider.place(relx = .5, rely=.5, relwidth = .005, relheight = .95, anchor = ctk.CENTER)

    n_4 = ctk.CTkFrame(N_45, fg_color=bpink, border_color=dpink, border_width=2)
    n_4.place(relx=.75,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    n_4_go = ctk.CTkButton(n_4, fg_color=pink, font=(coolfont,18), text = "Default N4 Deck", hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("n_4", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    n_4_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    n_4_info = ctk.CTkLabel(n_4, fg_color = cream, font=(coolfont,18), text_color=dpink, corner_radius=5,border_width=2,border_color=pink)
    n_4_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    n_4_view = ctk.CTkButton(n_4, fg_color=dpink, font=(coolfont,15), text="View Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("n_4")))
    n_4_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)

    N_32 = ctk.CTkFrame(test, fg_color = pink, border_color=dpink, border_width=2)
    N_32.pack(padx = 40, pady = 10, fill = "x")

    n_3 = ctk.CTkFrame(N_32, fg_color=bpink, border_color=dpink, border_width=2)
    n_3.place(relx=.25,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    n_3_go = ctk.CTkButton(n_3, fg_color=pink, font=(coolfont,18), text = "Default N3 Deck", hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("n_3", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    n_3_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    n_3_info = ctk.CTkLabel(n_3, fg_color = cream, font=(coolfont,18), text_color=dpink, corner_radius=5,border_width=2,border_color=pink)
    n_3_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    n_3_view = ctk.CTkButton(n_3, fg_color=dpink, font=(coolfont,15), text="View Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("n_3")))
    n_3_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(N_32,fg_color=dpink, text="")
    divider.place(relx = .5, rely=.5, relwidth = .005, relheight = .95, anchor = ctk.CENTER)

    n_2 = ctk.CTkFrame(N_32, fg_color=bpink, border_color=dpink, border_width=2)
    n_2.place(relx=.75,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    n_2_go = ctk.CTkButton(n_2, fg_color=pink, font=(coolfont,18), text = "Default N2 Deck", hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("n_2", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    n_2_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    n_2_info = ctk.CTkLabel(n_2, fg_color = cream, font=(coolfont,18), text_color=dpink, corner_radius=5,border_width=2,border_color=pink)
    n_2_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    n_2_view = ctk.CTkButton(n_2, fg_color=dpink, font=(coolfont,15), text="View Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("n_2")))
    n_2_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)

    N_10 = ctk.CTkFrame(test, fg_color = pink, border_color=dpink, border_width=2)
    N_10.pack(padx = 40, pady = 10, fill = "x")
    
    n_1 = ctk.CTkFrame(N_10, fg_color=bpink, border_color=dpink, border_width=2)
    n_1.place(relx=.25,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    n_1_go = ctk.CTkButton(n_1, fg_color=pink, font=(coolfont,18), text = "Default N1 Deck", hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("n_1", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    n_1_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    n_1_info = ctk.CTkLabel(n_1, fg_color = cream, font=(coolfont,18), text_color=dpink, corner_radius=5,border_width=2,border_color=pink)
    n_1_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    n_1_view = ctk.CTkButton(n_1, fg_color=dpink, font=(coolfont,15), text="View Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("n_1")))
    n_1_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(N_10,fg_color=dpink, text="")
    divider.place(relx = .5, rely=.5, relwidth = .005, relheight = .95, anchor = ctk.CENTER)
    
    ext_1 = ctk.CTkFrame(N_10, fg_color=bpink, border_color=dpink, border_width=2)
    ext_1.place(relx=.75,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    ext_1_go = ctk.CTkButton(ext_1, fg_color=pink, font=(coolfont,18), text = ext.title1, hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("ext_1", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    ext_1_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    ext_1_info = ctk.CTkLabel(ext_1, fg_color = cream, font=(coolfont,18), text_color=dpink, text = "Nothing to see here!", corner_radius=5,border_width=2,border_color=pink)
    ext_1_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    ext_1_view = ctk.CTkButton(ext_1, fg_color=dpink, font=(coolfont,15), text="View/Edit Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("ext_1")))
    ext_1_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
    ext_1_view.place_forget()
    

    N = ctk.CTkFrame(test, fg_color = pink, border_color=dpink, border_width=2)
    N.pack(padx = 40, pady = 10, fill = "x")
        
    ext_2 = ctk.CTkFrame(N, fg_color=bpink, border_color=dpink, border_width=2)
    ext_2.place(relx=.25,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    ext_2_go = ctk.CTkButton(ext_2, fg_color=pink, font=(coolfont,18), text = ext.title2, hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("ext_2", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))
    ext_2_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    ext_2_info = ctk.CTkLabel(ext_2, fg_color = cream, font=(coolfont,18), text_color=dpink, text = "Nothing to see here!", corner_radius=5,border_width=2,border_color=pink)
    ext_2_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    ext_2_view = ctk.CTkButton(ext_2, fg_color=dpink, font=(coolfont,15), text="View/Edit Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("ext_2")))
    ext_2_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
    ext_2_view.place_forget()

    
    divider = ctk.CTkLabel(N,fg_color=dpink, text="")
    divider.place(relx = .5, rely=.5, relwidth = .005, relheight = .95, anchor = ctk.CENTER)
        
    ext_3 = ctk.CTkFrame(N, fg_color=bpink, border_color=dpink, border_width=2)
    ext_3.place(relx=.75,rely=.5,relheight = .9, relwidth = .47, anchor = ctk.CENTER)
    ext_3_go = ctk.CTkButton(ext_3, fg_color=pink, font=(coolfont,18), text = ext.title3, hover_color=dpink,border_width=3,border_color=dpink, command = lambda: (indicator(learn_flash), k.learn("ext_3", character, info,radic,radica, mnemonic,c1,c2,c3,c4,c5, indicator,finished,finished_pic, resize)))  
    ext_3_go.place(relx = .5, rely = .18,relwidth = .95, relheight = .3, anchor = ctk.CENTER)
    ext_3_info = ctk.CTkLabel(ext_3, fg_color = cream, font=(coolfont,18), text_color=dpink, text = "Nothing to see here!", corner_radius=5,border_width=2,border_color=pink)
    ext_3_info.place(relx = .5, rely = .55, relwidth = .95, relheight = .4, anchor = ctk.CENTER)
    ext_3_view = ctk.CTkButton(ext_3, fg_color=dpink, font=(coolfont,15), text="View/Edit Data",hover_color=ddpink, command=lambda: (indicator(view), view_load("ext_3")))
    ext_3_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
    ext_3_view.place_forget()

    def show_hide():
        global ext_1_view, ext_2_view, ext_3_view
        if ext.ext1 == "N":
            ext_1_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
        if ext.ext2 == "N":
            ext_2_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
        if ext.ext3 == "N":
            ext_3_view.place(relx=.5,rely=.87, relwidth = .8, relheight = .2, anchor = ctk.CENTER)
        
    show_hide()
    
    create = ctk.CTkButton(main_frame, fg_color=pink,hover_color=dpink, font = (coolfont, 15),border_color=dpink, border_width= 3, text = "Create New Deck", command=lambda: indicator(add_new_deck))
    create.place(relx=.26, rely=.37, relheight = .072, relwidth=.2, anchor = ctk.CENTER)

    delete_button = ctk.CTkButton(main_frame, fg_color=dpink,hover_color=ddpink,border_color=ddpink, border_width= 3, font = (coolfont, 15), text = "Delete a Deck", command=lambda: indicator(delete_deck))
    delete_button.place(relx=.47, rely=.37, relheight = .072, relwidth=.2, anchor = ctk.CENTER)

    title = None
    if ext.ext1 == "Y":
        ext_1_go.configure(state = "disabled")
    if ext.ext2 == "Y":
            ext_2_go.configure(state = "disabled")
    if ext.ext3 == "Y":
            ext_3_go.configure(state = "disabled")



def learn_flash():
    global character, info, radic,radica, mnemonic, c1,c2,c3,c4,c5
    side_bar()

    header = ctk.CTkLabel(main_frame, fg_color = cream, font=(coolfont,15), text = "Stage 1: Learn new KANJI!", text_color=dpink, corner_radius=5,border_width=3,border_color=dpink)
    header.place(relx=.565, rely=.07,relwidth = .4,relheight =.07, anchor = ctk.CENTER)

    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.5, relwidth = .81, relheight = .78, anchor = ctk.CENTER)

    character = ctk.CTkLabel(back, fg_color = cream, border_width=2,border_color=pink, font=(coolfont,130), text_color=dpink)
    character.place(relx=.25,rely=.25,relwidth=.45,relheight=.45, anchor = ctk.CENTER)

    info = ctk.CTkLabel(back, fg_color = bpink, font=(coolfont,18), text_color=dpink, justify = "left", anchor = "nw")
    info.place(relx=.735,rely=.25,relwidth=.51,relheight=.43, anchor = ctk.CENTER)

    radic = ctk.CTkLabel(back, fg_color=bpink, font=(coolfont,25), text_color=dpink, anchor="n")
    radic.place(relx=.73, rely=.34, relwidth = .48, relheight = .31, anchor = ctk.CENTER)

    radica = ctk.CTkLabel(back, fg_color=bpink, font=(coolfont,45), text_color=dpink,wraplength=380)
    radica.place(relx=.73, rely=.35, relwidth = .48, relheight = .23, anchor = ctk.CENTER)

    mnemonic = ctk.CTkLabel(back, fg_color = pink, border_width=2,border_color=cream,font=(coolfont,20), text_color=cream,wraplength =600)
    mnemonic.place(relx=.5,rely=.74,relwidth=.96,relheight=.45, anchor = ctk.CENTER)

    c1 = ctk.CTkButton(main_frame,hover_color=dpink, fg_color=pink, state="disabled" ,text_color_disabled=bpink, font = (coolfont,27), text = "", border_color=cream, border_width=2,command=lambda: k.update_learn(c1,0,c1,c2,c3,c4,c5,character,info,radica,mnemonic))
    c1.place(relx=.35,rely=.93, relwidth = .1, relheight = .07, anchor = ctk.CENTER)

    c2 = ctk.CTkButton(main_frame,hover_color=dpink, fg_color=pink, text_color_disabled=bpink, font = (coolfont,27), border_color=cream,  text = "",border_width=2,command=lambda: k.update_learn(c2,1,c1,c2,c3,c4,c5,character,info,radica,mnemonic))
    c2.place(relx=.46,rely=.93, relwidth = .1, relheight = .07, anchor = ctk.CENTER)

    c3 = ctk.CTkButton(main_frame,hover_color=dpink, fg_color=pink, text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2,  text = "",command=lambda: k.update_learn(c3,2,c1,c2,c3,c4,c5,character,info,radica,mnemonic))
    c3.place(relx=.57,rely=.93, relwidth = .1, relheight = .07, anchor = ctk.CENTER)

    c4 = ctk.CTkButton(main_frame,hover_color=dpink, fg_color=pink, text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, text = "", command=lambda: k.update_learn(c4,3,c1,c2,c3,c4,c5,character,info,radica,mnemonic))
    c4.place(relx=.68,rely=.93, relwidth = .1, relheight = .07, anchor = ctk.CENTER)

    c5 = ctk.CTkButton(main_frame,hover_color=dpink, fg_color=pink, text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, text = "", command=lambda: k.update_learn(c5,4,c1,c2,c3,c4,c5,character,info,radica,mnemonic))
    c5.place(relx=.79,rely=.93, relwidth = .1, relheight = .07, anchor = ctk.CENTER)

    

    done = ctk.CTkButton(main_frame, fg_color=dpink, text = "Finish", hover_color=ddpink,font = (coolfont, 19), command=lambda: (indicator(page = radical_build), k.radical_show(target, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8)))
    done.place(relx=.91,rely=.93, relwidth = .12, relheight = .07, anchor = ctk.CENTER)

def radical_build():

    global target, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8, undo,Check,learn_kai
    side_bar()

    header = ctk.CTkLabel(main_frame, fg_color = cream, font=(coolfont,15), text = "Stage 2: Construct the KANJI!", text_color=dpink, corner_radius=5,border_width=3,border_color=dpink)
    header.place(relx=.565, rely=.07,relwidth = .4,relheight =.07, anchor = ctk.CENTER)
    
    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.54, relwidth = .81, relheight = .84, anchor = ctk.CENTER)

    target = ctk.CTkLabel(back, fg_color=pink, border_color=dpink,border_width=4, font = (coolfont,40), corner_radius=5,text_color = cream)
    target.place(relx=.5, rely = .12,relwidth = .8, relheight = .17, anchor = ctk.CENTER)

    assemble = ctk.CTkLabel(back, fg_color=dpink, border_width=0,border_color=cream,  font=(coolfont,25), text_color=cream, corner_radius=5, text = "Current Selection: ", wraplength = 600)
    assemble.place(relx=.5, rely = .34,relwidth = .9, relheight = .23, anchor = ctk.CENTER)

    choices = ctk.CTkFrame(back, fg_color=dpink, border_color=cream, border_width=2)
    choices.place(relx = .22,rely = .725, relwidth = .35, relheight = .5, anchor = ctk.CENTER)

    b1 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b1, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b1.place(relx=.3,rely=.13, relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    b2 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b2, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b2.place(relx=.3,rely=.38, relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    b3 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b3, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b3.place(relx=.3,rely=.63, relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    b4 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b4, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b4.place(relx=.3,rely=.88, relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    b5 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b5, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b5.place(relx=.7,rely=.13, relwidth = .3, relheight = .2, anchor = ctk.CENTER)
    
    b6 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b6, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b6.place(relx=.7,rely=.38, relwidth = .3, relheight = .2, anchor = ctk.CENTER)
    
    b7 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b7, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b7.place(relx=.7,rely=.63, relwidth = .3, relheight = .2, anchor = ctk.CENTER)
    
    b8 = ctk.CTkButton(choices,hover_color=dpink, fg_color=pink,text_color_disabled=bpink, font = (coolfont,27), border_color=cream, border_width=2, command=lambda: k.radical_press(b8, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8))
    b8.place(relx=.7,rely=.88, relwidth = .3, relheight = .2, anchor = ctk.CENTER)

    learn_kai = ctk.CTkLabel(back,fg_color=pink,text_color = cream, text = "Come on! Lets build some kanji!", border_color=cream , border_width=3, wraplength = 300, font = (coolfont, 20))
    learn_kai.place(relx=.68,rely=.67, relwidth = .55,relheight =.35, anchor = ctk.CENTER)

    undo = ctk.CTkButton(back, text = "Undo", font = (coolfont, 20), fg_color=cream, text_color=dpink, border_color=dpink,border_width=2, hover_color=dcream, command=lambda: k.undo(assemble,b1,b2,b3,b4,b5,b6,b7,b8))
    undo.place(relx=.53,rely=.92,relwidth = .15,relheight = .1, anchor = ctk.CENTER)

    Check = ctk.CTkButton(back, text = "Check", font = (coolfont, 20), fg_color=cream, text_color=dpink, border_color=dpink,border_width=2, hover_color=dcream, command=lambda: (k.check(target, assemble, choices,b1,b2,b3,b4,b5,b6,b7,b8,done,undo,Check,learn_kai)))
    Check.place(relx=.69,rely=.92,relwidth = .15,relheight = .1, anchor = ctk.CENTER)

    done = ctk.CTkButton(back, fg_color=cream, text = "Finish", text_color=dpink, border_color=dpink,border_width=2, hover_color=dcream,font = (coolfont, 19), command=lambda: (k.meaning_connect_function(kanji_button, indicator, meaning_connect, meaning_button)))
    

def meaning_connect():
    global kanji_back,meaning_back, done1,kai_back,kai_talk
    side_bar()

    header = ctk.CTkLabel(main_frame, fg_color = cream, font=(coolfont,15), text = "Stage 3: Connect the Meaning!", text_color=dpink, corner_radius=5,border_width=3,border_color=dpink)
    header.place(relx=.565, rely=.07,relwidth = .4,relheight =.07, anchor = ctk.CENTER)
        
    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.54, relwidth = .81, relheight = .84, anchor = ctk.CENTER)

    kanji_back = ctk.CTkFrame(back, fg_color=bpink)
    kanji_back.place(relx = .15, rely=.5, relwidth = .25,relheight = .9, anchor = ctk.CENTER)

    meaning_back = ctk.CTkFrame(back, fg_color=bpink)
    meaning_back.place(relx = .43, rely=.5, relwidth = .25,relheight = .9, anchor = ctk.CENTER)

    kai_back = ctk.CTkLabel(back, fg_color=bpink,image = ext.meaning_begin_image,text = "",border_color=dpink,corner_radius=5)
    kai_back.place(relx = .78, rely=.5, relwidth = .42,relheight = .97, anchor = ctk.CENTER)
    if ext.mode == "D":
            kai_back.active_pil_image = ext.meaning_begin_image._dark_image
    else:
            kai_back.active_pil_image = ext.meaning_begin_image._light_image


    kai_talk = ctk.CTkLabel(kai_back,fg_color = pink, border_color=cream , border_width=3,corner_radius=5, text = "Let's get started! Just press a button then press its match!",wraplength=200,font=(coolfont,20),text_color = cream)
    kai_talk.place(relx = .5,rely=.2,relwidth = .9,relheight = .33,anchor = ctk.CENTER)


    tezt_go = ctk.CTkButton(main_frame,fg_color = "blue", command=lambda: indicator(whackaa))
    # tezt_go.place(relx = .565,rely=.9,relwidth = .1,relheight = .1, anchor = ctk.CENTER)

    done1 = ctk.CTkButton(back, fg_color=cream, text = "Finish", text_color=dpink, border_color=dpink,border_width=2, hover_color=dcream,font = (coolfont, 40),command=lambda: indicator(whackaa))

    
    
def kanji_button(kanji):
    global kai_back,done1,kai_talk
    kanji_spawn = ctk.CTkButton(kanji_back, fg_color=dpink, border_color=ddpink, border_width=3, font=(coolfont,20), hover_color=ddpink, text = kanji)
    kanji_spawn.pack(fill = "x", padx = 30, pady = 10, anchor = 'center', expand = True, ipady = 20)
    kanji_spawn.configure(command=lambda btn = kanji_spawn: k.meaning_connect_but(btn, done1,kai_back,kai_talk,resize))

def meaning_button(meaning):
    global done1,kai_back,kai_talk
    meaning_spawn = ctk.CTkButton(meaning_back, fg_color=dpink, border_color=ddpink, border_width=3, font=(coolfont,15), hover_color=ddpink, text = meaning)
    meaning_spawn.pack(fill = "x", padx = 10, pady = 10, anchor = 'center', expand = True, ipady = 20)
    meaning_spawn.configure(command=lambda btn = meaning_spawn: k.meaning_connect_but(btn,done1,kai_back,kai_talk,resize))


def view():
    global view_frame

    side_bar()

    view_frame = ctk.CTkScrollableFrame(main_frame,fg_color=bpink,border_color=pink, border_width=2,scrollbar_button_color=dpink, scrollbar_button_hover_color=dpink)
    view_frame.place(relx = .565, rely= .6, relwidth = .81, relheight = .72, anchor = ctk.CENTER)

    organize = ctk.CTkFrame(main_frame, fg_color=linen)
    organize.place(relx = .56, rely=.18, relwidth = .77, relheight = .1, anchor = ctk.CENTER)

    organized = ctk.CTkLabel(organize,fg_color=dpink, corner_radius=5, border_width=2,border_color=ddpink,text_color = cream)
    organized.place(relx=.5,rely=.5,relwidth=1,relheight=1,anchor = ctk.CENTER)

    print()

    if k.current_deck == "n_5" or k.current_deck == "n_4" or k.current_deck == "n_3" or k.current_deck == "n_2" or k.current_deck == "n_1":
        SN = ctk.CTkLabel(organized,fg_color=dpink, text = "", anchor = "w", font=(coolfont,15),text_color = cream)
        SN.place(relx = .04,rely=.5, relwidth = .07,relheight = .9, anchor = ctk.CENTER)
    else:
        SN = ctk.CTkLabel(organized,fg_color=dpink, text = "", anchor = "w", font=(coolfont,15),text_color = cream)
        SN.place(relx = .04,rely=.5, relwidth = .07,relheight = .9, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(organized, fg_color=cream, text="",text_color = cream)
    divider.place(relx = .08, rely = .5, relwidth = .003, relheight = .9, anchor = ctk.CENTER)

    CHARACTER = ctk.CTkLabel(organized, fg_color=dpink, text = "Kanji:", anchor = "w", font=(coolfont,15),text_color = cream)
    CHARACTER.place(relx = .13,rely=.5,relwidth = .09,relheight = .9, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(organized, fg_color=cream, text="",text_color = cream)
    divider.place(relx = .18, rely = .5, relwidth = .003, relheight = .9, anchor = ctk.CENTER)

    MEANING = ctk.CTkLabel(organized, fg_color=dpink, text = " Main Meaning: ", anchor = "w", font=(coolfont,15),text_color = cream)
    MEANING.place(relx=.31,rely=.5,relwidth=.25,relheight=.9,anchor = ctk.CENTER)

    divider = ctk.CTkLabel(organized, fg_color=cream, text="")
    divider.place(relx = .44, rely = .5, relwidth = .004, relheight = .9, anchor = ctk.CENTER)

    READING = ctk.CTkLabel(organized,fg_color=dpink, text = " Reading:", anchor = "w", font=(coolfont,15),text_color = cream)
    READING.place(relx = .645,rely=.5,relwidth = .4,relheight = .9, anchor = ctk.CENTER)

    divider = ctk.CTkLabel(organized, fg_color=cream, text="")
    divider.place(relx = .8475, rely = .5, relwidth = .004, relheight = .9, anchor = ctk.CENTER)

    STATUS = ctk.CTkLabel(organized,fg_color=dpink, text = " Status:", anchor = "w", font=(coolfont,15),text_color = cream)
    STATUS.place(relx=.92,rely=.5,relwidth = .14, relheight = .9,anchor = ctk.CENTER)

    back = ctk.CTkButton(main_frame, fg_color=pink, font=(coolfont, 15), text = "Back to Data Page", hover_color=dpink, command = lambda: indicator(edit))
    back.place(relx = .565, rely = .08, relwidth = .25, relheight = .07, anchor = ctk.CENTER)

def view_packing(card, serial,index):
    first = ctk.CTkLabel(view_frame, fg_color=dpink, border_color=cream,border_width=0)
    first.pack(padx = 5, pady = 5, fill = "x", ipady=20)

    if k.current_deck == "n_5" or k.current_deck == "n_4" or k.current_deck == "n_3" or k.current_deck == "n_2" or k.current_deck == "n_1":

        SN= ctk.CTkLabel(first,fg_color=pink, text = serial, font=(coolfont,15),text_color = cream)
        SN.place(relx = .04,rely=.5, relwidth = .07,relheight = .9, anchor = ctk.CENTER)
    else:
        SN= ctk.CTkButton(first,fg_color=dpink, text = "Edit", font=(coolfont,15), border_width=1, border_color = ddpink,text_color = cream, hover_color=ddpink, command = lambda i=index: edit_card(i))
        SN.place(relx = .04,rely=.5, relwidth = .07,relheight = .9, anchor = ctk.CENTER)

    
    divider = ctk.CTkLabel(first, fg_color=cream, text="")
    divider.place(relx = .08, rely = .5, relwidth = .003, relheight = .9, anchor = ctk.CENTER)
    
    CHARACTER = ctk.CTkLabel(first, fg_color=pink, text = card["character"] ,font=(coolfont,15),text_color = cream)
    CHARACTER.place(relx = .13,rely=.5,relwidth = .09,relheight = .9, anchor = ctk.CENTER)
    
    divider = ctk.CTkLabel(first, fg_color=cream, text="")
    divider.place(relx = .18, rely = .5, relwidth = .003, relheight = .9, anchor = ctk.CENTER)
    
    MEANING = ctk.CTkLabel(first, fg_color=pink, text = card["meaning"], font=(coolfont,15),text_color = cream)
    MEANING.place(relx=.31,rely=.5,relwidth=.25,relheight=.9,anchor = ctk.CENTER)
    
    divider = ctk.CTkLabel(first, fg_color=cream, text="")
    divider.place(relx = .44, rely = .5, relwidth = .004, relheight = .9, anchor = ctk.CENTER)
    
    READING = ctk.CTkLabel(first,fg_color=pink, text = card["hiragana"] + " (" + card["romaji"] + ")",font=(coolfont,15),text_color = cream)
    READING.place(relx = .645,rely=.5,relwidth = .4,relheight = .9, anchor = ctk.CENTER)
    
    divider = ctk.CTkLabel(first, fg_color=cream, text="")
    divider.place(relx = .8475, rely = .5, relwidth = .004, relheight = .9, anchor = ctk.CENTER)
    
    STATUS = ctk.CTkLabel(first,fg_color=pink, text = card["status_reading"], font=(coolfont,15),text_color = cream)
    STATUS.place(relx=.92,rely=.5,relwidth = .14, relheight = .9,anchor = ctk.CENTER)

def add_new_deck():
    global title_deck,done,pic,pic_label
    side_bar()
    ext.rn = ""

    if ext.ext1 == "N" and ext.ext2 == "N" and ext.ext3 == "N":
        indicator(finished)
        return

    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.54, relwidth = .81, relheight = .84, anchor = ctk.CENTER)

    pic = ctk.CTkLabel(back, fg_color=bpink, image = ext.new_deck_image,text = "")
    pic.place(relx = .5,rely=.4, anchor = ctk.CENTER)

    pic_label = ctk.CTkLabel(pic, fg_color = cream, border_color=dpink, border_width=4, text = "Don't ask why i'm a sphere, just type in the title of your new deck!", font = (coolfont,20), text_color = pink)
    pic_label.place(relx = .25, rely = .5, relwidth = .45, relheight = .7, anchor = ctk.CENTER)


    title_deck = ctk.CTkEntry(back, fg_color=dpink,border_color=ddpink,placeholder_text="Enter the title of your new deck!", placeholder_text_color=bpink, font=(coolfont,20),text_color=cream)
    title_deck.place(relx = .4, rely = .87, relwidth = .7, relheight = .1, anchor = ctk.CENTER)

    done = ctk.CTkButton(back, fg_color=dpink, hover_color=ddpink, font=(coolfont,20), text = "Finished", command=lambda: intiate_title())
    done.place(relx=.87,rely =.87,relwidth = .2, relheight =.1 , anchor = ctk.CENTER )

    back = ctk.CTkButton(main_frame, fg_color=pink, font=(coolfont, 15), text = "Back to Data Page", hover_color=dpink, command = lambda: indicator(edit))
    back.place(relx = .565, rely = .07, relwidth = .25, relheight = .07, anchor = ctk.CENTER)

def add_new_cards():
    global character_entry, meaning_entry, meaning2_entry, romaji_entry, mne_read_entry, mne_mean_entry, pic_add
    side_bar()
   
    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.5, relwidth = .81, relheight = .78, anchor = ctk.CENTER)

    pic_add = ctk.CTkLabel(back, fg_color=bpink, image = ext.add_card_image, text = "")
    pic_add.place(relx = .8, rely = .5, relwidth = .3, relheight = .9, anchor = ctk.CENTER)


    character_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Kanji:", border_color=cream, border_width=0,text_color=cream)
    character_label.place(relx = .08, rely = .08, relwidth = .1, relheight = .05 , anchor = ctk.CENTER)
    character_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="Examples: 食、方、女", placeholder_text_color=bpink, font = (coolfont,20),text_color=cream)
    character_entry.place(relx= .33, rely = .14,relwidth = .6, relheight =.07, anchor = ctk.CENTER)

    meaning_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Meaning:", border_color=cream, border_width=0,text_color=cream)
    meaning_label.place(relx = .11, rely = .23, relwidth = .15, relheight = .05 , anchor = ctk.CENTER)
    meaning_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="Examples: car, toy, walk", placeholder_text_color=bpink, font = (coolfont,20),text_color=cream)
    meaning_entry.place(relx= .28, rely = .29,relwidth = .5, relheight =.07, anchor = ctk.CENTER)

    meaning2_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Second Meaning:", border_color=cream, border_width=0,text_color=cream)
    meaning2_label.place(relx = .16, rely = .38, relwidth = .25, relheight = .05 , anchor = ctk.CENTER)
    meaning2_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="OPTIONAL", placeholder_text_color=bpink, font = (coolfont,20),text_color=cream)
    meaning2_entry.place(relx= .28, rely = .44,relwidth = .5, relheight =.07, anchor = ctk.CENTER)

    romaji_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Romaji:", border_color=cream, border_width=0,text_color=cream)
    romaji_label.place(relx = .09, rely = .53, relwidth = .12, relheight = .05 , anchor = ctk.CENTER)
    romaji_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="Examples: tsukau, nihon, ki", placeholder_text_color=bpink, font = (coolfont,17),text_color=cream)
    romaji_entry.place(relx= .28, rely = .59,relwidth = .5, relheight =.07, anchor = ctk.CENTER)

    mne_read_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Reading mnemonic:", border_color=cream, border_width=0,text_color=cream)
    mne_read_label.place(relx = .18, rely = .68, relwidth = .29, relheight = .05 , anchor = ctk.CENTER)
    mne_read_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="Put a sentence that will help u remember the reading!", placeholder_text_color=bpink, font = (coolfont,17),text_color=cream)
    mne_read_entry.place(relx= .48, rely = .74,relwidth = .9, relheight =.07, anchor = ctk.CENTER)

    mne_mean_label = ctk.CTkLabel(back, fg_color=dpink, corner_radius=5, font=(coolfont,15), anchor="w", text = "Meaning mnemonic:", border_color=cream, border_width=0,text_color=cream)
    mne_mean_label.place(relx = .18, rely = .83, relwidth = .29, relheight = .05 , anchor = ctk.CENTER)
    mne_mean_entry = ctk.CTkEntry(back, fg_color=pink,border_color=dpink, placeholder_text="Put a sentence that will help u remember the meaning!", placeholder_text_color=bpink, font = (coolfont,17),text_color=cream)
    mne_mean_entry.place(relx= .48, rely = .89,relwidth = .9, relheight =.07, anchor = ctk.CENTER)

    if title is not None:
        add_card = ctk.CTkButton(main_frame, fg_color=dpink, border_color=ddpink, border_width=2, font=(coolfont, 20), text = "Add card to " + title, hover_color= ddpink, command=lambda: add_cards(),text_color=cream)
        add_card.place(relx = .565, rely = .93, relwidth = .4, relheight = .07, anchor = ctk.CENTER)

    else:
        update = ctk.CTkButton(main_frame, fg_color = pink, font = (coolfont, 20), text = "Update Card", command=lambda: update_but(),text_color=cream,hover_color=dpink)
        update.place(relx = .415, rely = .93, relwidth = .3, relheight = .07, anchor = ctk.CENTER)
        delete = ctk.CTkButton(main_frame,fg_color=dpink, font = (coolfont, 20),text = "Delete Card", command=lambda: delete_button(),text_color=cream,hover_color=ddpink)
        delete.place(relx = .715, rely = .93, relwidth = .2, relheight = .07, anchor = ctk.CENTER)


    back = ctk.CTkButton(main_frame, fg_color=pink, font=(coolfont, 15), text = "Back to Data Page", hover_color=dpink, command = lambda:(deck_check(), indicator(edit)),text_color=cream)
    back.place(relx = .565, rely = .07, relwidth = .25, relheight = .07, anchor = ctk.CENTER)

def delete_deck():
    global del_button_1, del_button_2, del_button_3,kai_picture
    side_bar()

    delete_label = ctk.CTkLabel(main_frame, fg_color = bpink, border_width=3, border_color=ddpink,text = "")
    delete_label.place(relx=0.565,rely=.4,relwidth=.7,relheight=.55, anchor = ctk.CENTER)  

    kai_bubble = ctk.CTkLabel(delete_label, fg_color=cream, border_color=pink,wraplength = 275, border_width=3,text_color=dpink, font = (coolfont, 20), text = "Make sure you are absolutely confident you're ready to delete. This action is permanent!")
    kai_bubble.place(relx = .34,rely=.25,relheight=.45,relwidth = .56, anchor = ctk.CENTER)   

    kai_picture = ctk.CTkLabel(delete_label, fg_color=bpink, image = ext.delete_image, text = "") 
    kai_picture.place(relx=.83,rely=.5,relwidth = .3,relheight=0.95, anchor = ctk.CENTER)

    delete_c = ctk.CTkFrame(delete_label, fg_color=pink, corner_radius=3, border_color = dpink, border_width=2)
    delete_c.place(relx=.35,rely=.74, relwidth = .65, relheight = .45, anchor = ctk.CENTER)

    del_button_1 = ctk.CTkButton(delete_c,fg_color=dpink, border_color = ddpink, border_width=2, font = (coolfont, 20), hover_color=ddpink, command=lambda: DELETE_BUTTUN_FUNC_p1(ext.title1, 1))
    del_button_2 = ctk.CTkButton(delete_c,fg_color=dpink, border_color = ddpink, border_width=2,font = (coolfont, 20), hover_color=ddpink, command=lambda: DELETE_BUTTUN_FUNC_p1(ext.title2, 2))
    del_button_3 = ctk.CTkButton(delete_c,fg_color=dpink, border_color = ddpink, border_width=2,font = (coolfont, 20), hover_color=ddpink, command=lambda: DELETE_BUTTUN_FUNC_p1(ext.title3,3))

    back = ctk.CTkButton(main_frame, fg_color=pink, font=(coolfont, 15), text = "Back to Data Page", hover_color=dpink, command = lambda: indicator(edit))
    back.place(relx = .565, rely = .07, relwidth = .25, relheight = .07, anchor = ctk.CENTER)

    

    if ext.ext1 == "N":
        del_button_1.configure(text = ext.title1)
        del_button_1.pack(fill = "x", padx = 10,pady = 9, ipady = 10)
    if ext.ext2 == "N":
            del_button_2.configure(text = ext.title2)
            del_button_2.pack(fill = "x", padx = 10,pady = 5, ipady = 10)
    if ext.ext3 == "N":
            del_button_3.configure(text = ext.title3)
            del_button_3.pack(fill = "x", padx = 10,pady = 5, ipady = 10)

    
def whackaa():
    global start, count_downa,count_down, kanji_label,nine_grid, timer,kai_back,kai_talk
    side_bar()
    
    header = ctk.CTkLabel(main_frame, fg_color = cream, font=(coolfont,15), text = "Stage 4: Whack the Reading!", text_color=dpink, corner_radius=5,border_width=3,border_color=dpink)
    header.place(relx=.565, rely=.07,relwidth = .4,relheight =.07, anchor = ctk.CENTER)
            
    back = ctk.CTkFrame(main_frame, fg_color = bpink, corner_radius=5, border_width=5,border_color=dpink)
    back.place(relx = .565, rely=.54, relwidth = .81, relheight = .84, anchor = ctk.CENTER)

    divida = ctk.CTkFrame(back, fg_color=dpink)
    divida.place(relx = .565, rely=.5, relwidth = .0035,relheight = .99, anchor = ctk.CENTER)
    
    kai_back = ctk.CTkLabel(back, fg_color=bpink,image = ext.meaning_begin_image,text = "",border_color=dpink,corner_radius=5)
    kai_back.place(relx = .78, rely=.5, relwidth = .42,relheight = .97, anchor = ctk.CENTER)

    if ext.mode == "D":
            kai_back.active_pil_image = ext.meaning_begin_image._dark_image
    else:
            kai_back.active_pil_image = ext.meaning_begin_image._light_image

    kai_talk = ctk.CTkLabel(kai_back,fg_color = pink, border_color=cream , border_width=3,corner_radius=5, text = "The learning continues! Press the start button!",wraplength=200,font=(coolfont,20),text_color = cream)
    kai_talk.place(relx = .5,rely=.2,relwidth = .9,relheight = .35,anchor = ctk.CENTER)

    nine_grid = ctk.CTkFrame(back,fg_color=bpink)
    nine_grid.place(relx=.2825, rely= .63, relwidth = .5, relheight = .5, anchor = ctk.CENTER)

    timer = ctk.CTkLabel(back, fg_color=dpink,corner_radius=10, border_color=ddpink,border_width=2,font=(coolfont,20), text = "", text_color = cream)
    timer.place(relx = .2825, rely=.31, relwidth = .5, relheight = .1, anchor = ctk.CENTER)

    kanji_label = ctk.CTkLabel(back, fg_color=ddpink, font = (coolfont,50),corner_radius=5, border_color =cream, border_width=3,text_color = cream, text = "")
    kanji_label.place(relx = .2825, rely = .15, relwidth = .5,relheight = .2, anchor = ctk.CENTER )
    

    start = ctk.CTkButton(back, fg_color=cream,font=(coolfont,20), text = "Start", command=lambda: start_goo(3), text_color=dpink, hover_color=linen)
    start.place(relx = .2825, rely = .93, relwidth = .4, relheight = .08, anchor = ctk.CENTER)

    count_down = ctk.CTkFrame(main_frame, fg_color=brown, corner_radius=5, border_color=dbrown,border_width=4)

    
    count_downa = ctk.CTkLabel(count_down, fg_color=brown, corner_radius=5, border_color=dbrown,border_width=4, font=(coolfont,100),text_color=cream)
    count_downa.place(relx = .5, rely = .5, relwidth = 1, relheight = 1.01, anchor = ctk.CENTER)

    def ninebynine():
        global kanji_label,nine_grid, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button

        for i in range(3):
            nine_grid.grid_columnconfigure(i, weight=1)
            nine_grid.grid_rowconfigure(i, weight=1)

        one_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink, state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(one_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        one_button.grid(row=0, column=0, padx=5, pady=5,sticky = "nsew")

        two_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text ="Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(two_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        two_button.grid(row=0, column=1, padx=5, pady=5,sticky = "nsew")

        three_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(three_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        three_button.grid(row=0, column=2, padx=5, pady=5,sticky = "nsew")

        four_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(four_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        four_button.grid(row=1, column=0, padx=5, pady=5,sticky = "nsew")

        five_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink, state = "disabled",text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(five_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button,indicator,kanji_mid,kai_talk,kai_back, resize))
        five_button.grid(row=1, column=1, padx=5, pady=5,sticky = "nsew")

        six_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(six_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button,indicator,kanji_mid,kai_talk,kai_back, resize))
        six_button.grid(row=1, column=2, padx=5, pady=5,sticky = "nsew")

        seven_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(seven_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        seven_button.grid(row=2, column=0, padx=5, pady=5,sticky = "nsew")

        eight_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink, state = "disabled",text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(eight_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        eight_button.grid(row=2, column=1, padx=5, pady=5,sticky = "nsew")

        nine_button = ctk.CTkButton(nine_grid, fg_color=dpink, corner_radius=100, border_color=ddpink,state = "disabled", text = "Waiting...", border_width=5, hover_color=ddpink, font = (coolfont,15), command=lambda: k.reading_press(nine_button,threebythree,timer,kanji_label,window,start,button_list, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back, resize))
        nine_button.grid(row=2, column=2, padx=5, pady=5,sticky = "nsew")

    ninebynine()

    
start_up()

def switch():
    if theme.get() == 1:
        ctk.set_appearance_mode("Dark")
        ext.mode = "D"
    else:
        ctk.set_appearance_mode("Light")
        ext.mode = "L"

def deck_check():
    global deck,deckc

    if deck == []:
                if deckc == "1":
                    ext.deck_n["ext_1"] = []
                    ext.title1 ="Empty deck"
                    ext.ext1 = "Y"
                if deckc == "2":
                    ext.deck_n["ext_2"] = []
                    ext.title2 ="Empty deck"
                    ext.ext2 = "Y"
                if deckc == "3":
                    ext.deck_n["ext_3"] = []
                    ext.title3 ="Empty deck"
                    ext.ext3 = "Y"

    print(deck)
    print(deckc)


def add_deck_rev():
    global options
    c_dec = options.get()
    ext.c_deck = c_dec.rsplit(" ", 1)[0]
    print("LETS CHECK")
    print(ext.c_deck)
    print("LETS CHECK")
    if ext.c_deck == "None":
        options.configure(fg_color=ext.wrong,button_color=ext.wrong,button_hover_color=ext.dwrong, dropdown_fg_color=ext.wrong,dropdown_hover_color=ext.dwrong)
    elif c_dec == "Nothing to review!!":
        ext.rn = "kai"
        indicator(finished)
    else:
        indicator(kanji_m)
        kp.load_new_deck_0(m_target_l, m_one, m_two,m_three, m_four, m_target_lt, m_romaji, indicator, finished)

def add_deck_revt():
    global options
    c_dec = options.get()
    ext.c_deck = c_dec.rsplit(" ", 1)[0]
    print("LETS CHECK")
    print(ext.c_deck)
    print("LETS CHECK")
    if ext.c_deck == "None":
        options.configure(fg_color=ext.wrong,button_color=ext.wrong,button_hover_color=ext.dwrong, dropdown_fg_color=ext.wrong,dropdown_hover_color=ext.dwrong)
    elif c_dec == "Nothing to review!!":
            ext.rn = "kai"
            indicator(finished)
    else:
        indicator(kanji_mt)
        kp.load_new_deck_0(m_target_l, m_one, m_two,m_three, m_four, m_target_lt, m_romaji, indicator, finished)

def config():
    global options
    options.configure(fg_color=pink,button_color=pink, values = ["None"], font = (coolfont, 15), button_hover_color=dpink, dropdown_fg_color=dpink,dropdown_hover_color=ddpink)

def DELETE_BUTTUN_FUNC_p1(num,extt):

    are_u = ctk.CTkFrame(main_frame, fg_color=grey)
    are_u.place(relx = .565,rely=.82, relwidth = .65, relheight = .25, anchor = ctk.CENTER)
    
    SURE = ctk.CTkLabel(are_u, fg_color = dgrey, text = "Are you sure you want \nto delete " + num + "?", font = (coolfont,20),text_color=cream)
    SURE.pack(fill = "x", padx = 10, pady = 5, ipady = 40)
    
    yes = ctk.CTkButton(are_u, fg_color=ext.right, text = "YES", hover_color=ext.dright, font = (coolfont,20), command = lambda: yes(extt))
    yes.pack(fill = "x", expand = "True", side = "left", padx = 20, ipady = 15, pady=10)
    
    no = ctk.CTkButton(are_u, fg_color=ext.wrong, text = "NO", hover_color=ext.dwrong, font = (coolfont,20), command=lambda: no())
    no.pack(fill = "x", expand = "True", side = "right", padx = 20, ipady = 15, pady = 10)

    def yes(extt):   
        if extt == 1:
            ext.deck_n["ext_1"] = []
            ext.title1 ="Empty deck"
            ext.ext1 = "Y"
        if extt == 2:
            ext.deck_n["ext_2"] = []
            ext.title2 ="Empty deck"
            ext.ext2 = "Y"
        if extt == 3:
            ext.deck_n["ext_3"] = []
            ext.title3 ="Empty deck"
            ext.ext3 = "Y"

        indicator(delete_deck)

    def no():
        are_u.place_forget()

def start_goo(num):
    global start, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button,kai_back,kai_talk
    start.configure(state = "disabled", text = "")
    count_down.place(relx = .565, rely = .5, relwidth = .5, relheight = .3, anchor = ctk.CENTER)


    
    count_downa.configure(text = num)

    num  = num - 1
    
    
    k.time_left = 10

    if num >=0 :
        start.after(1000, lambda: start_goo(num))
    else:
        start.after(1000,lambda: (count_down.place_forget(), k.whacka_start(threebythree, timer, kanji_label,window,start, one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button, indicator,kanji_mid,kai_talk,kai_back,resize),unlock(), change()))

def unlock():
    one_button.configure(state = "normal")
    two_button.configure(state = "normal")
    three_button.configure(state = "normal")
    four_button.configure(state = "normal")
    five_button.configure(state = "normal")
    six_button.configure(state = "normal")
    seven_button.configure(state = "normal")
    eight_button.configure(state = "normal")
    nine_button.configure(state = "normal")

def change():
    global kai_back,kai_talk
    kai_back.configure(image = ext.meaning_idle_image)
    if ext.mode == "D":
        kai_back.active_pil_image = ext.meaning_idle_image._dark_image
    else:
        kai_back.active_pil_image = ext.meaning_idle_image._light_image
    resize()
    kai_talk.configure(text = "What could it be....")

def threebythree(text1,text2,text3,text4,text5,text6,text7,text8,text9,text1_5,text2_5,text3_5,text4_5,text5_5,text6_5,text7_5,text8_5,text9_5):
    global one_button,two_button,three_button,five_button,four_button,six_button,seven_button,eight_button,nine_button
    
    one_button.configure(text = text1 + "\n(" + text1_5 + ")")
    two_button.configure(text = text2 + "\n(" + text2_5 + ")")
    three_button.configure(text = text3 + "\n(" + text3_5 + ")")
    five_button.configure(text = text4 + "\n(" + text4_5 + ")")
    four_button.configure(text = text5 + "\n(" + text5_5 + ")")
    six_button.configure(text = text6 + "\n(" + text6_5 + ")")
    seven_button.configure(text = text7 + "\n(" + text7_5 + ")")
    eight_button.configure(text = text8 + "\n(" + text8_5 + ")")
    nine_button.configure(text = text9 + "\n(" + text9_5 + ")")

def continue_view(chosen_deck):
    global loading
    if not chosen_deck or loading:
        return

    try:
        _, bottom_pos = view_frame._scrollbar.get()
    except Exception as e:
        return

    print(bottom_pos)
    if bottom_pos > 0.85:
        loading = True
        nextbatch(chosen_deck)

def idk_why_i_had_to_make_this_a_function():
    global loading
    loading = False

def nextbatch(chosen_deck):
    global serial, amount, loading
    try:
        if isinstance(chosen_deck, str) and chosen_deck in ext.deck_n:
            deck = ext.deck_n[chosen_deck]
        else:
            deck = chosen_deck

        start_idx = serial - 1
        amount = serial + 8

        for offset, card in enumerate(deck[start_idx:]):
            if serial >= amount:
                break
            index = start_idx + offset
            view_packing(card, serial, index)
            serial += 1
    finally:
        loading = False

def update_but():
    global deck, character_entry, meaning_entry, meaning2_entry, romaji_entry, mne_read_entry, mne_mean_entry,index,deckc
    
    character = character_entry.get().strip()
    if character == "":
        character_entry.configure(placeholder_text = "Please input a character!", placeholder_text_color = ext.dwrong)
        return
    else:
        radical = RADICAL_DB.get(character, [])

    meaning = meaning_entry.get().strip()
    if meaning == "":
        meaning_entry.configure(placeholder_text = "Please put a meaning!", placeholder_text_color = ext.dwrong)
        return
    meaning2 = meaning2_entry.get()
    if meaning2 == "":
        meaning2 = None

    romaji_en = romaji_entry.get().lower().strip()
    if romaji_en == "":
        romaji_entry.configure(placeholder_text = "Please put a romaji spelling!", placeholder_text_color = ext.dwrong)
        return

    hiragana = jaconv.alphabet2kana(romaji_en)
    print(hiragana)
    for letter in letter_list:
        if letter in hiragana:
            romaji_entry.delete(0,"end")
            romaji_entry.configure(placeholder_text = "Please make sure you typed the romaji correctly", placeholder_text_color = ext.dwrong)
            return


    mne_read = mne_read_entry.get()
    if mne_read == "":
        mne_read_entry.configure(placeholder_text = "Please put a reading mnemonic. It will help!", placeholder_text_color = ext.dwrong)
        return

    mne_mean = mne_mean_entry.get()
    if mne_mean == "":
            mne_mean_entry.configure(placeholder_text = "Please put a meaning mnemonic. It will help!", placeholder_text_color = ext.dwrong)
            return

    new_dict = {"character" : character,
                "meaning" : meaning,
                "meaning2": meaning2,
                "hiragana" : hiragana,
                "romaji" : romaji_en,
                "type" : None,
                "radicals": radical,
                "status_reading": 0,
                "due_time_reading": None,
                "status_meaning": 0,
                "due_time_meaning": None,
                "mnemonic_reading": mne_read,
                "mnemonic_meaning": mne_mean}

    
    if deckc == "1":
        CD.Extra_1[index] = new_dict
    if deckc == "2":
            CD.Extra_2[index] = new_dict
    if deckc == "3":
            CD.Extra_3[index] = new_dict
    indicator(view)
    view_load(deck)

def delete_button():
    global index
    del deck[index]
    if len(deck) == 0:
        if deck == ext.deck_n["ext_1"]:
            ext.ext1 = "Y"
            ext.title1 = "Empty Deck"
        if deck == ext.deck_n["ext_2"]:
            ext.ext2 = "Y"    
            ext.title2 = "Empty Deck"
        if deck == ext.deck_n["ext_3"]:
            ext.ext3 = "Y"
            ext.title3 = "Empty Deck"
            
    indicator(view)
    view_load(deck)


def view_load(chosen_deck):
    global cover_,serial,chosen_decks, deck, loading

    loading = False
    cover_ = ctk.CTkFrame(window, fg_color=linen, border_color=brown, border_width=15)
    cover_.place(relx = 0.5, rely =0.5, relwidth =1.005, relheight = 1.005, anchor = ctk.CENTER)

    try:
        deck = ext.deck_n[chosen_deck]
    except:
            for name, deck_test in ext.deck_n.items():
                    if chosen_deck == deck_test:
                        chosen_deck = name
    
    
    chosen_decks = chosen_deck
    k.current_deck = chosen_deck
    serial = 1
    print(chosen_decks)


    window.bind_all("<MouseWheel>", lambda event: continue_view(chosen_decks))
    view_frame._scrollbar.bind("<ButtonRelease-1>",lambda event: continue_view(chosen_decks),)

    
    for index, card in enumerate(deck):
        if serial > 8:
            break
        else:
            view_packing(card, serial,index)
            serial += 1


    view_frame.update_idletasks()
    window.after(200, lambda: cover_.place_forget())

def side_label(page):
    global hira_l, kana_l, kanji_l, start_l
    if page == hira_mid or page == hira_m or page == hira_t:
        hira_l.configure(fg_color = brown)
    if page == kana_mid or page == kana_m or page == kana_t:
        kana_l.configure(fg_color = brown)
    if  page == kanji_mr:
        kanji_l.configure(fg_color = brown)
    if page == kanji_mid or page == kanji_m:
        kanji_nr_l.configure(fg_color = brown)
    if page == about:
        about_l.configure(fg_color = brown)
    if page == user_s:
        user_s_l.configure(fg_color = brown)
    if page == prefrences:
        learning_l.configure(fg_color = brown)


def intiate_title():
    global title, ext_1_go,ext_2_go,ext_3_go, title1, deck, ext_1_view,ext_2_view,ext_3_info,deckc

    title = ""
    title = title_deck.get()

    if title == "":
        title_deck.configure(placeholder_text = "Please put a title!", placeholder_text_color = ext.dwrong)
        return
    elif title == ext.title1 or title == ext.title2 or title == ext.title3:
        title_deck.delete(0, ctk.END)
        title_deck.configure(placeholder_text = "You've already used that title!", placeholder_text_color = ext.dwrong)
        return
    
    if ext.ext1 == "Y":
        ext.ext1 = "N"
        ext_1_go.configure
        ext.title1 = title
        deck =  ext.deck_n["ext_1"]
        deckc = "1"
        indicator(add_new_cards)


    elif ext.ext2 == "Y":
        ext.ext2 = "N"
        ext_2_go.configure
        ext.title2 = title
        deck =  ext.deck_n["ext_2"]
        deckc = "2"
        indicator(add_new_cards)


    elif ext.ext3 == "Y":
            ext.ext3 = "N"
            ext_3_go.configure
            ext.title3 = title
            deck =  ext.deck_n["ext_3"]
            deckc = "3"
            indicator(add_new_cards)

    else:
        print("uhm")
        print(ext.ext1)
        print(ext.ext2)
        print(ext.ext3)
    
    


def add_cards():
    global deck, character_entry, meaning_entry, meaning2_entry, romaji_entry, mne_read_entry, mne_mean_entry
    
    character = character_entry.get().strip()
    if character == "":
        character_entry.configure(placeholder_text = "Please input a character!", placeholder_text_color = ext.dwrong)
        return
    else:
        radical = RADICAL_DB.get(character, [])

    meaning = meaning_entry.get().strip()
    if meaning == "":
        meaning_entry.configure(placeholder_text = "Please put a meaning!", placeholder_text_color = ext.dwrong)
        return
    meaning2 = meaning2_entry.get()
    if meaning2 == "":
        meaning2 = None

    romaji_en = romaji_entry.get().lower().strip()
    if romaji_en == "":
        romaji_entry.configure(placeholder_text = "Please put a romaji spelling!", placeholder_text_color = ext.dwrong)
        return

    hiragana = jaconv.alphabet2kana(romaji_en)
    print(hiragana)
    for letter in letter_list:
        if letter in hiragana:
            romaji_entry.delete(0,"end")
            romaji_entry.configure(placeholder_text = "Please make sure you typed the romaji correctly", placeholder_text_color = ext.dwrong)
            return


    mne_read = mne_read_entry.get()
    if mne_read == "":
        mne_read_entry.configure(placeholder_text = "Please put a reading mnemonic. It will help!", placeholder_text_color = ext.dwrong)
        return

    mne_mean = mne_mean_entry.get()
    if mne_mean == "":
            mne_mean_entry.configure(placeholder_text = "Please put a meaning mnemonic. It will help!", placeholder_text_color = ext.dwrong)
            return

    new_dict = {"character" : character,
                "meaning" : meaning,
                "meaning2": meaning2,
                "hiragana" : hiragana,
                "romaji" : romaji_en,
                "type" : None,
                "radicals": radical,
                "status_reading": 0,
                "due_time_reading": None,
                "status_meaning": 0,
                "due_time_meaning": None,
                "mnemonic_reading": mne_read,
                "mnemonic_meaning": mne_mean}

    if deckc == "1":
            CD.Extra_1.append(new_dict)
    if deckc == "2":
                CD.Extra_2.append(new_dict)
    if deckc == "3":
                CD.Extra_3.append(new_dict)

    character_entry.delete(0,"end")
    meaning_entry.delete(0,"end")
    meaning2_entry.delete(0,"end")
    romaji_entry.delete(0,"end")
    mne_read_entry.delete(0,"end")
    mne_mean_entry.delete(0,"end")
    print(deck)

def loadingg(numm):
    global cover_time
    if cover and cover.winfo_exists():
        if numm == "one":
            cover.configure(image = ext.loading1_image)
            if ext.mode == "D":
                cover.active_pil_image = ext.loading1_image._dark_image
            else:
                cover.active_pil_image = ext.loading1_image._light_image
            resize()
            cover_time = window.after(200, lambda: loadingg("two"))
            cover.update_idletasks()
            print("hello")
            
        elif numm == "two":
            cover.configure(image = ext.loading2_image)
            if ext.mode == "D":
                cover.active_pil_image = ext.loading2_image._dark_image
            else:
                cover.active_pil_image = ext.loading2_image._light_image
            resize()
            print("hello2")
            cover_time = window.after(200, lambda: loadingg("three"))
            cover.update_idletasks()
            
        elif numm == "three":
            cover.configure(image = ext.loading3_image)
            if ext.mode == "D":
                cover.active_pil_image = ext.loading3_image._dark_image
            else:
                cover.active_pil_image = ext.loading3_image._light_image
            resize()
            cover_time = window.after(200, lambda: loadingg("one"))
            cover.update_idletasks()
            
    else:
        print("help")



def indicator(page):
    global ghost_pic,theme,cover
    if not window.winfo_exists():
        return
    ext.streak = 0
    ext.t_streak = 0
    cover = ctk.CTkLabel(window, fg_color=linen, border_color=brown, border_width=15, text = "", image = None)
    cover.place(relx=0.5, rely=0.5, relwidth=1.005, relheight=1.005, anchor=ctk.CENTER)
    cover.lift()
    if page == about:
        loadingg("one")
    window.update()

    for child in main_frame.winfo_children():
        child.destroy()
        
    
    page()


    resize()
    if cover_time:
        window.after_cancel(cover_time)
    cover.update_idletasks()
    if page == edit:
            k.update(n_5_info,n_4_info,n_3_info,n_2_info,n_1_info, ext_1_info,ext_2_info,ext_3_info,n_5_go,n_4_go,n_3_go,n_2_go,n_1_go,ext_1_go,ext_2_go,ext_3_go)
    cover.place_forget()
    



def resize_static(label, image, per, min_h, mode, min_w, text_label,full):
    global cover 

    if label is not None and label is cover:
        if image is None:
            active_pil = getattr(label, "active_pil_image", None)
        if active_pil is None:
            return
    
    if full == "just_text" and text_label:
            try:
                if not text_label.winfo_exists():
                    return
            except Exception:
                return
            win_w = window.winfo_width()
            label_size = win_w * 0.78
            new_wrap = max(200, int(label_size * 0.60))
            text_label.configure(wraplength = new_wrap)
            return
    elif full == "button":

        if label is None:
            return
        try:
            if not label.winfo_exists() or not label._text_label.winfo_exists():
                return
        except Exception:
            return
        btn_w = label.winfo_width()
        if btn_w <= 1:
            btn_w = int(window.winfo_width() * 0.35)
        new_wrap = max(50, btn_w - 30)
        if min_w:
            new_wrap = min(new_wrap, min_w)
        label._text_label.configure(wraplength=new_wrap)
        return

    win_w = window.winfo_width()
    win_h = window.winfo_height()
    
    if win_h <= 100 or win_w <= 100:
        return
    
    if label is None:
        return

    try:
        if not label.winfo_exists():
            return
    except Exception:
        return
    
    try:
        light_pil = image._light_image
        dark_pil = image._dark_image
    except Exception:
        light_pil = label.active_pil_image
        dark_pil = label.active_pil_image

    orig_w, orig_h = light_pil.size
    aspect_ratio = orig_w / orig_h

    if mode == "h":
        new_h = max(min_h, int(win_h * per))
        new_w = int(new_h * aspect_ratio)
    else:
        new_w = max(min_w, int(win_w * per))
        new_h = (int(new_w / aspect_ratio))
    
    if full == True:
        new_wrap = max(200, int(new_w * 0.90) - 60)
        if label:
            label.configure(width=new_w, height=new_h)
        if text_label:
            text_label.configure(wraplength = new_wrap)
    if full == False:
        new_wrap = max(200, int(new_w * 0.50) - 40)
    
        if label:
            label.configure(width=new_w, height=new_h)
        if text_label:
            text_label.configure(wraplength = new_wrap)

    scaled_img = ctk.CTkImage(
        light_image=light_pil,
        dark_image=dark_pil,
        size=(new_w, new_h)
    )

    label.configure(image=scaled_img)
    label.image_ref = scaled_img

def edit_card(i):
    global deck,index
    indicator(add_new_cards)
    card = deck[i]
    index = i
    character_entry, meaning_entry, meaning2_entry, romaji_entry, mne_read_entry, mne_mean_entry
    character_entry.insert(0, card["character"])
    meaning_entry.insert(0, card["meaning"])
    if card["meaning2"]:
        meaning2_entry.insert(0, card["meaning2"])
    romaji_entry.insert(0, card["romaji"])
    mne_read_entry.insert(0, card["mnemonic_reading"])
    mne_mean_entry.insert(0, card["mnemonic_meaning"])


def resize(e=None):
    if e is not None and e.widget != window:
            return

    resize_static(ghost_pic, ext.ghost_mid_image, per = 0.62, min_h=350, mode = "h", min_w=0, text_label=None, full = False)
    resize_static(chest_pic,ext.chest_mid_image, per=0.61, min_h=350, mode="h", min_w=0, text_label=None, full = False)
    resize_static(kai_pic,ext.kai_mid_image, per=0.54, min_h=350, mode="h", min_w=0, text_label=None, full = False)
    resize_static(kai_picr,ext.kai_mid_rimage,per=0.33,min_h=300,mode = "h", min_w=0, text_label=None, full = False)
    resize_static(k_feedback,None, per = 0.425, min_h=0, mode="w", min_w=608,text_label = k_feedback_label, full = False)
    resize_static(k_feedback_t,None, per = 0.4, min_h=0, mode="w", min_w=608, text_label = k_feedback_label_t, full = False)
    resize_static(feedback,None, per = 0.39, min_h=0, mode="w", min_w=608,text_label=feedback_label, full = False)
    resize_static(feedback_t,None, per = 0.425, min_h=0, mode="w", min_w=608,text_label=feedback_label_t, full = False)
    resize_static(mr_feedback_t,None, per = 0.425, min_h=0, mode="w", min_w=608,text_label=mr_feedback_label_t, full = False)
    resize_static(mr_feedback,None, per = 0.39, min_h=0, mode="w", min_w=608,text_label=mr_feedback_label, full = False)   
    resize_static(m_feedback,None, per = 0.39, min_h=0, mode="w", min_w=608,text_label=m_feedback_label, full = False)
    resize_static(m_feedback_t,None, per = 0.39, min_h=0, mode="w", min_w=608,text_label=m_feedback_label_t, full = False)
    resize_static(chest_text,ext.chest_text_image,per=0.32,min_h = 240, mode = "w", min_w=462, text_label=chest_text_text, full = True) 
    resize_static(ghost_text,image=ext.ghost_text_image,per=0.32,min_h = 240, mode = "w", min_w = 462, text_label=ghost_text_text, full = True)
    resize_static(kai_text,image=ext.kai_text_image,per=0.31,min_h = 240, mode = "w", min_w = 462, text_label=kai_text_text, full = True)
    resize_static(finished_pic,None,per= .45,min_h=None,mode = "w",min_w=648,text_label=None, full = False)
    resize_static(kai_back,None,per = .55,min_h=494,mode="h", min_w=0,text_label=kai_talk, full = False)
    resize_static(pic_kai,ext.edit_image,per = .45,min_h=0,mode = "w", min_w=656,text_label=actual, full = False)
    resize_static(None, image = None, per = 0, min_h=0, mode = "w", min_w = 0, text_label = kai_textr, full = "just_text")
    resize_static(pic,image = ext.new_deck_image,per = .425, min_h=None, min_w=591, mode  = "w", text_label=pic_label, full = False)
    resize_static(pic_add, image = ext.add_card_image, per = .45, min_h=421, mode = "h", min_w = None, text_label=None, full = False)
    resize_static(cover,image=None,per=.54,min_h = 0, mode = "w", min_w=810,text_label=None, full = False)
    resize_static(kai_picture,image=ext.delete_image,per = .36, min_h=314, mode = "h", min_w=0, text_label=None, full = False)
    resize_static(intro_label,image=ext.intro_image,per = .52,min_h=0,mode="w",min_w=729, text_label=None, full = False)
    resize_static(m_one,image=None,per = .6, min_h=314, mode = "h", min_w=0, text_label=None, full = "button")
    resize_static(m_two,image=None,per = .6, min_h=314, mode = "h", min_w=0, text_label=None, full = "button")
    resize_static(m_three,image=None,per = .6, min_h=314, mode = "h", min_w=0, text_label=None, full = "button")
    resize_static(m_three,image=None,per = .6, min_h=314, mode = "h", min_w=0, text_label=None, full = "button")


def on_closing():
    CD.save_character_data()
    
 
    ext.save_user_profile()

    k.save_user_profile()
    
    print("Everything saved! Closing app.")
    window.destroy()


window.protocol("WM_DELETE_WINDOW", on_closing)

window.bind("<Configure>", resize)



window.mainloop()



