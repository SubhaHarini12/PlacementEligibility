from langgraph.graph import StateGraph,START,END
from typing import TypedDict

class AssignmentState(TypedDict):
    name:str
    technical_score:int
    communication_score:int
    aptitude_score:int
    average:float
    result:str

def calculate_average(state:AssignmentState):
    average=(
        state["technical_score"]+state["communication_score"]+state["aptitude_score"]
    )/3
    return {"average":average}

def evaluate_performance(state:AssignmentState):
    if state["average"]>=80:
        result="Placement Ready"
    elif state["average"]>=60:
        result="Need Training"
    else:
        result="Not Eligibile yet"
    return {"result":result}

graph=StateGraph(AssignmentState)
graph.add_node("calculate",calculate_average)
graph.add_node("evaluate",evaluate_performance)
graph.add_edge(START,"calculate")
graph.add_edge("calculate","evaluate")
graph.add_edge("evaluate",END)

app=graph.compile()

result=app.invoke({
    "name":"Subha",
    "technical_score":85,
    "communication_score":75,
    "aptitude_score":80,
    "average":0,
    "result":""
})
print("Student Name:",result["name"])
print("Average:",result["average"])
print("Placement status:",result["result"])