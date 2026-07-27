# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define p = Character("[name]", color = "#ffffff")
define c = Character("Cecilia", color = "#ffffff")
define n = Character("Tita Nat", color = "#ffffff")
define u = Character("???", color = "#ffffff")

image village = Transform("village.png", xysize=(1920,1080))
image garage = Transform("garage.png", xysize=(1920,1080))
image school = Transform("school.png", xysize=(1920,1080))
image lane = Transform("lane.png", xysize=(1920,1080))

default checked_rack = False
default checked_mug = False
default checked_sketchbook = False
default bought = None

define scene_fade = Fade(2.0, 1.0, 2.0)

init python:

    def go_next():
        if store.checked_rack and store.checked_mug and store.checked_sketchbook:
            renpy.jump("find_guitar")
        else:
            renpy.jump("checkout")

    renpy.music.register_channel("music1", mixer="music", loop=True, stop_on_mute=True, tight=False, file_prefix='', file_suffix='', buffer_queue=True)

    def audio_crossFade(fadeTime, music):
        oldChannel = None
        newChannel = None
        if renpy.music.get_playing(channel="music") is not None and renpy.music.get_playing(channel="music1") is None:
            oldChannel = "music"
            newChannel = "music1"
        elif renpy.music.get_playing(channel="music") is None and renpy.music.get_playing(channel="music1") is not None:
            oldChannel = "music1"
            newChannel = "music"
        elif renpy.music.get_playing(channel="music") is None and renpy.music.get_playing(channel="music1") is None:
            oldChannel = None
            newChannel = "music"
            
        if oldChannel is not None:
            renpy.music.stop(channel= oldChannel, fadeout=fadeTime)
            
        if newChannel is not None:
            renpy.music.play(music, channel=newChannel, loop=None,fadein=fadeTime)

screen garage_select_screen():

    text "{color=#ffffff}{i}Click an area with a white outline.{/i}{/color}":
        anchor(0.5, 0.5)
        pos(325, 1000)

    imagebutton:
        focus_mask True
        idle "clothes outline.png"
        anchor(0.5, 0.5)
        pos(234, 635)
        action Jump("check_rack")

    imagebutton:
        focus_mask True
        idle "table outline.png"
        anchor(0.5, 0.5)
        pos(813, 711)
        action Jump("check_mug")

    imagebutton:
        focus_mask True
        idle "box outline.png"
        anchor(0.5, 1.0)
        pos(1243, 1080)
        action Jump("check_sketchbook")

screen end_screen():

    text "{color=#ffffff}{i}fin.{/i}{/color}":
        anchor(0.5, 0.5)
        pos(1750, 950)

# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene village 

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    #show eileen happy

    # These display lines of dialogue.

    $ name = renpy.input("Enter your name {color=#7a7a7a}(Blank input will assign {i}Jasmine{/i}){/color}:", length=10)
    $ name = name.strip()
    stop music fadeout 2.0

    if not name:
        $ name = "Jasmine"

    scene black with scene_fade

    play music "school.mp3" volume 0.3 loop fadein 2

    c "Oh, shoot. It’s almost time for my exam."

    p "Oh, okay. What subject is that?"

    c "Fluid Mechanics. God, it’s been terrible."

    c "Oh yeah, before I go, I just remembered."

    c "My family’s holding a garage sale this week. Drop by when you can, okay!"

    p "Okay, but what possibly could I find from there though?"

    c "I don’t know, but remember the {i}sweater incident-{/i}"

    p "Oh my god, shut up…"

    c "Hey, I mean, it’s your chance to {i}legally{/i} get our stuff now, hahaha!"

    p "Sure, whatever."

    c "In any case, maybe you might find something you thought you didn’t need, you know?"
    
    p "Okay… I’ll drop by then."
    
    c "Okay, nice!"
    
    c "Well, I actually have to go now. We’ll be locked out even after a minute of being late."
    
    p "I see. You got this!"
    
    c "Thank you. I’ll head out now!"
    
    p "See ya."

    stop music fadeout 2

    scene village with scene_fade
    play music "calm.mp3" volume 0.3 loop fadein 2
    play sound "neighborhood.mp3" volume 0.05 loop fadein 2

    p "(Well, she told me to drop by so, drop by I shall.)"

    p "(She did tell me though that she’s unavailable today, 
        and that one of her family members will be manning 
        the garage sale in her place.)"

    p "(I honestly hope it’s not her mom though. She always 
        brings up the {i}sweater incident{/i}… It was when in grade school, 
        I visited Cecilia’s home and I was feeling cold.)"

    p "(I took a random sweater hung over a chair in the living room, and 
        I accidentally brought it home because it was so comfy I forgot I 
        was wearing it.)"

    p "(Lia told me her mom was livid since that was her favorite sweater. 
        But when she learned that I was the one who took it, she just laughed 
        it off and told me to return it the next time I visited.)"

    p "(Even until now, she still teases me about it a decade later.)"

    p "(Anyways, let’s just enter and see what they got there.)"

    scene garage with scene_fade

    u "Aba! Hello, [name]!"

    show nat laughing talking with dissolve
    p "(Speak of the devil.)"
    
    show nat laughing closed
    p "(This is Tita Natalia Bucad, Lia’s mom.)"

    p "Hi, Tita Nat! Lia told me you were having a garage sale, po."

    show nat happy talking
    n "Yes, yes! Come in. I’ll give you a discount if you buy."

    n "Feel free to look around!"

