// Story graph and ending metadata (classic script, loaded before the player).
// Node IDs are persisted in saves and must remain stable. A node is
// [episode, place, defaultSpeaker, choices]; a choice is [label, destination, delta].
// Numeric deltas add to counters; strings replace values. @ IDs enter minigames.
// Dialogue and staging live in ../script-full.js; ending extensions in ../endings.js.
// Published Story Studio overrides are applied only after baseline graph assembly.
// The story's map: scene: [episode, place, who speaks, choices]. The words are in script-full.js.
// A choice is [label, next scene, what it changes]. An empty label means the story simply carries on.
const N={
arrival:[1,"Crew quarters","Alex",[["Knock on the next door","jackRoom"]]],
jackRoom:[1,"Crew quarters","Jack",[["Try to get to know him tomorrow","deck",{jack:1}],["Give him his space","deck"]]],
deck:[2,"Deck","Apollo",[["Draw a jellyfish in my sketchbook","@sketch"],["Get some rest before the library","library"],["Stay up and chart the stars","chart",{truth:1}]]],
chart:[2,"Cartography station","Alex",[["Chart the stars","@chart"]]],
library:[2,"Library","Yunoire",[["Promise to keep her secret","opal",{yunoire:1}],["Ask who she's looking for","novaNote",{truth:1}]]],
novaNote:[2,"Library","Yunoire",[["I'll help you find her","opal",{yunoire:1}]]],
opal:[2,"Captain's quarters","Charlotte",[["","@market"]]],
port:[3,"Port","Jack",[["Tell Jack how much I miss Earth","gift",{jack:1}],["Talk about the mysteries of Aeterra","gift",{truth:1}]]],
gift:[3,"Port","Apollo",[["Accept the invitation","candy"],["Keep our relationship professional","candy",{resolve:1}]]],
candy:[3,"Library","Yunoire",[["","@plant"]]],
warning:[4,"Library","Yunoire",[["Take her warning seriously","dinner",{truth:1,yunoire:1}],["Decide she's being unfair to Apollo","dinner"]]],
dinner:[4,"Apollo's quarters","Apollo",[["Think about telling the captain","dorm",{resolve:1}],["Keep the discovery between us","dorm"]]],
dorm:[4,"Crew quarters","Jack",[["","@seahorse"]]],
argument:[5,"Library","Yunoire",[["Wish I'd told her I'm sorry","tarot",{yunoire:1}],["She can't expect me to risk everything","tarot"],["Wonder if Jack could help us work together","tarot",{jack:1,yunoire:1}]]],
tarot:[5,"Captain's quarters","Charlotte",[["Trust my gut feeling","@tarot",{resolve:1}],["Keep looking for answers","@tarot",{truth:1}]]],
monster:[6,"Deck","Alex",[["Remember every detail of it","@leviathan"],["Warn Yunoire first","panic",{yunoire:1}],["Run for the library and hide","panic"]]],
panic:[6,"Library","Yunoire",[["Go straight to Charlotte","captain",{resolve:1}]]],
captain:[6,"Captain's quarters","Charlotte",[["Tell her everything I know","report",{truth:1}],["Choose my words carefully","report"]]],
report:[6,"Captain's quarters","Charlotte",[["","antidote"]]],
antidote:[7,"Library","Yunoire",[["Help prepare the antidote","@mix",{yunoire:1}],["Wait until I know more","toast"],["Ask Jack to help prepare it","@mix",{jack:1}]]],
kitchen:[7,"Dining hall","Jack",[["","toast"]]],
toast:[7,"Dining hall","Alex",[["Watch Charlotte carefully","beach",{resolve:1}],["Talk to Jack privately","beach",{jack:1}],["Check on Yunoire","beach",{yunoire:1}]]],
beach:[8,"Island beach","Jack",[["","@camp"]]],
tent:[8,"Island campsite","Jack",[["Confess my feelings to Jack","jackKiss",{jack:2,romance:"jack"}],["I think my feelings are for Yunoire","yunoireHeart",{yunoire:2,romance:"yunoire"}],["I need to focus on the mission","paradise",{romance:"none",resolve:1}]]],
jackKiss:[8,"Island campsite","Alex",[["","paradise"]]],
yunoireHeart:[8,"Island campsite","Alex",[["","paradise"]]],
paradise:[8,"Island beach","Olive",[["","morning"]]],
morning:[9,"Island beach","Jack",[["Run for the ship","capture"]]],
capture:[9,"Deck","Apollo",[["It was me. She deserves help.","confess",{resolve:1,yunoire:1}],["Stand up with Jack for a fair trial","confess",{jack:1,truth:1}],["Say nothing and let Apollo decide","silence"]]],
silence:[9,"Deck","Alex",[["Accept what happened","endSilence"],["Change my mind. Stand up for her.","confess",{resolve:1}]]],
confess:[9,"Deck","Apollo",[["Take his sword","blade"]]],
blade:[9,"Deck","Alex",[["Open my eyes","wake"]]],
wake:[9,"F.A.T.E. Labs","Nova",[["","hospital"]]],
hospital:[10,"F.A.T.E. Labs","Leo",[["What is Apollo really doing?","cult",{truth:1}],["Let him explain","cult"]]],
cult:[10,"F.A.T.E. Labs","Leo",[["What happened to Earth?","earth"]]],
earth:[10,"F.A.T.E. Labs","Leo",[["Ask what happens to Jack and Yunoire","eliminate",{truth:1}],["Think about my parents","eliminate"]]],
eliminate:[10,"F.A.T.E. Labs","Leo",[["I won't abandon them","nova",{resolve:1}],["Hear what Nova has to say","nova"]]],
nova:[10,"Simulation room","Nova",[["Why won't you talk to Yunoire?","closure",{truth:1,yunoire:1}],["That doesn't seem right to me","closure"]]],
closure:[10,"Simulation room","Nova",[["Show me what going home looks like","simulation"]]],
simulation:[11,"Simulated childhood home","Alex",[["","@glitch"]]],
verdict:[11,"Simulation room","Nova",[["Return to Earth anyway","endEarth"],["Stay inside F.A.T.E.","endSimulation"],["Smash the data orb and escape","smash",{resolve:1}]]],
smash:[11,"Simulation room","Nova",[["","escape"]]],
escape:[11,"Shore","Yunoire",[["Tell her the truth about Nova","storm",{truth:1,yunoire:1}],["We need to get back to the Sunset","storm"]]],
storm:[11,"Dark ocean","Alex",[["Ride the serpent","@storm"],["Take the long way around","serpent"]]],
serpent:[11,"Dark ocean","Alex",[["Return to confront Apollo","confront"],["Leave the ship behind with Yunoire","runaway"]]],
runaway:[11,"Open waters","Yunoire",[["We must go back for them","confront",{resolve:1}],["Let's make a new life together","endYunoire"]]],
confront:[12,"Deck","Apollo",[["Expose his manipulation before the crew","command",{truth:1}],["Demand he leave the crew alone","command",{resolve:1}]]],
command:[12,"Deck","Apollo",[["Resist the command","@resist"],["Lower my sword","endApollo"]]],
resist:[12,"Deck","Alex",[["Stand my ground","shot"]]],
noAntidote:[12,"Deck","Alex",[["Try to call for Yunoire","rescue"],["Give in","endApollo"]]],
rescue:[12,"Deck","Yunoire",[["Take the antidote from Yunoire","shot",{antidote:1}],["Let Apollo decide what happens","endApollo"]]],
shot:[12,"Deck","Charlotte",[["Let Yunoire pull me out of the way","aftermath"],["Try to reason with Charlotte","aftermath",{resolve:1}]]],
aftermath:[12,"Deck","Alex",[["Speak to the crew","speech"],["Leave Charlotte with the crew and walk away","endDrift"]]],
speech:[12,"Deck","Alex",[["Stay with the crew","reunion"],["Take Jack and leave the expedition","endJack"]]],
reunion:[13,"Deck","Jack",[["","sisters"]]],
sisters:[13,"Captain's quarters","Charlotte",[["","finale"]]],
finale:[13,"Library","Yunoire",[["","together"]]],
together:[13,"Dining hall","Alex",[["We'll face it together","epilogue"],["Tell Yunoire how I really feel","endTogether"],["Leave a record of F.A.T.E.'s experiment","endTruth"]]],
epilogue:[13,"Island beach","Nova",[["","endCanon"]]]
},E={"endSilence":["A Quiet Sea","Yunoire's secret is gone, and so is the chance to find Nova. The Sunset continues its voyage. Alex learns how much silence can cost."],"endEarth":["Homecoming","Alex returns to Earth and finds her parents alive. She has the home she longed for, but can never forget the people she left on Aeterra."],"endSimulation":["A Perfect World","F.A.T.E. can simulate every life Alex could have lived. She chooses a world that cannot hurt her, but never quite becomes her own."],"endYunoire":["Beyond the Horizon","Yunoire and Alex leave the Sunset behind. The sea is vast; their future belongs to them, if they can bear the cost of leaving the others."],"endApollo":["The Golden Cage","Apollo's voice becomes the only certainty Alex has left. The ship sails on, its secrets undisturbed."],"endDrift":["Sea Glass","Apollo is gone, but so is Alex's faith in the expedition. She walks away from the crew with no destination."],"endJack":["A Shore of Our Own","Jack and Alex choose a smaller, uncertain life away from the expedition. This time, nobody chooses for them."],"endCanon":["Bonus Life","The Sunset sails on. Alex, Jack, and Yunoire face the unknown together. The experiment has not ended, but their choices are their own."],"endTogether":["Two Against the Tide","Alex and Yunoire admit what they have felt all along. With the crew free, they set their sights on a new horizon."],"endTruth":["Anomaly","Alex records what F.A.T.E. did and shares the evidence with the crew. The experiment's subjects are no longer willing to be subjects."]};
// Unified branching script, with legacy save migration.
N.dream=[5,"Dream","Alex",[["","monster"]]];
const OLD_SCENES={"canon_01":"arrival","canon_02":"arrival","canon_03":"jackRoom","canon_04":"deck","canon_05":"library","canon_06":"opal","canon_07":"port","canon_08":"port","canon_09":"gift","canon_10":"candy","canon_11":"warning","canon_12":"dinner","canon_13":"dorm","canon_14":"argument","canon_15":"tarot","canon_16":"tarot","canon_17":"dream","canon_18":"monster","canon_19":"panic","canon_20":"captain","canon_21":"report","canon_22":"antidote","canon_23":"kitchen","canon_24":"beach","canon_25":"paradise","canon_26":"paradise","canon_27":"morning","canon_28":"capture","canon_29":"wake","canon_30":"hospital","canon_31":"nova","canon_32":"simulation","canon_33":"verdict","canon_34":"escape","canon_35":"confront","canon_36":"reunion","canon_37":"sisters","canon_38":"finale","canon_39":"together","canon_40":"epilogue"};
Object.assign(N,SEAFOAM_ENDINGS.nodes);Object.assign(LINES,SEAFOAM_ENDINGS.lines);
delete E.endSilence;delete E.endDrift;delete E.endTogether;
E.endTruth=["The Anomaly","The simulation cannot predict the next page of Alex’s life. The Sunset sails toward an unknown future."];
N.silence[3]=[["Stand up for her before it is too late","confess",{resolve:1}]];
N.runaway[3]=[["Go back for the crew","confront",{resolve:1}]];
N.serpent[3]=[["Return to confront Apollo","confront"],["Talk to Yunoire about leaving","runaway"]];
N.verdict[3]=[["Return to Earth anyway","endingEarth"],["Stay inside F.A.T.E.","endingSimulation"],["Smash the data orb and escape","smash",{resolve:1}],["Look at the other timelines","anomalyQuestion"]];
N.command[3]=[["Resist the command","@resist"],["Lower my sword","endingApollo"]];
N.noAntidote[3]=[["Try to call for Yunoire","rescue"],["Give in","endingApollo"]];
N.rescue[3]=[["Take the antidote from Yunoire","shot",{antidote:1}],["Let Apollo decide what happens","endingApollo"]];
N.aftermath[3]=[["Speak to the crew","speech"]];
N.speech[3]=[["Stay with the crew","reunion"]];
N.together[3]=[["We'll face it together","finalJournal"],["Begin a life with Yunoire","endingYunoire"],["Begin a life with Jack","endingJack"],["Sail beyond F.A.T.E.'s predictions","endingAnomaly"]];
const ENDING_LEGACY={endSilence:"silence",endDrift:"speech",endTogether:"together"};
// Optional explicitly published Story Studio export. No data is applied until an export replaces the empty file.
const STUDIO_PUBLISHED=window.SEAFOAM_STORY_PROJECT;
if(STUDIO_PUBLISHED?.version===1&&STUDIO_PUBLISHED.nodes&&STUDIO_PUBLISHED.lines&&STUDIO_PUBLISHED.endings){
 const p=STUDIO_PUBLISHED,valid=Object.keys(N).every(id=>Array.isArray(p.nodes[id])&&Array.isArray(p.nodes[id][3])&&Array.isArray(p.lines[id])&&p.lines[id].length)&&Object.keys(E).every(id=>Array.isArray(p.endings[id]));
 if(valid){Object.assign(N,p.nodes);Object.assign(LINES,p.lines);Object.assign(E,p.endings)}
}
