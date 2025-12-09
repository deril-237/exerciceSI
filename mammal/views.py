from flask import Flask, render_template, request
from .core import facts, conclusions, backward_chainning, rules,EvaluateVeracity

app = Flask(__name__)

@app.route('/', methods=('GET', 'POST'))
def index(): 
  if(request.method == "GET"): 
    return render_template('index.html', facts=facts.values(), conclusions=conclusions.values())
  
  choose = request.form.get('choose')
  selected_facts = request.form.getlist('facts')
  errors = {}

  verification = True
  if(choose is None): 
    errors['choose'] = "S'il vous plait choissez un option"
    verification = False
  
  if(len(selected_facts) == 0): 
    errors['facts'] = 'Choisiez au moins une carateristique de votre animal'
    verification = False

  if(not verification): 
    return render_template('index.html', facts=facts.values(), conclusions=conclusions.values(), errors=errors)
  
  goal: EvaluateVeracity = {"assertion": conclusions[choose], "value": True}
  print(goal)
  base_facts: list[EvaluateVeracity] = [{"assertion": fact, 'value': fact['name'] in selected_facts} for fact in facts.values()]
  proof = backward_chainning(goal=goal, base_facts_evaluate=base_facts, rules=rules)
  print(proof)
  return render_template('result.html', goal=goal['assertion'], proof=proof)
  
if(__name__ == '__main__'):
  app.run(debug=True)