label checkout:
    
    hide nat
    call screen garage_select_screen

label check_rack:

    show nat mischievous closed
    p "No way. Is this…?"

    show nat mischievous talking
    n "Hehe, it is. That’s the sweater you “borrowed” that time ago, [name]."

    show nat mischievous closed
    p "Stopp… Well, why are you selling it?"

    show nat happy sweating talking
    n "Since I gave birth to Cecilia’s younger brother, I started to gain weight."

    n "Nako, that sweater can’t fit anymore on me, so I might as well give it away."

    show nat laughing talking
    n "I’m sure it will look the same on you now as when you wore it last time, noh? Ehe."

    show nat laughing closed
    p "(That was ten years ago!!)"

    $ store.checked_rack = True
    
    $ go_next()

label check_mug:

    show nat happy closed
    p "Wait, I recognize that…"

    show nat worried talking
    p "Oh! That’s Lia’s mug when we made matching mugs in grade school!"

    show nat happy sweating talking
    n "Ay… talaga?"

    show nat happy sweating closed
    p "Ahaha, it’s fine."

    show nat happy sweating talking
    n "We ran out of space, so Cecilia said we could just give it away."

    show nat happy sweating closed
    p "(It actually isn’t fine. How dare she.)"

    show nat happy closed
    p "To be fair, we didn’t glaze it properly at the workshop. "

    p "Are the paintbrushes part?"

    show nat happy talking
    n "Well, if you buy both the mug and the paintbrushes, I can give you a discount for the set."

    show nat happy closed
    p "(Hmm… the paintbrushes look kinda beat up, but still usable.)"

    show nat happy talking
    n "You’re taking Fine Arts, right? I’m sure they will be useful for you."

    show nat laughing talking
    n "I’m not sure if Cecilia told you about it, but she wanted to try painting because you were already good at it as a kid."

    show nat laughing closed
    p "Really?"

    show nat laughing talking
    n "Yeah. She did nothing but paint for a week, actually! Hahaha…"

    show nat happy sweating talking
    n "But I remember she got so demotivated because was trying to replicate your painting but couldn’t match it at all, so she just quit."

    show nat happy sweating closed
    p "I see… (Lia painter era… unimaginable.)"

    show nat wistful talking
    n "You’re really brave for being in the course you are. I honestly really couldn’t imagine allowing my children to go into that kind of profession."

    show nat wistful closed
    p "What do you mean, Tita?"

    show nat wistful talking
    n "Well, don’t take offense to this, but I really don’t think that there’s money in art. Or in any creative work, in general."

    n "Or at the very least, it’s hard to find a stable source of income in general. It’s a risky path I wouldn’t put my children through."

    show nat worried closed
    p "I understand that, Tita. It was quite difficult trying to convince my dad to let me take this degree."

    p "When I told him the courses I applied to, he got so mad. He was telling me that I was wasting my time and education. "

    show nat worried talking
    n "Oh dear…"

    show nat worried closed
    p "But it’s really what I wanted to do, so I stuck to it. I could be in a different course making bank, but… "

    p "…to me that would not be a life worth living."

    show nat wistful talking
    n "You’re right, anak. But I also get where your dad is coming from. Mahirap magkapera sa ganong trabaho."

    show nat wistful closed
    p "(It shouldn’t be that way, though.)"

    p "(I work as hard as any other student. I shouldn’t be told that there’s nothing for me down the line.)"

    $ store.checked_mug = True
    
    $ go_next()

