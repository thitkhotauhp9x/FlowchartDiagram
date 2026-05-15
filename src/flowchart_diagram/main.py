from langchain.agents import create_agent
from langchain_core.messages import HumanMessage
from langchain_openai import ChatOpenAI
import networkx as nx
import matplotlib.pyplot as plt

from hat.cat.diagrams.flowchart.models.flow_chart import FlowChart
from hat.cat.diagrams.flowchart.models.input_agent import InputAgent
from hat.cat.diagrams.flowchart.tools.decision_creator import create_decision
from hat.cat.diagrams.flowchart.tools.flow_chart_getter import get_flowchart
from hat.cat.diagrams.flowchart.tools.flow_creator import create_flow
from hat.cat.diagrams.flowchart.tools.process_creator import create_process
from hat.cat.diagrams.flowchart.tools.terminator_creator import create_terminator


def main():
    agent = create_agent(
        tools=[
            create_process,
            create_terminator,
            create_decision,
            create_flow,
            get_flowchart,
        ],
        model=ChatOpenAI(model="gpt-4o-mini"),
        response_format=FlowChart,
    )

    response = agent.invoke(
        InputAgent(
            messages=[
                HumanMessage(
                    content="Tạo flowchart để minh hoạ cách tìm giá trị nhỏ nhất trong một mảng số nguyên"
                )
            ]
        ),
    )
    structured_response: FlowChart = response["structured_response"]
    to_digraph(structured_response)


def to_digraph(flowchart: FlowChart):
    G = nx.DiGraph()

    for flow in flowchart.flows:
        G.add_edge(flow.source.data, flow.target.data)

    for node in [*flowchart.terminators, *flowchart.decisions, *flowchart.processes]:
        G.add_node(node.element_id.data, label=node.name)

    pos = nx.spring_layout(G)

    nx.draw(
        G, pos, with_labels=True, arrows=True, node_size=2000, node_color="lightblue"
    )

    plt.show()


if __name__ == "__main__":
    main()
