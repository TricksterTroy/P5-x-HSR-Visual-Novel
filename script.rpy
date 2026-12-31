
define r = Character("Ren Amamiya", color="#FF0000")
define rt = Character("Ren Amamiya (thinking)", color="#FF0000")
define f = Character("Fuuka Yamagishi", color="#00FFEE")
define c = Character("Cyrene", color="#FF00C3")
define ryuji = Character("Ryuji Sakamoto", color="#F2F527")
define ann = Character("Ann Takamaki", color="#C91A35")
define morgana = Character("Morgana", color="#1e1e1e")
define mt = Character("Morgana (thinking)", color="#1e1e1e")
define yusuke = Character("Yusuke Kitagawa", color="#598AFF")
define makoton = Character("Makoto Niijima", color="#0e255a")
define futaba = Character("Futaba Sakura", color="#0e5a21")
define haru = Character("Haru Okumura", color="#85306a")

image bg shibuya:
    "shibuya.webp"
    xysize (1920, 1080)

image bg Leblanc:
    "leblanc.jpg"
    xysize (1920, 1080)

image c = "cyrene.webp"
image r = "ren.webp"
image f = "fuuka.webp"
image ryuji = im.Scale("ryuji.webp", 500, 750)
image ann = "ann.webp"
image morgana = "morgana.png"
image yusuke = "yusuke.png"
image makoton = "makoton.webp"
image futaba = "futaba.webp"
image haru = "haru.webp"