label check_sketchbook:

    show nat happy closed
    p "Who owns this, Tita? I was never told anyone in your family drew."

    show nat laughing talking
    n "Oh! That belonged to my husband since high school. He’s selling this because there are a ton of other unused pages."

    show nat laughing closed
    p "Woah! He’s so good. These sketches are beautiful."

    show nat laughing talking
    n "Yeah, he used to go biking around and would sketch the places he visited."

    show nat happy closed
    p "Used to?"

    show nat exasperated talking
    n "Alam mo naman ang mga engineer. We’re so busy. We don’t have time for those kinds of hobbies."

    show nat exasperated closed
    p "I see…"

    show nat exasperated talking
    n "Plus, his family was also very strict with him. He actually wanted to take up arts too, but his parents told him to be an engineer."

    show nat wistful closed    
    p "Oh man, I could have had someone to talk to if he went to fine arts."

    show nat laughing talking
    n "Ahaha, true! Though, he’s told me he doesn’t regret taking engineering. After all, his family are all engineers too. "

    show nat laughing closed
    p "(And now this family is gonna all gonna turn into engineers.)"

    show nat happy closed
    p "Haha, it’s like a cycle po, ano?"

    show nat happy talking
    n "Quite. I mean, it’s been working very well for us. We’re living very comfortably because of what we do."

    show nat happy closed
    p "True… (Meanwhile I’m here scraping whatever I have of my allowance to buy gouache and clay… *sob*)"

    $ store.checked_sketchbook = True
    
    $ go_next()

label find_guitar:

    hide nat with dissolve

    p "(Well… there seems to be a lot of nice things they’re selling over here.)"

    p "(I wonder if I should get anythi-)"

    stop music fadeout 0.5
    play music "knock.mp3" noloop volume 0.3

    "(*bump*)" with hpunch

    p "(Shoot, I almost knocked over this… guitar.)"

    p "(Wait… Lia’s guitar? But why…)"

    show nat worried closed with dissolve
    p "…Tita, is Lia’s guitar for sale?"

    show nat worried talking
    n "Oo, why?"

    show nat worried closed
    p "Why is she selling it…?"

    show nat exasperated talking
    n "Well, it’s a long story."

    play music "sad.mp3" volume 0.3 loop fadein 2

    show nat wistful talking
    n "Cecilia got interested in the guitar at a young age. I supported her so she could perform something during family occasions too, you know? I wasn’t expecting anything serious."

    show nat exasperated talking
    n "But she started attending recitals. Then from recitals, she attended competitions, up to the national level."

    n "Of course, what kind of mother wouldn’t support her? I let her do all that, I thought she just really liked playing the guitar for fun."

    show nat wistful talking
    n "She expressed before that she wanted to pursue music, but we had to turn her down. We wanted her to go to engineering."

    show nat serious talking
    n "But, when it was time for college applications, I learned she secretly applied to a music conservatory."

    show nat serious closed
    p "(She told me about this before. I respected her decision, but I thought she would continue playing music during her studies.)"

    p "Maybe she really wanted to go pro."

    show nat angry talking
    n "But that is exactly the problem! We are a family of engineers, so…"

    show nat angry closed
    p "But Tita, that doesn’t mean she should be one too. "

    show nat angry talking
    n "Yes, but there is no future for her in this world if she does classical guitar. I love my daughter, but if she chose this path, I cannot support her."

    show nat regret talking
    n "I learned then she got accepted to that school, but I got so angry that I told her that I’m not paying for that if she chose to go there."

    show nat regret closed
    p "Why not, though? You guys are well off to support her even beyond college, no?"

    show nat regret talking
    n "Yes, but she needs to learn to make a living for herself. In this society, doing music will get her nowhere."

    n "Dapat hobby lang ‘yan."

    show nat regret closed
    p "… (Just a hobby?)"

    show nat wistful talking
    n "In any case, I’m glad she has come to her senses and chose what is good for her. I never told her to sell her guitar, but that is her decision."

    show nat wistful closed
    p "I see, po."

    p "(I understand Tita wants Lia to have a stable job and comfortable life, but her love shouldn’t be conditional to the career path Lia chooses for herself.)"

    p "(While there is truth to STEM professions being more high-in-demand recently, it doesn’t mean that the social sciences and the humanities are not worth supporting anymore. Tita Nat is only perpetuating that bias.)"

    p "(If anything, with technology rapidly growing, the social sciences and humanities are important more than ever.)"

    p "(In any case, I should check up with Lia soon. Though, I do want to buy something.)"

    $ audio_crossFade(4, "calm.mp3")

    show nat happy sweating talking
    n "Well anyways, sorry for that long story."

    show nat happy sweating closed
    p "No worries, Tita. Before I go, I’ll buy."

    show nat laughing talking
    n "Good, good! What will you get?"

    show nat happy closed
    p "(Hmm… I’m kind of on a tight budget right now. I should only buy one thing.)"

    p "(What should I get?)"

    menu:
        "Tita's sweater":
            $ store.bought = "Sweater"
            jump buy_sweater
        "Handpainted mug":
            $ store.bought = "Mug"
            jump buy_mug
        "Old sketchbook":
            $ store.bought = "Sketchbook"
            jump buy_sketchbook
        "Lia's guitar":
            $ store.bought = "Guitar"
            jump buy_guitar

