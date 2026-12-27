/* SEAFOAM: every spoken line in the game, scene by scene.
   Episodes 1-9 and 13 follow the episode scripts. Episodes 10-12 follow the newer timed script.
   How to edit:
     == name            starts a scene (the names are used by the choices in index.html)
     @ Place | A | B    where we are, who stands left, who stands right
     Name: words        a spoken line
     * words            narration
     [not yunoire]      put before a line to skip it when that person is Alex's romance  */
const SCRIPT = `
== arrival
@ Crew quarters | Alex |
Alex: Aeterra. A new world, a new life. With my luggage behind me, I walk down the corridors of the Sunset, looking for my room.
* The first door is the wrong one. Before I try the next, I think back to how I got here.
@ Captain's quarters | Alex | Charlotte
Alex: Hi, I'm Alex. I'm applying for the cartography position?
Charlotte: Unfortunately, that position has been filled. Apollo is our cartographer.
Alex: Oh, well…
Charlotte: I'm afraid we're looking for seafaring experience. That will be all.
@ Ship hallway | Alex | Apollo
* I was halfway down the hall when he came after me, holding a room key.
Apollo: Hey, DaVinci, I need an assistant after all.

== jackRoom
@ Crew quarters | Alex | Jack
* The right room, on the second try. The door opens.
Alex: Hi, I’m your new roommate Alex!
Jack: Okay.
* That night Jack snores. I can't take it, so I leave.

== deck
@ Deck | Alex | Apollo
* I sit on the deck, drawing jellyfish. Apollo comes down to sit with me.
Apollo: Can’t sleep?
Alex: Yea.
Apollo: Hm. You can't see all these stars from Myria with all the light pollution.
Alex: Well actually, you can see a few from the Twilight District.
Apollo: The Twiligh-
* His pager beeps.
Apollo: That's the captain, I have to go… your sketches look great.
Apollo: I'd like to meet up in the library tomorrow. But get some rest for now.
Alex: Sure, goodnight.
Apollo: Goodnight.

== library
@ Library | Alex |
Alex: Greek mythology… Human mythology! Kir mythology! History of Myria…
* I start to doze off. A loud crash wakes me.
Alex: Apollo?
@ Library | Alex | Yunoire
Alex: Oh um, uh… hi!
Yunoire: Shh! Keep it down…
@ Library | Alex | Apollo
* She slips out of sight as Apollo walks through the door.
Apollo: Hey.
Alex: Uhhh… Good morning?
Apollo: Hah, yeah. It’s strange trying to keep track of time on this tidally-locked planet.
Alex: Yeah, but this side is… really beautiful.
Apollo: And, unfathomably dangerous.
Alex: Right.
Apollo: So, yes, why I called you here.
Apollo: Your job is to study all the creatures we come across. Yes, your jellyfish drawings are very pretty but we have bigger fish to fry… So to speak.
Apollo: Kir mythology… interesting.
Apollo: Remember to put these books back where you found them. I’ll page you if anything.
@ Library | Alex | Yunoire
* He leaves. She reappears behind me.
Yunoire: Wow, what an asshole.
Alex: What? No. No. He’s the only reason I was able to join the crew.
Alex: Wait. So who are you? A stowaway?
Yunoire: My name is Yunoire. I’m not a part of your… crew. But, I am looking for someone.
Yunoire: She left without telling anyone and this is my only chance to find her.
Alex: Where do you think she went?
Yunoire: She was abducted. And I think the captors are located at the eye of the storm.
Alex: And you want to sail… right into it? What makes you think she’s even there?
Yunoire: I’ve been doing my research.
Alex: Right…
Yunoire: Can you ask that man to use his mind control powers on the captain?
Alex: Mind control powers?
Yunoire: Kir can influence human thought and change their moods. How do you think I’m convincing you to sail straight into the super storm?
Alex: Well, it also says that Kir’s eyes glow crazy colors when they do. So, I’ll have to see it to believe it.
Alex: Either way, your secret is safe with me.

== opal
@ Captain's quarters | Alex | Charlotte
* Captain Charlotte speaks over the intercom.
Charlotte: Attention, this is your Captain speaking. I want to thank you all again for joining us on this journey.
Charlotte: We have reached Opal port. Keep in mind this area is very dangerous.
Charlotte: Please, no purchases that are not approved by either Apollo or myself. Stay safe, thank you.
* She turns off the intercom.
Charlotte: Ms. Hart, I’m glad you joined the crew. Your work is incredible. I love your scientific approach.
Alex: That means so much, Captain.
Charlotte: Just call me Charlotte.

== port
@ Port | Alex | Jack
* A market has sprung up around Opal Port. I have very little money, and I'm not sure it's even worth using. Someone comes up behind me.
Jack: Do they pay you?
Alex: What… who?
Jack: The Captain... and her... assistant? Do they pay you for your work? I get paid as a chef but maybe that’s because they don’t want to be poisoned haha.
Alex: Oh, um, no. I guess I get paid in meals and board.
Jack: And yet I never see you in our room... Come on, let me buy you a meal out here.
@ Opal Port restaurant | Alex | Jack
* I pick at my food with my fork.
Jack: It tastes just like spaghetti... except... they’re worms... it’s... not bad, I promise.
Alex: Oh! It’s not that... I was just thinking about... ya know... how different everything is... and how sudden it all happened.
Jack: Yeah.
Alex: I was... holed up in my bedroom on New Year’s Eve. Parents weren’t home yet. Traffic. Then I got this message on my computer screen.
Jack: So did I.
Alex: I didn’t get to say goodbye to anyone.
Jack: Yeah. I don’t get this bullshit about not knowing who sent us here. Kirs have been studying us for centuries, apparently.
Alex: Yeah, but they escaped their planet as well. They started over, too. They’ve only been here for a few... decades?
Jack: You don’t think they’re behind it? Does... some other species oversee us? Seems a little too complicated to me.
Alex: No reason to get worked up over conspiracy theories. I think we all have a similar agenda: survive.
Alex: And to do that, we need to do more research on what this planet has to offer us.
Jack: Offer us? That’s the same thinking that nearly wiped out the Kirs when they ran out of resources on their planet. Hell, seemed like we were going down that route too.
Alex: But we destroyed our planet with war. It’s time we learn to trust each other.
Jack: We destroyed our planet with a computer glitch. The nukes were defensive... and they malfunctioned…
Alex: Now THAT’S a conspiracy theory…
Jack: Do you miss... home?

== gift
@ Opal Port restaurant | Alex | Jack
Alex: Yeah, definitely. At first, it felt like I was... dreaming? A new surprise awaits me every day.
Alex: But, I think I’m starting to like it here.
Jack: Yeah, me too.
@ Port | Jack | Apollo
* We head back to the ship with bags full of Kir candies.
Apollo: What’ve we got here?
Jack: Lots... lots of candy!
Apollo: Ok, that’s fine.
@ Port | Alex | Apollo
* Jack boards. Apollo stops me.
Apollo: Ms. Hart, I picked up a sketchbook for you. It’s made by the same merchant I bought mine from.
Alex: Oh wow. This is beautiful. Thank you!!
Apollo: Don’t mention it. I still have to show you what I’ve been working on. Meet me for dinner in my quarters and we can compare notes.

== candy
@ Port | Alex | Apollo
Alex: Oh, okay! Yeah, I’ll be there.
@ Library | Alex |
* Later, I drop off my bag of candy in the library.
Alex: Psssssst! Is anyone home?
@ Library | Alex | Yunoire
Yunoire: Uh yeah! Hey!
Alex: I got us Kir candy from the port!
Yunoire: Oh uh... I also visited the port.
Alex: What?? You could’ve been seen!!
Yunoire: I was fine... but um... I got this plant.
* A tall, overgrown plant in the back corner of the library waves at us.
Yunoire: Surprise...!??
Alex: WHAT THE HELL??

== warning
@ Library | Alex | Yunoire
Alex: Yunoire, is the plant… alive? Are they… okay?
Yunoire: Yeah, they’re fine now. I think they were a bit seasick… maybe nervous… they’re usually planted in the ground… They don’t seem to like being potted, either.
Alex: What… is… What are they anyway?
Yunoire: So, this sort of expands upon my mentioning that Kirs have the ability to control human minds. This plant has been documented to act as an… antidote… for Kir persuasion.
Alex: How would anyone know that…? Is this... a myth? A guess?
Yunoire: Believe me when I say I don't condone this… but… it's true that our species has… historically… abducted and studied human beings.
Yunoire: It was about a century ago that Kirs discovered their powers over humans. This plant… or rather… an extract of this plant is theorized to negate these effects.
Alex: Wow. That’s a lot to take in… but, what are YOU doing with an antidote?
Yunoire: Honestly, I don't trust that "Apollo" character. I want to see this voyage accomplish something… I want to learn more about the secrets of this planet… and obviously… find Nova.
Alex: Nova? That's the friend that went missing?
Yunoire: I truly hope your boss has good intentions. I just find it suspicious.
Alex: Find what suspicious?
Yunoire: He's the only Kir on this expedition. Don't you find that strange? He knows that he has the power to manipulate you all. I am CERTAIN he's up to no good.
Alex: He doesn't seem to be hurting anyone… I wouldn't know what his motivation would be. He seems to be excited about this expedition.
Yunoire: The antidote will be ready in the next few days. I want you to try it.
Alex: I uh… thank you. I'll think about it.
Yunoire: I really hope you do...

== dinner
@ Library | Alex | Yunoire
Alex: Great talk! I have to go… I... have a meeting!
@ Apollo's quarters | Alex | Apollo
Apollo: Hello Ms. Hart. Thank you for joining me. Come sit before our meal gets cold.
Alex: Oh! Wow, this looks great.
Apollo: I took a look at your sketchbook when you left it in the dining hall the other day.
Alex: Oh, you did? Oh no, I-
Apollo: Fantastic work. I recognized a good number of them. Excellent renderings. Cute descriptions.
Apollo: But… there is one creature that I've seen that I want you to take a look at. Go grab my sketchbook over there.
Alex: Oh! Over there?
* I open it to the last page. It shows a long serpent.
Alex: What's… thiiiiiiis...?
Apollo: No clue. I was hoping you could identify it. You're probably more familiar with our library and resources than I am at this point… you always seem to be in there.
Alex: Hm. No, I've never seen this creature before... I'll... go digging!
Apollo: Okay. Good. It's just… curious. I have half a mind to follow it… find out what such a large creature calls home… see if it would be habitable for creatures like… Us.
Alex: So, this is a colonization mission?
Apollo: No. Map charting and scientific discovery. But, I am excited to see where it leads us.
Alex: Right. Have you looked into it… the um… that big… superstorm people talk about? The one that converges near the meridian?
Apollo: Something about pressure systems created from the extreme cold and extreme heat of each hemisphere on this planet. We definitely do NOT want to be near that thing.
Alex: I'm curious what's at the eye of the storm… an isolated species… treasure… the fountain of youth??
Apollo: Hah, “the Fountain of Youth”. I’ve heard of that. Yes. Humans seem to age pretty rapidly.
Apollo: Do tell me what you find out about that creature. Come by whenever.
Alex: Okay. Goodnight.
Apollo: Goodnight.

== dorm
@ Crew quarters | Alex | Jack
Jack: Goodnight.
Alex: Goodnight.
* The light turns off.

== argument
@ Library | Alex | Jack
* Jack and I share snacks on the library couch while I sketch.
Alex: What’s… this one?
Jack: Oh that’s murk-water taffy… It has a licorice taste.
Alex: Oh... ew.
Jack: Excuse me? Ew? These are delicious. You can have the little… chocolate pieces.
Alex: What? A chef who doesn’t like chocolate? Unheard of…
Jack: Hah, well at least we make a good team.
Jack: Well, I have to get ready for my shift in the kitchen.
Jack: Are you heading back to our room, too?
Alex: Uhhh no. I have some sketching to do. I’ll see you later.
Jack: Alright cool, later.
@ Library | Alex | Yunoire
* Yunoire emerges from the shadows of the bookshelves.
Yunoire: Who was that?
Alex: That’s my roommate Jack. He’s been sneaking us extra meal rations.
Yunoire: Oh. That’s nice.
Yunoire: …
Yunoire: I just don’t want any distractions from our plan. Hopefully, he’s somebody you can trust.
Alex: Right, umm. So about our plan...
Yunoire: Are you any closer to convincing the captain to follow my map?
Alex: I uh… no... I tried bringing it up but…
Yunoire: Alex, this is so important. Please, try harder.
Alex: I mean… What if I can’t? What’s your backup plan? What if I wasn’t willing to help?
Yunoire: What you’re saying is… you’re NOT willing to help.
Alex: What I’m saying IS I… I…
* Yunoire's eyes start to glow.
Yunoire: Tell me the truth.
Alex: I simply don’t want to because I don’t want to manipulate the people I’m growing close to and I’m starting to resent the dilemma you’re presenting.
* The glow fades. Neither of us expected that.
Alex: You-
Yunoire: Alex, I didn’t mean to-
Alex: Yunoire, I...
Yunoire: You’re the only person I have here. I need to be able to count on you.
Alex: That’s not my problem!
Yunoire: ...Fine.
Alex: I’m… going back to my room.

== tarot
@ Ship hallway | Alex | Charlotte
* I pace the halls until Captain Charlotte notices me.
Charlotte: Ms. Alex, is something wrong?
Alex: Oh no… I’m fine… just… thinking.
Charlotte: About what?
Alex: My friend… wants me to do something I don’t want to do. But, I still want to be friends with them.
Alex: I… also… I also don't want to disappoint them. They might… stop being my friend... And that also upsets me.
Charlotte: Hmm. That does sound very polarizing. Even if I had all the details I don’t think I could tell you what to do.
Charlotte: How about… you follow me to my quarters. I could do a simple card reading for you.
Alex: Oh! I’m not sure-
Charlotte: It’s not about believing in… divination... for me, really.
Charlotte: It’s more about… introspection… and how you interpret it. Come with me.
@ Captain's quarters | Alex | Charlotte
Charlotte: I know you’re busy so... I think I’m just going to do a 1 card spread. But, this kind of spread usually requires a yes or no question. What is your question?
Alex: Do I have to say it out loud?
Charlotte: Let’s.
Alex: Okay. Um…
Alex: Should… Ummm… Should I… Am I being taken advantage of?
* She cuts the cards.
Charlotte: The Moon, reversed.
Charlotte: You are dealing with fear and anxiety… but these will soon wash away as you become honest with your intentions and feelings.
Charlotte: This card may mean that you have a deeper understanding of the situation than you might give yourself credit for and you need to follow your gut feeling.
Charlotte: You must not make sharp judgments but rather listen to your dreams and intuition. The pool of water represents your subconscious and the formation of thought.
Charlotte: The two dogs represent the tamed and untamed aspects of our mind and personality.
Alex: My gut feeling. Rather than… thinking too much into things… okay. I’m just… having a hard time figuring out what my “gut feeling” even is at this point.
Charlotte: I’d imagine you could pay more attention to your dreams and your reactions to those to help you sort through your feelings. Think about it more to trigger a dream tonight.

== monster
@ Deck | Alex |
* I sketch at the edge of the deck. A light rain starts, and the ocean stirs.
Alex: A little creature vanishes beneath the surface. Then something impossibly large emerges from the froth and looks directly at me.

== panic
@ Library | Alex | Yunoire
Alex: ANYONE IN HERE??
Yunoire: Uhh, just me.
Alex: Listen to me… I just… saw some kind of… giant sea monster… or something? I don’t know what this means… but I figured I’d warn you.
Alex: I won’t say anything… to anybody. But, you can’t expect me to help you any further especially after what you did.
Yunoire: Um, thank you… I know, I regret what happened.
Alex: As you should.
* She looks hurt. This isn't how I want it to end, but there's no time to say more.

== captain
@ Captain's quarters | Apollo | Charlotte
* I burst through the Captain's door. She and Apollo are standing very close together.
Alex: Captain! Err... Charlotte! I just witnessed… a large sea monster looming over the ship… It's at least 3 stories tall… and I’m not even talking about its tail!
Apollo: Haven’t you ever heard of knocking?
Charlotte: A what??
Alex: But… Wh… you haven’t told her yet?
Charlotte: Told me what??
Apollo: Have you forgotten that you report directly to me, Ms. Hart? You will not bother the captain with things like these. We will discuss this later.
Charlotte: That’s enough, Apollo. She’s obviously shaken. Don’t forget that I am the Captain and there will be NO secrets on this ship.
@ Captain's quarters | Alex | Charlotte
Charlotte: Alex, what is going on?!

== report
@ Captain's quarters | Alex | Charlotte
Alex: Uh… Well, Apollo mentioned… possibly… seeing a foreign creature… Or rather… large size… possibly… following us?
Alex: And… I saw an enormous, serpent-like creature tower above me and look me straight in the eye. I’m guessing that it hasn’t attacked the ship yet… but who knows-
@ Captain's quarters | Apollo | Charlotte
Apollo: Who knows what it wants? This seems to be more severe of a situation than I anticipated.
Apollo: Obviously, if I would have thought this creature to be larger than a row-boat I would have shared this with you, Charlotte.
Alex: …Right, okay… So, as I was saying, we don’t know if it will attack… so I think we should dock at the nearest body of land and reinforce the ship as a precaution.
Charlotte: Agreed. We can actually do that relatively soon. I saw an island up ahead.
Apollo: Excellent.
Apollo: Ms. Hart, you’re dismissed.
Charlotte: Thank you, Alex.
@ Crew quarters | Alex | Jack
* Back in our room, Jack is playing video games. I stare out the window for a while, then find the courage.
Alex: Hey, Jack?
Jack: Yeah?
Alex: I need to introduce you to someone.

== antidote
@ Ship hallway | Alex | Jack
* The Captain's voice carries over the speakers as I lead Jack to the library.
Charlotte: This is your Captain speaking. We have been alerted to a large sea creature with its eyes on this ship.
Charlotte: To make sure we are taking every precaution, we are anchoring down at the nearest island. We will arrive in approximately 5 hours. Dinner will be held in the Great Hall. Please make preparations accordingly.
Alex: Jack, I can trust you, right?
Jack: I mean yeah, it depends…
@ Library | Jack | Yunoire
* Yunoire steps out of the bookshelves.
Yunoire: My name is Yunoire, and I presume your name is Jack… I am a stowaway on this ship and Alex has been helping me keep my secret. So far...
Alex: Uh yeah, yep. That’s pretty much it... Well, actually, the thing is… She’s hitching a ride with us because she’s looking for her uh… friend?
Yunoire: Yes. I’m looking for my friend, Nova. More than a friend… more like a sister. A few months ago, we started to get involved with a local gang.
Yunoire: We’re one of the few Nyxie Kirs in our town so it’s very easy for us to infiltrate ships that come by and… Redistribute a bit of their wealth to our families.
Yunoire: No, I am not here to steal. I am here because, over the course of a week, half of our members went missing. And, when Nova went missing, she left a note.
Alex: What did the note say?
Nova's note: Dear Yunoire, thank you for always being by my side. I will never forget you. However, I must go.
Nova's note: The patterns we let ourselves get into were destroying us. Please realize this. There are eyes on you. Be on your best behavior, for me.
Nova's note: With Love, Nova
Yunoire: “There are eyes on you.” People going missing. I’m certain she was taken somewhere… for some type of punishment.
Jack: I agree… that doesn’t sound good.
Alex: So you’ll help us?
Jack: Yeah. How do we get you to her?
Yunoire: Well first, I’d like to test out a theory about this Apollo person. He’s sort of standing in my way.
* She points to the mysterious plant.
Jack: The Cartographer? Alex, that’s your boss right?
Alex: Yeah…
Yunoire: Let me explain... You see, Kirs seem to have an ability to manipulate human pheromones… we can control human minds this way… emotions and even thoughts.
Yunoire: However, I’ve been curing a potion from a plant that produces an antidote, negating the effects of those pheromones.
@ Library | Alex | Yunoire
Yunoire: I’ve noticed the way Apollo looks at Alex... and from an outside perspective, he’s up to something sinister. Kirs have a “tell” for when they’re purposefully trying to use these powers.
Yunoire: Their eyes glow… don’t you think it’s weird that Apollo wears sunglasses indoors… or even… on the side of the planet the sun doesn't even shine on?
Alex: His… fashion sense is a bit unconventional. I think they look cool! Besides, I like Apollo. He believed in me enough to let me work for him.
Jack: He’s also beeping you at all hours of the day. Even I can tell there’s something going on between you two.
Yunoire: Alex, he’s doing this on purpose… he’s making you “feel special” so you develop loyalty and do what he wants.
Yunoire: It's both abuse of power, pheromone manipulation and grooming. I've seen him in here with other women, it's like he's reading a script.
Alex: I mean… He’s very insecure. He just wants validation from… people.
Yunoire: Are you sure he doesn’t just enjoy controlling people?
Yunoire: Because what I see is him tearing you down just to bring you back up with attention from him. I’ve seen him be very rude to you, to make him the only source of your self-worth. His approval.
Yunoire: Remember, it’s not just you that he’s doing this to. Don’t you think you need to step up for the other girls?
Alex: I don’t know...
Alex: I don’t know why I don’t care… about how it affects me. I never really wanted to think too hard about it.
Alex: I know the person I’m infatuated with isn’t real… I think I can read him pretty well. But, I always doubt my intuition. And maybe, I’m clinging onto this false reality because it’s the one I want.
Alex: On the other hand… maybe I’m wrong about him, maybe he needs me. Maybe I need… that… companionship.
Yunoire: You’re not wrong about him. You’re smarter than that.
@ Library | Jack | Yunoire
Jack: Also, companionship? You have us. We obviously care about you.
Yunoire: Exactly. This Apollo person is preying upon all these lonely, lost people it seems. Just look around the crew. This is just a game for him. I bet he doesn’t even care about science.
Alex: So, if I don’t do anything to stop it… I’m part of the problem...
Yunoire: Yeah. I’d say so.
Jack: I wouldn’t say it’s in any way your fault...
Yunoire: Well, it won’t be your fault… because I have a plan!

== kitchen
@ Dining hall | Alex | Jack
* Jack moves the trays of food while I squeeze the plant into the wine glasses.
Jack: Behind you.
Alex: Okay… …Done!
Jack: Now get back to your seat before things get suspicious.

== toast
@ Dining hall | Alex | Apollo
* My seat is to the right of Apollo. Dinner is served.
Apollo: Were you just in the kitchen?
Alex: Uh yeah! I had to talk to my roommate about something.
Apollo: Oh yes… the scruffy chef… watch out… he looks like a heartbreaker.
Alex: Ahh what?? No it’s not... We’re not… He’s not! He’s a very nice… friend.
Apollo: Cute.
@ Dining hall | Charlotte | Apollo
* Apollo clinks his glass for a toast.
Apollo: Hello everyone! If we haven’t met, my name is Apollo. I am the cartographer on this expedition and the right hand of the Captain.
Apollo: Now, we all may be a little uneasy as we make landfall. Honestly, we don’t know what this creature is up to. But, we will do everything in our power to protect the crew.
Apollo: And, that starts with this glass.
* He drinks the Captain's glass of wine.
Apollo: Captain Charlotte and I are pregnant.
* The dining hall bursts into applause.
Apollo: I will do everything to protect my child, and this family we have forged. Cheers!

== beach
@ Island beach | Alex | Jack
* We leave the ship with the rest of the crew, tent bag in hand.
Jack: Well, that was unexpected; I didn’t even realize they were together.
Alex: I… had some kind of idea. But yeah, pregnant??
Jack: I guess we could try slipping the antidote into her what… maternity nutrition… shakes…?
Alex: Augh, I have no idea! What if everyone else starts catching on to his… Antics… and she doesn’t?? They begin to blame her… This is kind of putting her in danger.
Jack: This is just a setback; we’ll try something else.
Alex: Yeah, okay.
Jack: I'm sorry this is all on your conscience.
Alex: I’m also worried about Yunoire.
Jack: I know. We're doing everything we can.

== tent
@ Island campsite | Alex | Jack
* We get settled in our tent.
Alex: Are we? We should just commandeer the ship if we were truly doing everything we could.
Jack: Do you want to do that?
Alex: Umm… I uh…
Jack: I need to hear you say it.
Alex: L… let me sleep on it, I guess.
Jack: Of course. Just know you have my support.
Alex: Thank you… You know, it’s really nice to have a friend like you. You make me feel like I can do anything.
Jack: And, even if you can’t, it’s okay. We’ll figure it out.
Alex: That’s very sweet. You’re very sweet.
Alex: Do you ever long for someone that’s more than just a friend?
Jack: Uh, yeah, all the time.

== jackKiss
@ Island campsite | Alex | Jack
Alex: I like you a lot. And I… was wondering if I could kiss you?
Jack: Yeah, I’d like that.
Alex: For a moment, the rest of the world disappears. I let myself enjoy the feeling of being understood.

== yunoireHeart
@ Island campsite | Alex |
Alex: I think of Yunoire waiting in the library. I want her to know how much she means to me.

== paradise
@ Island campsite | Olive | Saria
* While we sleep, two Kirs walk around the campsite.
Olive: Who are these people?
Saria: Looks like they docked here to repair their ship.
Olive: Yeah… and did they pay the port fees?
Saria: Nope… and they’ll likely be gone in the morning. We should take care of this now.
Olive: The boss will be impressed.
Saria: Yeah, hopefully.
@ Island beach | Olive | Apollo
* They spot Apollo.
Apollo: Hello, my name is Apollo, and you are?
Olive: Olive.
@ Island beach | Saria | Apollo
Saria: Saria… we work for Mr. Trygg.
@ Island beach | Olive | Apollo
Olive: Trygg the Champion… The Undefeated… he owns this island… the largest Gambling Retreat on the Dark Side of Aeterra…
Apollo: Oh yes! I have heard of this place. I had no idea this is where we docked! My apologies. We had a bit of a fright with a sea monster a few leagues back that way.
Apollo: We’re reinforcing the ship a bit. I assume we owe you port fees?
@ Island beach | Saria | Apollo
Saria: Yes, you do. 200 Dark Coins.
Apollo: Ah, I believe we only have Myrian Marks. What’s the conversion there again?
@ Island beach | Olive | Apollo
Olive: We don’t accept anything but Dark Coins… we can’t exchange that for you for the sake of our guests’ privacy. You shouldn’t even know where Paradise is...
Apollo: The crew is sleeping right now, but we will leave in just a few hours. I sincerely apologize for the inconvenience.
Olive: That’s not going to be acceptable. You’re coming with us!
@ Island beach | Saria | Apollo
Saria: Wait, Olive.
Saria: Where is your ship going?
Apollo: Uh, well we’re a bit aimless. We’re working on maps of the Dark side of Aeterra… writing encyclopedias and seeing where it takes us.
Apollo: Of course, I don’t have to document this island at all if that is a concern.
Saria: It is. But we’re interested in joining you. If we can join your crew and leave this hell hole behind, you wouldn’t have to deal with Mr. Trygg. And neither would we.
Apollo: I’m sorry, girls, but that’s not going to work. This is a ship of humans. Having… three Kirs would complicate how things work around here.
@ Island beach | Olive | Apollo
Olive: What, are they your mind-slaves? Are you their master? What is that supposed to mean?
@ Island beach | Saria | Apollo
Saria: I think that’s precisely what he means. He’s controlling them.
Apollo: It’s not like that… I just can’t trust other Kirs with MY crew. Especially not females… secreting pheromones without even noticing it.
Saria: Let us travel with your crew, or else we let them in on… what I presume is your secret. And, you’ll have a word with Mr. Trygg.
Apollo: Look, I don’t want to cause any trouble. I am not dishonest with my crew, but… I also don’t want you to create an unnecessary rift.
Apollo: You can come with us, but we only have one extra room. Space is pretty cramped.
@ Island beach | Olive | Apollo
Olive: What about your room? Suite, I presume? We’ll take yours.
Apollo: Fine… I suppose it’s about time I move into the Captain’s quarters anyway.
Olive: Wait, you’re not the captain? Why?
@ Island beach | Olive | Saria
Saria: That would be too obvious.
Apollo: I’ll show you to your room now, ladies.
Olive: This is happening, we’re getting out of here!
Saria: Yeah, we are.
@ Library | | Yunoire
* In the library, Yunoire puts a book back on a high shelf. Dust billows down and makes her sneeze.
@ Library | Apollo | Yunoire
* Apollo, walking past, hears it. He opens the door and drags her out.

== morning
@ Island beach | Alex |
* The sky turns from purple to green. My watch beeps.
Alex: ...Jack…?
@ Island beach | Alex | Jack
* He is outside, smoking a cigarette on the beach.
Alex: Hey, is everything alright?
Jack: Yeah.
Jack: We probably shouldn’t keep any more secrets from each other anymore, right?
Alex: Right.
Jack: I uh… like chocolate.
Alex: Huh?
Jack: I gave you the chocolate candies because you’re the weirdo who doesn’t like licorice. But… I love chocolate.
Alex: Pfft, what would I do without you, my chivalrous white knight?
Jack: Oh I don’t know, stay trapped at the top of the tower, like the damsel in distress you are.
Alex: Hah! Excuse me?? I am not-!
Olive: RISE AND SHINE HUMANS! WE’VE FOUND A STOWAWAY~!
Alex & Jack: YUNOIRE

== capture
@ Deck | Yunoire | Apollo
* The crew has gathered around the mast, where Yunoire is tied up.
Apollo: Okay that seems like everyone…
Apollo: It seems like some of you think this is some sort of vacation. We do not invite our friends. We do not keep secrets. We do not harbor stowaways.
Apollo: Who thought this was a good idea? Who’s Kir is this?
Yunoire: You say that as if I’m some sort of pet.
Apollo: I should be asking which one is your human but I don’t think I’ll get anything out of you.
@ Deck | Apollo | Charlotte
Charlotte: This woman was found in the library. Who was last seen in the library?
Crew member: That Alex girl spends a lot of time in the library!
Charlotte: Alex, a word?
Apollo: It’s not Alex. She’s too much of a rule-follower. She wouldn’t do that.

== confess
@ Deck | Alex | Apollo
Alex: No, it was me.
* Yunoire and Jack look terrified.
Alex: She needs help. And I trust her.
Apollo: Ms. Hart, you need to be careful who you trust. You’re too young and naive to be making these decisions.
Alex: Ironic coming from you…
@ Deck | Apollo | Charlotte
Charlotte: We’ll leave the Kir at this island.
Apollo: She’s a Nixie, she’ll just swim after us.
Charlotte: We have the two locals bring her to the resort… What are they doing here again?
* Apollo turns to Charlotte and focuses his powers.
Apollo: Consultants.
* Charlotte nods. I sharply inhale.
Apollo: We’ll execute her.
@ Deck | Jack | Apollo
Jack: She deserves a fair trial!
Apollo: My ship, my rules.

== blade
@ Deck | Alex | Yunoire
* I dive for Apollo's sword and cut Yunoire loose. She bolts and dives off the ship. As the water splashes her, her legs fuse into a tail.
@ Deck | Alex | Charlotte
Charlotte: WHAT HAVE YOU DONE??
Alex: The right thing.
@ Deck | Alex |
Alex: A brilliant white light erases the deck from beneath my feet.

== wake
@ F.A.T.E. Labs | Alex | Nova
* Everything is blurry. Then bright white lights, and people in white lab coats.
Nova: Ah, you’ve finally woken up! Welcome to FATE. My name is Nova. Your doctor will be in right away.

== hospital
@ F.A.T.E. Labs | Alex | Leo
* I drift off again. Voices, somewhere above me.
Unknown female voice: The Human is awake. I'll be right back.
Unknown male voice: Sure.
Leo: Hi, Alex. I’m Leo. You’re in a hospital. You’re safe here.
Alex: What happened?
Leo: What’s the last thing you remember?
Alex: I was on board… The Sunset… Apollo found out about Yunoire. He was going to kill her… I took his sword and… I saw a bright light… and now I’m here.
Leo: You took his sword. That’s going to be a big problem later, according to our calculations.
Leo: Oh. The light. That was us. We saw what was happening and got you off the ship.
Alex: Wh… huh?
Leo: You’re at F.A.T.E. Labs. Future Action Testing Ecosystem. The “ecosystem” is Aeterra.
Leo: We brought humans and Kirs to a planet that didn’t belong to either of us. We wanted to see if we could share it.

== cult
@ F.A.T.E. Labs | Alex | Leo
Leo: We took an interest in the Sunset because of your boss. Says here Apollo wants an island of his own, “to be populated by Kir-human hybrids under his spiritual guidance.”
Leo: I’m just going to write “cult.”
Leo: You didn’t know about the island. I thought you knew.
Leo: We use what happens on Aeterra to build simulations. Change one decision on that ship, run it again, see who makes it home.
Leo: Do that enough times and maybe we find a way for your people and mine to live together without a war. If we can’t, we’re supposed to say which species ought to survive.
Leo: Advertising companies pay for the data collection. They want to know what people will buy next. Me, I wanted to know what you’d do next. Had the whole voyage right up until you took his sword.
Leo: I know why you wanted it out of his hand. Yunoire was right there. What I keep wondering is… did you want Apollo to see it in yours? Just long enough for him to be scared, too?
Leo: The Alex in our simulation keeps giving me one reason or the other. I think you had both. If you can help me understand what we missed, we might actually finish this thing.
Leo: But you’ve barely had time to sit up. What do you want to know?
Alex: Umm… earlier, I heard someone introduce themselves as Nova. Is that the person Yunoire is looking for?
Leo: Same Nova. She runs the lab. She’ll be in to see you.
Alex: Okay. How long do I have to stay here for?
Leo: That part’s up to you. I’d like you to stay and let us study your brain. You know too much about us to go back to Aeterra, but if you want to go home, we can send you back to Earth.

== earth
@ F.A.T.E. Labs | Alex | Leo
Alex: Return to Earth? Wasn’t Earth destroyed?
Leo: No. Earth’s still there. We needed you to choose Aeterra. We had a pretty good idea you wouldn’t if you knew you could stay home.
Alex: Are my parents alive?
Leo: Yes. Both of them.
Leo: They’re a little different from how you remember them. Would it help to see what it might be like when they open the door? We can run that for you.

== eliminate
@ F.A.T.E. Labs | Alex | Leo
Alex: What happens to Yunoire and Jack?
Leo: You’d like a simulation of the two of them? Sure. Where do you want me to start?
Alex: Um, what do they think happened to me? Can I leave a goodbye note?
Leo: Oh. A real note.
Leo: No, Alex. Yunoire saw you disappear. If she thought a god had taken you, she’d go looking for the god.
Leo: And as close as you and Jack have gotten, we have to assume he’d go with her. They’ll both have to be eliminated from the experiment.
Alex: No, you can’t do that! Just… bring them here. Yunoire just wants to see Nova again. And, I don’t want… Jack… killed...
Leo: Bring Jack here? And when he wakes up in this bed and asks me how long he has to stay, what would you like me to tell him?
Leo: He’d hate it here. I think you know that. It’s a selfish thing to ask, Alex. Interesting.
Leo: Yunoire… that’s Nova’s decision. You can ask her yourself.

== nova
@ F.A.T.E. Labs | Alex | Nova
Nova: Hello, Alex.
Nova: Yunoire can’t work here. If I brought her here, I would essentially be trapping her. Kirs don’t actually have a planet to go back to.
Alex: But, you’re planning on killing her?
Nova: That was never the plan until... you… created an anomaly in our system. Not… your fault. But, the experiment comes first. I can’t hold on to emotions, right now.
Nova: I’ve tried my best to leave her out of this but... Well… anyway… let me just show you something.
@ Simulation room | Alex | Nova
Nova: This is the simulation room. Anything that could or would or will happen, can be simulated here.
Nova: Let’s say you wanted to know what would happen if you confessed your feelings for Yunoire before you confessed to Jack. Would you… like to see that?
Alex: No, it’s not real.
Nova: On the contrary, it’s the closest we’ve ever come to being real. We have an astounding 97.86% accuracy.
Nova: It's amazing how much data we've collected and how our AI is able to make sense of it.
Nova: The F.A.T.E. system has been pretty therapeutic for me, actually. I regularly play out scenarios with this. I don’t even need to figure out what I’m going to have for lunch.
Nova: The data has already predicted what I would choose if I had gone through the process of giving it thought. Effortless!
Nova: I know Yunoire would forgive me. But I also know I would ruin everything FATE has built if I told her what was going on. Sometimes it’s enough just to know what would happen.

== closure
@ Simulation room | Alex | Nova
Alex: But she doesn’t know. She still hurts. No closure. Seems selfish, to me.
Nova: I suppose it is, but I’m not a part of the experiment. I simply curate data.
Nova: How about your parents? Would you like to know how that will go, since I’m assuming you’d like to return to Earth after we run our tests?
Alex: Umm, I don’t know.
Nova: You absolutely have to try it. Yeah, the Deja Vu will be insane but it could help you approach the reunion a little better when it comes to that.
Alex: Ok, sure.

== simulation
@ Simulated childhood home | Alex |
* I plug into the data orb and wake up in my own bedroom.
Alex: Mom?
Mom: What was that?
Dad: I don’t know, honey.
Alex: Mom? Dad?
@ Simulated childhood home | Mom | Dad
Mom: Alex!
Dad: Alex!
Dad: Where have you been?? We haven’t seen you in... almost a year!
Mom: Alex, are you okay??
@ Simulated childhood home | Alex | Dad
Alex: No… I’m so confused right now.
Dad: Did somebody hurt you? What happened?
Alex: Yeah... I was taken to another planet or something. And I got a job as a… Well, I was drawing different sea creatures for this new planet.
Alex: And I… and I tried to hide a stowaway but she got caught… and then they told me it was all an experiment...
@ Simulated childhood home | Alex | Mom
Mom: Alex, are you on drugs?
Dad: Marie, get her some water.
Mom: Why don’t you lay down and rest? We’ll talk through this.
Alex: Oh... okay.
Alex: I’m not on drugs.
@ Simulated childhood home | Alex | Dad
Dad: Okay, well you do realize you’ve missed your senior year of high school right? Where were you?
Alex: I told you everything I know. I know… it’s hard to believe but… it’s the truth.
@ Simulated childhood home | Alex |
* Mom calls Dad into the kitchen. They whisper together.
Alex: Ugh… I’ve seen enough.

== verdict
@ Simulation room | Alex | Nova
Alex: So, if I go back to Earth I’ll have to come up with some elaborate lie or else… how do I explain any of this??
Nova: Riiiiight. Exactly. This is difficult to explain. You know, if you decide to donate your brain to science, however, we’ll plug you into the FATE system and you can experience any type of life you want to-
Alex: This isn’t FAIR. You’ve doomed us!
Nova: No, it’s not. I won’t deny it, you’re lab mice to us. But we’re giving you a choice now.

== smash
@ Simulation room | Alex | Nova
* I pick up the data orb and smash it. Every orb in the room goes dark.
Nova: Oh no... oh no... NO!!
* I run, trying every door until one unlocks.
Nova: WHAT HAVE YOU DONE?
Alex: Something selfish, I guess.

== escape
@ Shore | Alex |
* Hallways, then windows, then daylight. A beach.
Alex: What now, Alex? When did you become so impulsive?
@ Shore | Alex | Yunoire
* The sea serpent rears its head from the water, with Yunoire riding on its back.
Yunoire: Alex!!
Alex: Yunoire??
Yunoire: This guy led me right to you.
Alex: We have to go back!
Yunoire: Why? I just got here. Nova has to be here.
Alex: She is but she does not want to see you. At least right now. Trust me.
Yunoire: I uh… okay. I believe you. Tell me everything.

== storm
@ Shore | Alex | Yunoire
Alex: I will, but we have to get out of here first.
Yunoire: I… didn’t think that far into the future. I was able to swim underwater with this big guy to avoid the storm but I don’t know how you’ll get back.
Alex: Oh. Um. Crud…
@ Dark ocean | Alex | Yunoire
Alex: The serpent is carrying us into the storm. We need to guide it safely back toward the Sunset.

== serpent
@ Dark ocean | Alex | Yunoire
Alex: The serpent turns toward the sky and breathes fire. The storm settles. For the first time, the way back is clear.
Alex: Hah… That works!

== confront
@ Deck | Alex | Apollo
* The ship rocks. I leap from the serpent and swing the sword. Apollo falls back, and his glasses shatter.
Apollo: Ms. Hart, can I help you??
Alex: Probably not.
Apollo: So, you’re upset, for me trying to kill your friend? I am sorry about that. I was only looking out for everyone’s safety. I agree, it was harsh.
Alex: Great, well then how about an apology for taking advantage of all these young, impressionable, humans?
Apollo: I assure you I have no idea what you’re talking about.
Alex: Ugh, you’re going to make me say it? Kir Persuasion? You’ve been using your pheromone manipulation on all of us. To what? Get your rocks off?
Apollo: No, I haven’t Alex. I understand your concern but I would do no such thing. Kirs who do that, make my stomach turn…
Alex: You know, even if you haven’t been using your powers… your position of power...
Alex: There is no way you’re not self-aware of your inappropriate behavior... as a Kir, as an adult, as our superior. We look up to you!
Apollo: Alex, calm down. I really do care what you think but I promise you this is not the case.
Apollo: I am very lucky to have developed real relationships with people on this crew. Nothing nefarious. What can I do to prove it to you?

== command
@ Deck | Alex | Apollo
Alex: You know what you’re doing.
* His eyes start to glow.
Apollo: Stop.

== resist
@ Deck | Alex | Apollo
Alex: I remember the antidote. His words no longer have to become my thoughts.
Alex: No. I won’t be your victim anymore!

== shot
@ Deck | Alex | Charlotte
* Charlotte is holding a blaster.
Charlotte: Alex, STOP.
Alex: Captain Charlotte… I know you love him, but he’s not the man you think he is.
Charlotte: You don’t know what you’re talking about. Put your weapon down, now!

== aftermath
@ Deck | Yunoire | Charlotte
* Yunoire leaps from the serpent and knocks me out of the way. The beam passes over my head and hits Apollo.
* Charlotte gasps and drops her blaster.
Yunoire: The antidote is in your saliva, Alex.
@ Deck | Alex | Charlotte
* I run to Charlotte and kiss her, to give her the antidote.
Alex: Everything will be okay.
Charlotte: Oh. Oh no...
Charlotte: I’m… my… I didn’t...
Alex: I’m so sorry.
Charlotte: What is going on??
@ Deck | Yunoire | Apollo
Yunoire: You’re disgusting.
@ Deck | Alex | Apollo
Apollo: I really hope you’re happy.
Alex: Do you?
@ Deck | Alex | Yunoire
Yunoire: Black eyes... He’s a Nixie Kir, too. Interesting.
* We pick him up and throw him overboard. The crew stares.

== speech
@ Deck | Alex | Yunoire
Yunoire: You should probably say something…
Alex: Me?
@ Deck | Alex |
Alex: Hi everyone. You probably don’t know me very well… I’ve kept to myself for the most part. But just like you, I loved Apollo.
Alex: At least, I loved who I thought he was… who I wanted him to be. A mentor, a friend, a confidant, and maybe even… something more. But that’s not who he was.
Alex: He kept his powers secret from us. He used his powers ON us. He toyed with us. He took advantage of us.
Alex: That man who was just shot… was a stranger. A cruel stranger. You did not know him. He wouldn’t let that happen.
Alex: I understand, despite this, our hearts are heavy. However, our mission has not changed. We will keep looking for the truth.
Alex: We will uncover the secrets of this… dark… mysterious world no matter what obstacles get in our way.

== reunion
@ Deck | Alex | Jack
* I look out on the ocean. Jack makes his way toward me.
Jack: Alex!
Jack: So, you and the captain…
Alex: What? The kiss?? I had to share the antidote. It’s in my saliva... or something.
Jack: Ok, I believe you.
[not yunoire] Jack: Pshh… I want an excuse to kiss you.
[not yunoire] Alex: Pfft, you don’t need an excuse.
* He hugs me. After a while, I start to cry into his shoulder.
Jack: Everything is okay now, right?
Alex: I don’t know… it doesn’t feel like it.
Jack: That’s okay. I’m here for you. It takes some time to feel normal again.
Alex: I know, thank you.

== sisters
@ Captain's quarters | Charlotte |
* Charlotte sits at her desk. A Tower card is left out from an earlier spread.
Charlotte: Ah, I get it now.
* A knock at the door.
Charlotte: Come in.
@ Captain's quarters | Charlotte | Saria
Saria: Hello Ms... Captain Charlotte. My sister and I tricked that Kir into letting us explore the world with you. We’re incredibly sorry.
Saria: At home, my sister was being… mistreated... by our employer. We wanted a way out. But I now realize that I looked the other way when it came to your exploitation… the abuse of this whole crew it seems.
Saria: Maybe I thought we’d be able to take control over the situation… oversee it… manage it… help? But in that moment, I only cared about OUR safety after years of…
Saria: ...I understand that you might not trust us, and we will return home. I just wanted to say that we regret what happened and we wish you all the best of luck.
Charlotte: You can stay. I wouldn’t want to put you in any more danger. Sometimes, people will do selfish things for self-preservation.
Charlotte: While you may have looked the other way, I suspect you were both motivated by each other’s well-being.
Charlotte: You may have disregarded some of your moral standings in order to save each other from each of your predicaments. I one-hundred percent sympathize.
* She puts her hand to her eyepatch.
Charlotte: There is no doubt I’ve made mistakes, too.
Charlotte: I accept your apology and I hope you’re in a better position to make better choices. You may stay with us as long as you’d like. Let me know if you’d like me to go over our Mission Brief.
@ Captain's quarters | Olive | Saria
Olive & Saria: Thank you!!

== finale
@ Library | Alex | Yunoire
* Yunoire is in the library, reading. Of course.
Yunoire: I am so proud of myself for being right! I mean, no, I don’t want to join their secret organization. But, I understand why Nova did.
Yunoire: So, I’ve made peace with the fact that I will not see her again. I am happy she is safe. But, we might not be.
Alex: You think they’ll come after us?
Yunoire: Oh, for sure.
Alex: But, I destroyed the FATE system…
Yunoire: They MUST have a backup system or something.
Alex: Nova seemed pretty upset...
Yunoire: I’m sure she was. But, let’s not let our guard down just yet.
Alex: Well, what do we do?
Yunoire: Ummm… I have no idea. But, we’ll figure it out as we go along!
Alex: Well, we have each other.
Alex: And we have Jack!
Yunoire: Yes… him too.

== together
@ Dining hall | Yunoire | Charlotte
* For the first time, Yunoire introduces herself to the whole crew.
Yunoire: Hi, my name is Yunoire.
Charlotte: Hello everyone. I know this has been a difficult week for all of us. And, I’m afraid we have even more bad news.
Charlotte: We have some very powerful people pursuing us. We could potentially be in a lot of danger. However, I believe that if we stick together, we can overcome this.
Charlotte: Our mission is the same: science, exploration, and adventure. Our discoveries will go down in history! Is everyone with me?
* The crowd cheers.
@ Dining hall | Alex | Jack
Alex: I can’t help but feel like this is my fault.
Jack: But it isn’t. At all. You coming back for us gave us a fighting chance.
@ Dining hall | Alex | Yunoire
Yunoire: Everyone will be okay. In my opinion, as long as we stay isolated from the rest of the experiment, they have no reason to intervene. We will be careful.
@ Dining hall | Alex | Jack
Jack: It’s tough, but we’ll take it day by day.
Alex: I love you guys.
@ Dining hall | Alex | Yunoire
Yunoire: We love you too.

== epilogue
@ Island beach | | Apollo
* On the beach the crew left behind, waves crash against Apollo's feet. Seafoam bubbles. His tail forms, and his fins flip back and forth.
@ F.A.T.E. Labs | Nova |
Nova: We’re not going to follow them… just yet. Alex and Jack will go their separate ways. Yunoire will give up on looking for me now that she knows what she's up against.
Nova: And our experiment… continues.
@ F.A.T.E. Labs | Charlotte |
* 10 years later. Charlotte walks down a large, echoing corridor and sits in front of a shadowy figure.
@ F.A.T.E. Labs | Charlotte | Apollo
Apollo: How are… the twins?
Charlotte: That’s why I’m here. I need your help.

== chart
@ Cartography station | Alex |
Alex: The night sky is full of unfamiliar stars. I should try to chart a route before I meet Apollo.

== novaNote
@ Library | Alex | Yunoire
Yunoire: Nova disappeared. People I knew started going missing. I need to know what happened to her.

== silence
@ Deck | Alex | Yunoire
Alex: I wait for someone else to speak. Nobody does. The decision is made without me.

== runaway
@ Open waters | Alex | Yunoire
Yunoire: I wanted to find Nova. Now I just want to know we can live our own lives. But what about everyone on the ship?

== noAntidote
@ Deck | Alex | Apollo
Alex: My hand won't move. I can hear his voice drowning out my own thoughts.

== rescue
@ Deck | Alex | Yunoire
Yunoire: Alex! Look at me. You're not alone.
`;
// Turns the text above into { scene: [ {place, left, right, speaker, text}, … ] }
const LINES = (() => {
  const scenes = {}; let list, at = {};
  for (const raw of SCRIPT.split('\n')) {
    let row = raw.trim(), skipFor = ''; if (!row) continue;
    if (row.startsWith('== ')) { list = scenes[row.slice(3)] = []; continue; }
    if (row.startsWith('@ ')) { const [place, left, right] = row.slice(2).split('|').map(x => x.trim()); at = { place, left, right }; continue; }
    const only = row.match(/^\[not (\w+)\] /); if (only) { skipFor = only[1]; row = row.slice(only[0].length); }
    const cut = row.indexOf(': '), told = row.startsWith('* ');
    list.push({ ...at, speaker: told ? '' : row.slice(0, cut), text: told ? row.slice(2) : row.slice(cut + 2), ...(skipFor && { skipFor }) });
  }
  return scenes;
})();