label start:

    # SHIBUYA SCENE

    scene bg shibuya

    show c at left
    show r at center
    show f at right

    play music "audio/tokyo daylight.mp3"

    "Saturday, 3:30 PM, Shibuya, Tokyo, Japan.."
    "3 PM.. Shibuya Station Square.."
    "People were walking around, enjoying the sunny weather. The streets were bustling with activity, and the sound of chatter filled the air."
    "And, for most students in Tokyo, specifically those that go to Shujin Academy, a prestigous prep private high school in Aoyama-Itchome.."
    "Ren had seen Fuuka in the morning in the Station Square as he switched to the Ginza Line. He made small talk, learning that she's a Persona-user before leaving to commute to Shujin."
    "He had decided that on his commute back through the Station Square, he would try to get to know Fuuka more."
    "By then, Fuuka was talking with a pink haired girl (which later he learned was Cyrene), and they eventually began discussing their roles."
    c "So what the fuck is a Shadow?"
    r "Shadows are a manifestation of a person's suppressed feelings and desires. It's like the dark side of their psyche."
    f "Yeah, Shadows are born from the negative emotions that people try to hide or ignore. They can be dangerous if left unchecked."
    r "Exactly. Shadows can take on various forms and abilities, depending on the person's inner struggles. They often represent the parts of ourselves that we don't want to acknowledge."
    f "Usually, we fight Shadows druing the Dark Hour, which is a hidden time between one day and the next. It's when the Shadows come out and prey on people's hearts. They crawl all over Tarturas, which is what Gekkoukan High School looks like druing the Dark Hour."
    r "Is that so..?"
    r "The way we do it, we use a phone app called the Metaverse Navigator, which lets us acess the Metaverse."
    r "The Metaverse is a realm based off the general public's cogniton. It's also where we, the Phantom Thieves, fight Shadows and steal the hearts of corrupt individuals."
    f "Sounds way more complicated than a 25th hour, honestly, but Tarturas is a 264 floor tower. By floor 100, we were pretty tired."
    r "You think the Dark Hour is bad? You should see the Metaverse. The main idea is Palaces, which are manifestations of a person's distorted desires. Each Palace has a ruler, which is the person whose desires are being manifested. We have to infiltrate the Palace and steal the ruler's heart to change their ways."
    r "On the flip side, there's Mementos, with no sole ruler. It's completely based off the general public's cognition. It's a place where we can fight Shadows and level up our Personas. Of course, we do that in Palaces too, but Mementos is more of a grind."
    f "Hmm."
    "The two Persona-users looked at each other, and then back at Cyrene."
    c "That sounds.. Alot worse then Amphoreus and the Eternal Recurrence."
    c "I mean, I've gone through over 36 million cycles, and watched all my friends die over and over again, but a world based off cognition sounds like a nightmare."
    c "I mean, I know what it's like to be trapped in a world that isn't real, but at least I knew it wasn't real. In the Metaverse, you don't even know if you're in the real world or not."
    c "Where are the rest of your friends? I mean, you guys are the Phantom Thieves, right? Where's the rest of your team?"
    f "*cough* Uh, well, you see.."
    r "We're.. from diffrent teams. I'm the Leader of the Phantom Thieves, and I'm pretty sure everybody else is sitting around in Cafe Leblanc, lazing around. Though.. Where did Morgana go..? I could've sworn he was in my bag-"
    c "That black cat?"
    r "You saw him?"
    c "Yeah, i saw him. I think I saw him crawl out of your bag and run off."
    r "Shit.. He dosent usually do this.. Maybe he went back to Leblanc. You see, he's kind of uhh.. a little.. Obbsessed."
    c "Obssessed..?"
    r "Yeah, it's a uhh.. Long story." 
    f "Well, I'm the Navigator for a diffrent Persona-user team, the Specialized Extracurricular Execution Squad, or SEES as we abbreviate it. We fight Shadows too, druing the Dark Hour. Our leader, Makoto.. Well, I havent seen him or the orders for like 5 days now. I think we all got split up somehow."
    r "I'll see if I could find the other Phantom Thieves in Leblanc. We'll see what we could do. Maybe the rest of your team somehow got into the Metaverse..."
    c "As for me.. I'm... Well. To put it lightly, I'm.. a bit lost. The last thing I remember was trying to put an end to the Eternal Recurrence by fighting Irontomb.."
    r "Irontomb? Who's that?"
    c "To put it into terms someone could understand.. Well... Irontomb is the computer running the Amphoreus Expirement."
    r "Uh.. What? What or who is an Amphoreus?"
    rt "(I have the feeling this is going to be a long story.. I should probably try to get these two to Leblanc so I can sit down and be comfortable.)"
    r "Uhh.. Well, for now, how about we go to Leblanc? It's a cafe in Yogen-Jaya. We can take the subway there and then walk a bit. I also wanna see if the rest of the Phantom Thieves are there, or if they somehow got split up somewhere else too."
    c "Sure, I guess. I dont really know how to get back to where I'm from, so I'll follow you for now."
    "Fuuka nods and the three of them head to the subway station."

    # TRANSITION FROM SHIBUYA TO LEBLANC

    stop music fadeout 2.0
    pause 2.0

    scene bg Leblanc with fade

    # LEBLANC SCENE

    show r at left
    show ryuji at center
    show ann at right

    play music "audio/beneath the mask.mp3" fadein 2.0

    r "Ah. You all ARE here. I was worried you guys got split up too."
    ann "Too?"
    r "Well, you see this gal Fuuka over here-"
    "Ren gestures to Fuuka, who is standing next to him."

    hide ryuji
    show f at center

    f "Hello there. I'm Fuuka Yamagishi, the Navigator for the Specialized Extracurricular Execution Squad, or SEES for short, which is another Persona-user group."
    ann "Another group of Persona-users? What the hell are you on about? I thought we were the only ones who could use Personas!"
    r "I guess we were wrong. I guess there are other groups of Persona-users out there. I guess the world is a bit bigger than we thought."

    hide f
    show ryuji at center

    ryuji "Wait, wait, wait. Hold on a second. You're telling me that there are other groups of Persona-users out there? And they have their own teams and everything?"
    r "Yeah, apparently. I guess we were wrong about being the only ones who could use Personas."
    ryuji "That's insane! I mean, I knew there were other people out there who could use Personas, but I never thought there would be entire teams of them!"

    hide r
    show morgana at left

    morgana "Oh, Skull, your pathetic. You have such a one tracked mind. You think the world revolves around us?"
    ryuji "Shut it, cat."
    morgana "I AM NOT A CAT! I AM A PERSONA USER! I HAVE A NAME! MORGANA!"
    ann "You are a cat though..."
    morgana "Lady Ann!? You too!? I thought you were on my side! I thought you understood me!"
    ann "Sorry, Morgana.. It's just the truth. Why would I deny the truth?"
    "Morgana had a look of pure betrayal on his face, his heart broken."
    mt "(I cant believe this.. My dear Lady Ann.. after all I've done! Helping Ren and that monkey Ryuji save her in Kamoshida's Palace!)"
    mt "(Healing her in battle, giving her callouts and general combat support..)"
    mt "*sigh* Dammit.. "
    hide morgana
    show r at left
    ryuji "Hey Ren, I also noticed you brought with you back a cutie!"
    "Ryuji gestured vaguely at Cyrene in the corner"
    r "Ryuji, that's not how it i-"
    ryuji "You picking up chicks? Man you got crazy ga-"
    hide ann 
    show makoton at right
    makoton "Ryuji, no. That is very rude. Do NOT continue that sentence. I will show you my fist of 'the Phantom Star' as you put it."
    ryuji "R-right.. Y-yes Makoto..."
    "Ryuji timidly backs off as he goes over to Sojiro to order a cup."
    hide makoton at right
    show c at right
    c "You sure have a.. Rambunctious group of friends, Ren."
    r "Yeah, well, that makes being Phantom Thieves more fun. Now.. What's your story?"
    c "Oh yeah, right, that!"
    c "Do you want the short version or the long version?"
    "Ren looks around Leblanc. At Morgana, then Ryuji ordering a cup from Sojiro, then to Makoto and Haru who were playfully bantering, and then at Futaba who was doing something on her laptop, before looking back at Cyrene."
    r "Well.. I guess I got time for the long version."













    return