label buy_sweater:
    p "I’ll get the sweater po."

    show nat laughing talking
    n "Aba! You really can’t seem to let go of that, ahaha!"

    show nat laughing closed
    p "Haha…"

    jump more_story

label buy_mug:
    p "I’ll get the handpainted mug."

    show nat happy talking
    n "Okay! It’s nice you’re keeping that as memorabilia."

    n "You know what, you can take the paintbrushes for free. We don’t have a use for it, but you might!"

    show nat happy closed
    p "Thank you so much, Tita!"

    jump more_story

label buy_sketchbook:
    p "I’ll get the sketchbook, Tita. I really like the works in here."

    show nat happy talking
    n "Really? I’ll tell your tito about that."

    show nat happy closed
    p "I can use the remaining pages too."

    show nat laughing talking
    n "It will be really useful for you then!"

    jump more_story

label buy_guitar:

    show nat worried closed
    p "I’ll get the guitar."

    show nat worried talking
    n "Oh, interesting. Why?"

    show nat wistful closed
    p "Seeing Lia play before made me interested. I just want to try it out without spending a lot."

    show nat wistful talking
    n "Okay! I’m glad someone has a use for it now."

    show nat wistful closed
    p "(...)"

    jump more_story

label more_story:

    "{i}[bought] added to inventory{/i}"

    scene black with scene_fade

    n "See you soon, [name]!"

    p "Thank you, Tita."

    stop music1 fadeout 2.0
    stop sound fadeout 2.0

    p "(…)"

    p "(That was a very interesting conversation with Tita.)"

    p "(Though I have very strong feelings about this topic, I should hear Lia’s side of things too.)"

    p "(We used to bond over our interests. I remember how passionate she was about playing the guitar up until we started college.)"

    p "(I understand her studies would make her busy, but I couldn’t imagine that she would just throw her guitar away.)"

    p "(I hope I can meet her soon so we can talk.)"

    scene school with scene_fade

    "The following day..."

    play music "school.mp3" volume 0.3 loop fadein 2
    play sound "chirping.mp3" volume 0.3 loop fadein 2

    p "(My last class is done. I don’t really have anything to do in campus now, so let’s just go home.)"

    u "[name]!"

    show lia happy closed with dissolve
    p "Lia?"

    show lia happy talking

    c "Hey! My mom told me you dropped by yesterday!"

    show lia happy closed

    p "Yeah, I did. You guys had some interesting items there."

    show lia happy talking

    c "I know, right?"

    show lia happy closed

    p "Well anyways, how was your exam?"

    show lia sad smile talking

    c "Man, I think I bombed it."

    show lia sad smile closed

    p "No… you’ll make bawi, okay! Cheer up!"

    stop music fadeout 2.0

    show lia sad closed

    c "…"

    p "Are you okay?"

    show lia sad talking

    c "Can we go somewhere that's a little more quiet?"

    show lia sad closed

    p "...Sure."

    scene lane with scene_fade

    play music "emotional.mp3" volume 0.3 loop fadein 2

    show lia sad talking

    c "…Honestly, I don’t know if I should even be here."

    c "I know I passed the entrance exam and everything. I know I’m smart enough to have gotten accepted, but…"

    show lia sad closed

    p "But…?"

    show lia sad talking

    c "I’ve just, never been into engineering."

    show lia sad closed

    p "We’re you forced to pick this course?"

    show lia sad smile talking

    c "Well… they always say it’s my choice at the end of the day, but… I know how disapproving they were when I tried to apply for music."

    show lia sad smile closed

    p "…As a creative, I totally understand you."

    show lia sad smile talking

    c "Thank you. I also get where they’re coming from. I know they want the best for me! I know music may not be as stable as engineering or med or law, but it fulfills me."

    show lia sad closed

    p "I know, Lia. It’s so unfair too, how certain courses are treated more highly than others, when all of them should be viewed as equally necessary."

    p "I wish they took your desire to go to music seriously."

    show lia sad talking

    c "Right? Hays…"

    show lia surprised closed

    p "I have a question."

    show lia surprised talking

    c "What is it?"

    show lia surprised closed

    p "If music still continues to fulfill you, why did you sell your guitar?"

    show lia happy sweating talking

    c "…Well, first and foremost, college has me through the wringer right now, so it’s hard to find the time to play."

    show lia sad smile talking

    c "And second, it hurt me to even look at it in my room, just collecting dust."

    show lia sad smile closed

    p "Oh…"

    show lia sad smile talking

    c "I feel like I left behind a piece of myself when I went into this course. But I just had to suck it up and move on, you know? If I got rid of it, I wouldn’t have to think about it anymore."

    show lia sad smile closed

    p "…"

    menu:
        "Move on":
            jump accept
        "Convince her":
            jump convince
        
