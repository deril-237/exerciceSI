from .chaining import Assertion,  Rule
facts: dict[str, Assertion] = {
  "a_des_poils": {
    "name":"a_des_poils", 
    "label": "L'animale à des poils"
  }, 
  "donne_du_lait": {
    "name": "donne_du_lait",
    "label": "Il donne du lait"
  }, 
  "a_des_plumes" : {
    "name": "a_des_plumes", 
    "label": "Il a des plumes", 
  }, 
  "vole": {
    "name": "vole",
    "label": "Il vole", 
  }, 
  "pond_des_oeufs": {
    "name": "pond_des_oeufs", 
    "label": "Pont'il des oeufs"
  }, 
  "mange_viande": {
    "name": "mange_viande", 
    "label": "Mange t'il de la viande"
  }, 
  "a_sabots": {
    "name": "a_sabots", 
    "label": "A t'il des sabot",
  }, 
  "a_rayures": {
    "name": "a_rayures", 
    "label": "A t'il des rayures", 
  }, 
  "a_taches": {
    "name": "a_taches", 
    "label": "A t'il des taches"
  }, 
  "a_long_cou": {
    "name": "a_long_cou", 
    "label": "A t'il un long cou"
  },
}

conclusions: dict[str, Assertion] = {
  "mammifère": {
    "name": "mammifère", 
    "label": "mammifère", 
  }, 
  "oiseau": {
    "name": "oiseau", 
    "label": "oiseau"
  }, 
  "carnivore": {
    "name": "carnivore", 
    "label": "carnivore", 
  }, 
  "ongulé": {
    "name": "ongulé", 
    "label": "ongulé", 
  }, 
  "tigre": {
    "name": "tigre", 
    "label": "tigre",
  }, 
  "guépard": {
    "name": "guépard",
    "label": "guépard", 
  }, 
  "girafe": {
    "name": "girafe",
    "label": "girafe",  
  }, 
  "pingouin": {
    "name": "pingouin",
    "label": "pingouin",  
  }
}

rules: list[Rule] = [
    {
        "conditions": [
            {"assertion": facts["a_des_poils"], "value": True}
        ],
        "conclusion": {"assertion": conclusions["mammifère"], "value": True},
    },
    {
        "conditions": [
            {"assertion": facts["donne_du_lait"], "value": True}
        ],
        "conclusion": {"assertion": conclusions["mammifère"], "value": True},
    },
    {
        "conditions": [
            {"assertion": facts["a_des_plumes"], "value": True}
        ],
        "conclusion": {"assertion": conclusions["oiseau"], "value": True},
    },
    {
        "conditions": [
            {"assertion": facts["vole"], "value": True},
            {"assertion": facts["pond_des_oeufs"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["oiseau"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["mammifère"], "value": True},
            {"assertion": facts["mange_viande"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["carnivore"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["mammifère"], "value": True},
            {"assertion": facts["a_sabots"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["ongulé"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["carnivore"], "value": True},
            {"assertion": facts["a_rayures"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["tigre"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["carnivore"], "value": True},
            {"assertion": facts["a_taches"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["guépard"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["ongulé"], "value": True},
            {"assertion": facts["a_long_cou"], "value": True},
        ],
        "conclusion": {"assertion": conclusions["girafe"], "value": True},
    },
    {
        "conditions": [
            {"assertion": conclusions["oiseau"], "value": True},
            {"assertion": facts["vole"], "value": False},
        ],
        "conclusion": {"assertion": conclusions["pingouin"], "value": True},
    },
]
