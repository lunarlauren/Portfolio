/* SEAFOAM ending chapters. vo=existing/excerpt references the original screenplay; vo=text requires no new recording. */
const SEAFOAM_ENDINGS={
  "nodes": {
    "finalJournal": [
      13,
      "Deck",
      "",
      [
        [
          "",
          "epilogue"
        ]
      ]
    ],
    "endingYunoire": [
      13,
      "Library",
      "",
      [
        [
          "",
          "endYunoire"
        ]
      ]
    ],
    "endingJack": [
      13,
      "Deck",
      "",
      [
        [
          "",
          "endJack"
        ]
      ]
    ],
    "endingApollo": [
      12,
      "Deck",
      "",
      [
        [
          "I trust you.",
          "endApollo"
        ],
        [
          "I trust you.",
          "endApollo"
        ],
        [
          "I trust you.",
          "endApollo"
        ]
      ]
    ],
    "endingEarth": [
      11,
      "F.A.T.E. Labs",
      "Leo",
      [
        [
          "",
          "endEarth"
        ]
      ]
    ],
    "endingSimulation": [
      11,
      "Simulation room",
      "Nova",
      [
        [
          "",
          "perfectExplore"
        ]
      ]
    ],
    "perfectExplore": [
      11,
      "Library",
      "",
      [
        [
          "Visit Jack in the kitchen",
          "perfectJack"
        ],
        [
          "Visit Yunoire in the library",
          "perfectYunoire"
        ],
        [
          "Open the sketchbook",
          "perfectReveal"
        ]
      ]
    ],
    "perfectJack": [
      11,
      "Dining hall",
      "Jack",
      [
        [
          "",
          "perfectExplore"
        ]
      ]
    ],
    "perfectYunoire": [
      11,
      "Library",
      "Yunoire",
      [
        [
          "",
          "perfectExplore"
        ]
      ]
    ],
    "perfectReveal": [
      11,
      "Crew quarters",
      "",
      [
        [
          "",
          "endSimulation"
        ]
      ]
    ],
    "anomalyQuestion": [
      11,
      "Simulation room",
      "Leo",
      [
        [
          "",
          "anomalyArchive"
        ]
      ]
    ],
    "anomalyArchive": [
      11,
      "Simulation room",
      "",
      [
        [
          "Predict another future",
          "verdict"
        ],
        [
          "Continue the experiment",
          "endingSimulation"
        ],
        [
          "Stop predicting",
          "smash",
          {
            "anomaly": 1,
            "resolve": 1
          }
        ]
      ]
    ],
    "endingAnomaly": [
      13,
      "Deck",
      "",
      [
        [
          "",
          "endTruth"
        ]
      ]
    ]
  },
  "lines": {
    "finalJournal": [
      {
        "place": "Deck",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "After dinner, Alex walks out onto the deck. The Sunset is still sailing.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "",
        "speaker": "Alex",
        "text": "There is still so much I haven’t seen.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She turns to a blank page.",
        "motion": "none",
        "vo": "text",
        "effect": "blank"
      }
    ],
    "endingYunoire": [
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "Alex finds Yunoire alone in the library.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Yunoire",
        "text": "You know, I spent so much time trying to find Nova that I never really thought about what I would do afterward.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Alex",
        "text": "What do you want to do?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Yunoire",
        "text": "I don't know. Nobody's ever really asked me that.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Alex",
        "text": "Well, we could figure it out.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Yunoire",
        "text": "Ummm… I have no idea. But, We’ll figure it out as we go along!",
        "motion": "none",
        "vo": "existing",
        "voRef": "38:9"
      },
      {
        "place": "Island beach",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "Several months later. A small research station overlooks the ocean. Alex documents wildlife while Yunoire explores beneath the waves.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Island beach",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "Yunoire emerges from the water holding a particularly strange creature. Alex looks at her overflowing sketchbook.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Island beach",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Alex",
        "text": "Seriously?",
        "motion": "none",
        "vo": "text",
        "leftEmotion": "surprised",
        "rightEmotion": "happy"
      },
      {
        "place": "Island beach",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "Yunoire grins. There is no map for what comes next.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "endingJack": [
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Alex sits beside Jack after the crew has dispersed.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "Everything is okay now, right?",
        "motion": "none",
        "vo": "existing",
        "voRef": "36:10"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Alex",
        "text": "I don’t know… it doesn’t feel like it.",
        "motion": "none",
        "vo": "existing",
        "voRef": "36:11"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "That’s okay. I’m here for you. It takes some time to feel normal again.",
        "motion": "none",
        "vo": "existing",
        "voRef": "36:12"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Alex",
        "text": "Do you ever think about doing something normal?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "Like what?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Alex",
        "text": "I don't know. Having somewhere to live. Knowing where I'll be tomorrow.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "Sounds expensive.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Alex laughs.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "But, yeah. Sometimes.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Port",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Several months later. Jack runs a small restaurant near the coast. Alex’s illustrations cover the walls.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Port",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Jack places a plate of unusual food in front of her.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Port",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Alex",
        "text": "These aren't worms again, are they?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Port",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Jack smiles as the restaurant fills with customers.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "endingApollo": [
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Apollo",
        "speaker": "",
        "text": "Alex lowers her sword. Her fingers no longer feel like her own.",
        "motion": "none",
        "vo": "text",
        "effect": "cage"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Apollo",
        "speaker": "Apollo",
        "text": "Alex, calm down. I really do care what you think",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "35:11"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "Some time later. Alex sits at her desk, drawing the same creature over and over.",
        "motion": "none",
        "vo": "text",
        "effect": "cage"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She tries the door. Locked.",
        "motion": "none",
        "vo": "text",
        "effect": "cage"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She opens her sketchbook. The drawings remain, but her notes have been crossed out.",
        "motion": "none",
        "vo": "text",
        "effect": "crossed"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "Apollo",
        "speaker": "Apollo",
        "text": "your sketches look great.",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "4:7"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "Apollo",
        "speaker": "",
        "text": "There is only one answer left.",
        "motion": "none",
        "vo": "text",
        "effect": "cage"
      }
    ],
    "endingEarth": [
      {
        "place": "F.A.T.E. Labs",
        "left": "Alex",
        "right": "Leo",
        "speaker": "Leo",
        "text": "if you want to go home, we can send you back to Earth.",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "30:25"
      },
      {
        "place": "F.A.T.E. Labs",
        "left": "Alex",
        "right": "Leo",
        "speaker": "",
        "text": "Alex accepts. The light takes her back to Earth.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulated childhood home",
        "left": "Alex",
        "right": "Mom",
        "speaker": "",
        "text": "Her parents embrace her. This time, there is no data orb to disconnect from.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulated childhood home",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "One year later. Her bedroom is familiar, but somehow it feels smaller.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulated childhood home",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She tries to draw Yunoire from memory. Then Jack. Some details no longer come to her.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Simulated childhood home",
        "left": "Alex",
        "right": "",
        "speaker": "Alex",
        "text": "I don't know what happened to them.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulated childhood home",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She looks at her computer, waiting for another message to appear. Nothing happens.",
        "motion": "none",
        "vo": "text",
        "effect": "blank"
      }
    ],
    "endingSimulation": [
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "Nova",
        "text": "We have an astounding 97.86% accuracy.",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "31:2"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "",
        "text": "Alex agrees. The room fades away.",
        "motion": "none",
        "vo": "text",
        "effect": "glitch"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "She wakes aboard the Sunset. Everything feels right.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Jack",
        "right": "Yunoire",
        "speaker": "",
        "text": "Jack and Yunoire are waiting in the library. Nobody argues. Nobody gets hurt.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Jack",
        "right": "Yunoire",
        "speaker": "Jack",
        "text": "Morning, Alex!",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Jack",
        "right": "Yunoire",
        "speaker": "Yunoire",
        "text": "We're so glad you're here.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "perfectExplore": [
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "Every room is familiar. The same people wait for Alex in the same places.",
        "motion": "none",
        "vo": "text",
        "effect": "glitch"
      }
    ],
    "perfectJack": [
      {
        "place": "Dining hall",
        "left": "Alex",
        "right": "Jack",
        "speaker": "Jack",
        "text": "Morning, Alex!",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Dining hall",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "He puts a plate on the table, just as he did yesterday.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "perfectYunoire": [
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "Yunoire",
        "text": "We're so glad you're here.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Library",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "She turns the same page again.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "perfectReveal": [
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "Alex discovers drawings she has never made.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "Alex",
        "text": "Did I draw these?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "Outside, the waves repeat in exactly the same pattern.",
        "motion": "none",
        "vo": "text",
        "effect": "glitch"
      },
      {
        "place": "Simulation room",
        "left": "",
        "right": "Nova",
        "speaker": "Nova",
        "text": "Sometimes it’s enough just to know what would happen.",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "31:7"
      },
      {
        "place": "Crew quarters",
        "left": "Alex",
        "right": "",
        "speaker": "",
        "text": "The same morning. The same music. Again.",
        "motion": "none",
        "vo": "text",
        "effect": "glitch"
      }
    ],
    "anomalyQuestion": [
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Leo",
        "speaker": "Leo",
        "text": "The Alex in our simulation keeps giving me one reason or the other. I think you had both. If you can help me understand what we missed, we might actually finish this thing. But you’ve barely had time to sit up. What do you want to know?",
        "motion": "none",
        "vo": "existing",
        "voRef": "30:21"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Leo",
        "speaker": "Alex",
        "text": "How many times have you done this?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Leo",
        "speaker": "",
        "text": "Leo stops writing. The images around them flicker.",
        "motion": "none",
        "vo": "text",
        "effect": "archive"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "Nova",
        "text": "Sometimes it’s enough just to know what would happen.",
        "motion": "none",
        "vo": "excerpt",
        "voRef": "31:7"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "Alex",
        "text": "That's why you're still here, isn't it?",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "Alex",
        "text": "You already know how Yunoire would react. But you've never actually given her the chance to react.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Simulation room",
        "left": "Alex",
        "right": "Nova",
        "speaker": "Alex",
        "text": "None of us have a choice if you only let us make the ones you want.",
        "motion": "none",
        "vo": "text"
      }
    ],
    "anomalyArchive": [
      {
        "place": "Simulation room",
        "left": "",
        "right": "",
        "speaker": "",
        "text": "F.A.T.E. // EXPERIMENT CONTROL\nPrevious timelines recovered. Prediction system awaiting instruction.",
        "motion": "none",
        "vo": "text",
        "effect": "archive"
      }
    ],
    "endingAnomaly": [
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Yunoire",
        "speaker": "",
        "text": "The Sunset sails toward an unexplored region of Aeterra. F.A.T.E.'s archive can no longer predict where it will go.",
        "motion": "none",
        "vo": "text"
      },
      {
        "place": "Deck",
        "left": "Alex",
        "right": "Jack",
        "speaker": "",
        "text": "Alex opens her sketchbook. The pages hold everything she has discovered, not everything she is supposed to become.",
        "motion": "none",
        "vo": "text",
        "effect": "journal"
      },
      {
        "place": "Deck",
        "left": "",
        "right": "",
        "speaker": "",
        "text": "For the first time, the system cannot generate a picture of what comes next.",
        "motion": "none",
        "vo": "text",
        "effect": "blank"
      },
      {
        "place": "Deck",
        "left": "",
        "right": "",
        "speaker": "",
        "text": "A blank page.",
        "motion": "none",
        "vo": "text",
        "effect": "blank"
      }
    ]
  }
};