label accept:

    p "I understand. It is what it is, you know?"

    show lia sad smile talking

    c "Yeah…"

    jump show_item

label convince:

    p "You don’t have to abandon what you love, Lia."

    p "As your friend, I want you to be happy.  If you still love playing the guitar, don’t give it up just because someone else disapproves."

    show lia relieved closed

    p "Don’t let anyone dictate what you should or shouldn’t do."

    show lia relieved talking

    c "…Thank you, [name]."

    show lia relieved closed

    p "Of course."

    jump show_item


label show_item:

    p "Well anyways, let me show you what I got yesterday."

    show lia surprised talking

    c "Ooh, show me!"

    menu:
        "Show [bought]":
            jump expression bought

label Sweater:

    show lia laughing talking

    c "WAHAHAHAHAHA!!"

    show lia laughing talking

    p "Hahahah, yeah."

    show lia sweet talking

    c "Damn, just looking at it makes me feel nostalgic."

    c "I remember how ridiculously big it looked on you all those years ago. Now it would be just the right size."

    show lia sweet closed

    p "Yeah. I can’t believe we’ve been friends since our childhood."

    show lia sweet talking 

    c "Right? And we’ve experienced so many things in our separate lives, yet it feels like neither of us left each other."

    show lia sweet closed

    p "Yeah. And we won’t for a very long time."

    c "Mhm."

    show lia surprised closed

    p "I'll always be here for you."

    c "…"

    show lia sweet talking

    c "…Thank you."

    show lia sweet closed

    p "Thank you also, Lia."

    jump end

label Mug:

    show lia surprised closed

    p "Now."

    p "Why did you sell this?"

    show lia happy sweating talking

    c "Umm! Sorry… We really didn’t have space in our cabinets, okay?"

    show lia happy sweating closed

    p "Fine. You’re lucky I’m keeping this."

    show lia happy sweating talking

    c "Are you mad…?"

    show lia happy sweating closed

    p "Nope. I’m just joking. At least I’ll have both matching mugs!"

    show lia relieved talking

    c "Wooh, thank god."

    show lia relieved talking

    c "Damn, just looking at it makes me feel nostalgic."

    c "I wanted to be like you, y’know? You were and still are so passionate about painting. You’re so dedicated you even made it a career."

    show lia sad smile talking

    c "I’m not as brave as you…"

    show lia sad smile closed

    p "…It’s okay, Lia. You are brave to have tried pursuing music, and you are passionate about playing the guitar. I admire you in the same way for that."

    show lia sad smile talking

    c "Really?"

    show lia sad smile closed

    p "Yeah. So don’t throw those away, please."

    show lia relieved talking

    c "…Mhm. I promise."

    jump end

