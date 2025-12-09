from typing import TypedDict

class Assertion(TypedDict): 
  name: str 
  label: str

class EvaluateVeracity(TypedDict): 
  assertion: Assertion
  value: bool

class Rule(TypedDict): 
  conditions: list[EvaluateVeracity]
  conclusion: EvaluateVeracity


def backward_chainning(goal: EvaluateVeracity, base_facts_evaluate: list[EvaluateVeracity],  rules: list[Rule]): 
  print(goal)
  result: None|bool = None
  # we verify if the goal in base_facts_evluate and true
  for base_fact_evaluate in base_facts_evaluate: 

   if goal["assertion"]["name"] == base_fact_evaluate["assertion"]["name"]: 
     result = base_fact_evaluate["value"] == goal["value"]
     break
  
  if(result is not None): 
    # goal in base_facts_evaluate
    return result
  
  for rule in rules:
    if(rule['conclusion']["assertion"]["name"] == goal["assertion"]["name"] and rule["conclusion"]["value"] == goal["value"]): 
   
      all_conditions_met = True
      for condition in rule["conditions"]:
        if not backward_chainning(condition, base_facts_evaluate, rules):
          all_conditions_met = False
          break
      
      # if all condition statisfy, goal is proof
      if all_conditions_met:
        result = True
  
  return result