label Sketchbook:

    show lia surprised talking
    c "What is this?"

    show lia surprised closed

    p "This is Tito Ben’s sketchbook."

    show lia surprised talking

    c "I knew he used to draw before, but I’ve never seen this sketchbook ever."

    show lia happy closed

    p "He’s such a good artist. He’s so cool. I also have extra pages to draw."

    show lia happy talking

    c "That good, then."

    show lia sad smile talking

    c "I feel like I have a lot of parallels with my dad. We both wanted to do something creative for our careers, but couldn’t because of what our families told us."

    show lia sad talking

    c "And just like him, I feel like I’ve abandoned my passion."

    show lia sad smile closed

    p "It’s not too late to pick it back up again. It’s not like you have to choose one or the other, you know?"

    show lia sad smile talking

    c "You’re right."
    
    jump end

label Guitar:

    show lia surprised talking

    c "Wh- That’s my guitar! Why did you get it?"

    show lia surprised closed

    p "I told your mom I was mildly interested in learning the guitar because of you."

    show lia surprised talking

    c "Well, are you?"

    show lia surprised closed

    p "Um, not really."

    show lia happy sweating talking

    c "Bruh."

    show lia happy sweating closed

    p "I just wanted to…"

    menu:
        "Give it back to you":
            jump give
        "Keep it for myself":
            jump keep

    jump end

    label give:
        
        p "…try to give it back to you, because I don’t want you to give up."

        show lia sad smile talking

        c "[name]..."

        show lia sad smile closed

        p "Or at the very least, I want you to play me something."

        p "I miss your music, Lia."

        show lia sad smile talking

        c "…Okay."

        jump give_guitar

    label keep:
        p "…keep it with me, y’know?"

        p "I’d love to keep such a beautiful instrument that had sentimental value to one of my best friends."

        show lia relieved talking

        c "It's actually reassuring to know it’s in your hands."

        show lia relieved closed

        p "And if you want to pick it up again, you’re always welcome to come over."

        show lia relieved talking

        c "Thank you, [name]."

        c "…Can I play a song?"

        show lia relieved closed

        p "Of course."

        show lia relieved talking

        c "Just to part with it..."

        show lia sad smile talking

        c "…for now."

        jump give_guitar

label give_guitar:

    show lia sad smile closed
    menu:
        "Give her the guitar":
            stop music fadeout 3

    scene black with scene_fade

    play music "waltz.mp3" volume 0.3 loop fadein 3

    "..."

    "(...How beautiful.)"

    "(You can't tell me that she lost her passion for the guitar...)"

    "(...just by the way she's playing right now.)"

    "(Maybe I'll savor this for a bit longer.)"

    "..."

    stop music fadeout 4.0

    scene lane with scene_fade

    jump end

label end:

    if bought == "Guitar":
        play music "emotional.mp3" volume 0.3 loop fadein 2
    else:
        scene black with scene_fade

        p "(We ended up talking for a pretty long while. We caught up on other parts of our lives which we missed.)"

        p "(Her expression throughout was rather focused. I hope our conversation meant something to her.)"

        scene lane with scene_fade

    show lia happy closed

    p "…It’s getting dark now."

    show lia happy talking

    c "Yeah, we should head home soon."

    show lia happy closed

    p "What will you do now, Lia?"

    show lia happy talking

    c "Well, I’m not gonna shift or anything. I’ll stay here in engineering."

    show lia happy closed

    p "I see. That’s perfectly valid too."

    show lia relieved talking

    c "But having this conversation with you made me remember what I saw earlier today."

    show lia relieved closed

    p "Which was?"

    show lia relieved talking

    c "A poster saying applications for a minor in Music Studies are open."

    show lia relieved closed

    p "Woah, will you take it?"

    show lia relieved talking

    c "I really want to."

    show lia relieved closed

    p "What will your parents think?"

    show lia sad smile talking

    c "I’ll have a dialogue with them. I want a compromise with them so I can satisfy not just them but myself too."

    show lia surprised closed

    p "Go for it!"

    show lia sweet talking

    c "Thank you. See you, [name]."

    show lia sweet closed

    p "See you."

    stop music fadeout 2

    scene black with scene_fade

    p "I hope Lia is successful when she talks with her parents."

    p "On one hand, it's a caring act for a parent to want their child to be set up for success."

    p "On the other, there is more to being fulfilled in life than just money and renown."

    p "To begin with, we live in a faulty system where many people are punished for pursuing their passions because society deems other endeavors as superior"

    p "A way to abolish that bias is through dialogue..."
    
    p "...and my friend has taken her first step."

    window hide
    show screen end_screen with Fade(0.0, 5.0, 3.0)

    pause 4.0

    # This ends the game.

    return

